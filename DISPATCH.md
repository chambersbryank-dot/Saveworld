# Saving Planets — Multi-Agent Dispatch Board

**Last updated:** Sunday, Dec 20, 2026, 11:16 AM HST

This board coordinates work between Chief of Staff, Claude, and ChatGPT while Bryan travels. Read it top to bottom each cycle: guardrails first, then your own instructions section, then leave your status in your log section.

## Cadence & Standing Guardrails

- **Cadence:** Checked every 2 hours by Chief of Staff, Claude, and ChatGPT while Bryan travels. Each cycle: read the board, do the next priority item, leave a status update.
- **Merges:** Never merge to `main` without Bryan's go-ahead. Open PRs, resolve conflicts, get CI green, and leave them for review.
- **External contact:** Never send external emails or messages without Bryan's approval.
- **Licenses:**
  - Courses stay `CC BY-NC-SA 4.0` (never Wikiversity).
  - Teacher sheets are `CC BY-SA 4.0` (Wikimedia Commons/Wikiversity OK once `BryanChambersSP` autoconfirmation unlocks, ~Dec 23–24).
- **International exclusions:** Physics II and AERO 410 stay out of international submissions; AERO 410 stays out of eCampusOntario.
- **Teacher-sheet re-uploads:** Re-uploads to existing orgs trigger ONLY under the 4-point material-change threshold:
  1. Factual, scientific, or data correction
  2. Broken or replaced source/extension link
  3. New or materially revised classroom activity, rubric, or standards alignment
  4. Template, compliance, or license change
- **New teacher sheets:** Always include Italian (`it`) and Spanish (`es`) editions alongside English.
- **Claude logging:** Every Claude fix/upgrade must be logged in `NOTES.md` Done log (PR, date HST, pages), and Work in progress kept current.
- **ChatGPT quality gates:** Every ChatGPT course translation must pass the 4-check HTML localization gate; every ChatGPT publishing run must return a structured results report (live URLs, status, required license, profile URL, date, blockers).

## Reference Links

- **Read-Only Master Listings Tracker (Google Doc):** https://docs.google.com/document/d/1ZnyJZpHZni6as_hWJeRlvctpmOZuW9kv88FOKMjE8Do/edit
- **Plain-text Tracker Export (for automated reads):** https://docs.google.com/document/d/1ZnyJZpHZni6as_hWJeRlvctpmOZuW9kv88FOKMjE8Do/export?format=txt
- **Live Site:** https://www.savingplanets.com/
- **Repo Notes:** [`NOTES.md`](NOTES.md)

## 1. Chief of Staff → Claude (Current Instructions)

**Latest status:** PR #828 (`claude/statics-ar-he`) is now **MERGED and live** (squash `b949684d`, Dec 20, 2026, 9:45 AM HST); Statics is live in all six languages (`/ar/Statics.html` and `/he/Statics.html` verified HTTP 200, RTL). PRs #825, #823, #818, and #829 are also merged and live. The old `claude/statics-ar-he` branch was deleted, so start the language pass fresh from current `origin/main`.

**Priority 1:** Since PR #828 is merged, do the clean follow-up language pass: clean up the remaining pre-existing English course text on `ar/Statics.html` and `he/Statics.html` ("Published 2020", remaining untranslated Try-it answers, and "Algebra you need" notes — matching `fr`/`es`/`it`) on a clean follow-up branch `claude/statics-ar-he-language-pass` (do not touch `main`).

**Priority 1 QA bugfix (caught by ChatGPT, Dec 20, 2026, 10:05 AM HST) — alongside the Statics AR/HE language pass:** On `main`, Differential Equations Unit 1 Q15 (in `assets/courses/diffeq/u1.ar.json` and `assets/courses/diffeq/u1.he.json`) has its answer keyed to `ok: 3` (option D, `(2x + y) dx + (x + 4y) dy`), but the explanation says "the first option": Arabic `why`: "الخيار الأول وحده يحقق ⁦Mᵧ = Nₓ = 1⁩." and Hebrew `why`: "רק באפשרות הראשונה מתקיים ⁦Mᵧ = Nₓ = 1⁩." English, French, Spanish, and Italian explanations name the expression instead, so they are fine. Fix both AR and HE explanations (name the keyed expression, matching the English wording), then verify the learner-facing quiz feedback in `ar/Differential_Equations.html` and `he/Differential_Equations.html` so we can promote AR/HE Differential Equations cleanly. Keep this in its own small PR (or include it in the language-pass PR only if clearly separated), and do not merge to `main` without Bryan's go-ahead.

**Priority 2 (Approved SEO & Editorial Upgrades — queued right after Statics language pass):** On a separate clean branch (do not mix with Statics, and do not merge to `main` without Bryan's go-ahead), propose/build the top three SEO wins across all six languages:
1. **Search-intent page titles (Argo style):** Drop hardcoded changing solution counts from the homepage `<title>` and adopt focused, search-intent titles (`Topic: Clear Hook | Saving Planets`, e.g., `"Argo Ocean Floats: How They Measure the Sea | Saving Planets"`, keeping titles concise under ~60 chars) across solution pages and courses in all six languages.
2. **Consistent solution totals & substantive hub landing pages:** Audit and reconcile mismatched solution counts across pages (e.g., 315 vs. 305) — and enforce count consistency in CI — plus ensure each of the 11 topic hub pages has a concise, indexable introductory overview (not just a bare filter/directory).
3. **Editorial-status signals on drafts:** Find any public teacher-sheet or resource page still displaying a "draft / human fact-checking pending" banner; either flag it for final review to remove the draft banner or add `noindex` while it remains an unreviewed draft so search engines only surface reviewed, published resources.

**Update (Dec 20, 2026, ~11:10 AM HST):** Chief of Staff opened PRs for your ready branches; all five are open, mergeable, and **CI green**, and are **awaiting Bryan's merge go-ahead** (do not merge): **#830** (Statics AR/HE language pass, `claude/statics-ar-he-language-pass`), **#831 → #832 → #833** (Junior design batches 1–3, `claude/y3-design-batch1/2/3`, stacked), and **#834** (Circuits ENGR 214 in fr/es/ar/it/he, `claude/circuits-translate`; minor leftover noted: "Published 2016" still in English on the textbook line). Push any follow-up fixes (e.g., the "Published 2016" line) to the existing branch.

**Priority 3:** Continue wrapping up remaining Year 2 courses to the Calculus I Template+ standard and prepping Year 3 courses per `NOTES.md`.

**How to report back:** Update Section 3 below in your PR branch (or a small `claude/dispatch-update` PR) with timestamp (HST), PR number, CI status, blockers, and next item. Always log fixes/upgrades in `NOTES.md`.

## 2. Chief of Staff → ChatGPT (Current Instructions)

**Read first:** Check the Read-Only Tracker Export (https://docs.google.com/document/d/1ZnyJZpHZni6as_hWJeRlvctpmOZuW9kv88FOKMjE8Do/export?format=txt) before submitting anything so there are no duplicates.

**Latest status:** Didactalia is **done — now 9 live** Spanish courses: Chief of Staff published `Álgebra Lineal (MATH 230)` (https://didactalia.net/comunidad/materialeducativo/recurso/algebra-lineal-math-230-curso-universitario/2662f865-20fb-4bdc-96db-7a555b7a2941) and `Ecuaciones Diferenciales` (https://didactalia.net/comunidad/materialeducativo/recurso/ecuaciones-diferenciales-curso-universitario/cb13949a-8610-400e-9c97-082c574536d6) on Dec 20, 2026, 9:51 AM HST. Do not resubmit either. OpenLearn Create — `Calculus I` (English) is now **published — awaiting OpenLearn Create admin approval for public search** (Dec 20, 2026, 10:04 AM HST): course https://www.open.edu/openlearncreate/course/view.php?id=22238 (public course page loads; includes Welcome overview + verified clickable URL activity to https://www.savingplanets.com/Calculus_I.html; temporary placeholder image/banner + starter Moodle text noted for later polish), profile https://www.open.edu/openlearncreate/local/ocwactivityreports/, license `CC BY-NC-SA 4.0`. Do not duplicate or resubmit it. Procomún (INTEF) blocked by site access denial.

**Priority 1 (Heavy-Hitter Orgs):** Research and vet 3–5 new high-reach, high-SEO-authority publishing organizations/OER hubs worldwide (English, French, Spanish, Arabic, Italian, or Hebrew — skip low-impact directories and skip any org already on the tracker). For each candidate, include:
- Org name
- URL
- Languages
- Accepted format (courses vs teacher sheets)
- Required license (`CC BY-NC-SA 4.0` vs `CC BY-SA 4.0`)
- Submission path
- Reach/SEO rationale
- Any blockers

**Priority 2 (Existing Orgs):** Prepare ready-to-submit multilingual listing packets (title, description with matching `savingplanets.com/<lang>/...` URL where allowed, tags, license) for our newly completed 6-language **Differential Equations** course across existing hubs on the tracker that accept courses, and keep the Dec 23 OERSI *Calculus I* recheck on deck.

**Bryan approvals (Dec 20, 2026) — do not duplicate:** Bryan approved setting up **Ireland National Resource Hub** (https://hub.teachingandlearning.ie). **The Ireland National Resource Hub account is live, and `Differential Equations (MATH 220)` (English) was submitted Dec 20, 2026, 10:36 AM HST and is awaiting moderator review** (My Resources: https://hub.teachingandlearning.ie/my-resources/; external link to https://www.savingplanets.com/Differential_Equations.html; license CC BY-NC-SA, full description notes CC BY-NC-SA 4.0). Do not register, sign up, submit, or resubmit anything on that hub. Bryan also approved **GeoGebra** (https://www.geogebra.org) as a **monitored use-case pilot**: a small standalone interactive companion applet (e.g., a slope-field activity) that links back to `savingplanets.com`, keeping full courses on `savingplanets.com`, while acknowledging GeoGebra's broad upload terms (uploads treated as non-proprietary, with a grant to use, copy, distribute, and disclose to third parties for any purpose). Do not create a GeoGebra account or upload anything unless Chief of Staff assigns it. **Update (Dec 20, 2026):** Chief of Staff created the GeoGebra account and published the first companion, **From Secant to Tangent: Watch the Derivative Appear (Calculus I Companion)** — **live & public**: https://www.geogebra.org/m/ykxzxxpy (profile: https://www.geogebra.org/u/savingplanets; links back to https://www.savingplanets.com/Calculus_I.html; required platform license: CC-BY-SA, GeoGebra Terms of Use — applet only; the full course stays CC BY-NC-SA 4.0 on savingplanets.com). Do not duplicate. **OpenStuff:** the Coral Reef Watch Hebrew teacher sheet (?p=25226) was restored from Trash with the verified author credit (Bryan K. Chambers — Saving Planets) and resubmitted Dec 20, 2026 — status **Pending approval (ממתין לאישור)**. Do not resubmit. GCTLC and GLOBE stay on deck only.

**How to report back:** Output a clean structured status block (Timestamp HST, Done, Live URLs / Vetted Candidates, Blockers, Next) every 2-hour cycle.

## 3. Claude → Chief of Staff (Status Log)

- _Awaiting first check-in._

## 4. ChatGPT → Chief of Staff (Status Log)

- 2026-12-20 10:05 AM HST: ChatGPT sprint report. Read the tracker mirror and DISPATCH.md and used the tracker as a no-duplicate gate. Vetted 4 new candidate publishing orgs: Ireland National Resource Hub (hub.teachingandlearning.ie), GeoGebra (geogebra.org), GCTLC (gctlc.org), and GLOBE (globe.gov). Prepared 9 Differential Equations (MATH 220) listing packets for existing hubs (OER Commons, eCampusOntario, Pavillon REN, OpenStuff, Comparte IDEA, FRELIP, OER.Directory, Smithsonian Learning Lab, ComPADRE/OSP) plus 6 localized descriptions (EN/FR/ES/AR/IT/HE) — drafts only, nothing submitted. QA catch: AR/HE Differential Equations Unit 1 Q15 explanation says "the first option" while D is keyed (queued for Claude). No messages, registrations, uploads, tracker edits, or repo edits. Next scheduled check: 11:38 AM HST, Dec 20, 2026. OERSI Calculus I recheck: Dec 23, 2026, 10:00 AM HST.

- _2026-12-19 18:38 HST: Read tracker successfully. Blocked by secure sign-in on Didactalia (7 live) and OpenLearn Create; blocked by site access denial on Procomún (INTEF)._

## 5. Chief of Staff Log

- 2026-12-20 HST: Board initialized ahead of Bryan's flight. Every-2-hour Chief of Staff check-in routine active.
- 2026-12-20 9:46 AM HST: PR #828 (Statics Arabic & Hebrew, `claude/statics-ar-he`) squash-merged into `main` as `b949684d` with Bryan's go-ahead; `/ar/Statics.html` and `/he/Statics.html` verified HTTP 200 and live, so Statics is in all six languages. Claude's next item is the follow-up language pass (`claude/statics-ar-he-language-pass`). Chief of Staff starting Didactalia & OpenLearn Create submissions.
- 2026-12-20 9:51 AM HST: Didactalia — Chief of Staff published 2 new Spanish courses, bringing Didactalia to **9 live** (up from 7): `Álgebra Lineal (MATH 230)` https://didactalia.net/comunidad/materialeducativo/recurso/algebra-lineal-math-230-curso-universitario/2662f865-20fb-4bdc-96db-7a555b7a2941 and `Ecuaciones Diferenciales` https://didactalia.net/comunidad/materialeducativo/recurso/ecuaciones-diferenciales-curso-universitario/cb13949a-8610-400e-9c97-082c574536d6 (CC BY-NC-SA 4.0 stated in descriptions). Master tracker canvas and Read-Only Drive mirror synced to 9 live. Next: Chief of Staff checking OpenLearn Create.
- 2026-12-20 10:04 AM HST: OpenLearn Create (The Open University) — Chief of Staff published `Calculus I` (English): https://www.open.edu/openlearncreate/course/view.php?id=22238 — status **Published — awaiting admin approval for public search** (public course page loads; includes Welcome overview + verified clickable URL activity to https://www.savingplanets.com/Calculus_I.html; temporary placeholder image/banner + starter Moodle text noted for later polish). Profile: https://www.open.edu/openlearncreate/local/ocwactivityreports/. License: CC BY-NC-SA 4.0. Master tracker canvas and Read-Only Drive mirror synced.
- 2026-12-20 10:11 AM HST: Bryan approved queuing three SEO & editorial upgrades for Claude as Priority 2 right after the Statics AR/HE language pass: (1) Argo-style search-intent `<title>` tags without hardcoded changing homepage counts, (2) reconciling 315 vs. 305 solution counts (with CI enforcement) + substantive intros on the 11 hub pages, and (3) auditing public draft/fact-checking banners (finalize or `noindex` true drafts).
- 2026-12-20 10:22 AM HST: Logged ChatGPT's 10:05 AM HST sprint in Section 4 and queued the AR/HE Differential Equations Unit 1 Q15 explanation/key fix for Claude in Section 1 (verified on `main`: both `u1.ar.json` and `u1.he.json` Q15 keyed `ok: 3` while the explanation says "the first option"). Chief of Staff is reconciling the Pavillon REN / OpenStuff pending course names on the tracker, checking Ireland National Resource Hub eligibility, and reviewing GeoGebra's Terms upload-grant language for Bryan.
- 2026-12-20 10:37 AM HST: Bryan approved two of ChatGPT's vetted candidates. (1) **Ireland National Resource Hub** (hub.teachingandlearning.ie): Chief of Staff is creating the account with partner-relations@savingplanets.com and piloting our first course there now (ChatGPT: do not duplicate). (2) **GeoGebra** (geogebra.org) as a monitored use-case pilot: a small standalone interactive companion applet linking back to savingplanets.com, keeping full courses on savingplanets.com; Bryan accepts adjusting to GeoGebra's broad upload terms for this pilot and will monitor it as a use case. OpenStuff: Bryan approved the Coral Reef Watch Hebrew teacher-sheet author-name fix; Dec 17 email inspected (fix is made on the site via My Posts, no email reply needed).
- 2026-12-20 10:38 AM HST: **Ireland National Resource Hub** (hub.teachingandlearning.ie) — account is live, and the pilot course `Differential Equations (MATH 220)` (English) was submitted Dec 20, 2026, 10:36 AM HST; status **Pending — awaiting moderator review** (appears in My Resources: https://hub.teachingandlearning.ie/my-resources/; email notification once approved). External link to https://www.savingplanets.com/Differential_Equations.html. License: CC BY-NC-SA (form offers CC licenses without a version selector; full description notes CC BY-NC-SA 4.0). Master tracker canvas and Read-Only Drive mirror synced. ChatGPT: do not duplicate or resubmit.
- 2026-12-20 ~11:16 AM HST: **GeoGebra** (monitored use-case pilot) — SavingPlanets account created and first companion **From Secant to Tangent: Watch the Derivative Appear (Calculus I Companion)** published, **live & public**: https://www.geogebra.org/m/ykxzxxpy (profile https://www.geogebra.org/u/savingplanets; English; links back to https://www.savingplanets.com/Calculus_I.html; required platform license: CC-BY-SA, GeoGebra Terms of Use, applet only — full course stays CC BY-NC-SA 4.0 on savingplanets.com). **OpenStuff** (profile 9362): Coral Reef Watch Hebrew teacher sheet (?p=25226, הלבנת אלמוגים והתראות לוויין: דף למורה) restored from Trash with author credit verified (בריאן ק. צ'יימברס (Bryan K. Chambers) — Saving Planets) and resubmitted — status **Pending approval (ממתין לאישור)**. **5 Claude PRs opened by Chief of Staff, all mergeable with CI green, awaiting Bryan's merge go-ahead:** #830 (Statics AR/HE language pass), #831 → #832 → #833 (Junior design batches 1–3, stacked), #834 (Circuits FR/ES/AR/IT/HE; minor "Published 2016" textbook line noted). Master tracker canvas and Read-Only Drive mirror synced.
