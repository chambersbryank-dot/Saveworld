#!/usr/bin/env python3
"""Regenerate or verify data/teacher-sheets/released-manifest.json.

  --write            rewrite the manifest from the PDFs in this checkout
  --verify           exit 1 if any listed PDF changed or disappeared, or a PDF is not listed
  --sheet Argo       limit verification (or writing) to one sheet

Standard library only.
"""
import argparse
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
MAN = ROOT / "data/teacher-sheets/released-manifest.json"


def pdfs():
    from teacher_sheet_numbers_check import slug_map, classify_doc
    slugs = slug_map(ROOT)
    rows = []
    paths = sorted((ROOT / "assets/teacher-sheets").glob("*-teacher-sheet.pdf"))
    paths += sorted((ROOT / "docs/tes").rglob("*.pdf"))
    for p in paths:
        rel = str(p.relative_to(ROOT))
        if rel.startswith("assets/teacher-sheets/"):
            sheet = p.name[: -len("-teacher-sheet.pdf")]
        else:
            sheet, _, _ = classify_doc(rel, slugs)
        rows.append({"path": rel, "sheet": sheet,
                     "sha256": hashlib.sha256(p.read_bytes()).hexdigest(),
                     "bytes": p.stat().st_size})
    return rows


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--verify", action="store_true")
    ap.add_argument("--sheet", action="append", default=[])
    args = ap.parse_args()
    rows = pdfs()
    if args.sheet:
        rows = [r for r in rows if r["sheet"] in set(args.sheet)]
    if args.write:
        old = json.loads(MAN.read_text(encoding="utf-8")) if MAN.exists() else {"files": []}
        if args.sheet:
            keep = [f for f in old.get("files", []) if f.get("sheet") not in set(args.sheet)]
            rows = sorted(keep + rows, key=lambda r: r["path"])
        out = {"title": "Released teacher-sheet PDF manifest",
               "note": "sha256 of every committed teacher-sheet PDF. Verify with --verify.",
               "files": rows}
        MAN.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(f"wrote {MAN.relative_to(ROOT)}: {len(rows)} files")
        return 0
    if not MAN.exists():
        print("manifest missing")
        return 1
    listed = {f["path"]: f for f in json.loads(MAN.read_text(encoding="utf-8"))["files"]}
    if args.sheet:
        listed = {k: v for k, v in listed.items() if v.get("sheet") in set(args.sheet)}
    current = {r["path"]: r for r in rows}
    bad = 0
    for path, f in sorted(listed.items()):
        if path not in current:
            print("MISSING", path); bad += 1
        elif current[path]["sha256"] != f["sha256"]:
            print("CHANGED", path); bad += 1
    for path in sorted(set(current) - set(listed)):
        print("NEW", path); bad += 1
    print(f"manifest files checked: {len(listed)}; problems: {bad}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
