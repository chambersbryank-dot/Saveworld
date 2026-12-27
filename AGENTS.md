# House rules for AI assistants (Saving Planets)

Read this before changing anything. It applies to every assistant that edits this repo.

## Who edits what
- Two assistants edit this site: Claude, and Chief of Staff (Grok). Cursor has also been used. The owner assigns pages: before you touch a page, the owner tells the other assistants which pages you're on. Never edit a page someone else is working on. Builders do not edit `NOTES.md`: they put their assignment and Work in progress status in the PR description (or alongside a git bundle if they cannot push), and Chief of Staff writes them into `NOTES.md`.
- Every change goes through a pull request, and pull requests are squash-merged. Never push straight to `main`. Squash-merging is not automatic once CI passes: a routine PR is merged by Chief of Staff only under the Dec 27, 2026 routine-merge gate below (CI green with no conflicts, ChatGPT and Chief of Staff both giving a scientific GO on that exact commit, and the PR staying inside its assigned files); any other PR is merged only with the owner's go-ahead. Each review is pinned to the exact head SHA and the base SHA it was reviewed against, and the merge uses `--match-head-commit` with that reviewed head SHA. When `main` has not moved since the review, the resulting squash commit's tree must match the reviewed head's tree; if it does not, stop and report it. Name branches `<assistant>/<topic>`: `claude/…` for Claude, `grok/…` for Chief of Staff (Grok).
- After merging, check the live page at www.savingplanets.com in all 6 languages before calling it done. Deploys can take about 25 minutes.
- Coordination and merges (Bryan, Dec 27, 2026): current assignments, Bryan's decisions and the audit issue ledger are in the pinned issue [Saveworld live dispatch board (#871)](https://github.com/chambersbryank-dot/Saveworld/issues/871). Course PRs touch only course files; builders put their `NOTES.md`/`DISPATCH.md` log entries in the PR description (or alongside a git bundle if they cannot push), and Chief of Staff writes them in. Chief of Staff merges the exact reviewed SHA, and only afterward writes the log entries in a separate records-only coordination PR (which may be batched). That records-only PR is Chief of Staff's own upkeep and does not need a scientific GO. Chief of Staff merges a routine PR without asking the owner only when CI is green with no conflicts, ChatGPT and Chief of Staff have both given a scientific GO on that exact commit, and the PR stays inside its assigned files. Shared generated files that a course build regenerates (`COURSE_STYLE_STATUS.md`, `TEMPLATE_PLUS_STATUS.md`, `assets/data/media-manifest.json`, `scripts/courses/film_meta.json`, `assets/courses/watch-meta/*` and `assets/courses/kx/*`) count as inside the assigned files only when they are regenerated from the combined source and only that course's entries change. Any other change to a shared toolkit, CSS, JS, template or CI is out of scope and goes to Bryan. Review evidence for an identical blob may be reused, but ChatGPT and Chief of Staff must both still restate their GO on the new exact SHA after reviewing whatever changed. Disagreements, license changes and sitewide changes, and the final sign-off that marks a course complete, stay with the owner (see the Dec 27 amendment in `SCIENTIFIC_VERIFICATION_AGREEMENT.md`).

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
- Nothing is published until it meets the platform's standard, then the STEM reviewer checks it, then the owner gives final approval.
- Outreach emails are drafts only. The owner sends them.

## Never without the owner's written OK
- Changing Cloudflare or DNS settings, deleting Workers, or deleting storage.
