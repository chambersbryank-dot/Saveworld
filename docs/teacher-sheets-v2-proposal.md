# Teacher sheets v2: how the website sheets adopt the new template (Ocean pilot, English)

Draft for review, December 6, 2026. Not for merge until Bryan approves. Content only: no CSS, no JS, no layout changes.

## What this PR does

- Rebuilds the For Teachers block (the `#teachers` section, which is also what `?sheet=1` shows and prints) on two Ocean pages, following the structure of the new Tes-compliant teacher sheet template:
  - Coral_Reef_Watch.html: "Coral Reef Watch: Reading a Satellite Heat Warning" (grades 6 to 8, 45 minutes; students calculate Degree Heating Weeks with NOAA's method and choose an alert level).
  - Hawaiian_Monk_Seal_Recovery.html: "Hawaiian Monk Seal Recovery: Can One Seal Help a Species?" (grades 6 to 8, 45 minutes; ratios and rates from NOAA Fisheries data, plus the Honey Girl story).
- Content lives in `data/teacher-sheets/en/<Page>.json`. `scripts/teacher-sheet-v2.py` renders it into the existing `<!-- TEACHER:START -->` ... `<!-- TEACHER:END -->` block. It is idempotent.
- Standards are stated honestly. The two pages get page overrides in `assets/data/standards.json` (MS-ESS3-3 and CCSS RST.6-8.1 only). MS-LS2-5 is dropped because neither lesson has students evaluate competing design solutions. Each sheet also has its own "How this lesson fits the standards" table (Strong or Partial, with what is and is not covered).
- `scripts/build-standards.py` gets one change. On v2 pages it puts the generated Standards block at a `<!-- STD-SLOT -->` marker instead of at the end of the block, so a later standards run cannot move or remove it. Tested: running the generator leaves both pilot pages byte-identical.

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
| Lesson plan, 5E, timed | `table.ts-plan` | 45 minutes on the web version (the Tes sample is 60) |
| Before class; if you have less time | `h4` + `ul`/`p` | |
| Student pages | "Student tasks": data table, reference table, `ol.ts-questions` | Practice data is labeled as made up; NOAA rules are real |
| Answer key (teacher only) | `details.ts-key` (collapsed) | See open question 1 |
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
  - The answer key `details` stays closed when printing.
- Teachers.html `data-codes` for these two cards will drop MS-LS2-5 the next time build-standards.py runs. That edit is left out of this PR to avoid a conflict with the Teachers.html restyle.

## Open questions for Bryan

1. Answer key on a public page. Students can open it. Options:
   - (a) Keep it collapsed, as in this draft.
   - (b) Show it only in print. That needs a CSS hook from COS-36.
   - (c) Leave it out of the website and keep it only in the downloadable teacher PDF.
2. Website PDFs. Printing the `?sheet=1` view gives about 7 pages per sheet. Should we also offer a built teacher PDF with the answer key, made from the same data file?
3. Lesson length. 45 minutes on the web and 60 on Tes, or the same everywhere?
4. Translations. English first. The other five languages follow only after the English text is approved and fact-checked by a person.

## Rollout after approval

- One sheet at a time, each with its own activity, checked sources and an honest standards table. Never a batch fill.
- Review cycles of about 5 sheets. Each needs a person's fact check and the curriculum review before the next batch.
- Before a sheet links to a site page, that page is refreshed (see the flagged list in the PR description).
