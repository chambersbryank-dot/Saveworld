# Saveworld / Saving Planets Project Notes

## How AI assistants share this repo (read first)

Claude (Anthropic), Grok and Cursor all work in this repository. These rules keep anyone from overwriting someone else's work. The site owner has the final say on anything here.

1. **Never commit straight to `main`.** Work on your own branch and open a pull request. The site owner merges.
   - Claude: `claude/<topic>`, Grok: `grok/<topic>`, Cursor: `cursor/<topic>`.
2. **Claim before you start.** Add a line to *Work in progress* below (who, branch, files or areas, date) and push it to your branch. If an area is already claimed, pick something else or ask the site owner.
3. **Start fresh.** Pull the latest `main` before you branch, and rebase on it again before opening the PR.
4. **Keep PRs small and focused.** One topic per PR, so two branches rarely touch the same file.
5. **Finish the loop.** When your PR is merged or closed, move your line from *Work in progress* to *Done log* with the PR number.
6. **Don't touch Cloudflare or DNS settings, delete Workers, or delete storage without the site owner's written OK.**

### Work in progress
| Who | Branch | Area / files | Started |
|-----|--------|--------------|---------|
| Claude | `claude/fix-broken-anchors` | In-page section links (sources, skip links, back-to-top, he/Topics glossary links); `scripts/sx_media.py`, `scripts/newsletter-draft.js` | 2026-12-13 |

### Done log
| Who | PR | What | Date |
|-----|----|------|------|

### Open items found in the Dec 13 audit (unclaimed)
- **Site size:** the published site is about 965 MB. GitHub Pages refuses sites over 1 GB. Move large media in `assets/` to R2 (media.savingplanets.com) and stop publishing `scripts/` (32 MB).
- **Hebrew glossary:** `he/Glossary.html` has 17 of 51 terms. `he/Topics.html` links the other 34 to the English glossary for now. Translate them, then point the links back.
- **SI Helper and Hebrew:** the Worker supports en/fr/es/ar/it only, so Hebrew visitors get English answers.
- **Cloudflare proxy:** the savingplanets.com and www DNS records are DNS-only, so Cloudflare's cache and firewall aren't in front of the site. This needs the site owner's decision.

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
