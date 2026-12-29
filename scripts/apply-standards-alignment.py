#!/usr/bin/env python3
"""Inject schema.org educationalAlignment JSON-LD and a compact Standards & outcomes alignment box
into every Saving Planets course page across all six languages (en, fr, es, ar, it, he).

Idempotent post-process step driven by data/standards-alignment.json and scripts/courses/years.json.
Usage:
    python3 scripts/apply-standards-alignment.py           # apply to all 180 course pages
    python3 scripts/apply-standards-alignment.py --check   # verify all 180 pages are up to date
"""
import argparse
import html
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LANGS = ("en", "fr", "es", "ar", "it", "he")
START_MARK = "<!-- STANDARDS:START -->"
END_MARK = "<!-- STANDARDS:END -->"

LD_RX = re.compile(
    r'(<script[^>]*type="application/ld\+json"[^>]*>)(.*?)(</script>)',
    re.S | re.I,
)
BLOCK_RX = re.compile(
    re.escape(START_MARK) + r".*?" + re.escape(END_MARK),
    re.S,
)
OUTCOMES_RX = re.compile(r'(<section id="outcomes">.*?)(</section>)', re.S)


def build_alignments(course_cfg: dict, frameworks: dict) -> list[dict]:
    items: list[dict] = []
    abet_so = frameworks["abet_so"]
    for num in course_cfg.get("abet_so", []):
        o = abet_so["outcomes"][num]
        items.append({
            "@type": "AlignmentObject",
            "alignmentType": "teaches",
            "educationalFramework": abet_so["name"],
            "targetName": o["targetName"],
            "targetUrl": abet_so["url"],
        })
    abet_aero = frameworks["abet_aero"]
    for key in course_cfg.get("abet_aero", []):
        c = abet_aero["criteria"][key]
        items.append({
            "@type": "AlignmentObject",
            "alignmentType": "teaches",
            "educationalFramework": abet_aero["name"],
            "targetName": c["targetName"],
            "targetUrl": abet_aero["url"],
        })
    exams = frameworks["exams"]
    for key in course_cfg.get("exams", []):
        ex = exams[key]
        items.append({
            "@type": "AlignmentObject",
            "alignmentType": "educationalLevel",
            "educationalFramework": ex["framework"],
            "targetName": ex["targetName"],
            "targetUrl": ex["url"],
        })
    return items


def build_html_box(course_cfg: dict, data: dict, lang: str) -> str:
    fw = data["frameworks"]
    i18n = data["i18n"]
    sep = "، " if lang == "ar" else ", "

    parts = [
        START_MARK,
        '<div class="crs-card" id="standards-alignment">',
        f'<h3>{html.escape(i18n["heading"][lang])}</h3>',
    ]

    so_nums = course_cfg.get("abet_so", [])
    if so_nums:
        so_items = []
        for n in so_nums:
            desc = html.escape(fw["abet_so"]["outcomes"][n]["short"][lang])
            num_html = n if lang == "en" else f'<bdi dir="ltr">{n}</bdi>'
            so_items.append(f"{num_html} ({desc})")
        parts.append(
            f'<p><strong>{i18n["abet_so_prefix"][lang]}</strong> {sep.join(so_items)}.</p>'
        )

    aero_keys = course_cfg.get("abet_aero", [])
    if aero_keys:
        aero_items = [
            html.escape(fw["abet_aero"]["criteria"][k]["label"][lang])
            for k in aero_keys
        ]
        parts.append(
            f'<p><strong>{i18n["abet_aero_prefix"][lang]}</strong> {sep.join(aero_items)}.</p>'
        )

    exam_keys = course_cfg.get("exams", [])
    if exam_keys:
        exam_items = []
        for k in exam_keys:
            name = html.escape(fw["exams"][k]["name"])
            exam_items.append(
                name if lang == "en" else f'<bdi dir="ltr" lang="en">{name}</bdi>'
            )
        parts.append(
            f'<p><strong>{i18n["exam_prefix"][lang]}</strong> {sep.join(exam_items)}.</p>'
        )

    parts.append(f'<p class="crs-note">{i18n["disclaimer"][lang]}</p>')
    parts.append("</div>")
    parts.append(END_MARK)
    return "".join(parts)


def update_jsonld(page_html: str, alignments: list[dict]) -> tuple[str, bool]:
    updated = False

    def repl(m: re.Match) -> str:
        nonlocal updated
        prefix, raw, suffix = m.group(1), m.group(2), m.group(3)
        try:
            obj = json.loads(raw)
        except Exception:
            return m.group(0)
        t = obj.get("@type")
        is_course = t == "Course" or (isinstance(t, list) and "Course" in t)
        if not is_course:
            return m.group(0)
        obj["educationalAlignment"] = alignments
        updated = True
        # Preserve compact single-line JSON-LD style used across course pages
        dumped = json.dumps(obj, ensure_ascii=False, separators=(",", ":"))
        return f"{prefix}{dumped}{suffix}"

    new_html = LD_RX.sub(repl, page_html)
    return new_html, updated


def update_box(page_html: str, box_html: str) -> tuple[str, bool]:
    if START_MARK in page_html and END_MARK in page_html:
        return BLOCK_RX.sub(lambda _: box_html, page_html, count=1), True
    m = OUTCOMES_RX.search(page_html)
    if not m:
        return page_html, False
    new_html = page_html[:m.start(2)] + box_html + page_html[m.start(2):]
    return new_html, True


def main() -> int:
    ap = argparse.ArgumentParser(description="Apply standards alignment metadata to all Saving Planets course pages.")
    ap.add_argument("--check", action="store_true", help="Check that all pages are up to date without writing.")
    args = ap.parse_args()

    years = json.loads((ROOT / "scripts/courses/years.json").read_text(encoding="utf-8"))["years"]
    pages = [p for y in years for p in y["pages"]]
    data = json.loads((ROOT / "data/standards-alignment.json").read_text(encoding="utf-8"))
    courses = data["courses"]

    missing_cfg = [p for p in pages if p not in courses]
    if missing_cfg:
        print(f"ERROR: missing course mappings in data/standards-alignment.json: {missing_cfg}", file=sys.stderr)
        return 1

    changed = 0
    errors = []
    for lang in LANGS:
        for page in pages:
            fp = ROOT / (page if lang == "en" else f"{lang}/{page}")
            if not fp.exists():
                errors.append(f"missing file: {fp}")
                continue
            orig = fp.read_text(encoding="utf-8")
            cfg = courses[page]
            alignments = build_alignments(cfg, data["frameworks"])
            box = build_html_box(cfg, data, lang)

            s, ld_ok = update_jsonld(orig, alignments)
            if not ld_ok:
                errors.append(f"no Course JSON-LD found: {fp}")
                continue
            s, box_ok = update_box(s, box)
            if not box_ok:
                errors.append(f"no <section id=outcomes> found: {fp}")
                continue

            if s != orig:
                changed += 1
                if not args.check:
                    fp.write_text(s, encoding="utf-8")

    if errors:
        for e in errors:
            print("ERROR:", e, file=sys.stderr)
        return 1

    if args.check:
        if changed:
            print(f"OUT OF DATE: {changed} course pages need scripts/apply-standards-alignment.py", file=sys.stderr)
            return 1
        print(f"OK: all {len(pages) * len(LANGS)} course pages have up-to-date standards alignment.")
        return 0

    print(f"Updated {changed} of {len(pages) * len(LANGS)} course pages.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
