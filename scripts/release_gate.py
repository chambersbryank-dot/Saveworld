#!/usr/bin/env python3
"""Teacher-sheet release gate.

  python3 scripts/release_gate.py --sheet Argo --lang en --commit HEAD

Exit 0 only when the sheet+language is release_ready at the given commit:
  * the checkout is that commit and the checked files are clean
  * no unresolved content correction for that sheet
  * an open row whose correction is fixed may stay open while host replacement is pending
  * a host whose receipt no longer matches the current artifact is not current
  * the strict numbers check passes for that sheet
  * manifest byte hash and content hash match the built PDF
  * the builder readiness report and one independent GO are recorded
  * the same seat does not approve twice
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

AUTHORIZED_REVIEWERS = {"Chief of Staff", "Claude", "Claude Duet", "ChatGPT"}
SEAT_OF = {
    "Chief of Staff": "Chief of Staff",
    "ChatGPT": "ChatGPT",
    "Claude": "Claude",
    "Claude Duet": "Claude",
}
BUILDER_ROLES = {"builder", "readiness", "builder readiness report"}
INDEPENDENT_ROLES = {"independent", "independent GO"}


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


def go_role(entry):
    if isinstance(entry, dict):
        return str(entry.get("role") or "").strip().lower()
    return ""


def seat_of(name):
    return SEAT_OF.get(name, "")


def commit_pin_ok(recorded, commit):
    if recorded == commit:
        return True
    parent = git("rev-parse", commit + "^")
    if parent.returncode != 0 or recorded != parent.stdout.strip():
        return False
    changed = git("diff", "--name-only", recorded, commit)
    names = [line for line in changed.stdout.splitlines() if line.strip()]
    return names == ["data/teacher-sheets/released-manifest.json"]


def content_correction_unresolved(entry):
    """Website release waits for the correction, not for later host replacement.

    An open row blocks release while the scientific, translation, or content
    correction is unresolved. Once that correction is fixed, the row may stay
    open until every host is replaced. Closing the ledger is a separate step.
    """
    if entry.get("status") != "open":
        return False
    # fixed=False means the correction itself is unfinished. An open row whose
    # correction is already fixed, or whose wrong value is gone and the row is
    # waiting on host replacement, does not block the website release.
    if entry.get("fixed") is False:
        return True
    return False


def open_entry_problems(ledger, sheet):
    open_ids = [
        e["id"] for e in ledger.get("entries", [])
        if e.get("sheet") == sheet and content_correction_unresolved(e)
    ]
    if open_ids:
        return ["unresolved ledger entries: " + ", ".join(open_ids)]
    return []


def host_parity_problems(row):
    """A stale host copy cannot be recorded as current."""
    problems = []
    content = row.get("content_sha256")
    for host in row.get("hosts") or []:
        if host.get("host") == "Tes":
            continue
        hosted = host.get("hosted_content_hash")
        if not hosted or not content or hosted == content:
            continue
        if host.get("status") in ("live_verified", "complete", "current"):
            problems.append(
                f"stale host copy called current for {row.get('path')} {host.get('host')}"
            )
        elif host.get("status") != "redistribution_pending":
            problems.append(
                f"host parity pending for {row.get('path')} {host.get('host')}"
            )
    return problems


def approval_problems(gos, commit, path):
    problems = []
    seats = []
    roles = []
    names = []
    for entry in gos:
        name = reviewer_name(entry)
        if name not in AUTHORIZED_REVIEWERS:
            problems.append(f"reviewer GO is not an authorized reviewer for {path}: {name or 'empty'}")
            continue
        if go_verdict(entry) != "GO":
            problems.append(f"reviewer entry is not a GO for {path}: {name}")
            continue
        if not commit_pin_ok(go_commit(entry), commit):
            problems.append(f"reviewer GO for {name} is not pinned to {commit[:10]}")
            continue
        names.append(name)
        seats.append(seat_of(name))
        roles.append(go_role(entry))
    if len(names) != len(set(names)) or len(seats) != len(set(seats)):
        problems.append(f"same seat approved twice for {path}")
    builder = [role for role in roles if role in BUILDER_ROLES]
    independent = [role for role in roles if role in INDEPENDENT_ROLES]
    if len(set(seats)) < 2 or not builder or not independent:
        problems.append(f"builder readiness report and one independent GO not recorded for {path}")
    return problems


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
    open_entries = open_entry_problems(ledger, args.sheet)
    man = json.loads((ROOT / "data/teacher-sheets/released-manifest.json").read_text(encoding="utf-8"))
    matching = [
        f for f in man.get("files", [])
        if f.get("sheet") == args.sheet and f.get("language", "en") == args.lang
    ]
    site_rows = [
        f for f in matching
        if str(f.get("path") or "").startswith("assets/teacher-sheets/")
    ]
    # Website release checks the site PDF. Tes editions stay a separate host
    # whenever that site PDF exists.
    rows = site_rows or matching
    problems = []
    problems.extend(open_entries)
    strict = subprocess.run(
        [sys.executable, str(ROOT / "scripts/teacher_sheet_numbers_check.py"),
         "--strict", "--sheet", args.sheet],
        cwd=ROOT, capture_output=True, text=True)
    if strict.returncode != 0:
        problems.append(f"strict gate failed for {args.sheet}")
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
        problems.extend(approval_problems(row.get("reviewer_gos") or [], commit, row["path"]))
        problems.extend(host_parity_problems(row))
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
