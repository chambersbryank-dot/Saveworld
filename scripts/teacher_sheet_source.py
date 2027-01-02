#!/usr/bin/env python3
"""Single-source rules for Saving Planets teacher sheets (Dec 29, 2026 amendment).

data/teacher-sheets/en/<Sheet>.json is the one authoritative source of a sheet's content.
data/teacher-sheets/tes/<Sheet>.json is a Tes *edition overlay*. Before this change the Tes
builder applied the overlay last (t.update(overlay["set"])), so any content key stored in the
overlay replaced the English source. On PR #966 that put the old Coral Reef Watch and Sargassum
answer text back into the Tes PDFs after the English source had been corrected.

Rules now:
  * Content keys in the overlay's "set" are used only when the English source does not have
    that key (older-format sources that keep tasks/answers instead of student_pages).
    When the source has the key, the source wins and the overlay value is ignored.
  * Only EDITION_KEYS (Tes presentation, links, review rows, version labels) may still be set
    by the overlay.
  * "replace" pairs are edition wording. A pair whose text is gone from the source is reported
    as stale instead of silently skipped, and --strict-overlay turns stale pairs into errors.
  * overlay_drift() lists every content key or replacement where the overlay disagrees with the
    source, so a stale overlay is visible before anything is built.
"""
import copy
import json
from pathlib import Path

EDITION_KEYS = {
    "slug", "lang", "site_links", "review", "review_required", "license", "license_url",
    "keywords", "extension", "extension_required", "released_pdf_sha256",
}
# Keys that describe the edition rather than the lesson content.
LABEL_KEYS = {"version", "sources_checked", "date_published", "date_modified"}


def load_overlay(root, sheet):
    p = Path(root) / "data/teacher-sheets/tes" / f"{sheet}.json"
    if not p.exists():
        return None
    return json.loads(p.read_text(encoding="utf-8"))


def _enc(s):
    return json.dumps(s, ensure_ascii=False)[1:-1]


def apply_tes_overlay(d, overlay, strict=False):
    """Return (tes_data, notes). The English source d is never overridden on content keys."""
    notes = {"ignored_overlay_keys": [], "filled_from_overlay": [], "stale_replacements": [],
             "edition_keys_from_overlay": []}
    s = json.dumps(d, ensure_ascii=False)
    for a, b in overlay.get("replace", []):
        ea, eb = _enc(a), _enc(b)
        if ea not in s:
            if (eb and eb in s) or (not eb):
                continue  # the source already carries the Tes wording
            notes["stale_replacements"].append(a[:120])
            if strict:
                raise SystemExit(f"Tes overlay replacement not found and not already applied: {a[:80]}")
            continue
        s = s.replace(ea, eb)
    t = json.loads(s)
    for k in overlay.get("drop", []):
        t.pop(k, None)
    for k, v in overlay.get("set", {}).items():
        if k in EDITION_KEYS or k in LABEL_KEYS:
            t[k] = copy.deepcopy(v)
            notes["edition_keys_from_overlay"].append(k)
        elif k not in t:
            t[k] = copy.deepcopy(v)
            notes["filled_from_overlay"].append(k)
        elif k == "glance" and _legacy_glance(t, v):
            t[k] = _merge_glance(t[k], v)
            notes["filled_from_overlay"].append("glance: What is included row")
        elif t[k] != v:
            notes["ignored_overlay_keys"].append(k)  # source wins
    return t, notes


def _legacy_glance(t, overlay_glance):
    """Older-format English source (tasks, no student_pages) whose glance lacks the Tes
    'What is included' row that the overlay adds. Only that presentation row is taken."""
    if "student_pages" in t or not isinstance(t.get("glance"), list):
        return False
    src_labels = {r[0] for r in t["glance"] if isinstance(r, list) and r}
    return any(isinstance(r, list) and r and r[0] == "What is included" for r in overlay_glance) \
        and "What is included" not in src_labels


def _merge_glance(src, overlay_glance):
    row = next(r for r in overlay_glance if isinstance(r, list) and r and r[0] == "What is included")
    out = list(src)
    idx = next((i + 1 for i, r in enumerate(out) if isinstance(r, list) and r and r[0] == "Time"), len(out))
    out.insert(idx, copy.deepcopy(row))
    return out


def overlay_drift(d, overlay):
    """Content disagreements between the English source and its Tes overlay."""
    drift = []
    if overlay is None:
        return drift
    dropped = set(overlay.get("drop", []))
    for k, v in overlay.get("set", {}).items():
        if k in EDITION_KEYS or k in LABEL_KEYS or k in dropped:
            continue
        if k in d and d[k] != v:
            if k == "glance" and _legacy_glance(d, v) and _merge_glance(d[k], v) == v:
                continue  # only the Tes "What is included" presentation row
            drift.append({"key": k, "kind": "overlay set differs from source (source wins)"})
    s = json.dumps(d, ensure_ascii=False)
    for a, b in overlay.get("replace", []):
        if _enc(a) not in s and not ((_enc(b) and _enc(b) in s) or not b):
            drift.append({"key": "replace", "kind": "stale replacement", "old": a[:120]})
    return drift
