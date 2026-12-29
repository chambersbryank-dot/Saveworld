# Teacher-sheet single source (implemented Dec 29, 2026)

Bryan's Dec 29 efficiency amendment moved the single source from a later phase to now.

## Rule

data/teacher-sheets/en/<Sheet>.json is authoritative. Editions are generated from it:

| Edition | Generator |
|---|---|
| Site page For Teachers block | scripts/teacher-sheet-v2.py, reads the English JSON |
| Site PDF | scripts/teacher-sheet-v2-pdf.py |
| Tes PDF and HTML | scripts/teacher-sheet-v2-pdf.py --tes, overlay applied by scripts/teacher_sheet_source.py |
| Tes DOCX | scripts/teacher-sheet-tes-docx.py from the Tes HTML |
| Translations ar/es/it/fr/he | linked derivatives in data/teacher-sheets/derivatives.json, recording the source sha256 they were translated from |

## Overlay path that restored older content

tes_data() in scripts/teacher-sheet-v2-pdf.py used to end with t.update(overlay["set"]). On PR #966 head d2e81305f0, the Coral Reef Watch and Sargassum overlays still held the older answer text, so the Tes PDFs lost the corrected English answers.

That update is removed. Content keys in set are used only when the English source lacks the key. Edition keys may still come from the overlay. On older-format sources that have no student_pages, the overlay may add the Tes "What is included" glance row and nothing else in glance.

On current main, the Billion Oyster Project and International Coastal Cleanup overlays still disagree with the English source on content. After this change the source wins, so those overlay-only wordings will not appear in a rebuilt Tes edition. The correction worker should put the intended wording in the English source. This branch does not rebuild or edit sheet files.

## Argo "After about 10 days at depth"

That sentence is still in data/teacher-sheets/en/Argo.json on main and on PR #966, and in Argo.html. The Tes overlay does not contain it. It was never corrected in the source; the overlay did not restore it. The overlay overwrite is real for the Coral Reef Watch and Sargassum Tes editions.

## Gate

scripts/teacher_sheet_numbers_check.py checks ledger wrong values, recomputes printed equations, checks answer specs against every rendered edition (inputs, formula, units, expected result, rounding), citation presence, translation linkage, language parity of numbers, overlay drift, and released PDF hashes. --report never fails. Strict mode exits 1 on findings. --sheet Argo limits the run to one sheet.

CI runs the gate in report mode. Switch it to strict after the open corrections are merged.
