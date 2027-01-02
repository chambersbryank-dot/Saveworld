#!/usr/bin/env python3
"""Regenerate or verify data/teacher-sheets/released-manifest.json.

  --write            rewrite the manifest from the PDFs in this checkout
  --verify           exit 1 if any listed PDF changed or disappeared, or a PDF is not listed
                     Reports 'same content, new bytes' separately from 'content changed'.
  --sheet Argo       limit verification (or writing) to one sheet

Content hash is SHA-256 of normalized pdftotext output. Host rows are fields on
each file record. Unknown host receipts stay null. Recorded receipts in
data/teacher-sheets/host-receipts.json are reapplied on --write, and a previous
manifest listing URL is kept when the ledger still says the host is unlisted.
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
SHA256_RX = re.compile(r"\b[a-f0-9]{64}\b")
LIFECYCLE = (
    "in_development",
    "independent_review",
    "release_ready",
    "live_verified",
    "redistribution_pending",
    "complete",
)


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
        # Ledger notes may quote a PDF byte hash. That is not a content hash of
        # normalized pdftotext output, so hosted_content_hash stays null until a
        # host receipt records the content hash.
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


def apply_host_parity(row, content_sha256):
    """Keep a historical receipt, and mark the host pending when the site artifact moved on.

    A receipt records the host copy that was checked. It is not rewritten when the
    site PDF changes. If the hosted content hash no longer matches the current
    artifact, the host is redistribution_pending and is not current.
    """
    hosted = row.get("hosted_content_hash")
    if not hosted or not content_sha256:
        return row
    if hosted == content_sha256:
        return row
    row["status"] = "redistribution_pending"
    return row


def receipt_closes_host(receipt, pdf_bytes, content_sha256):
    """A host closes only when a new receipt matches the current artifact.

    The historical receipt stays as evidence of the earlier host copy. A receipt
    with missing hashes, or hashes from a different file, does not close the host.
    Tes receipts do not close a site host.
    """
    if not isinstance(receipt, dict):
        return False
    if receipt.get("host") == "Tes":
        return False
    if not receipt.get("listing_url") or not receipt.get("hosted_content_hash"):
        return False
    if not receipt.get("sha256") or not receipt.get("md5"):
        return False
    if receipt.get("hosted_content_hash") != content_sha256:
        return False
    if receipt.get("sha256") != hashlib.sha256(pdf_bytes).hexdigest():
        return False
    if receipt.get("md5") != hashlib.md5(pdf_bytes).hexdigest():
        return False
    return receipt.get("status") == "live_verified"


def merge_host_rows(sheet, lang, path, ledger, prev_hosts=None, receipts=None, content_sha256=None):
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
        if not prev.get("listing_url"):
            continue
        row = by_key.get(key)
        if row is None:
            rows.append(dict(prev))
            by_key[key] = rows[-1]
            continue
        if not row.get("listing_url"):
            apply_recorded_receipt(row, prev)
    if content_sha256:
        for row in rows:
            apply_host_parity(row, content_sha256)
    return rows


def pdfs(old_files=None):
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
        rows.append({
            "path": rel,
            "sheet": sheet,
            "language": lang,
            "sha256": hashlib.sha256(p.read_bytes()).hexdigest(),
            "content_sha256": content_sha256(p),
            "bytes": p.stat().st_size,
            "lifecycle": (
                prev.get("lifecycle")
                if prev.get("lifecycle") in LIFECYCLE and prev.get("content_sha256") == content_sha256(p)
                else None
            ),
            "reviewer_gos": (
                prev.get("reviewer_gos") or []
                if prev.get("content_sha256") == content_sha256(p)
                else []
            ),
            "hosts": merge_host_rows(
                sheet, lang, rel, ledger, prev.get("hosts"), receipts, content_sha256(p)
            ),
        })
    return rows


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--verify", action="store_true")
    ap.add_argument("--sheet", action="append", default=[])
    args = ap.parse_args()
    old = json.loads(MAN.read_text(encoding="utf-8")) if MAN.exists() else {"files": []}
    rows = pdfs(old.get("files"))
    if args.sheet:
        rows = [r for r in rows if r["sheet"] in set(args.sheet)]
    if args.write:
        if args.sheet:
            keep = [f for f in old.get("files", []) if f.get("sheet") not in set(args.sheet)]
            rows = sorted(keep + rows, key=lambda r: r["path"])
        out = {
            "title": "Released teacher-sheet PDF manifest",
            "note": "sha256 of PDF bytes and content_sha256 of normalized pdftotext output. Verify with --verify. Unknown host receipts stay null. Recorded receipts are kept on --write.",
            "lifecycle_values": list(LIFECYCLE),
            "files": rows,
        }
        MAN.write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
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
        if not f.get("sha256") or not recorded_content:
            print("MISSING_HASH", path)
            bad += 1
            continue
        content_same = current[path]["content_sha256"] == recorded_content
        if byte_same and content_same:
            continue
        if (not byte_same) and content_same and recorded_content:
            print("SAME_CONTENT_NEW_BYTES", path)
            bad += 1
        else:
            print("CONTENT_CHANGED", path)
            bad += 1
    for path in sorted(set(current) - set(listed)):
        print("NEW", path)
        bad += 1
    print(f"manifest files checked: {len(listed)}; problems: {bad}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
