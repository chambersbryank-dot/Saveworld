# Teacher-sheet corrections ledger

corrections-ledger.json is the record of known teacher-sheet corrections. A correction is not done because it was discussed. It is done only when the English source data/teacher-sheets/en/<Sheet>.json is fixed, every copy and language is fixed, the site and every host that carries the sheet are replaced, and this ledger records that.

## Files

- corrections-ledger.json — one entry per known correction, including every row of the Dec 29, 2026 efficiency amendment (ids AMD-*).
- answer-specs/<Sheet>.json — inputs, formula, units, expected result and rounding for the scientific gate.
- derivatives.json — translations and Tes overlays linked to the English source. A translation is unlinked until the source sha256 it was translated from is recorded.
- released-manifest.json — sha256 of every committed teacher-sheet PDF.

## Single source

data/teacher-sheets/en/<Sheet>.json is the one authoritative source. The site HTML, site PDF, and Tes PDF/DOCX are generated from it by scripts/teacher_sheet_generate.py. The Tes overlay in data/teacher-sheets/tes/ may add keys the source does not have, and may set edition-only keys (links, review rows, license labels). It cannot replace a content key the source already has.

    python3 scripts/teacher_sheet_generate.py --sheet Argo --check
    python3 scripts/teacher_sheet_numbers_check.py --report --sheet Argo
    python3 scripts/teacher_sheet_manifest.py --verify --sheet Argo
    python3 -m unittest tests/test_teacher_sheet_integrity.py

--sheet limits the tools to one sheet so a release can go out as a per-sheet batch.

## Status fields

Each copy has a status. Hosts are source, site, OER Commons, MERLOT, Zenodo, eduki, OpenStuff, jenseigne.fr and Tes, taken from TRACKER_MIRROR.md. Tes.com replacement still needs Bryan's go-ahead.

Calculation fixes must be replaced on every host. Grammar or wording only is fixed in the source and does not need external replacement.
