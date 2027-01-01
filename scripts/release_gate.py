#!/usr/bin/env python3
"""Teacher-sheet release gate.

  python3 scripts/release_gate.py --sheet Argo --lang en --commit HEAD

Exit 0 only when the sheet+language is release_ready at the given commit:
  * no open material ledger entry for that sheet
  * manifest content hash matches the built PDF
  * two reviewer GOs are recorded on the manifest record

Unknown receipts stay unknown. This script never invents a GO or a host hash.
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from teacher_sheet_manifest import content_sha256  # noqa: E402

MATERIAL_TYPES = {"calculation", "currency"}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--sheet", required=True)
    ap.add_argument("--lang", required=True)
    ap.add_argument("--commit", default="HEAD")
    args = ap.parse_args()

    sha = subprocess.run(["git", "-C", str(ROOT), "rev-parse", "--verify", args.commit + "^{commit}"],
                         capture_output=True, text=True)
    if sha.returncode != 0:
        print(f"unknown commit {args.commit}")
        return 1
    commit = sha.stdout.strip()

    ledger = json.loads((ROOT / "data/teacher-sheets/corrections-ledger.json").read_text(encoding="utf-8"))
    open_material = [
        e["id"] for e in ledger.get("entries", [])
        if e.get("sheet") == args.sheet
        and e.get("status") == "open"
        and e.get("type") in MATERIAL_TYPES
    ]
    man = json.loads((ROOT / "data/teacher-sheets/released-manifest.json").read_text(encoding="utf-8"))
    rows = [f for f in man.get("files", []) if f.get("sheet") == args.sheet and f.get("language", "en") == args.lang]
    problems = []
    if open_material:
        problems.append("open material ledger entries: " + ", ".join(open_material))
    if not rows:
        problems.append(f"no manifest PDF for {args.sheet} {args.lang}")
    for row in rows:
        path = ROOT / row["path"]
        if not path.exists():
            problems.append(f"missing PDF {row['path']}")
            continue
        current = content_sha256(path)
        recorded = row.get("content_sha256")
        if not recorded:
            problems.append(f"manifest content hash missing for {row['path']}")
        elif current != recorded:
            problems.append(f"manifest content hash does not match built PDF {row['path']}")
        gos = row.get("reviewer_gos") or []
        if len(gos) < 2:
            problems.append(f"two reviewer GOs not recorded for {row['path']}")
        life = row.get("lifecycle")
        if life != "release_ready":
            problems.append(f"{row['path']} lifecycle is {life!r}, not release_ready")
    print(f"release_gate {args.sheet} {args.lang} @ {commit[:10]}")
    if problems:
        for p in problems:
            print("FAIL", p)
        return 1
    print("PASS release_ready")
    return 0


if __name__ == "__main__":
    sys.exit(main())
