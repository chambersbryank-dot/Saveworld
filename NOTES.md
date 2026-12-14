# Saveworld / Saving Planets Project Notes

## How AI assistants share this repo (read first)

**Moving files to R2:** add a job file to `.github/r2-jobs/` (one line per file or folder: `<repo path> <bucket>/<key prefix>`) in a PR. When it merges, the *Upload files to R2* workflow copies the files and checks the sizes. It only uploads and never deletes. Remove files from the repo in a separate PR, after the upload run passes.

The full house rules are in `AGENTS.md`. In short: the owner assigns pages to each assistant, nobody edits a page another assistant is on, every change is a PR that is squash-merged after CI passes, and every change is checked live in all six languages after deploy.

Log your assigned pages here when you start, and move the line to *Done log* when the PR is merged and checked live.

### Work in progress
| Who | Branch | Area / files | Started |
|-----|--------|--------------|---------|

### Done log
| Who | PR | What | Date |
|-----|----|------|------|
| Claude | (this PR) | About.html (all 6 languages, owner + Grok OK Dec 14): link to Vetted_Badge.html ("Vetted by Saving Planets" + translations, the page's own heading) beside "How we evaluate solutions", so the badge page is no longer an orphan. `scripts/build-evaluate.py` writes both links and now updates the block in place. | 2026-12-14 |
| Claude | (this PR) | SEO re-check fixes (owner OK Dec 14), head only: 98 meta descriptions over 160 characters shortened to 120–155 by hand, words cut and no facts added (fr 35, es 27, it 25, ar 7, en 2, he 2; solution, Learn_* and guide pages); og:/twitter: descriptions and matching JSON-LD descriptions updated; on-page text unchanged. Home titles fr/es/it shortened to 61–64 characters ("Des abysses à l'espace : cours STEM gratuits \| Saving Planets", "Del fondo marino al espacio: cursos STEM gratis \| Saving Planets", "Dai fondali allo spazio: corsi STEM gratuiti \| Saving Planets"); `scripts/build-competitive.py` matches. Scan after: 0 descriptions over 160, 0 titles over 65, 0 duplicates. | 2026-12-14 |
| Claude | #684, #685, #687 | Share images to R2 (owner OK Dec 14, approved courses included). `.github/workflows/r2-og-sync.yml` + `scripts/r2-og-sync.py` mirror `assets/og/` to `savingplanets-media/assets/og/` on every push that changes it (upload only, MD5-checked; first run 1,943 files, 141 MB). og:image / twitter:image / JSON-LD image on 2,353 pages (6 languages) use `https://media.savingplanets.com/assets/og/...`; generators that write the full URL switched host (build-og, apply-share-cards, build-courses, build-evaluate, build-teacher-guide; build-map keeps the page's current og:image). `/assets/og/` no longer published (`.github/site-exclude.txt`); the files stay in the repo for the generators. **Published size 846 → 708 MB** (deploy run 49374116683). Checked live Dec 14: tags absolute https, images 200 `image/jpeg`, Related cards render (they use hero photos), Facebook Sharing Debugger and X preview show the card images (owner), old www `/assets/og/` URL 404. | 2026-12-14 |
| Claude | #686 | Approved courses (owner OK Dec 14), head only, 6 languages: Propulsion (AERO 410) now has a translated description in every language (was English on all 6) and the French title "Propulsion aérospatiale (AERO 410)" (was identical to English); AERO 101 and Calculus I descriptions trimmed to 155 or fewer. Generators synced (`prop.py`, `i18n/courses/prop.json`, `aero101.json`, `calc1.json`). Clears the Propulsion title/description duplicate lint errors. Checked live Dec 14. | 2026-12-14 |
| Claude | #682 | Hebrew glossary: `he/Glossary.html` 17 → 51 terms (34 new Hebrew terms in `assets/data/glossary.json`, list rendered with the `build-batch-b.py` renderer; km as in fr/ar; "sediment" matches only "סחף"); JSON-LD DefinedTermSet matches the list; the 31 `he/Topics.html` links that went to the English glossary now go to the Hebrew one (all 40 resolve). Checked live Dec 14 (51 terms, 0 English glossary links, #subduction-zone lands on its term). | 2026-12-14 |
| Claude | #681 | Course pages, head only (all 6 languages): 141 descriptions brought to 120–155 characters (course name first), Intro_to_Programming titles to 53–57 ("Programming for Engineers (ENGR 130) \| Saving Planets" + fr/es/it); og:/twitter: and JSON-LD descriptions match; `DESC` in `scripts/courses/<id>.py` and `i18n/courses/<id>.json` updated so rebuilds keep it. **Skipped (approved, need STEM review + owner OK):** AERO 101, AERO 410/Propulsion, Calculus I (their 13 long descriptions remain). Checked live Dec 14 (en, fr, es, ar, it, he samples). | 2026-12-14 |
| Claude | #679, #680 | R2 media batch 2: Satellite Explorer clips (3) and the GLOBE_Review hero play from media.savingplanets.com (all 6 languages); `build-globe-review.py` reads the URL from the media manifest; 4 unused home-earth/home-beach videos archived to `savingplanets-archive/site-archive/2026-12-14/`; 8 files (11 MB) removed from the repo. Published size 857 → 846 MB. Checked live Dec 14 (all 6 languages; R2 clip plays). | 2026-12-14 |
| Claude | #623 | SEO quick fixes: hreflang on 28 English solution pages, `robots.txt` blocks `assets/partials/`, `_headers` (noindex on pages.dev only), `.github/site-exclude.txt`. robots.txt checked live Dec 14. | 2026-12-14 |
| Grok (row closed by Claude, Grok OK Dec 14) | #640, #644 | `grok/tplus-<course>` batch 3 Work in progress row removed as stale: Flight_Dynamics_Controls (#640) and Engineering_Graphics_CAD (#644) are merged and live (see their rows below). | 2026-12-14 |
| Claude | #671 | AERO 101 (Intro_to_Aerospace_Engineering, all 6 languages): "Aerospace Math Toolkit", 9 panels (unit conversion, checking units, scientific notation, rearranging formulas, trig and force components, powers and ratios, natural logs and the rocket equation, slopes and the lift curve, radians and circular orbits), each with 2 worked examples, 3 practice problems with hint and answer, a common mistake and an OpenStax link; numbers recomputed in Python, formulas rendered with KaTeX 0.18.2 in Actions. Solving Guide: 6 PDFs (23 pages each) on R2, card in Readings. Units unchanged. New reusable `.github/workflows/course-guide.yml` + `scripts/guide-r2.py` build guide PDFs in Actions and upload them straight to R2 (no PDFs in the repo); `scripts/aero101-toolkit.py`, data in `scripts/courses/aero101_plus/`. Checked live in all 6 languages Dec 14 (9 panels, guide link, PDFs 200). STEM review and owner approval done Dec 14; published (see Publishing status). | 2026-12-14 |
| Claude | #666 | Space.html `#satmap` rebuilt as an orbit explorer (all 6 languages): Near Earth / High orbits / Sun–Earth line views on a Blue Marble globe, readable and true scale, search, satellite card (height, speed, period, orbit), lessons on LEO, MEO, GEO, HEO, SSO, L1–L2 and Beyond Earth with ESA/NASA sources, plus a table of all satellites. Files: `scripts/build-orbit-explorer.py`, `assets/orbit-explorer.js/.css`, `assets/data/orbit-explorer.*.json`. The 10 other hubs keep `sat-view.js`. Checked live in all 6 languages Dec 14. | 2026-12-14 |
| Claude | #668 | Search.html (all 6 languages) in the AERO 101 look: light page, Earth watermark and formula field, white liquid-glass buttons/tabs/search box/cards (`assets/search-aero.css`, linked before `</body>`); SI questions now float on a ring around the search bar (`search/search-ui.js`, mirrored for ar/he; phones keep the stacked list). Page heading translated (was English on every language). Checked live Dec 14 (fr desktop, he mobile). | 2026-12-14 |
| Claude | #661, #662 | Homepage title and description (all 6 languages), owner wording: "Ocean Floor to Outer Space: Free STEM Courses \| Saving Planets" + translations; description 156 characters or fewer (owner's English, translated); og/twitter tags, `i18n/seo-meta.json` and `scripts/build-competitive.py` match. On-page headline unchanged. Checked live in all 6 languages Dec 13. | 2026-12-13 |
| Claude | #663 | General_Chemistry_I (all 6 languages): NASA Ocean Color link → https://www.earthdata.nasa.gov/centers/ob-daac (the old address forwards there); Sources entry now "NASA Earthdata. (n.d.). Ocean Biology DAAC (OB.DAAC)."; chem110.py / chem1_plus updated. | 2026-12-13 |
| Claude | #664 | Search tooling: `@huggingface/transformers` 3.7.6 → 4.3.2 (Dependabot #501, closed as superseded): removes `tar`, **0 open Dependabot alerts** (was 19). Search index rebuilt in Actions with the new `.github/workflows/search-index.yml`; quick check `scripts/search-compare.mjs`: old vs new vectors cosine mean 0.997, same first result 6/6 test questions. Live search checked Dec 13 (smart results on, PACE first for an ocean-color question). | 2026-12-13 |
| Claude | #649 | Captions line under every lecture film (77 films) on Calculus_II, Calculus_III, Physics_I, General_Chemistry_I (all 6 languages), replacing the "could not be retrieved" note, as on Calculus I; `scripts/tplus.py` keeps it for calc2/calc3/phys1/chem1 only. Checked live Dec 13 (fr, it, ar, he: new line present, old note 0). | 2026-12-13 |
| Claude | #650, #651 | Page titles: 17 duplicate titles made page-specific and translated (title-duplicate 18 → 1), then 107 titles brought into 30–60 characters (title-length 148 → 10); og:title / twitter:title match; head only. Left: homepage (owner choosing), Intro_to_Programming (open PR #575), Propulsion (other agent). Checked live Dec 13 (en, fr, it, he samples). | 2026-12-13 |
| Claude | #654 | "B.S. Environmental Science (Self-Study), Coming Soon" wording (matches the menu) on Undergraduate_Studies and From_Classroom_to_Solution, all 6 languages; `scripts/build-classroom-to-solution.py` updated. Checked live Dec 13. | 2026-12-13 |
| Claude | #656 | `scripts/build-home-nav.py` repaired: keeps hand-marked menu highlights, pages without Donate / Help, and newer styles.css / site.js versions; runs on named pages (`build-home-nav.py fr/X.html …`); `--dry-run`; wholesale still needs `SP_ALLOW_WHOLESALE_NAV=1`. Full dry run now 56 pages instead of 98 (50 = the pages fixed in #657; 6 = From_Classroom_to_Solution, which would gain the Undergraduate Studies highlight, left alone). | 2026-12-13 |
| Claude | #657 | Translated top nav on 50 pages (BOS_Foundation, California_Condor_Recovery, Colorado_River_Delta, Great_Lakes_Sea_Lamprey_Control, Green_Belt_Movement, Instituto_Terra, Macquarie_Island, Mouse_Free_Marion, Seine_Cleanup_and_Public_Swimming, Tampa_Bay_Estuary_Program × fr/es/ar/it/he), page by page with the repaired script; nav identical to Blue_Ventures in each language, nothing outside the nav changed. A scan finds no English nav labels left on translated pages. Checked live Dec 13 (all 5 languages). | 2026-12-13 |
| Grok | #655 | Coral_Reef_Watch teacher sheet (English; the v2 sheet has no fr/es/ar/it/he edition, and those pages' old teacher box has no such sentence): the two "tends to appear" at 4 °C-weeks sentences now use NOAA's wording ("DHWs over 4 °C-weeks have been shown to cause significant coral bleaching..."), in the data file, the page teacher block and the website PDF. Coral Reef Watch Tes files in `docs/tes/` rebuilt with the Founder approval row recorded (Dec 13, 2026); fact check row left blank. | 2026-12-13 |
| Grok | #648 | Calculus I (all 6 languages): study-guide PDFs (Download PDF) regenerated from the current pages with the existing generator; the 21 film notes are now the captions line and the NASA CO2, NSIDC and DOE wind links use their new addresses. New hashed PDFs on R2, Download PDF links and media manifest updated; no PDFs in the repo. Review line CAO date changed from November 1, 2026 to December 13, 2026 (Bryan, Dec 13). Checked live in all 6 languages Dec 13: PDFs 200, old note 0, old URLs 0, captions line 21. | 2026-12-13 |
| Grok | #646 | Coral_Reef_Watch teacher sheet: Tes version only (CC BY-SA, PDF + Word in docs/tes/, not published; Tes overrides in data/teacher-sheets/tes/Coral_Reef_Watch.json; one new practice-data chart in assets/teacher-sheets/img/Coral_Reef_Watch/). No website page changed. teacher-sheet-tes-docx.py no longer needs the zip tool and no longer leaves the build machine's file path in picture descriptions. Review log left blank: no step signed yet. | 2026-12-13 |
| Grok | #640 | Flight_Dynamics_Controls (all 6 languages): Template+ (10 units; 200 quiz items and 200 flashcards, all new items original and worked by hand; 20 embedded NPTEL/MIT OCW lectures; 8 toolkit panels; MIT OCW lecture notes as readings via the new `notes` book kind in `tplus.py`; formulas in `assets/courses/kx/`). Solving Guide: 6 PDFs on R2 (25–27 pages), `tplus-solving-guide.py fdc`. Checked live in all 6 languages Dec 13; Lighthouse mobile median en 96, he 95, a11y 100. | 2026-12-13 |
| Grok | #644 | Engineering_Graphics_CAD (all 6 languages): Template+ (9 units; 180 quiz items and 180 flashcards, all new items original and worked by hand; 20 embedded NPTEL lectures; 9 toolkit panels; free course pages (NPTEL, ISO, Onshape, FreeCAD, NIST, EPA) as readings via the `notes` book kind; formulas in `assets/courses/kx/`). Solving Guide: 6 PDFs on R2 (27–31 pages), `tplus-solving-guide.py cad`. Checked live in all 6 languages Dec 13; Lighthouse mobile median en 96, he 96, a11y 100. | 2026-12-13 |
| Grok | #638 | Calculus I (all 6 languages): the 21 "could not be retrieved" film notes replaced with "Captions for this lecture are available on YouTube." (translated per language); NASA CO2, NSIDC and DOE wind links point to their new addresses, with the renamed NASA and NSIDC page titles in Sources. CAO date unchanged. Builder sources updated. | 2026-12-13 |
| Claude | #635, this PR | Webb sheet: Tes version (CC BY-SA, PDF + Word in `docs/tes/`), data-driven review log, website 2.1 (13.8 m). Founder-only sign-off for now (`review_required`). | 2026-12-13 |
| Grok | #637 | Physics_I (all 6 languages): the 74 pre-rendered formulas (about 320 KB of each page, the same in every language) moved into one shared `assets/courses/kx/Physics_I.<hash>.json` (`scripts/kx_external.py`; `tplus.py` runs it on write); `assets/courses.js` fetches it after load or when a section opens. Live Lighthouse mobile he median 93 (was 91), en 96. Checked live in all 6 languages, Dec 13. | 2026-12-13 |
| Chief of Staff (Grok) | #622 | Generators and weekly build (scripts only, no page changes): refreshed-layout hook on the Learn hub, Kids, paths, Student Questions and About-page generators; build-learn.py leaves Learn.html and Orbit_Lab.html alone; `weekly-sync.sh` runs end to end; `weekly-guard.py` + `weekly-allow.txt` limit it to the Roman and map-launch data; build-nav.py / build-home-nav.py refuse to run wholesale. Verified on a copy: unguarded 2,770 files changed, guarded 3 data files and 0 pages. Still open: generators for homepage, hubs, solution pages and courses do not match the live pages; see the PR description. | 2026-12-13 |
| Chief of Staff (Grok) | #627 | Ways to Help (all 6 languages): the Donate / Help link (`#donate`) jumped to the content section below the hero, which scrolled the page title in the hero up behind the fixed nav. Added a CSS-only rule `#donate { scroll-margin-top: 100vh }` so the jump stays at the top of the page and the title stays fully visible below the nav. Checked live in all 6 languages at 1280 and 390, Dec 13. | 2026-12-13 |
| Claude | #615, #620 | Upload-only R2 workflow added. `assets/social/` (Starship Flight 15 social media, 8 files, 39 MB) archived to `savingplanets-archive/site-archive/2026-12-13/assets/social/` (sizes verified), then removed. Site about 941 to 902 MB. | 2026-12-13 |
| Grok | #605, #611, #616 | Calculus_II Template+ (all 6 languages): 17 lecture films, 20-question quizzes and 20-card flashcards per unit, Calculus I–II toolkit, Solving Guide on R2, critical CSS, and the film player and quiz/flashcard scripts loaded as on Calculus_I. Checked live Dec 13. | 2026-12-13 |
| Grok | #624 | Calculus_III Template+ (all 6 languages): 21 lecture films, 8 units, quizzes and flashcards, toolkit, Solving Guide on R2, critical CSS. Checked live Dec 13. | 2026-12-13 |
| Grok | #628 | Physics_I Template+ (all 6 languages): 24 lecture films, 8 units, 9 toolkit panels, quizzes and flashcards, Solving Guide on R2 (20 to 22 pages). Checked live Dec 13. | 2026-12-13 |
| Grok | #630 | General_Chemistry_I Template+ (all 6 languages): 15 lecture films, 5 units, 8 toolkit panels, quizzes and flashcards, Solving Guide on R2 (18 to 19 pages). Checked live Dec 13. | 2026-12-13 |
| Grok | #601, #612 | Course pages: in-page link scroll fix in the shared fold script (28 courses × 6 languages); Arabic glossary no longer squeezed on phones. Checked live Dec 13. | 2026-12-13 |
| Chief of Staff (Grok) | #610 | From Classroom to Solution (all 6 languages): quote attributions changed from `<footer>` to `<p class="cts-attrib">`, so footer-v2.js builds the site footer at the bottom again; bottom footer now matches the homepage footer (`data-no-newsletter` keeps the newsletter block and its Privacy link out); `scripts/build-classroom-to-solution.py` updated. Checked live in all 6 languages Dec 13. | 2026-12-13 |
| Claude | #607 | Deploys publish only site files (`.github/site-exclude.txt`); site about 986 MB to 941 MB. Checked live. | 2026-12-13 |
| Chief of Staff (Grok) | #613 | Old-template refresh, About batch, Rawanes_Mission_Log and audit partials (all 6 languages): Sitemap, Spread_the_Word, Corrections, Changelog, How_We_Evaluate, Media_Provenance, Vetted_Badge, Adopt_a_Solution, Rawanes_Mission_Log; floating Donate/Help and old hero credits on Topics, Search, Earth_Satellite_Explorer, CO2M, Mission_Blue_Hope_Spots, Orbit_Lab, Glossary, Artemis_II, Amazing_Facts, Lesson_Builder, Lesson_Plan; raw .html link text on Learn_Aero, Learn_Orbits, Learn_Physics. Checked live Dec 13. | 2026-12-13 |
| Chief of Staff (Grok) | #614 | Generators: new `scripts/refresh_layout.py`; `build-learn.py`, `build-calcs.py` and `build-top-ten.py` now emit the refreshed layout instead of the old one. Checked on a scratch copy Dec 13. | 2026-12-13 |
| Chief of Staff (Grok) | #604 | Old-template refresh, Learn batch: 32 Learn hubs, guides, labs and calculators (192 pages, all 6 languages) moved to the pranjay standard (`assets/pranjay.css` + new `assets/learn-refresh.css`). Calculators checked against main. Checked live Dec 13. | 2026-12-13 |
| Chief of Staff (Grok) | #606 | Old-template refresh, Kids batch: Boarding_Pass, Kids_World, Myth_or_Fact_Arcade, Satellite_Explorer, Space_Passport, Top_Ten (36 pages, all 6 languages). Checked live Dec 13. | 2026-12-13 |
| Grok (nav fix) | #602 | Added "Why Self-Study" as the last item of the top-nav Undergraduate Studies dropdown, sitewide in all 6 languages, and made the Environmental Science item read "(Self-Study), Coming Soon"; updated scripts/build-home-nav.py. Checked live Dec 13. | 2026-12-13 |
| Claude | #599 | Fixed in-page section links on 68 pages (all 6 languages); added AGENTS.md house rules. Checked live Dec 13. | 2026-12-13 |

### Publishing status (owner, Dec 14)
- **Approved and published Dec 14, 2026:** AERO 101 (Intro to Aerospace Engineering), AERO 410 (Propulsion) and Calculus I (Calculus_I.html), per the owner. Future changes to these go through STEM review and owner approval again before any listing update.

### Pending from the Dec 13 site-fix handover (Claude)
- **Last duplicates in the SEO lint:** Propulsion (AERO 410) title (en/fr) and description (all 6) — owned by another agent.

### Open items found in the Dec 13 audit (unclaimed)
- **Site size:** 708 MB published (Dec 14, after share images moved to R2, #687). GitHub Pages refuses sites over 1 GB. All repo videos and share images are now on R2; HTML itself is about 450 MB (trim inline CSS after the course template work). Facebook/X may show old cached previews without an image for pages shared before Dec 14 until they re-scrape (Sharing Debugger "Scrape Again" or Batch Invalidator fixes it at once).
- **SI Helper and Hebrew:** the Worker supports en/fr/es/ar/it only, so Hebrew visitors get English answers.
- **Cloudflare proxy:** the savingplanets.com and www DNS records are DNS-only, so Cloudflare's cache and firewall aren't in front of the site. This needs the site owner's decision.

- **Course-page SEO:** done for all courses (#681, #686). Remaining lint notes: `fb:app_id` is not set (Facebook shows it as a warning; sharing works without it).
- **NOTES.md merges:** a branch made from an older main can quietly undo other people's rows when it merges. Rebase on the latest main before merging any NOTES.md change.

- **Teacher sheet sign-offs:** for now the Founder signs each sheet (fact check + approval; set `"review_required": ["fact_check", "founder"]` in its data). Reviewers sign in the shared sign-off sheet (Claude Sheet "Saving Planets review sign-off log"). Copy each signed row into `review` in the sheet's data (Tes: `data/teacher-sheets/tes/<Page>.json` under `set`), then rebuild. Never fill a step that wasn't signed.
- **Tes version of a teacher sheet:** `python3 scripts/teacher-sheet-v2-pdf.py --tes <Page>.html` then `python3 scripts/teacher-sheet-tes-docx.py docs/tes/<slug>.html`. Output in `docs/tes/` (not published).

### Known hazards (all editors: Grok and Claude)
- **`scripts/build-home-nav.py` (repaired Dec 13, #656):** run it on named pages, or `--dry-run` first. The note below describes the old behavior.
- **Do not re-run `scripts/build-home-nav.py` wholesale for now.** On a copy of main (Dec 13, 2026) a full run changed 92 pages: it dropped the Undergraduate Studies menu highlight on `Learn.html` and similar pages, and rewrote the whole nav (including critical CSS) on 50 translated solution pages. `scripts/build-nav.py` calls it, so the same caution applies there.
- Until the script is repaired, edit nav markup directly, and only on the pages you are changing. Before committing any nav regeneration, check how many pages the diff touches.
- **Weekly build (Dec 13, 2026, PR #622):** `scripts/weekly-sync.sh` now runs end to end. Generators run through `soft()` (a stale generator is a WARNING, not a stop; the list of failed steps prints at the end), and `scripts/weekly-guard.py` puts every tracked file back to the committed version unless it is listed in `scripts/weekly-allow.txt` (today only the Roman and map-launch data files). Reason: an unguarded full run on main changed 2,697 pages (454 English, about 450 in each other language) and rewrote `styles.css`, `site.js` and `i18n/*.json`, because many generators still emit the pre-refresh layout (hand-edited homepage wording, hubs, solution pages). Do not add a page to the allow list until its generator reproduces the live page; never add course pages or Claude-claimed pages. `build-nav.py` and `build-home-nav.py` now refuse to run unless `SP_ALLOW_WHOLESALE_NAV=1` and are not in the weekly script. The slow derived-data tail (critical CSS, SEO passes, share cards, search index, UET) is skipped unless `WEEKLY_FULL_TAIL=1`.

---
## Benchmark: savingplanets.com vs Leading Educational Sites (Dec 8, 2026)

Live pages checked: savingplanets.com (home, Teachers, Undergraduate Studies, World Map, Lesson Builder, fr/), ocw.mit.edu, oyc.yale.edu, khanacademy.org, pbslearningmedia.org, science.nasa.gov/kids/earth (Climate Kids successor), education.nationalgeographic.org, ck12.org.

### Where Saving Planets Is Ahead
- **Positive-action framing + sourced solutions catalog**: ~314 solutions in 11 hubs, Five W's structure, hand-checked numbers with dates. No doom/guilt. Unique vs climate-doom heavy or pure theory sites.
- **Languages**: Full parallel sites in EN/FR/ES/AR/IT/HE with hreflang. Stronger multilingual OER than most OCW-style sites (mostly EN).
- **Aerospace/jet propulsion self-study track**: Modeled on Embry-Riddle catalog, with Orbit Lab, launch tracker, space solutions. No direct equivalent on compared sites.
- **Teacher tools**: Printable one-page sheets per solution (Five W's + discussion Qs + sources), grade/subject filters (K-2 to 9-12, NGSS/CCSS tags), Lesson Builder generating printable plans from site content, World Map pins + CSV export for a11y.
- **Integrations**: TES, OER Commons (AERO 101 listed), PWA, private in-browser search.
- **Speed/nav**: Static HTML, lightweight, fast loads, clear hub nav, skip links. Accessibility: screen-reader list + CSV on map.

### Comparison Snapshot
| Aspect | SP | MIT OCW | Yale OYC | Khan | PBS LM | NASA Kids | NatGeo Ed | CK-12 |
|--------|----|---------|----------|------|--------|-----------|-----------|-------|
| Nav | Clean hubs + map | Search + subject browse | Course list | Dashboard heavy | Search/filter heavy | Simple kids | Filter by grade/subject | Explore + standards |
| Speed | Fast static | Fast | Fast | JS-heavy | JS-heavy | Fast | Fast | JS-heavy |
| A11y | Good (lists, CSV, skip) | Strong | Strong | Strong | Strong | Good | Good | Good |
| Course depth | Self-study AE path + solutions | Full MIT syllabi/notes/exams/videos (2500+) | Lecture videos + syllabi (~40 courses) | Practice + mastery paths | Media + lesson plans | Short explainers + games | Interactives + maps | FlexBooks + practice |
| Languages | 6 full | Mostly EN | EN | 50+ | Some | EN/ES | EN | EN |
| Teacher tools | Sheets, filters, Lesson Builder, NGSS tags, TES | Educator portal, downloadable | Download/reuse OK | Assign, track, standards maps, Khanmigo AI | Standards filter, Lesson Builder, Classroom, folders | Limited | Filters, Explorer Classroom | Standards browser, AI planners, alignment |
| Content quality | High (sourced, positive, current) | University-level | University-level | High for K-12 practice | High media | Kid-friendly | High visual | Textbook-style |

### Top Gaps & Actionable Recommendations (Priority)
1. **High: Deeper standards alignment & Classroom export**  
   Leaders (Khan, PBS, CK-12) have granular state/NGSS/CCSS browsing + Google Classroom sync. SP has hub-level NGSS tags + Lesson Builder.  
   **Action**: Add per-sheet/standard filter UI + one-click Classroom/Google Drive export of sheets/plans. Tag more solutions to specific PEs.

2. **High: Assessment & progress tracking**  
   Khan/CK-12 excel at mastery practice and teacher dashboards. SP is content-first.  
   **Action**: Lightweight quiz/Match mode tied to solutions + optional teacher class roster (no heavy LMS). Start with printable exit tickets from Lesson Builder.

3. **Medium: Course structure polish**  
   MIT/Yale have full syllabi, calendars, problem sets. SP AE path is strong but some "coming soon" cards.  
   **Action**: Complete remaining labs/courses; add downloadable syllabi PDFs and worked problem sets for core AE courses.

4. **Medium: Accessibility audit & speed**  
   SP is already good; peers have formal WCAG statements.  
   **Action**: Run full WAVE/axe audit; add alt-text completeness report and keyboard nav for map filters. Publish a11y statement.

5. **Medium: Language expansion & quality**  
   6 languages is ahead, but machine translations need human review (noted on fr/).  
   **Action**: Prioritize human review for FR/ES first; add Portuguese or Chinese for TES/OER reach.

6. **Lower: University/OER positioning**  
   Already on OER Commons.  
   **Action**: Package full AE self-study as downloadable CC BY-NC-SA course pack; list more on OER Commons and MERLOT.

7. **New avenue**: Sister site beforesavingplanets.com + aerospace track as dual-track (pre-college + undergrad) bridge for TES teachers and university open education.

**Overall**: SP leads in positive real-world solutions + multilingual + aerospace niche. Closing standards/export and light assessment gaps would raise the bar for teachers/universities/TES/OER Commons adoption.

---

(Previous notes preserved in git history; latest live context as of Dec 2026: ~314 solutions, 6 languages, Lesson Builder, Match, World Map, TES, aerospace track.)
