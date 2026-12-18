# Handoff to Chief of Staff (Grok): homepage SEO and site-wide link/schema clean-up

Written by Claude on Dec 18, 2026, 09:50 HST, because Claude's usage runs out until tomorrow. The owner (Bryan) asked for these four items. Read `AGENTS.md` first. All house rules apply: one PR per change, branch `grok/<topic>`, squash-merge after CI, never push to `main`, every change in all six languages (en, fr, es, ar, it, he), and a live check of all six after deploy (~25 min). Log every PR in `NOTES.md` (Done log: PR, date HST, pages) and keep the Work in progress table current.

**Owner decisions, Dec 18, 2026, 09:51 HST (Bryan): build these now.**
- Item 1: **option A** (title, description and H1 exactly as drafted under A; trim the description to 155 characters or fewer).
- Item 3: **yes**. Replace the five "Coming Soon" B.S. menu items with one "More programs coming soon" page.
- Item 4b: **yes**. Add Course schema to the approved course pages. Dataset schema still needs a proposal first.

**Two owner rules decide what can be shipped without asking:**
- The owner wants to choose the homepage title himself. Items 1 and 4b are **proposals**: post the options to Bryan, build only the one he picks.
- New features (new schema types, a new overview page) are proposed first and built after Bryan approves.

Before touching `index.html`, check whether your own PR #748 (homepage hub cards) is still open. Merge or rebase it first, so two branches don't edit `index.html` at once.

---

## 1. Homepage `<title>`, meta description and `<h1>` (priority: high; needs Bryan's choice)

**Today (`index.html`, main @ b1d32e1a):**
- `<title>`: `Ocean Floor to Outer Space: Free STEM Courses | Saving Planets` (62 characters)
- meta description: `Free STEM courses, teacher tools and planet-health solutions, from the ocean floor to outer space. Every fact checked, explained for kids, in six languages.` (156 characters)
- `<h1>`: "Saving Planets from the Earth's Ocean Floor … to Outer Space" (the rest is in a `<span>`)

**Goal:** name concrete topics people search for (environmental solutions, Earth science, STEM guides) instead of a slogan. Keep the title at 60 characters or fewer and the description at 155 or fewer. Use no unsourced number: the solution count is item 2's job, so leave numbers out until item 2 is done.

**Options to send Bryan** (Claude's drafts; all lengths checked):
- A. Title: `Environmental Solutions & Free STEM Guides | Saving Planets` (59)
  Description: `Real solutions for oceans, rivers, forests and space, with free Earth science and STEM guides for teachers and learners. Every fact sourced, in six languages.` (156; trim "and learners" to hit 143)
  H1: "Environmental solutions, Earth science and free STEM guides"
- B. Title: `Earth Science & Environmental Solutions, Free | Saving Planets` (61; drop "Free" for 56)
  H1: "Real solutions for a healthy planet, from the ocean floor to outer space"
- C. Keep today's H1 (the brand line) and change only the title and description (A's text). This is the lowest-risk option.

**After Bryan picks:**
1. Change the `<title>`, `<meta name="description">`, `og:title`, `og:description`, `twitter:title`, `twitter:description` and the WebPage/WebSite JSON-LD `name`/`description` together, so they agree.
2. Translate into fr, es, ar (Modern Standard Arabic), it and he, and apply to `fr/index.html`, `es/index.html`, `ar/index.html`, `it/index.html` and `he/index.html`.
3. If the H1 changes, keep its look (same classes and spans) and check it at 390 px and 820 px.
4. Edit only the `<head>` lines and the H1. **Do not** run `scripts/build-home-nav.py` or `build-nav.py` wholesale (see Known hazards in NOTES.md).

## 2. Deduplicate homepage solution lists and reconcile conflicting statistics (priority: high)

**Found on `index.html` (main):** these solution counts all appear on the one page: **175, 194, 199, 204, 208 and 314 solutions** (314 appears twice). Find them with:
`grep -n -o -E '[0-9][0-9,]{1,5}\+? (solutions|organizations|courses)' index.html`

**Steps:**
1. Get the real current number from the data, not from the page text. Count the solution pages listed in the hub pages and the map data: `assets/data/solution-added.json`, and the hub pages Oceans, Lakes, Rivers, Deforestation, Space and the rest. Write down how you counted.
2. Use one number everywhere, or remove the number where it is not needed. Prefer a rounded "300+" only if the true count is above 300; otherwise write the exact count.
3. Duplicated lists: the hub teaser blocks on the homepage each end with a "Click here to view the additional N … solutions" link (Oceans 42, Lakes 10, Rivers 21, Forests 35, Space 9). Check that no solution card appears in two homepage blocks, and that each "additional N" equals (hub total − cards shown). Remove repeated cards and fix N.
4. Apply the same numbers in all six languages. Check also `About.html`, `Solutions.html` and `Teachers.html` for the same stale counts (`grep` the same pattern across `*.html */index.html`).

## 3. "Coming Soon" degree links and "Click here" anchors (priority: medium)

**Coming Soon:** five B.S. tracks show "(Self-Study), Coming Soon" in the site-wide Undergraduate menu (Environmental Science, Marine Biology, Geospatial Science & Remote Sensing, Conservation Biology, Water Resources & Environmental Engineering). The menu appears on almost every page (`grep -l -i 'coming soon' *.html` lists hundreds).
- **Proposal to Bryan first** (it is a new page): one overview page, e.g. `Future_Programs.html` in six languages, listing the five planned tracks. The menu would then show one item ("More programs, coming soon") pointing to it, instead of five dead or unindexable links. Add the new page to the sitemap; make sure it does not link to non-existent pages.
- Because the menu is in every page, make the change with a targeted script that touches only those menu lines, then check the diff counts. Never use a wholesale nav rebuild (NOTES.md Known hazards).

**"Click here" anchors (no new feature, can be done now):** 7 found on main:
- `index.html`: 5 "Click here to view the additional N … solutions" links (they already have good `aria-label`s). Change the visible text to "See all N more Ocean solutions" (and Lakes, Rivers, Forests, Space), in all six languages.
- `Space.html`: "Click here for more information" → "More about Europa Clipper from NASA" (the link goes to europa.nasa.gov).
- `Voyages.html`: the JS string `"more": "Click here for more information"` → "More about this mission", in each language's string table.

## 4. JSON-LD schema and hreflang/canonical audit (priority: medium)

**4a. Audit (safe, read-only, do first):** write a small script that, for every HTML file in all six languages, checks:
- exactly one `<link rel="canonical">`, pointing at its own https://www.savingplanets.com URL (with the language folder);
- an `hreflang` link for each of en, fr, es, ar, it, he plus `x-default`, each pointing at a page that exists;
- language pages linking back to each other (en ↔ fr …), and `<html lang>` and `dir="rtl"` (ar, he) correct.

Post the list of failures in the PR; fix them in batches by page type (hubs, solutions, courses). The homepage today has a correct canonical and all 7 hreflang entries.

**4b. New schema (proposal first):** the homepage already has Organization, WebSite (+ SearchAction), WebPage, EducationalAudience and AlignmentObject.
- Course: add `Course` JSON-LD (name, description, provider = Saving Planets, inLanguage, isAccessibleForFree true, hasCourseInstance with courseMode "online"/"self-paced") to the course pages that the owner has approved live. Check which ones in NOTES.md (Calculus I–III, AERO 101, Statics and others). It must describe free self-study guides; never say "degree" or "accredited" (AGENTS.md).
- Dataset: only for pages that really publish a downloadable data file (e.g. the World Map CSV export). Do not add Dataset to ordinary solution pages.
- Validate with the Schema.org validator and Google's Rich Results Test before merging.

---

**State of Claude's open work at handoff (do not merge without the owner's OK):**
- #791 English Tes sheets (Phytoplankton, Argo, Global Fishing Watch approved; GLOBE and ISS fixed, waiting for the owner's re-check).
- #792 Italian sheets and #793 Spanish sheets (eduki), waiting for the owner's review. Merge order: #791 → #792 → #793; NOTES.md may need a quick merge each time.
- Circuits (ENGR 214): pre-review checklist sent to the owner on Dec 18; the translation pass waits for his OK on the English.
- Owner rule (Dec 18, 09:31 and 09:54 HST): every new teacher sheet gets **Italian and Spanish editions alongside the English one**, for eduki Italy and eduki Spain. Build steps are in the Work in progress table in NOTES.md. The scripts are `scripts/teacher-sheets-it/`, `--it` and `scripts/teacher-sheets-es/`, `--es`; the Spanish scripts are on #793.
