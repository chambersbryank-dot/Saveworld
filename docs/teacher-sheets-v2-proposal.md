# Teacher sheets v2: how the website sheets adopt the new template (Ocean pilot, English)

December 6, 2026. Approved by Bryan to ship (10:02 AM HST). Content only: no CSS, no JS, no layout changes.

## What this PR does

- Rebuilds the For Teachers block (the `#teachers` section, which is also what `?sheet=1` shows and prints) on seven Ocean pages, following the structure of the new Tes-compliant teacher sheet template. Every lesson is 60 minutes, grades 6 to 8:
  - Coral_Reef_Watch.html: "Coral Reef Watch: Reading a Satellite Heat Warning" (Degree Heating Weeks with NOAA's method; choose an alert level).
  - Hawaiian_Monk_Seal_Recovery.html: "Hawaiian Monk Seal Recovery: Can One Seal Help a Species?" (ratios and rates from NOAA Fisheries data).
  - Tsunami_Early_Warning.html: "Tsunami Early Warning: Racing the Wave" (DART sensor data and arrival-time math; GUARDIAN labeled "Potential solution on the horizon").
  - Hawaii_Wildlife_Fund.html: "Hawaiʻi Wildlife Fund: Why Every Hawksbill Counts" (monitoring numbers and human impacts).
  - Blue_Ventures.html: "Blue Ventures: Do Short Octopus Fishing Breaks Work?" (percent change from two peer-reviewed studies; short-term gains vs long-term decline).
  - Rare_Fish_Forever.html: "Rare Fish Forever: Sharing the Sea With a Reserve" (three fishery designs; ratios; judging self-reported results).
  - Mote_Marine_Laboratory.html: "Mote Marine Laboratory: Clones, Spawning and Reef Restoration" (card model for asexual vs sexual reproduction, MS-LS3-2).
- Content lives in `data/teacher-sheets/en/<Page>.json`. `scripts/teacher-sheet-v2.py` renders it into the existing `<!-- TEACHER:START -->` ... `<!-- TEACHER:END -->` block. It is idempotent.
- Each sheet has a built teacher PDF, `assets/teacher-sheets/<Page>-teacher-sheet.pdf`, made from the same data file by `scripts/teacher-sheet-v2-pdf.py` (run it before `teacher-sheet-v2.py`). The teacher box links it as plain text ("Download the teacher sheet (PDF)"), no button.
- The Answer Key is visible on the public page and prints, under a clear "Answer Key" heading, and starts at the top of a new page in print and in the built PDF (Bryan's decisions, Dec 6, 2026).
- Standards are stated honestly with page overrides in `assets/data/standards.json`; MS-LS2-5 is only claimed where the lesson evaluates competing designs, and MS-LS3-2 is added for Mote. Each sheet has a "How this lesson fits the standards" table (Strong or Partial, with what is and is not covered).
- `scripts/build-standards.py` gets one change. On v2 pages it puts the generated Standards block at a `<!-- STD-SLOT -->` marker, so a later standards run cannot move or remove it. Tested: running the generator leaves all seven pages byte-identical.

## Structure (website version, top to bottom)

| Template section (Tes version) | Website version | Notes |
|---|---|---|
| Title, one-line lead | `.ts-title`, `.ts-lead` | Grade band, time and big question up front |
| (none) | `.teacher-actions` | Kept so batchb.js keeps adding Print or save as PDF, Email this sheet, and Related teacher sheets |
| How this sheet was made and checked | `.ts-made` | SI disclosure; curriculum staff by role title only (Co-founder; STEM Curriculum Specialist); no personal names |
| At a glance | `table.ts-glance` | Subject, grades, time, materials, safety, classroom trial status |
| Big question, goals, success criteria | `.ts-bigq`, `ol`, `ul` | Backward design (UbD) |
| Teacher background with numbered sources | `h4` + `p`, refs link to `#ts-src-n` | Every fact has a source number |
| Words to teach; common mistakes; prerequisites | table, `ul`, `.ts-prereq` | |
| Lesson plan, 5E, timed | `table.ts-plan` | 60 minutes, same as the Tes sample |
| Before class; if you have less time | `h4` + `ul`/`p` | |
| Student pages | "Student tasks": data table, reference table, `ol.ts-questions` | Practice data is labeled as made up; NOAA rules are real |
| Answer Key | `div.ts-key` (visible on screen and in print) with the heading "Answer Key". In print and in the built PDF it starts at the top of a new page (`break-before: page` / `page-break-before: always`, inserted by the generator). | Decided Dec 6, 2026 |
| Support, challenge and access (UDL) | table | |
| How to assess it (rubric) | `table.ts-rubric` | |
| How this helps save planets (people and nature) | `.ts-planet` | Required on every solution sheet |
| Standards alignment (honest) | `table.ts-align` + the generated Standards block | |
| Sources and further reading (TASL) | `ol.ts-sources` with ids, then "On savingplanets.com" | Only specific, lesson-relevant pages; never homepage, donate or download |
| Review log; feedback line | `.ts-review` | Fact check by a person, Founder approval and classroom trial left blank on purpose; feedback goes to Contact.html#dept-teachers |
| Related teacher sheets | unchanged | batchb.js already adds three from the same category (COS-52) |
| Teach it with savingplanets.com page | not needed on the site | The topic page itself is the "teach it" page. The links stay in Sources > On savingplanets.com |

The website keeps its own license (CC BY-NC-SA 4.0, in the footer). CC BY-SA 4.0 applies only to the Tes files.

## What changes from the current website sheets

- The three generic discussion questions ("What is X, and what problem does it help solve?" ...) are removed. They are identical on 47 of 51 Ocean pages, which is exactly the templated pattern Tes objected to. Each v2 sheet has its own activity, numbers and questions.
- Standards are no longer inherited from the Ocean hub. Today every Ocean sheet lists MS-ESS3-3, MS-LS2-5 and RST.6-8.1 whatever the lesson does.
- Sources are numbered and checked, with a date.

## Coordination with other work in progress

- COS-52 (the `?sheet=1` view, print and email): untouched. The block keeps `id="teachers"`, `.teacher-box` and `.teacher-actions`.
- COS-36 (teacher page restyle): no CSS here. New elements use `ts-*` classes so the restyle can target them. Notes for that work:
  - Tables are unstyled today.
  - h3 headings inside the teacher box are very light on the light sheet background and hard to read.
- Teachers.html `data-codes` for these cards will drop MS-LS2-5 the next time build-standards.py runs. That edit is left out of this PR to avoid a conflict with the Teachers.html restyle.

## Decisions (Bryan, Dec 6, 2026)

1. Answer key visible on the public page and printed.
2. A built, downloadable teacher PDF per sheet, linked as plain text in the teacher box.
3. Lessons are 60 minutes everywhere.
4. Translations: English first; the other five languages follow only after the English text is fact-checked by a person.

## Rollout after approval

- One sheet at a time, each with its own activity, checked sources and an honest standards table. Never a batch fill.
- Review cycles of about 5 sheets. Each needs a person's fact check and the curriculum review before the next batch.
- Before a sheet links to a site page, that page is refreshed (see the flagged list in the PR description).
