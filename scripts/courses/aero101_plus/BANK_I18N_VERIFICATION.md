# Introduction to Aerospace Engineering (AERO 101), translated question banks: verification

Check by Claude, Dec 29 2026, under SCIENTIFIC_VERIFICATION_AGREEMENT.md. Made with `python3 scripts/courses/aero101_plus/bank_i18n_checks.py --table`. The checker reads only the published files and does not import the builder. The English values themselves are recomputed in BANK_VERIFICATION.md (`bank_checks.py`: 118 values, 74 printed steps, 6 second methods, 0 problems).

Result: 0 problems in 7,200 translated lines (1,000 questions, 1,000 flashcards); 12 of 12 planted errors caught. No native speaker has read these translations.

| File / Section | Item Checked | Published Value | Recalculated Value | Status (Pass / Fail) | Fix Required |
|---|---|---|---|---|---|
| assets/courses/aero101/u1–u10.{fr,es,ar,it,he}.json | Questions and flashcards in each language | 200 and 200 | 200 and 200 | Pass | None |
| same | Answer position, numeric answer, tolerance and source of 1,000 questions | same as English | same as English | Pass | None |
| same | Numbers and math symbols in 7,200 lines | same as English | same as English | Pass | None |
| same | Printed calculations | same as English | same as English | Pass | None |
| same | Four different options in 800 multiple-choice questions | 800 | 800 | Pass | None |
| same | Repeated questions or flashcards within a unit | 0 | 0 | Pass | None |
| same | English words left over, wrong script, broken direction marks | 0 | 0 | Pass | None |
| planted errors | number, sign, answer position, equal options, English line, subscript, direction mark, tolerance, source, repeated card, unit, empty line | 12 | 12 caught | Pass | None |
| scripts/quiz-sweep.py | Every question in all courses and languages | 0 left to look at | 0 left (13 new hits read and accepted) | Pass | None |
