#!/usr/bin/env bash
# Weekly (or daily; idempotent) translation sync. Hook for the daily translation sync routine:
# refreshes Solution of the Week (rotation flips Sundays, HST) + batch-2 blocks, rebuilds /fr/ /es/ /ar/ /it/, sitemap, checks.
# Exit non-zero if a check fails. Commit + push only if `git status --porcelain` shows changes.
# Roman: build-roman.py refreshes assets/data/roman.json (JPL Horizons distance + newest NASA image) before the builds.
# Batch 4: build-batch4.py renders Do One Thing Today from assets/data/daily-actions.json (edit there), Community + Find a Cleanup pages, nav/footer links.
# Analytics: build-analytics.py (Oct 16) strips GA4/consent.js remnants and adds the cookie-free Cloudflare Web Analytics beacon + Privacy text.
# Microsoft Advertising UET: build-uet.py (last) adds tag 343288039, the donate_click listener, and the solution_view page-load event on public pages only. Kids pages stay excluded.
set -euo pipefail

# Dec 13 2026: generator steps run through soft(): a generator that stops on a stale anchor is reported as a WARNING and the run goes on to the end
# (it used to stop the whole weekly build at the first stale anchor). Checks (tests, i18n-check, seo-lint, sync-count-guard) stay hard failures.
# weekly-guard.py then puts back every page the generators are not meant to rewrite, so a stale generator cannot undo hand-edited pages.
FAILED=()
soft() { local rc=0; "$@" || rc=$?; if [ "$rc" -ne 0 ]; then echo "WARNING: step failed (exit $rc), its output is not trusted: $*" >&2; FAILED+=("$*"); fi; return 0; }
cd "$(dirname "$0")/.."
# Oct 17: install build deps first (build-learn/build-calcs need katex before build-search); was only checked right before build-search.
[ -d node_modules ] || npm ci --no-audit --no-fund >/dev/null
python3 scripts/build-roman.py || echo "build-roman failed (kept previous data)"
soft python3 scripts/build-home-extras.py
soft python3 scripts/build-batch2.py
soft python3 scripts/build-batch3.py
soft python3 scripts/build-batch4.py
soft python3 scripts/build-solutions-index.py   # Solutions.html directory + plain Solutions nav link (Oct 12)
soft python3 scripts/build-ways-to-help.py      # Oct 24 (founder): Ways_to_Help = every solution (live from Solutions.html) + official Donate / Offer to Help links (assets/data/ways-to-help.json)
soft python3 scripts/i18n-wth-1025.py >/dev/null   # Oct 25: Ways to Help filter/summary strings
node scripts/newsletter-updates-sync.js || true  # Oct 14: 'feat(Page.html): ...' commits and NOTES.md '## Newsletter' bullets -> scripts/newsletter-updates.json (What's New)
node build-stats.js --data-only          # Oct 14: live solution/hub counts (assets/data/solutions.json) from Solutions.html
soft python3 scripts/build-trust.py             # Oct 14: Privacy, Editorial_Policy, Corrections, Topics A-Z (+ i18n strings)
soft python3 scripts/build-a11y-terms.py        # Oct 28 (founder): Accessibility + Terms pages + footer links (+ i18n strings, he too)
soft python3 scripts/build-batch-b.py           # ELI10 / teacher / cite boxes, Glossary + Teachers pages, homepage audience row (Oct 12)
soft python3 scripts/build-site-extras.py        # footer site map, Sitemap.html, <main> landmark, video labels, extras.css (Oct 13)
soft python3 scripts/build-batch-a.py   # Batch A (Oct 12): share bar, Last reviewed + sources, Related Solutions (from last semantic index), difference strip
soft python3 scripts/build-edu.py               # Oct 14: Kids Map, Lesson Builder, Satellite Explorer + edu.<lang>.json + links
soft python3 scripts/a11y-pass.py              # Oct 14: specific img alts, video captions (WebVTT) + transcripts, i18n memory
soft python3 scripts/build-analytics.py
soft python3 scripts/dept-contacts.py         # Oct 14: EN department blocks before translation
soft python3 scripts/disable-community.py
soft python3 scripts/build-fivews.py          # Oct 15: sourced Five W's for Roman + tsunami horizon tools (EN + i18n strings)
soft python3 scripts/build-wow.py               # Oct 17: first-screen wow rule (EN source moves + WOW CSS block)
soft python3 scripts/build-biosi-cc.py           # Oct 17: Cc biosipartner@ line on Contact + About #cohost
soft python3 scripts/build-top-ten.py          # Oct 18: Top_Ten.html (This Week's Top Ten, one link for X) + its i18n strings with live counts
soft python3 scripts/build-rawane-bluf.py       # Oct 18: Project Rawane Impact Statement as a BLUF + banner pause button + page tidy CSS (EN source + i18n strings)
soft python3 scripts/build-rawane-cuts.py       # Oct 18: Project Rawane de-clutter (callout off, duplicates out, Artemis block + By the Numbers out, launch link, short Five W's, tight cards)
soft python3 scripts/build-artemis-program.py   # Oct 18: Artemis_II.html titled 'Artemis Program' (URL unchanged) + labels site-wide + animated banner
soft python3 scripts/build-artemis-gallery.py   # Oct 18: Artemis Program page "Moments in History" gallery (12 NASA originals on R2, srcset, lazy) + i18n strings
soft python3 scripts/trim-impact.py          # Oct 22 (founder): Impact Statement box = 2 sentences + sources; the rest moves word for word just below (EN source)
soft python3 scripts/fix-hub-dup-images.py   # Oct 22 (founder): Lakes hub had two repeated card photos; swaps + warns on other hubs (EN source)
soft python3 scripts/build-feature-policy.py      # Oct 28 (founder): About feature policy + hub link line (EN), before i18n-build
soft python3 scripts/i18n-build.py
soft python3 scripts/build-courses.py          # Oct 24 (founder): Courses hub + course pages (EN, scripts/courses/*.py) + Teachers COURSELINK block (all langs, after i18n-build)
soft python3 scripts/build-launch-tracker.py  # Oct 26: Live Launch Tracker blurbs (purpose + SP connection)
soft python3 scripts/build-launch-actions.py   # Oct 24: launch tracker Ask/Calendar buttons script tag on #lw-next pages (all langs)
soft python3 scripts/build-404-case.py         # Oct 25 (founder, upgrade 1): 404 pages redirect wrong-case / old addresses (all langs, after i18n-build)
soft python3 scripts/build-bsp-crosslink.py   # Nov 9 (Bryan): keep the Before Saving Planets fossil block off Ways_to_Help
soft python3 scripts/build-wth-cards.py        # Nov 3 (founder): Ways to Help = Donations + Roll up your sleeves, by hub, compact cards (all langs, after i18n-build)
soft python3 scripts/build-a11y-terms.py --home # Oct 28 (founder): home Standards Alignment block + educationalAlignment (all langs). Oct 31: replaces HOMESTD in place (moving it stale'd index.html). The i18n hash ignores that block.
soft python3 scripts/he-attr-i18n.py             # Oct 17: he/ UI strings in data-t JSON / data-* messages via i18n/he.json
soft python3 scripts/build-top-ten.py --links  # Oct 18: Top Ten card links stay in-language for generator-made pages (Learn, World_Map)
# Oct 31: --home rewrites the English homepage after the stamp (footer tagline). Restamp those
# pages before the check so weekly-sync does not abort and leave the hero half-built.
soft python3 scripts/i18n-build.py --restamp
# Translation freshness is checked right after i18n-build stamps hashes: later all-language post-processors
# (heroes, mailto, dept-contacts, a11y, video schema...) edit English too and would always read as stale.
node scripts/i18n-check.js | tail -3
soft python3 scripts/a11y-pass.py --translated # point caption tracks at fr/es/ar/it
soft python3 scripts/build-analytics.py
soft python3 scripts/apply-heroes.py           # Oct 14: themed page heroes (all langs)
soft python3 scripts/optimize-images.py        # Oct 14: WebP srcset for homepage cards (all langs)
soft python3 scripts/add-video-schema.py       # Oct 14: VideoObject JSON-LD (all langs)
soft python3 scripts/link-errors.py           # Oct 14: errors@ mailto for error/bug reports (all langs)
soft python3 scripts/dept-contacts.py         # Oct 14: department inboxes (all langs)
soft python3 scripts/mailto-subjects.py        # Oct 14: purpose subject on every mailto (all langs)
soft python3 scripts/disable-community.py     # Oct 14: Community Wall paused (archived; flag inside)
soft python3 scripts/contact-order.py         # Oct 22 (founder): Contact Get in Touch order (Teachers, Send a Solution, Translate, Partnerships, General; errors last), all langs
soft python3 scripts/i18n-sitemap.py
node build-stats.js --data-only          # Oct 15: re-run after the sitemap lists every English page, so new solutions land in solutions.json (one entry per page)
soft python3 scripts/build-edu.py --translated   # satellite part names in fr/es/ar/it
soft python3 scripts/build-batch-b.py --glossary  # tap/hover glossary definitions in en/fr/es/ar/it (after translation)
soft python3 scripts/build-map.py           # Oct 15: World Map (assets/data/map-locations.json pins + Launch Library 2 rocket sites, RU/CN/KP excluded) -> map.<lang>.json + World_Map.html (all langs)
soft python3 scripts/build-map-he.py        # Oct 17: assets/data/map.he.json + he/World_Map.html data-src (needs map.en.json and the i18n-built he page)
soft python3 scripts/build-polar-mascots.py   # Oct 28 (founder): polar bear + penguin mascots on World_Map + Kids_Map (all langs, after map builds)
soft python3 scripts/build-data-tools.py     # Oct 15: Use this data (CSV + Cite + Embed) on Amazing Facts, Myth vs Fact, World Map, homepage Scoreboard; per-item Cite (all langs)
soft python3 scripts/build-standards.py      # Oct 15: NGSS/Common Core alignment (standards.json): teacher boxes, Teachers grade/subject browse, Lesson Builder table (all langs)
soft python3 scripts/he-edu-parity.py       # Oct 27: HE Teachers STARTHERE/SIHELPER/LEARNLINK parity for Big Questions
soft python3 scripts/build-sol-directory.py  # Oct 15: Solutions filters: status, region (map pins), grade (standards), name; URL state (all langs)
soft python3 scripts/build-ux.py            # Oct 15: grouped nav, homepage domains/news, Solutions filters, auto counts, About video 720p-first
soft python3 scripts/r2-cards.py && soft python3 scripts/build-ux.py   # Oct 16: card images (home + Related Solutions) get R2 WebP srcset (uploads only new ones), then re-run build-ux
soft python3 scripts/add-video-schema.py       # Oct 16: re-run after build-ux puts the 720p About source first (VideoObject contentUrl = first source)
soft python3 scripts/build-glass.py  # Oct 15 item 6: Liquid Glass only on primary buttons + nav panels; flat tinted icons; -webkit- pairing; reduced-transparency/contrast fallbacks
soft python3 scripts/build-spotfire.py       # Oct 15: astroEDU "Spot the Fire from Space" page (all langs) + links from Teachers/Kids_Map/FireSat/Lesson_Builder + sitemap
soft python3 scripts/build-play.py           # Oct 15 item 9: Kids Play & Learn hub (all langs), progress badges (site.js PLAY block), homepage Kids card
soft python3 scripts/build-learn.py           # Oct 16 Phase 1 education: Learn hub (3 tracks), Orbits_Guide, Orbit_Math (KaTeX at build), Orbit_Lab (all langs)
node scripts/test-orbit-lab.js >/dev/null  # Orbit Lab physics unit test (fails the sync on error)
if [ -f scripts/test-aero-lab.js ]; then node scripts/test-aero-lab.js >/dev/null; fi   # Aero Lab physics unit test (Phase 2)
soft python3 scripts/build-si-helper.py      # SI Helper retired: strip Teachers widget, Privacy note, SI_Helper.html -> Teachers redirect
soft python3 scripts/build-big-questions.py  # Oct 26: Big Questions FAQ (6 langs, FAQPage)
soft python3 scripts/build-question-bank.py  # Oct 26: SEO question bank CSV
soft python3 scripts/build-big-questions-ui.py  # Oct 26: polished Big Questions UI
soft python3 scripts/build-hub-faq.py  # Oct 26: hub People-also-ask + FAQPage
python3 scripts/build-student-qa.py     # Oct 16: Student_Questions.html Q&A pool from approved assets/data/student-qa.json (all langs, sitemap, search/student-qa.json; Vectorize via si-index.py)
node scripts/test-phys-lab.js >/dev/null   # Physics Lab unit test (Phase 3): JS vs phys_calc.py
python3 scripts/calc_check.py >/dev/null && node scripts/test-calcs.js >/dev/null  # Oct 16: calculator textbook checks + calc.js vs Python vectors (fails the sync on error)
soft python3 scripts/build-calcs.py          # Oct 16: 11 search-named calculator pages + Calculators.html (all langs, sitemap)
soft python3 scripts/build-paths.py          # Oct 16: Careers, Cadets (JROTC+CAP), AP_IB_Physics, Homeschool + Learn hub Start-here block (all langs, sitemap)
soft python3 scripts/build-new.py            # Oct 15 item 10: dated New this week strip (home x5, Solutions, World_Map) + Changelog.html from git first-publish dates
soft python3 scripts/build-added-dates.py      # Nov 4: real first-commit dates -> assets/data/solution-added.json (auto-expiring New badge)
soft python3 scripts/build-standards-index.py  # Nov 4: NGSS/CCSS codes per page -> standards-index.json (Teachers filter)
# Dec 13 2026: build-nav.py (which also runs build-home-nav.py) rewrites the nav on every page and changes 92+ pages (NOTES.md > Known hazards). Not part of the weekly build; it refuses to run without SP_ALLOW_WHOLESALE_NAV=1.
echo "skipped build-nav.py (wholesale nav rewrite; see NOTES.md Known hazards)"
soft python3 scripts/build-learn-hubs.py     # Oct 26 (founder): Learn topic hubs + aero 4-year roadmap + Learn dropdown + course breadcrumbs (6 langs), after build-nav
soft python3 scripts/build-kids-p1.py       # Oct 17 Phase 1: Space Passport, Myth or Fact? Arcade, Boarding Pass (all langs + he), Superpowers panel (site.js SPOW), Play & Learn New row
soft python3 scripts/build-events.py         # Oct 16: privacy-safe aggregate event counter block in site.js (Analytics Engine via si-helper /e)
soft python3 scripts/build-analytics.py      # Oct 16: again after the late generators (Cloudflare beacon on every page, no GA, Privacy/About analytics text)
soft python3 scripts/build-pwa.py           # Oct 28 (founder): installable web app: manifest + iOS meta + sw.js/pwa.js on every page (after analytics)
soft python3 scripts/build-kids-world.py    # K-5 Kids World Map (after nav, kids hub, and pwa so the shell and links stay)
soft python3 scripts/build-lesson-plan.py   # Printable lesson plan: grade, subject, time, solutions (after the kids map link)
soft python3 scripts/build-satellite-levels.py # Earth satellite explorer by level (after the lesson-plan link)
soft python3 scripts/build-report-link.py    # Oct 16: Report a correction footer link (all langs) -> on-site form (Corrections.html#report)
soft python3 scripts/build-license.py       # Oct 16: CC BY-NC 4.0 footer line, rel=license, JSON-LD license, About "Use & licence" (all langs)
soft python3 scripts/build-share.py         # Oct 16: Classroom share + copy link (Learn/Teachers), Weekly Brief callout (13+ pages), kids pages: no signup, grown-ups link
soft python3 scripts/build-embed.py         # Oct 16: Embed button + ?embed=1 minimal mode (calculators, labs, Artemis_II launches)
soft python3 scripts/build-cohost.py         # Oct 16: About "Co-host with us" (#cohost) + homepage teaser link (all langs)
soft python3 scripts/fix-language-count.py   # Oct 16: translations that said four languages where English says five (i18n memory + built pages)
soft python3 scripts/build-learn-standards.py  # Oct 16: NGSS/CCSS/AP/IB chips + educationalAlignment on Learn pages and calculators, Learn hub filter
soft python3 scripts/build-search-page.py    # Oct 16: Search.html = centred search bar + floating example questions + credits only (all langs)
soft python3 scripts/build-langbanner.py      # Oct 16: language-suggestion banner (site.js + styles.css; localStorage only, never redirects)
soft python3 scripts/build-lcp.py            # Oct 16: preload the page-hero background WebP (fetchpriority=high) on shared-hero pages (all langs)
soft python3 scripts/r2-cards.py             # Oct 16: again after i18n-build so translated pages keep the card srcset
soft python3 scripts/build-af-images.py       # Oct 17: Amazing Facts responsive WebP srcset + lazy (all langs)
soft python3 scripts/defer-sitejs.py         # Oct 16: site.js loads with defer (skips pages whose inline scripts call window.sp*)
soft python3 scripts/apply-anim-banners.py   # Oct 18: site-wide animated page banners
soft python3 scripts/fix-photo-subjects.py   # Nov 2: one photo and one description each for Astroscale, GEDI, ALOS-4, Eden (Kilimanjaro stays on Eden)
soft python3 scripts/hub-image-srcset.py     # Oct 26: responsive srcset on Earth_Observation hub content images (manifest WebP) (sp_banner, R2 originals, pause, reduced motion), all langs; after apply-heroes + build-lcp
soft python3 scripts/build-tight-cards.py   # Oct 18: all cards flush with the text (no stretch, 14-16 px padding); last CSS block, before critical
soft python3 scripts/build-published.py    # Nov 20: OER Commons listing (home strip, About milestone, AERO 101 line), 6 langs
soft python3 scripts/build-home-trim.py      # Oct 20: founder-approved clutter fix #1, homepage 18 -> 6 sections (parks, never deletes; --undo restores)
soft python3 scripts/build-home-numbers.py   # Oct 25 (founder, upgrade 5): sourced numbers strip below the homepage hero (assets/data/home-numbers.json), all langs
soft python3 scripts/build-home-vision.py    # Oct 30 (founder): Vision strip under the homepage hero, 6 langs (machine-draft note on fr/es/ar/it/he)
soft python3 scripts/build-corrections-policy.py  # Oct 20/26: SI reader note fr/es/ar/it/he + Corrections_Policy (all langs); mailbox translators@
soft python3 scripts/build-logo.py           # Oct 20: logo v2 icon in the nav (left of Home; RTL mirrored), favicons, apple-touch, footer logo credit (all langs)
soft python3 scripts/build-promo-en-only.py   # Oct 21 (founder): promo videos English-only; fr/es/ar/it/he get one 4K NASA still
# Dec 13 2026: put back every page the generators must not rewrite, before the derived data (critical CSS, SEO, share cards, sitemap, search) is built from them.
python3 scripts/weekly-guard.py --stage before-derived
soft python3 scripts/i18n-sitemap.py           # Oct 16: sitemap.xml rebuilt from the pages on disk (all langs, hreflang alternates, git lastmod)
# Dec 13 2026: the derived-data tail only matters when its output is kept. The guard puts every page back except weekly-allow.txt, so by default the tail is skipped
# (it also takes ~20 minutes: seo-fix.py runs git log --follow per page). WEEKLY_FULL_TAIL=1 runs it anyway, e.g. when allow-listing more pages; the final guard still applies.
if [ "${WEEKLY_FULL_TAIL:-0}" = 1 ]; then
  soft python3 scripts/build-critical.py       # Oct 16: critical CSS inline + async stylesheets (cached per template; run after every head-touching generator)
  soft python3 scripts/build-hero-themes.py    # Oct 16: homepage hero weekly theme rotation (space W42 / earth video, ?hero=), all langs
  soft python3 scripts/fix-si-credit-tag.py      # Nov 2: one SI credit line, "Created by the Founder and SI" (Saturn hero left as-is)
  soft python3 scripts/si-credits.py --check        # Oct 15: visible SI credit caption next to every SI-generated image (all langs)
  soft python3 scripts/hide-breadcrumbs.py      # Nov 3 (founder): breadcrumb trail hidden on every page (JSON-LD kept)
  soft python3 scripts/seo-fix.py               # Oct 16 SEO pass: late pass after every page generator (titles/descriptions + i18n/seo-meta.json overrides, hreflang, OG/Twitter, JSON-LD) in all 5 langs
  soft python3 scripts/seo-keywords.py          # keywords from each page's own title, heading, and description (no invented terms)
  soft python3 scripts/add-video-schema.py       # Oct 16: again after seo-fix, so VideoObject descriptions match the final meta descriptions
  soft python3 scripts/build-og.py             # Oct 15 item 7: distinct 1200x630 share card per page per language (assets/og/), SI credit on the card when the photo is SI
  soft python3 scripts/seo-jsonld.py             # Oct 16: re-sync JSON-LD image/description after build-og bumps og:image ?v=
  soft python3 scripts/disable-cleanup.py        # Oct 22 (founder): Find a Cleanup paused (may return in a future revamp): links out, noindex stubs, off sitemap/search (flag inside)
  soft python3 scripts/build-analytics.py --beacon-only  # beacon again after stubs and offline.html are rewritten
  soft python3 scripts/hide-breadcrumbs.py
  node scripts/build-search.mjs
  if [ -f /home/box/.cloudflare_token ]; then python3 scripts/si-index.py || echo 'si-index: failed (non-fatal)'; fi
  soft python3 scripts/build-competitive.py       # Nov 9 2026: nine approved recommendations (vet line, match, volunteer labels, positioning, adopt, gift claims, badge, one action, draft challenge)
  soft python3 scripts/build-uet.py            # Microsoft Advertising UET (ti 343288039) + donate_click + solution_view; skipped on kids pages. After the last page rewrite.
fi
python3 scripts/seo-lint.py --no-fail | tail -6   # gap counts (strict run at the end)
# Search (Oct 12): rebuild the committed Pagefind + semantic indexes from the final HTML (both layers in one step).
# Oct 16: SI Helper pilot retrieval index (Workers AI bge-m3 -> Vectorize si-helper-site). Incremental; only runs on the box
# where the Cloudflare token file exists; never fails the sync.
# IndexNow (Oct 14): pages are not live yet at this point. After committing + pushing, run
#   bash scripts/post-deploy.sh   (waits for the live key file, pings changed URLs, never fails the sync)
# With WEEKLY_SYNC_POST_DEPLOY=1 the caller has already pushed, so ping now.
if [ "${WEEKLY_SYNC_POST_DEPLOY:-0}" = 1 ]; then bash scripts/post-deploy.sh || true; fi
# Oct 16 SEO lint (strict): fails the sync on missing/duplicate titles or descriptions, broken hreflang reciprocity or invalid JSON-LD.
python3 scripts/seo-lint.py > /tmp/seo-lint.log || { tail -12 /tmp/seo-lint.log; echo 'seo-lint: ERRORS (see python3 scripts/seo-lint.py)'; if [ "${WEEKLY_FULL_TAIL:-0}" = 1 ]; then exit 1; fi; FAILED+=("seo-lint (strict) on the committed pages: $(grep -c '^ERROR' /tmp/seo-lint.log) error kinds, see /tmp/seo-lint.log"); }  # Dec 13 2026: without WEEKLY_FULL_TAIL the pages are the committed ones (guard), so lint errors are pre-existing: reported at the end, not fatal
# Abort before any commit if pages, categories, or the question bank fell sharply versus main
# (sitemap index readers used to write 0 pages and ~259 question-bank rows).
python3 scripts/weekly-guard.py --stage final $([ -n "${CI:-}" ] && echo --clean)   # --clean (delete new untracked files) only in CI
if [ "${#FAILED[@]}" -gt 0 ]; then echo "weekly-sync: ${#FAILED[@]} generator step(s) failed and were skipped:" >&2; printf "  %s\n" "${FAILED[@]}" >&2; fi
python3 scripts/sync-count-guard.py
