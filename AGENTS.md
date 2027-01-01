# House rules for AI assistants (Saving Planets)

Read this before changing anything. It applies to every assistant that edits this repo. Every builder and reviewer must follow the [Universal Scientific Verification Checklist](#saving-planets--universal-scientific-verification-checklist).

## Saving Planets — Universal Scientific Verification Checklist

Approved by Bryan at 12:13 PM HST on Jan 1, 2027, after agreement between Chief of Staff and ChatGPT. This is the single mandatory standing operating procedure for every builder and every reviewer (Chief of Staff, ChatGPT, Claude/Duet), for every course, sheet and language. Where any earlier verification, review, fix-and-merge or release rule conflicts with this checklist — in this file, `SCIENTIFIC_VERIFICATION_AGREEMENT.md`, `NOTES.md`, `DISPATCH.md`, pinned issue #871 or agent prompts — this checklist controls. It replaces the Jan 1, 2027, 11:24 AM HST fix-and-merge rule (reviewer confirms after merge) with the hybrid rule in section 3, and replaces the fixed ChatGPT-and-Chief-of-Staff reviewer pairing in the Dec 27, 2026 merge rules with two of the three reviewer seats. Other requirements that do not conflict remain in force.

### 1. Builder — before requesting review
- Complete all approved requirements; touch only the files in scope (course PRs = course files only).
- Recalculate every number from first principles and verify every fact against a primary source (exact URL + date). Arithmetic alone is not verification.
- One authoritative source per sheet/page; regenerate all six languages (en, ar, es, it, fr, he) from it. Flag any stale copy; never let an overlay overwrite a newer fix.
- Grep the whole site (homepage, Amazing Facts, arcade, CSVs, PDFs, all languages) for every old value you changed.
- Test normal operation AND a deliberately planted error; the gate must fail on the planted error.
- Every correction gets a corrections-ledger.json entry and its own planted-error test.
- After any quiz or course change, run the quiz sweep across all courses and all six languages.
- Rebuild PDFs; content hash must match released-manifest.json.
- Fix defects, rerun all affected tests, confirm green CI.
- Request review with the exact head SHA, PDF hashes and evidence (sources, test output, render checks incl. Arabic/Hebrew RTL).
- **Documented test evidence:** The builder provides documented test results (output, logs, hashes), not just a statement that the tests passed. If the evidence is incomplete, the work is not ready for review.

### 2. Independent reviewer
- Verify against the approved requirements at the exact head SHA; if the head moves, re-review the new head under the targeted re-review rule below. If the scope changed, the review restarts.
- Recalculate independently; post the table: File / Section | Item Checked | Published Value | Recalculated Value | Status (Pass / Fail) | Fix Required
- Any Fail or any item you could not verify = NO-GO (a verification hold is a NO-GO).
- Confirm tests actually detect failures (planted error fails CI).
- Check regressions, unintended changes, unsupported claims, every language and RTL layout.
- Do not edit the builder's files during review.
- Post GO or NO-GO on the PR citing the SHA; list exactly what to fix.
- **Targeted re-review:** When the scope is unchanged, re-review only the corrected sections and their affected dependencies. Existing verification evidence carries forward for material that is demonstrably unchanged.

### 3. Release
- Two GOs from the three seats (Chief of Staff, ChatGPT, Claude/Duet) on the same SHA. All three preferred; the third reviews after merge and anything found becomes a new correction PR.
- If one seat is offline: two-person validation (Chief of Staff + the online agent); no waiting.
- **Fix-and-merge (hybrid):** A reviewer's findings go back to the builder, who fixes exactly what was flagged. Every corrective commit creates a new SHA, so the builder retests with documented evidence. If the flagging reviewer is online, they do a targeted confirmation of the corrected SHA BEFORE the merge. If they are offline, Chief of Staff merges and the reviewer confirms AFTER the merge. Any new number or fact beyond the findings needs two GOs again. This replaces the Jan 1, 2027, 11:24 AM HST rule under which the reviewer always confirmed after the merge.
- **Approval invalidation and release record:** Any change to content, generators or relevant shared inputs invalidates the affected approvals. `released-manifest.json` is the authoritative release record; `host-receipts.json` is supporting evidence.
- No open material ledger entry; all mandatory checks green.
- **Fail-closed gates:** Gates must fail when required files, checks, hashes or evidence are missing, not only when a value is wrong.
- Merge one PR at a time: squash with --match-head-commit, run scripts/post-deploy.sh, verify live in all six languages.
- Release ready = two GOs on the same SHA + no open material ledger entry + PDF matches manifest hash. Only then replace on every host; record each host row.
- Bryan's go-ahead is needed only for Tes.com publishing and anything that spends money or creates a legal/financial commitment.

### 4. Continuous improvement
- Closed corrections are enforced in CI forever; any recurrence fails CI on any date.
- Every recurrence gets a root-cause note to Bryan.
- Strengthen automated safeguards permanently; remove redundant tests only when independent verification remains.
- Bryan gets caught / fixed / replaced reports plus one weekly count; interrupt him only for recurrences, blockers or his decisions.

### Workflow
- Builder: Build → Test → Fix → Retest → Document evidence.
- Reviewer: Verify → Challenge → Issue exact-SHA GO or NO-GO.
- GO: merge and release (two GOs, green CI, verified deployment).
- NO-GO: return to builder, who corrects, retests and gets a targeted re-review.

### 5. Review Readiness Gate
Approved by Bryan at 1:11 PM HST on Jan 1, 2027. This section adds to the Universal Scientific Verification Checklist; it does not replace or weaken any existing rule. It applies equally to ChatGPT, Claude (or Claude Duet) and Grok/Chief of Staff, including PRs that Chief of Staff builds.

1. **Phase 1 — Builder ownership.** Build → Verify → Test → Fix → Retest. The builder repeats this internally until every requirement of this checklist passes, before requesting any independent review.
2. **Phase 2 — Readiness report.** The builder freezes the head and posts ONE readiness report comment on the PR for the exact head SHA, using the `PR readiness report` template below. It covers: scientific calculations and sources; multilingual grammar and terminology; quiz questions and answer keys; Arabic/Hebrew rendering at 390, 768 and 1280 px with screenshots; planted-error tests and blocking CI; artifact hashes and release evidence; and every other requirement of this checklist.
3. **Evidence required.** Mark each item Pass or Fail and attach evidence (command output, plant results, links). A bare claim is not evidence. If the report is missing, is for a different SHA, or has any missing or failing item, Chief of Staff sends the PR straight back to the builder, and no reviewer time is spent on it.
4. **Independent browser render.** Before reviewers start, Chief of Staff independently renders the builder's exact head SHA and checks the Arabic and Hebrew pages at 390, 768 and 1280 px, posting the screenshots and result on the PR with that SHA. ChatGPT has no browser. A builder without a browser asks Chief of Staff to render the frozen SHA first, then posts its one readiness report linking to those screenshots for the same SHA. A failing render returns the PR to the builder.
5. **Phase 3 — Independent verification.** After the readiness gate and Chief of Staff's render pass, reviewers work in parallel on the same frozen SHA. The builder does not push while review is in progress. Chief of Staff consolidates all findings into one correction comment for the builder, who fixes them under the existing rules.
6. **Changed heads and targeted re-review.** Any new push invalidates prior GOs. The builder retests and posts one readiness report for the new exact head SHA; unchanged evidence may be carried forward only as section 2 allows. Targeted re-review covers only changed sections and their affected dependencies, under the rules in sections 2 and 3, including the hybrid fix-and-merge rule, new numbers or facts, and a restart when the scope changes.
7. **Phase 4 — Release.** Merge → Verify live → Distribute to hosts → Update records, under every requirement in section 3.
8. **Accountability.** If a PR needs a third correction cycle, pause it before further review. Chief of Staff writes a short root-cause note explaining why the builder's readiness checks missed the defect, adds the missed check to the readiness gate or CI, and then resumes the PR after a new readiness gate check. Report this to Bryan in the weekly count unless it blocks something.
9. **Regression library.** Every defect found in review gets a `corrections-ledger.json` entry and its own planted-error test. The test must fail CI on any future course where the same defect occurs, not only on the course where it was found. Closed corrections remain enforced forever.
10. **Operational targets.** Baseline: Aerodynamics I (PR #1026) took 8 correction cycles and 9 reviewed commits.

| Metric | Target |
|---|---|
| Correction cycles | 0–1 normally |
| Reviewed commits | 1–2 normally |
| Recurring known defects | 0 |
| Scientific verification | Full |
| Readiness report completion | 100% |

These targets are operational only. They are never a reason to overlook a real defect or to reduce scientific verification.

#### PR readiness report
Builders: copy this template into one PR comment, outside the code block, and fill in every field for the exact head SHA.

```text
PR readiness report
Builder:
Head SHA (full 40 characters):
Scope / changed files and languages:
Correction cycle:

Mark every item Pass or Fail and include evidence. No item may be left blank.

| # | Checklist item | Status | Evidence |
|---|---|---|---|
| 1 | Scientific calculations and sources | | Recalculation from first principles; primary-source URLs and dates |
| 2 | Multilingual grammar and terminology | | Checks for every language; authoritative source and regenerated copies; stale-copy search |
| 3 | Quiz questions and answer keys | | Question and answer-key checks; quiz sweep output across all courses and all six languages |
| 4 | Arabic/Hebrew rendering at 390, 768 and 1280 px | | Arabic screenshots: 390 px, 768 px, 1280 px; Hebrew screenshots: 390 px, 768 px, 1280 px; rendered SHA |
| 5 | Planted-error tests and blocking CI | | Normal test command and output; planted-error output showing failure; green CI links for this SHA |
| 6 | Artifact hashes and release evidence | | File paths and SHA-256 hashes; PDF content hashes matching released-manifest.json; release evidence |
| 7 | Corrections ledger and regression tests | | Ledger entries and planted-error tests for each correction, or evidence that no correction was needed; ledger status |
| 8 | All remaining checklist requirements | | Evidence for any remaining section 1 requirements, including scope |

For targeted re-review only — previous SHA, changed sections, affected dependencies, and links to unchanged evidence carried forward:
```

One standard. Three agents. Equal accountability. Zero shortcuts on scientific integrity.

## Who edits what
- Two assistants edit this site: Claude, and Chief of Staff (Grok). Cursor has also been used. The owner assigns pages: before you touch a page, the owner tells the other assistants which pages you're on. Never edit a page someone else is working on. Builders do not edit `NOTES.md`: they put their assignment and Work in progress status in the PR description (or alongside a git bundle if they cannot push), and Chief of Staff writes them into `NOTES.md`.
- Every change goes through a pull request, and pull requests are squash-merged. Never push straight to `main`. Squash-merging is not automatic once CI passes: a routine PR is merged by Chief of Staff only under the [Universal Scientific Verification Checklist](#saving-planets--universal-scientific-verification-checklist) (CI green with no conflicts, the approvals required by the checklist, and the PR staying inside its assigned files); any other PR is merged only with the owner's go-ahead. Each review is pinned to the exact head SHA and the base SHA it was reviewed against, and the merge uses `--match-head-commit` with that reviewed head SHA. When `main` has not moved since the review, the resulting squash commit's tree must match the reviewed head's tree; if it does not, stop and report it. Name branches `<assistant>/<topic>`: `claude/…` for Claude, `grok/…` for Chief of Staff (Grok).
- After merging, check the live page at www.savingplanets.com in all 6 languages before calling it done. Deploys can take about 25 minutes.
- Coordination and merges (Bryan, Dec 27, 2026): current assignments, Bryan's decisions and the audit issue ledger are in the pinned issue [Saveworld live dispatch board (#871)](https://github.com/chambersbryank-dot/Saveworld/issues/871). Course PRs touch only course files; builders put their `NOTES.md`/`DISPATCH.md` log entries in the PR description (or alongside a git bundle if they cannot push), and Chief of Staff writes them in. Chief of Staff merges the exact reviewed SHA, and only afterward writes the log entries in a separate records-only coordination PR (which may be batched). That records-only PR is Chief of Staff's own upkeep and does not need a scientific GO. Chief of Staff merges a routine PR without asking the owner only when CI is green with no conflicts, the approvals required by the [Universal Scientific Verification Checklist](#saving-planets--universal-scientific-verification-checklist) are in place, and the PR stays inside its assigned files. Shared generated files that a course build regenerates (`COURSE_STYLE_STATUS.md`, `TEMPLATE_PLUS_STATUS.md`, `assets/data/media-manifest.json`, `scripts/courses/film_meta.json`, `assets/courses/watch-meta/*` and `assets/courses/kx/*`) count as inside the assigned files only when they are regenerated from the combined source and only that course's entries change. Any other change to a shared toolkit, CSS, JS, template or CI is out of scope and goes to Bryan. When a head changes, re-review and carry forward evidence only as the [Universal Scientific Verification Checklist](#saving-planets--universal-scientific-verification-checklist) describes (targeted re-review and hybrid fix-and-merge). Disagreements, license changes and sitewide changes, and the final sign-off that marks a course complete, stay with the owner (see the Dec 27 amendment in `SCIENTIFIC_VERIFICATION_AGREEMENT.md`).

## The site
- Mostly plain HTML and CSS, plus Python build scripts in `/scripts` and a little JavaScript.
- Keep it HTML-first. Only add JavaScript for targeted learning tools (practice problems, simulations, calculators, maps). No heavy JS frameworks.
- Six languages: English, French, Spanish, Arabic, Italian, Hebrew. Every change goes into all six. Exception (Bryan, Dec 27, 2026): an approved English-first course build (for example English Aircraft Performance) may change the English page only; the five translations (`fr`, `es`, `ar`, `it`, `he`) follow in the later translation pass, and only after any hold on those translations is released. Arabic is Modern Standard Arabic, not Darija.
- Site media lives in Cloudflare R2 (bucket `savingplanets-media`), not in the repo.
- Videos must play in Safari on iPad.

## Look and feel
- "AERO template" or "template" means style, fonts and layout only, matching the AERO 101 course page. It never means content.
- Buttons use the white liquid-glass style from AERO 101 and the home page.
- Send the owner live links to review, not screenshots.

## Sources and facts
- Cite sources as clickable superscript numbers that jump to a numbered Sources list (APA 7) at the bottom of the page, with back-links.
- Number figure and video captions (Figure 1.1, Video 1.1).
- OpenStax sources include "CC BY-NC-SA 4.0" and "Access for free at openstax.org."
- Never make up facts, numbers, quotes or testimonials. Only use real quotes with a source.

## Tone and wording
- No doom: never guilt or scare people into helping or giving. Keep it hopeful and practical.
- Don't name staff in public copy, except on the About page.
- Undergraduate programs are free self-study guides. Never suggest they're accredited degrees.

## Publishing
- Teacher sheets go to Tes. Course study guides go to OER Commons.
- Rule E21: every teacher sheet includes an optional hands-on extension link taken from its solution page's "Get Involved" section. It appears only inside the PDF/Word, in the teacher notes and on its own described line on the Sources page, never in titles, descriptions, covers or preview pages. The link must need no login, be directly relevant and non-commercial, and not come from Russia, China, North Korea or Iran. It doesn't count toward the one-savingplanets.com-link limit. (`scripts/teacher-sheet-v2-pdf.py` checks this, and the one-link limit, on every Tes and Arabic build.)
- Nothing is published until it meets the platform's standard and the release requirements of the [Universal Scientific Verification Checklist](#saving-planets--universal-scientific-verification-checklist). Bryan's go-ahead is needed only for Tes.com publishing and anything that spends money or creates a legal/financial commitment.
- Outreach emails are drafts only. The owner sends them.

## Never without the owner's written OK
- Changing Cloudflare or DNS settings, deleting Workers, or deleting storage.
