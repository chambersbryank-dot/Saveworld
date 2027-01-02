#!/usr/bin/env python3
"""Regenerate or verify data/teacher-sheets/released-manifest.json.

  --write            rewrite candidate file hashes from the PDFs in this checkout.
                     Hosts, lifecycle, reviewer GOs and recorded receipts are preserved.
                     --write never grants approval and never drops historic host rows.
  --verify           exit 1 if any listed PDF changed or disappeared, or a PDF is not listed
  --sheet Argo       limit verification (or writing) to one sheet

released-manifest.json is the single release record. host-receipts.json is supporting
evidence. Content hash is SHA-256 of normalized pdftotext output.
"""
import argparse
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
MAN = ROOT / "data/teacher-sheets/released-manifest.json"
LEDGER = ROOT / "data/teacher-sheets/corrections-ledger.json"
RECEIPTS = ROOT / "data/teacher-sheets/host-receipts.json"
RECEIPT_FIELDS = ("listing_url", "date_checked", "note", "status", "hosted_content_hash")
URL_RX = re.compile(r"https://[^\s)>\"]+")
DATE_RX = re.compile(
    r"(?:(?:Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|Jun(?:e)?|"
    r"Jul(?:y)?|Aug(?:ust)?|Sep(?:tember)?|Oct(?:ober)?|Nov(?:ember)?|"
    r"Dec(?:ember)?)\s+\d{1,2},\s+\d{4}|\d{4}-\d{2}-\d{2})"
)
LIFECYCLE = (
    "in_development",
    "independent_review",
    "release_ready",
    "live_verified",
    "redistribution_pending",
    "complete",
    "draft",
)
PRESERVE_TOP = (
    "title", "note", "lifecycle_values", "release_record", "hosts_note",
)


def configure(root):
    """Point manifest paths at a checkout. Tests use this for scratch promotions."""
    global ROOT, MAN, LEDGER, RECEIPTS
    ROOT = Path(root).resolve()
    MAN = ROOT / "data/teacher-sheets/released-manifest.json"
    LEDGER = ROOT / "data/teacher-sheets/corrections-ledger.json"
    RECEIPTS = ROOT / "data/teacher-sheets/host-receipts.json"


def normalize_pdf_text(text):
    return re.sub(r"\s+", " ", text or "").strip()


def content_sha256(path):
    p = subprocess.run(["pdftotext", "-layout", str(path), "-"], capture_output=True)
    if p.returncode != 0:
        raise RuntimeError(f"pdftotext failed for {path}")
    text = normalize_pdf_text(p.stdout.decode("utf-8", "replace"))
    if not text:
        raise RuntimeError(f"pdftotext returned empty text for {path}")
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def language_of(rel):
    parts = Path(rel).parts
    if len(parts) >= 3 and parts[0] == "docs" and parts[1] == "tes" and parts[2] in ("ar", "es", "it", "fr", "he"):
        return parts[2]
    return "en"


def host_rows_for_sheet(sheet, lang, ledger):
    hosts = {}
    for entry in ledger.get("entries", []):
        if entry.get("sheet") != sheet:
            continue
        for host, note in (entry.get("hosts") or {}).items():
            hosts.setdefault(host, note if isinstance(note, str) else "")
    rows = []
    for host, note in hosts.items():
        urls = URL_RX.findall(note or "")
        dates = DATE_RX.findall(note or "")
        rows.append({
            "host": host,
            "language": lang,
            "listing_url": urls[0] if urls else None,
            "hosted_content_hash": None,
            "date_checked": dates[0] if dates else None,
            "status": None,
            "note": note or None,
        })
    return rows


def load_receipts():
    if not RECEIPTS.exists():
        return []
    data = json.loads(RECEIPTS.read_text(encoding="utf-8"))
    return data.get("receipts") or []


def blank_host_row(host, lang):
    return {
        "host": host,
        "language": lang,
        "listing_url": None,
        "hosted_content_hash": None,
        "date_checked": None,
        "status": None,
        "note": None,
    }


def apply_recorded_receipt(row, receipt):
    for field in RECEIPT_FIELDS:
        if receipt.get(field) is not None:
            row[field] = receipt[field]
    return row


def apply_host_parity(row, content_hash):
    hosted = row.get("hosted_content_hash")
    if not hosted or not content_hash:
        return row
    if hosted == content_hash:
        return row
    row["status"] = "redistribution_pending"
    return row


def merge_host_rows(sheet, lang, path, ledger, prev_hosts=None, receipts=None, content_hash=None):
    """Seed hosts from the ledger, then keep recorded publication receipts."""
    rows = host_rows_for_sheet(sheet, lang, ledger)
    by_key = {(row["host"], row["language"]): row for row in rows}
    for receipt in receipts or []:
        if receipt.get("path") != path or receipt.get("language") != lang:
            continue
        key = (receipt.get("host"), receipt.get("language"))
        row = by_key.get(key)
        if row is None:
            row = blank_host_row(receipt.get("host"), lang)
            rows.append(row)
            by_key[key] = row
        apply_recorded_receipt(row, receipt)
    for prev in prev_hosts or []:
        key = (prev.get("host"), prev.get("language"))
        row = by_key.get(key)
        if row is None:
            rows.append(dict(prev))
            by_key[key] = rows[-1]
            continue
        for field in RECEIPT_FIELDS:
            if prev.get(field) is not None and row.get(field) is None:
                row[field] = prev[field]
        if prev.get("listing_url") and not row.get("listing_url"):
            apply_recorded_receipt(row, prev)
    if content_hash:
        for row in rows:
            apply_host_parity(row, content_hash)
    return rows


def pdfs(old_files=None, candidate=True):
    from teacher_sheet_numbers_check import slug_map, classify_doc
    slugs = slug_map(ROOT)
    ledger = json.loads(LEDGER.read_text(encoding="utf-8")) if LEDGER.exists() else {"entries": []}
    receipts = load_receipts()
    old = {f["path"]: f for f in (old_files or [])}
    rows = []
    paths = sorted((ROOT / "assets/teacher-sheets").glob("*-teacher-sheet.pdf"))
    paths += sorted((ROOT / "docs/tes").rglob("*.pdf"))
    for p in paths:
        rel = str(p.relative_to(ROOT))
        if rel.startswith("assets/teacher-sheets/"):
            sheet = p.name[: -len("-teacher-sheet.pdf")]
        else:
            sheet, _, _ = classify_doc(rel, slugs)
        lang = language_of(rel)
        prev = old.get(rel, {})
        byte_hash = hashlib.sha256(p.read_bytes()).hexdigest()
        try:
            content_hash = content_sha256(p)
        except RuntimeError:
            content_hash = prev.get("content_sha256")
        same_content = prev.get("content_sha256") == content_hash and content_hash
        lifecycle = prev.get("lifecycle")
        reviewer_gos = list(prev.get("reviewer_gos") or [])
        if candidate:
            # Candidate rebuilds never keep a previous approval after the bytes change.
            if prev.get("sha256") and prev.get("sha256") != byte_hash:
                lifecycle = "draft"
                reviewer_gos = []
            elif rel.startswith("assets/teacher-sheets/"):
                from teacher_sheet_release import pdf_release_state
                if pdf_release_state(str(p)) == "draft":
                    lifecycle = "draft"
                    reviewer_gos = []
                elif lifecycle == "draft":
                    # A previous candidate write must not keep an identical approved edition draft.
                    lifecycle = None
        rows.append({
            "path": rel,
            "sheet": sheet,
            "language": lang,
            "sha256": byte_hash,
            "content_sha256": content_hash,
            "bytes": p.stat().st_size,
            "lifecycle": lifecycle if lifecycle in LIFECYCLE or lifecycle is None else "draft",
            "reviewer_gos": reviewer_gos if same_content or prev.get("sha256") == byte_hash else [],
            "hosts": merge_host_rows(
                sheet, lang, rel, ledger, prev.get("hosts"), receipts, content_hash
            ),
        })
    return rows


def write_manifest(rows, old):
    out = {k: old[k] for k in PRESERVE_TOP if k in old}
    out["title"] = old.get("title") or "Released teacher-sheet PDF manifest"
    out["note"] = (
        "sha256 of PDF bytes and content_sha256 of normalized pdftotext output. "
        "Verify with --verify. Unknown host receipts stay null. Recorded receipts, "
        "hosts and lifecycle fields are kept on --write. Candidate --write never grants approval."
    )
    out["lifecycle_values"] = list(LIFECYCLE)
    out["release_record"] = "data/teacher-sheets/released-manifest.json"
    out["files"] = rows
    MAN.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--verify", action="store_true")
    ap.add_argument("--sheet", action="append", default=[])
    ap.add_argument("--root", default=str(ROOT))
    args = ap.parse_args()
    configure(args.root)
    old = json.loads(MAN.read_text(encoding="utf-8")) if MAN.exists() else {"files": []}
    rows = pdfs(old.get("files"), candidate=True)
    if args.sheet:
        rows = [r for r in rows if r["sheet"] in set(args.sheet)]
    if args.write:
        if args.sheet:
            keep = [f for f in old.get("files", []) if f.get("sheet") not in set(args.sheet)]
            rows = sorted(keep + rows, key=lambda r: r["path"])
        write_manifest(rows, old)
        print(f"wrote {MAN.relative_to(ROOT)}: {len(rows)} files")
        return 0
    if not MAN.exists():
        print("manifest missing")
        return 1
    listed = {f["path"]: f for f in old["files"]}
    if args.sheet:
        listed = {k: v for k, v in listed.items() if v.get("sheet") in set(args.sheet)}
    current = {r["path"]: r for r in rows}
    bad = 0
    for path, f in sorted(listed.items()):
        if path not in current:
            print("MISSING", path)
            bad += 1
            continue
        byte_same = current[path]["sha256"] == f.get("sha256")
        recorded_content = f.get("content_sha256")
        if not f.get("sha256"):
            print("MISSING_HASH", path)
            bad += 1
            continue
        if recorded_content:
            content_same = current[path]["content_sha256"] == recorded_content
            if byte_same and content_same:
                if "hosts" in f and not current[path].get("hosts") and f.get("hosts"):
                    print("HOSTS_DROPPED", path)
                    bad += 1
                continue
            if (not byte_same) and content_same:
                print("SAME_CONTENT_NEW_BYTES", path)
                bad += 1
            else:
                print("CHANGED", path)
                bad += 1
        elif not byte_same:
            print("CHANGED", path)
            bad += 1
        if f.get("hosts") and not current[path].get("hosts"):
            print("HOSTS_DROPPED", path)
            bad += 1
    for path in sorted(set(current) - set(listed)):
        print("NEW", path)
        bad += 1
    print(f"manifest files checked: {len(listed)}; problems: {bad}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
