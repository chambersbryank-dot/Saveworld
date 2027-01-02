#!/usr/bin/env python3
"""List teacher-sheet release records that still need a host check.

Prints live_verified and redistribution_pending items, and hosts whose
hosted content hash differs from the manifest content hash.
Unknown hashes are listed as unknown, not invented.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MAN = ROOT / "data/teacher-sheets/released-manifest.json"


def main():
    man = json.loads(MAN.read_text(encoding="utf-8"))
    watch = []
    mismatches = []
    unknown = []
    for row in man.get("files", []):
        life = row.get("lifecycle")
        if life in ("live_verified", "redistribution_pending"):
            watch.append(row)
        for host in row.get("hosts") or []:
            hosted = host.get("hosted_content_hash")
            manifest_hash = row.get("content_sha256")
            if not hosted:
                unknown.append((row["path"], host.get("host"), host.get("language")))
            elif manifest_hash and hosted != manifest_hash:
                mismatches.append((row["path"], host.get("host"), hosted, manifest_hash))
    print(f"live_verified or redistribution_pending: {len(watch)}")
    for row in watch:
        print(f"  {row.get('lifecycle')} {row['path']}")
    print(f"hosts whose content hash differs from the manifest: {len(mismatches)}")
    for path, host, hosted, manifest_hash in mismatches:
        print(f"  HASH_DIFF {path} {host} hosted={hosted} manifest={manifest_hash}")
    print(f"hosts with unknown content hash: {len(unknown)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
