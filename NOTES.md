# Saveworld / Saving Planets Project Notes

[Previous content preserved conceptually; full prior NOTES.md history remains in git. New section added below for continuity.]

## Benchmark: savingplanets.com vs Leading Educational Sites (Dec 22, 2026)

Live pages checked: savingplanets.com (home, Teachers.html, Undergraduate_Studies.html, World_Map.html, Solutions.html, About.html, fr/ variants), ocw.mit.edu, oyc.yale.edu, online.stanford.edu / YouTube OCW-style, khanacademy.org/schools/teachers, pbslearningmedia.org, climatekids.nasa.gov (via NASA STEM), nationalgeographic.org/education, ck12.org.

### Comparison Matrix

| Aspect | savingplanets.com | MIT OCW | Yale OYC | Stanford Online | Khan Academy | PBS LearningMedia | NASA Climate Kids | NatGeo Education | CK-12 |
|--------|-------------------|---------|----------|-----------------|--------------|-------------------|-------------------|------------------|-------|
| Navigation | Clean hubs (11), map pins, A-Z Topics, grade/subject filters on teachers; skip links; private search | Search + topic/dept filters; mobile-optimized new site; offline TOGO | Simple course list by dept; video-first | Mixed free/paid; platform-heavy (edX/Coursera) | Strong teacher dashboard + student mastery paths | Standards-first search, folders, favorites, Lesson Builder | Kid-friendly big questions + games | Resource library + MapMaker + Explorer Classroom | FlexBooks + concepts + adaptive |
| Speed (qualitative from live loads) | Fast static HTML/CSS/JS; no heavy frameworks; good for mobile | Improved mobile site; video-heavy can lag | Older but video/audio downloads fast | Varies by platform | Polished but JS-heavy | Media-rich, account-gated features | Lightweight for kids | Solid media | Interactive + adaptive JS |
| Accessibility | Skip to content, screen-reader list + CSV download on map, alt texts, CC credits, 6 langs | Strong; CC license, transcripts on many | Transcripts + audio | Varies | High; standards, captions | High; standards tabs, alt, Spanish options | Kid-focused, some text-heavy | Good media, maps | High; adaptive, multilingual support claimed |
| Course depth/structure | Self-study B.S. Aerospace path (Years 1-4 tracks: Aero, Astro, Jet, Rocket); units with films, quizzes, cards, glossaries, print; ~315 solutions + 11 hubs; Lesson Builder/Match | 2500+ full MIT courses: syllabi, notes, exams, videos; Scholar series for independents | Selected full lecture series + materials; no new courses | Free lectures/YouTube + paid certificates; not full free curriculum | Mastery practice K-12 + AP; adaptive | Media clips + interactives; not full courses | Games, activities, videos for K-8 climate | Articles, lessons, maps, Explorer sessions | FlexBooks, PLIX, simulations, adaptive practice; standards-aligned |
| Languages | 6 (en, fr, es, ar, it, he) with full translations of solutions/courses | Primarily English; some global use | English | English | English + some; global | English + Spanish options | English (+ some Spanish materials) | English | Claims 300+ via AI; core English |
| Teacher tools | Printable sheets (Five W's + Qs), grade/subject filters (NGSS/CC), Adopt a Solution, Lesson Builder, Match, TES packs (Word/PDF), Classroom-friendly exports in progress, World Map pins | Educator portal, remix CC, YouTube, offline | Basic download | Limited free teacher tools | Khanmigo AI (lesson plans, quizzes, snapshots), state standards maps, Google Classroom, assignments | Standards tags (NGSS/CC/state), Lesson Builder, Quiz Maker, Google Classroom share, folders, rosters | Educator resources, NGSS search | Resource library filters, MapMaker, OER on OER Commons, Explorer Classroom | Teacher Assistant AI, customize FlexBooks, assign, standards (CCSS/NGSS), LMS integrations |
| Content quality | Positive action focus; every solution sourced + date-checked; NASA/NOAA images; no doom; aerospace track unique; CC BY-NC-SA | University-level rigor; full materials; CC | High-quality lectures from Yale faculty | High but fragmented | Excellent practice + explanations | Trusted PBS media | Accurate NASA science, engaging for kids | Explorer storytelling + maps | Solid STEM textbooks + interactives |

### Where savingplanets.com is Ahead
- Positive, solutions-first framing (no guilt/scare) across all content — unique vs climate-focused peers.
- Six full languages on solutions + courses + maps (most peers English-primary or partial).
- World Map with pins + keyboard/CSV fallback + Orbit Explorer — superior spatial navigation.
- Dedicated aerospace/jet propulsion self-study track + undergraduate-style path (not just K-12 media).
- Lesson Builder + Match + printable teacher sheets + TES integration already live.
- Static, fast, privacy-first (search local, no tracking on learning pages).
- ~315 verified, sourced solutions in 11 hubs with kid-friendly + teacher sheets.

### Top Gaps & Actionable Recommendations (Priority)

**P1 - High (raise the bar for teachers/universities/TES/OER Commons)**
1. Expand standards tagging: Full NGSS/CCSS/state filters on all solution sheets + courses (like PBS/Khan). Action: Add standards JSON to teacher-sheet data; surface in Teachers.html filters. Impact: Direct TES/OER Commons discoverability.
2. Google Classroom + LMS export: One-click assign for sheets, quizzes, units (PBS/Khan/CK-12 standard). Action: Add Classroom share buttons + LTI-lite or simple roster export. Impact: Immediate classroom adoption.
3. Deeper adaptive practice on courses: Quizzes + cards exist; add mastery paths or hints like Khan/CK-12. Action: Extend Template+ banks with adaptive logic or simple progress tracking. Impact: University/self-study stickiness.
4. Accessibility audit + fixes: Run Lighthouse on key pages; ensure color contrast, full ARIA on map/filters, captions on all films. Action: CI Lighthouse checks. Impact: University/TES compliance.

**P2 - Medium (open new avenues)**
5. OER Commons / TES full listing: Package more courses + sheets as remixable CC packs (NatGeo model). Action: Auto-generate OER metadata from existing data. Impact: University + global OER reach.
6. Interactive simulations: Add simple PLIX-style or Orbit/Climate interactives (CK-12/NASA). Action: Embed lightweight JS or link existing NASA tools. Impact: Engagement parity.
7. Multilingual standards + teacher tools: Extend filters/exports to all 6 languages. Action: Translate standards tags. Impact: Global teachers.
8. Speed optimizations: Image WebP, critical CSS already strong; audit large map pages. Action: Lighthouse baseline + fixes.

**P3 - Lower**
9. AI teacher assistant light (Khanmigo-style lesson generator from sheets). Action: Optional local/edge tool.
10. Certificate-style completion badges for self-study paths (no accreditation claim).

**Overall**: savingplanets.com leads in solutions-positive multilingual spatial + aerospace depth. Closing standards + Classroom/LMS + adaptive gaps would make it the preferred free resource for teachers, TES, OER Commons, and university self-study on planetary solutions. Next: implement P1 items in parallel with ongoing course Template+ work.

Live check date: Dec 22, 2026 HST. Sources: direct page loads + official help/docs.