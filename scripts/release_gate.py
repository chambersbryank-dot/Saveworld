#!/usr/bin/env python3
"""Teacher-sheet release gate.

  python3 scripts/release_gate.py --sheet Argo --lang en --commit HEAD

Exit 0 only when the sheet+language is release_ready at the given commit:
  * the checkout is that commit and the checked files are clean
  * no open material ledger entry for that sheet
  * manifest byte hash and content hash match the built PDF
  * two distinct reviewer GOs are recorded for that same commit
  * a translation for that language is linked to the current English source

Unknown receipts stay unknown. This script never invents a GO or a host hash.
"""
import argparse
import hashlib
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from teacher_sheet_manifest import content_sha256  # noqa: E402

MATERIAL_TYPES = {"calculation", "currency"}
AUTHORIZED_REVIEWERS = {"ChatGPT", "Claude Duet"}


def git(*args):
    return subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, text=True)


def reviewer_name(entry):
    if isinstance(entry, str):
        return entry.strip()
    if isinstance(entry, dict):
        return str(entry.get("reviewer") or "").strip()
    return ""


def go_commit(entry):
    if isinstance(entry, dict):
        return str(entry.get("commit") or "").strip()
    return ""


def go_verdict(entry):
    if isinstance(entry, dict):
        return str(entry.get("verdict") or "").strip()
    return ""


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--sheet", required=True)
    ap.add_argument("--lang", required=True)
    ap.add_argument("--commit", default="HEAD")
    args = ap.parse_args()

    sha = git("rev-parse", "--verify", args.commit + "^{commit}")
    if sha.returncode != 0:
        print(f"unknown commit {args.commit}")
        return 1
    commit = sha.stdout.strip()
    head = git("rev-parse", "HEAD")
    if head.returncode != 0 or head.stdout.strip() != commit:
        print(f"checkout is not {commit}")
        return 1
    dirty = git("status", "--porcelain")
    if dirty.returncode != 0 or dirty.stdout.strip():
        print("working tree is not clean")
        return 1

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
    if args.lang != "en":
        trans = ROOT / "data/teacher-sheets" / args.lang / f"{args.sheet}.json"
        english = ROOT / "data/teacher-sheets/en" / f"{args.sheet}.json"
        if not trans.exists():
            problems.append(f"missing translation data/teacher-sheets/{args.lang}/{args.sheet}.json")
        elif not english.exists():
            problems.append(f"missing English source for {args.sheet}")
        else:
            der = json.loads((ROOT / "data/teacher-sheets/derivatives.json").read_text(encoding="utf-8"))
            rel = f"data/teacher-sheets/{args.lang}/{args.sheet}.json"
            rec = next((d for d in der.get("derivatives", []) if d.get("path") == rel), {})
            recorded = rec.get("translated_from_source_sha256")
            current = hashlib.sha256(english.read_bytes()).hexdigest()
            if not recorded:
                problems.append(f"UNLINKED {rel}")
            elif recorded != current:
                problems.append(f"STALE {rel}")
            if rec.get("link_status") == "linked, current" and recorded != current:
                problems.append(f"stale translation marked current: {rel}")
    if not rows:
        problems.append(f"no manifest PDF for {args.sheet} {args.lang}")
    for row in rows:
        path = ROOT / row["path"]
        if not path.exists():
            problems.append(f"missing PDF {row['path']}")
            continue
        byte_hash = hashlib.sha256(path.read_bytes()).hexdigest()
        if not row.get("sha256"):
            problems.append(f"manifest byte hash missing for {row['path']}")
        elif byte_hash != row.get("sha256"):
            problems.append(f"manifest byte hash does not match built PDF {row['path']}")
        try:
            current = content_sha256(path)
        except RuntimeError as exc:
            problems.append(str(exc))
            continue
        recorded = row.get("content_sha256")
        if not recorded:
            problems.append(f"manifest content hash missing for {row['path']}")
        elif current != recorded:
            problems.append(f"manifest content hash does not match built PDF {row['path']}")
        gos = row.get("reviewer_gos") or []
        names = []
        for entry in gos:
            name = reviewer_name(entry)
            if name not in AUTHORIZED_REVIEWERS:
                problems.append(f"reviewer GO is not an authorized reviewer for {row['path']}: {name or 'empty'}")
                continue
            if go_verdict(entry) != "GO":
                problems.append(f"reviewer entry is not a GO for {row['path']}: {name}")
                continue
            recorded_commit = go_commit(entry)
            if recorded_commit != commit:
                problems.append(f"reviewer GO for {name} is not pinned to {commit[:10]}")
                continue
            names.append(name)
        if len(set(names)) < 2:
            problems.append(f"two distinct reviewer GOs not recorded for {row['path']}")
        if len(names) != len(set(names)):
            problems.append(f"duplicate reviewer GO for {row['path']}")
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
