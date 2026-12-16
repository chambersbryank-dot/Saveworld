# Deep Math Template+ : the Calculus I reference pattern

Written December 8, 2026. Owner: Bryan K. Chambers (Founder), Saving Planets.

Calculus I (MATH 110) is the benchmark for deep math and STEM courses on savingplanets.com. It is built on the AERO 101 Template+ standard. Use this document when you build the next deep course (Calculus II, Calculus III, Linear Algebra, Differential Equations, Physics, and so on).

Live reference page: https://www.savingplanets.com/Calculus_I.html (also /fr/, /es/, /ar/, /he/, /it/ versions).
Companion Solving Guide: https://www.savingplanets.com/assets/courses/Calculus_I_Solving_Guide.pdf (also _fr, _es, _ar, _it, _he).
Build scripts: scripts/calc1-template-plus.py (page), scripts/courses/calc1_plus/ (unit data u1.py to u10.py, films.py, top.py, common.py), scripts/calc1-solving-guide.py (PDF), scripts/calc1-add-animations.py (animations).

## 1. Vocabulary (Bryan's glossary, Dec 7, 2026)

- Template: style, fonts and layout only. Never content.
- Content: what a course teaches (units, objectives, problems, videos, readings, glossary). Always specific to the course's field.
- Template+: the template together with its content, kept as one unit. AERO 101 is the Template+ reference. A new course matches AERO 101's style, fonts and layout, and has at least the same number of each content element, with material specific to its own field.
- Course: one complete, self-contained class page that OER Commons would accept.
- Study pathway: a sequence of courses toward a goal. It is a menu, not a course.
- Teacher sheet: a 60-minute lesson with a printable answer key and a teacher PDF.
- Refresh: rebuild a page on the template, keeping or improving its content. Polish: small fixes on a refreshed page without restructuring. Live: merged, deployed, verified, and the link sent to Bryan.

## 2. Page section order (top to bottom)

1. Hero and title block (AERO template hero, page-scoped title rules so the long page does not reflow on mobile).
2. For Teachers (counts, how to use the course, license line, no-credit line).
3. Learning outcomes (each outcome mapped to the unit that teaches it and the practice that checks it).
4. Readings (free sources, with the line that a listing is not an endorsement; OpenStax book, the Solving Guide PDF, MIT OpenCourseWare).
5. How to solve it (the course-wide solving method: Pólya's four steps, tailored to the field, with a short worked pass).
6. Units and dimensions (the units-and-dimensions habit for the field; for calculus, rates and areas carry units).
7. Units (10 collapsible units, one per week or pair of weeks, see section 3).
8. Design exercise (one open-ended applied problem that ties the course to saving planets; Calculus I uses the least-material rain tank).
9. Computer labs.
10. Exams with solutions (midterm set and final set, every problem with a full solution and a boxed answer).
11. Formula sheet (equations, constants, and a plain-text line under every equation).
12. Glossary (alphabetical, accent-insensitive sort in every language).
13. Self-assessment rubric.
14. Related courses.

## 3. Per-unit components (every unit, in this order)

1. Watch and Learn: openly licensed lecture films (see section 5). Tiered: Start here, Go deeper.
2. Learning objectives: 4 per unit.
3. Key concepts: about 5 per unit, each one a plain sentence plus a picture-it hint.
4. Key equations: KaTeX-rendered, each linked to Formula_Help.html, with a plain-text line under it for screen readers.
5. Problem-solving roadmap: numbered steps for this unit's kind of problem (decide the type, simplify first, name the unknown, solve, check).
6. Algebra you need: a short refresher of the exact algebra the unit's problems use.
7. Worked examples, step by step: 3 per unit, numbered N.k (for example 9.1), each with a question, a collapsible full solution, and a boxed answer.
8. Try it: finish the steps: one problem per unit where the learner completes the last steps, with a hint and the answer behind a toggle.
9. Practice problems: 4 per unit, each with a collapsible full solution.
10. Common misconceptions: 3 per unit as a myth versus fact pair ("Myth" and "Fact" labels, color is never the only cue).
11. Flashcards: about 21 per unit, a deck with keyboard controls and a printable list.
12. Self-check quiz: 20 questions per unit, one correct option, with a short explanation of why.
13. How this helps save the planet: ties the unit to people and to nature (Saving Planets rule: say both).
14. Go Deeper: one paragraph of extra depth.
15. Free texts and simulators: exact OpenStax section links, OCW pages, and simulators, each with its license.

Optional extras that are welcome but not required: a short "Watch it" animation figure (section 6).

## 4. Counts and minimums versus AERO 101

The rule: a new course has at least as many of each element as AERO 101, with material specific to its own field. Counts measured on the live pages on December 8, 2026:

- Units: AERO 101 = 10, Calculus I = 10 (minimum 10)
- Lecture films: 21 and 21 (minimum 21; films must be openly licensed and embeddable)
- Learning objectives: 40 and 40
- Key concepts: 48 and 48
- Key equations: 38 and 42
- Worked examples: 30 and 31 (Calculus I adds Try it, 10, counted separately)
- Practice problems (units): 40 and 40
- Common misconceptions: 30 and 30
- Quiz questions: 200 and 200
- Flashcards: 209 and 209
- Exam problems: AERO 101 = 10 (4 midterm, 6 final). Calculus I = 11 (4 midterm, 7 final), so deep math courses should plan for 11 or more.
- Formula sheet equations: 19; constants: 8; glossary terms: 24 (AERO 101 has 20 glossary terms)
- Go Deeper: 10 and 10
- Extra sections that deep math courses add: How to solve it, Units and dimensions, Design exercise, a companion Solving Guide PDF, Try it with hints, and the Algebra you need refresher.

## 5. Videos, readings and OpenStax linking

- Films: MIT OpenCourseWare videos (CC BY-NC-SA 4.0) from MIT 18.01, 18.01SC and RES.18-005. Each unit has 2 to 3 films where a real MIT video exists. Record the title, series, length and upload date in scripts/courses/calc1_plus/films.py. The player credits the license and links the MIT terms of use, and offers APA and MLA citations.
- Player: Plyr with the YouTube no-cookie embed, a poster image first (no iframe until the learner presses play), speed control, "Cite this video", and the iPad-safe embed.
- Captions: see section 7.
- Readings: link the exact OpenStax Calculus Volume 1 section for each unit (CC BY-NC-SA 4.0), plus OCW pages. Credit them with numbered footnotes and the Sources list (section 14), not with inline credit lines.
- Companion Solving Guide: a free PDF in six languages compiled from the page itself (roadmaps, Algebra you need, worked examples, Try it, practice, misconceptions, answer key at the end), styled like the AERO 101 course and v2 teacher sheets. Link it from Readings.
- Any site-hosted video must be H.264 MP4 (yuv420p, faststart) so it plays on iPad Safari.

## 6. Step-by-step visuals (animations and still frames): approach and licensing

Goal: help learners who learn by watching someone work a problem on screen.

Allowed sources, in order of preference:
1. CC0 or public-domain files (Wikimedia Commons, with a machine-readable license on the file page). No attribution is legally required, but we credit anyway.
2. CC BY and CC BY-SA files from Wikimedia Commons: allowed if unmodified and credited with author, title, license link and source link. Show the license of each item beside it; do not merge it into a work under a different license.
3. MIT OpenCourseWare materials (CC BY-NC-SA 4.0) and OpenStax figures (CC BY-NC-SA 4.0): allowed with attribution, non-commercial use only.
Conditional sources (usable only when every condition is met):
- Khan Academy videos and articles: CC BY-NC-SA (3.0 US) per the Khan Academy Help Center page "Can I use Khan Academy's videos/name/materials/links in my project?" (https://support.khanacademy.org/hc/en-us/articles/202262954) and the Trademark and Brand Usage Policy (https://support.khanacademy.org/hc/en-us/articles/202263034). Embedding a video with Khan's own player is permitted. Conditions: show "Note: All Khan Academy content is available for free at www.khanacademy.org" with a link; do not imply endorsement; no ads or paid wall around it (Khan counts website advertisements as commercial); never frame or surround it with third-party branding. Partner-made videos can carry a different license, so confirm the Creative Commons line at the bottom of each video page before using it. Exercises: the license is implicit, so link out rather than copy.
- 3Blue1Brown: there is no Creative Commons license. The author's FAQ (https://www.3blue1brown.com/faq/) allows stills or clips only if they total less than 60 seconds, add to them in the surrounding context, carry clear on-screen attribution to 3Blue1Brown, and link to the original. Full lessons need a licensing inquiry through the contact form. Re-uploading is a copyright violation. Because this is not an open license, OER Commons would not treat it as open: link out only, do not embed or copy.
- Anything whose license is not stated on its page: do not use. List it as a finding.

Rules for adding one:
- Record the exact license, author, file page URL and download URL in the findings list below and in the caption.
- Convert GIFs to H.264 MP4 (yuv420p, even dimensions, faststart, no audio) with a webp poster. Keep each file small (under about 300 KB where possible); host larger files on Cloudflare R2 (savingplanets-media).
- Use a video element with controls, muted, loop, playsinline, preload none, a poster, width and height attributes, and an aria-label that describes what happens. Never autoplay.
- Put a visible caption with a one-sentence "what to notice", then the credit line with license links.
- If the animation uses approximations (for example a numerical slope), say so in the caption and give the exact values.
- Translate the title, caption, alt text and credit in all six languages (Modern Standard Arabic; keep math in bdi dir="ltr").
- Add the clip near the unit's worked examples, not in the middle of them.

Calculus I additions (CC0, Wikimedia Commons):
- Unit 10: Riemann Sum.gif by Jacopo Bertolotti, CC0 1.0, https://commons.wikimedia.org/wiki/File:Riemann_Sum.gif
- Unit 7: NewtonMethod x2-9.gif by Giraffe Gregor, CC0 1.0, https://commons.wikimedia.org/wiki/File:NewtonMethod_x2-9.gif

## 7. Captions for lecture videos

- The MIT lecture videos used on Calculus I all have human-edited English captions on YouTube (checked December 8, 2026), and YouTube offers its auto-translate for French, Spanish, Arabic, Hebrew and Italian.
- The embed sets cc_load_policy=1 so captions are on when the video starts, plus cc_lang_pref and hl set to the page language so the player interface and any matching caption track use the page language.
- Opt in per figure with data-cc="1" (see assets/courses/nasa-film.js). The player adds a Captions on/off button (aria-pressed) in six languages.
- Limit: YouTube does not let an embed force an auto-translated track. Learners who want French, Spanish, Arabic, Hebrew or Italian captions use the YouTube settings menu (Subtitles, Auto-translate). English captions are on by default on every page. One lecture also carries a Haitian Creole human track labeled French, so never force a language code by script.
- Each film also has the transcript with timed lines where the site publishes one; add a transcript when a film is added.

## 8. Internationalization (six languages)

- Languages: en, fr, es, ar (Modern Standard Arabic, not Darija), he, it. The page is built for all six together; none is optional.
- RTL (ar, he): dir=rtl on the page, every run of math or Latin text wrapped in bdi dir="ltr" (the build uses the bidi_html helper), plain-text banks (quiz and flashcard JSON) use Unicode isolates.
- Numbers: decimal comma in fr, es, it prose; keep the plain-text equation lines in the ASCII style.
- Quiz and flashcard banks: assets/courses/calc1/uN.LANG.json for each unit and language.
- No staff names in public copy. Roles only, for example "STEM Curriculum Specialist".

## 9. Accessibility and performance targets

- Lighthouse mobile performance at least 93 and accessibility 100 on every course page, checked before merge.
- Every equation has a plain-text line, every image and clip has a description, color is never the only cue, controls are at least 44 px, focus is visible, and reduced-motion is respected.
- Collapsible sections are details elements so content is reachable without JavaScript where possible.
- Media is lazy: posters first, iframes created on click, preload none for site video.

## 10. Print requirements

- Every course page prints its full content (units, exams, formula sheet, glossary) on every course page and every language. The shared print rule lives in assets/courses.css: the body class crs-page keeps the main course element visible, even though batchb.css hides other children of main for teacher-sheet print views.
- Print view: no site chrome, collapsed sections forced open, links show their URL, each unit starts on a new page, color becomes black on white.
- Teacher sheets are different: the answer key starts on a new page under the heading "Answer Key". Do not change those rules when editing course print CSS.
- Test every new course with headless Chrome print-to-PDF in at least en, ar and he and confirm the page count is large (a broken print gives 1 page).

## 11. OER Commons checklist

Before any OER Commons submission, check the course against /workspace/oer-commons-rules/OER-Commons-checklist.txt (Bryan reviewed it Dec 7, 2026) and show Bryan the pass or fail result first. Key points: one complete course per record (never a menu or hub), license stated on the page, openly accessible, direct course URL, accurate metadata, AI use disclosed in the OER Commons description, human review and authorship visible (About page team bios), no broken links or images.

## 12. Build checklist for the next deep course

1. Pick the field's free textbook (OpenStax or similar) and openly licensed films. Confirm each license and that embedding works.
2. Write the 10 units to the per-unit list in section 3 with the counts in section 4 (field-specific content, not copied from another course).
3. Run every number through a computation check before publishing (the course module's checks; worked example, practice and exam answers recomputed).
4. Build the page on the AERO 101 template, all six languages together, including the bank JSON.
5. Add How to solve it, Units and dimensions, a Design exercise, the Formula sheet and the Glossary.
6. Build the companion Solving Guide PDF in six languages and link it from Readings.
7. Add captions (data-cc) and, where a clearly licensed one fits, a step-by-step animation (section 6).
8. Print test, Lighthouse test (mobile at least 93, accessibility 100), RTL check, iPad Safari check for video.
9. Bump the cache version (assets/courses.css and courses.js query strings) for the page in all six languages when shared CSS or JS changed; use scripts/bump-course-assets.py.
10. Open a pull request, wait for CI, squash-merge, verify live in all six languages, run scripts/post-deploy.sh (IndexNow should return 200), and send Bryan the live link.
11. OER Commons: run the checklist first.

## 13. Findings log: step-by-step visual sources checked December 8, 2026

Added to Calculus I (all CC0):
- Riemann Sum.gif, Jacopo Bertolotti, CC0 1.0. Unit 10.
- NewtonMethod x2-9.gif, Giraffe Gregor, CC0 1.0. Unit 7.

Usable later (license verified on the Commons file page):
- Epsilon-delta limit.svg, Sabate, public domain (Unit 2, limits).
- Squeeze theorem example.svg, public domain (Unit 2).
- NewtonMethod x2-5.gif, CC0 (alternate Newton example).
- Newton-Raphson method.gif, ARAKI Satoru, CC BY-SA 4.0 (credit and link required).
- What is Derivative (animation).gif, Кубриков, CC BY-SA 4.0 (Unit 4; credit and link required).
- Chain rule animation.gif, Brnbrnz, CC BY-SA 4.0 (Unit 5).
- Riemann sum (leftbox), (middlebox), (rightbox) gifs, 09glasgow09, CC BY-SA 3.0 (Unit 10).
- MIT OCW 18.01SC recitation and problem-solving videos (CC BY-NC-SA 4.0): already embedded; more can be added from the same series.
- OpenStax Calculus Volume 1 figures (CC BY-NC-SA 4.0): static; usable as step-by-step still frames with credit.

Usable later, with conditions (see section 6):
- Khan Academy calculus videos: CC BY-NC-SA 3.0 US per the Khan Academy Help Center; embed with the required "Note: All Khan Academy content is available for free at www.khanacademy.org" line, no ads or paywall around it, and a per-video license check. Not added today because no single video was chosen and checked.

Not used, and why:
- 3Blue1Brown: no open license. The FAQ allows clips under 60 seconds with attribution, and full lessons need a licensing inquiry. Link out only.
- Any GIF or video without a license stated on its page.

## 14. Sources and citation style (footnotes, numbered captions, APA 7 plus TASL)

Added December 8, 2026, from Calculus I (live: https://www.savingplanets.com/Calculus_I.html#sources). Script: scripts/calc1-footnotes.py. Same idea as the Webb 2024 YR4 teacher sheet: clickable superscript numbers that jump to a numbered Sources list.

Rules
- No inline credit lines, "Credit:" fragments or license boxes in the body. Every attribution is a superscript number placed after the item it supports (a reading link, a video or figure caption, a "How this helps save the planet" sentence).
- Markup of a citation: sup class crs-cite containing a link with href="#src-N", id="ref-N", role="doc-noteref" and a translated aria-label ("Source N"). A repeated source reuses its number; later citations get ids ref-N-2, ref-N-3.
- One always-visible section id="sources" role="doc-endnotes" near the bottom (after the last unit and rubric, before Related courses), never inside a collapsed fold. Heading is translated in all six languages (Sources, Sources, Fuentes, المصادر, מקורות, Fonti). It is an ordered list; each item has id="src-N", a translated note, and one or more back-links (role="doc-backlink", the arrow ↩, translated aria-label) to ref-N. The arrow is mirrored in Arabic and Hebrew.
- Numbering: in order of first citation on the page (document order), as in APA numbered styles.
- Captions: every video and figure gets a numbered caption below it in a figure/figcaption pair, numbered per unit: "Video 3.2." and "Figure 7.1." (unit number, then running number in that unit). The caption is a short thesis-style sentence ("Newton's method closing in on the zero of f(x) = x² − 9, starting at x₁ = 8.") followed by its superscript source number. Captions are translated into the six languages; the numbers are the same in every language. Keep the alt text or aria-label on the media itself.
- Page text never makes the reader hunt: the explanation of what a figure shows stays in the caption note under it.

Entry format: APA 7 with TASL (Title, Author, Source link, License) in one entry
- Numbered list, order of first citation. Descriptor in square brackets: [Video], [Animated image], [Diagram], [Interactive simulation], [Course materials], [Web application].
- Entries are bibliographic data, so they stay in English (marked lang="en", direction left-to-right inside right-to-left pages). The note after each entry (license sentence, what we changed, "linked for study only") is translated.
- OpenStax figure or text that is adapted (template; use only when material is really adapted): Strang, G., Herman, E., et al. (2016). Figure X.Y: Title [Diagram]. In Calculus Volume 1. OpenStax. exact section URL. Adapted by Saving Planets (say what changed). CC BY-NC-SA 4.0 (license link). Access for free at openstax.org.
- OpenStax reading reference (not adapted): Strang, G., Herman, E., et al. (2016). Section title in sentence case. In Calculus Volume 1. OpenStax. section URL. License: CC BY-NC-SA 4.0 (link). Access for free at openstax.org. Linked as a reading; not reproduced here. The first OpenStax entry is the whole book and carries the longer statement (free open textbook; we do not reproduce its text, problems or figures; anything we adapt will be marked "adapted and translated by Saving Planets" and shared under CC BY-NC-SA 4.0).
- MIT OpenCourseWare video: Strang, G. (2010, September 15). Title [Video]. MIT OpenCourseWare. YouTube URL. Use the lecturer as author only when certain (Strang for RES.18-005, Jerison for 18.01 Fall 2006); otherwise "MIT OpenCourseWare." as group author and YouTube as the site. Note: series name, CC BY-NC-SA 4.0 with link, link to the OCW terms of use, "Linked for free study only; Saving Planets is not affiliated with or endorsed by MIT." License verified in each video's description (it says Creative Commons BY-NC-SA).
- CC0 animation: Bertolotti, J. (2022). Riemann Sum [Animated image]. Wikimedia Commons. file page URL. License: CC0 1.0 (public domain dedication). Note any conversion (GIF to MP4).
- Government or organization pages: Organization. (n.d.). Title in sentence case. URL. Use (n.d.) when the page shows no date. Add a license line only when one is stated on the source.
- Use real years, real figure numbers and real titles. If a date or license cannot be verified, do not invent it: write (n.d.) and leave the license out.

License-safety verdict (CC BY-NC-SA 4.0)
- Section 3(a)(2) of the license lets you satisfy attribution "in any reasonable manner based on the medium, means, and context", and says a link to a resource that holds the required information can be reasonable. Superscript numbers to an always-visible, printed Sources list with the creator, title, source link and license link meet that, and are standard in textbooks.
- OpenStax asks for its own credit line, "Access for free at openstax.org" (plus the book title, authors and license). Putting it in the Sources entry for each OpenStax item, next to the license link, is a reasonable place. Reuse of an OpenStax figure should also carry the line in the caption note if the figure is shown without its entry nearby.
- Marking adaptations: if the material is changed (a translated or reworked passage or figure), the entry must say so ("adapted and translated by Saving Planets") and the adapted material must be shared under CC BY-NC-SA 4.0 (ShareAlike). Original Saving Planets text that only cites a section needs no marking.
- No endorsement: never imply OpenStax, MIT or any author endorses Saving Planets (the Sources lead says so). No OpenStax logos or covers.
- NonCommercial: adapted OpenStax or MIT material must stay on free pages without ads or paid access around it. Original content can be commercial; adapted material cannot. Keep donation or sponsor blocks away from adapted material.
- Residual risks: the license is not a lawyer's opinion; Bryan's attorney can confirm. Keep every adapted item in the same list so it can be audited, and re-check the scan (no copied or closely paraphrased OpenStax text) whenever new problems are written.
- Print: the Sources list prints (page break before it), back-links are hidden in print, and the numbers stay visible.

## 15. Additional Studies (supplementary review) and mobile speed rules

- Additional Studies sit in one collapsible fold right under the "Prerequisites" line (#glance), closed by default. Calculus I update 1 is "Additional Studies: Precalculus Toolkit" (#precalc-toolkit) with four panels: review of functions, domain and range, composition, transformations of graphs. Each panel has an explanation in our own words, a "Key idea" KaTeX formula, 2 worked examples, 4 practice problems (hint plus revealable answer), 1 "Common mistake" note and a "Go deeper in the textbook" link to the matching OpenStax Calculus Volume 1 Chapter 1 section, cited through the footnote and Sources system.
- Calculus I update 2 (December 10, 2026) adds five panels to the same fold: radians, the unit circle, trig identities, inverse functions, exponential functions (nine panels in all: 18 worked examples, 36 practice problems). Same structure per panel: short explanation, key-idea formula (lazy KaTeX), 2 worked examples, 4 practice problems with hint and reveal answer, 1 common mistake, and a plain-text "Go deeper in the textbook" line with a clickable superscript to the numbered Sources entry (no direct book link). "Need a refresher?" links: Units 4 and 5 go to the three trig panels, Unit 6 to inverse and exponential. Content: scripts/courses/calc1_plus/toolkit2_a.py and toolkit2_b.py; generator scripts/calc1-precalc-toolkit2.py; answer checks scripts/calc1-toolkit2-check.py. After any run, regenerate the Solving Guide PDFs (their superscripts follow the Sources numbering).
- The main textbook does not change: the Readings "Course textbook" card, the per-unit OpenStax readings and the book's Sources entry stay. Additional Studies are supplementary.
- Content is original. No OpenStax text, examples or figures. Every answer is checked twice by script (scripts/calc1-toolkit-check.py).
- Unit 1 opens with a small "Need a refresher?" line that links to the fold.
- Source of truth: scripts/courses/calc1_plus/toolkit.py (six languages), built into the pages by scripts/calc1-precalc-toolkit.py, which renumbers Sources in order of first use.
- Mobile speed: pre-rendered KaTeX inside closed sections waits in template.crs-kx (scripts/calc1-lazy-katex.py) and assets/courses.js puts it in place when the section opens and before printing. Re-run the script after anything re-renders the KaTeX. The Sources list uses content-visibility:auto (laid out only near the screen, always in print). The back-to-top placement skips phones, where mobile-fix.css hides those links.
- No direct book link in "Go deeper in the textbook" lines (Bryan, December 9, 2026): the line reads "Go deeper in the textbook: OpenStax Calculus 1, 1.1 Review of Functions" as plain text, followed only by the clickable superscript number that jumps to the numbered Sources entry. The Sources entry keeps the OpenStax link, CC BY-NC-SA 4.0, "Access for free at openstax.org." and its back-links. scripts/calc1-precalc-toolkit.py builds the line this way, so update 2 follows the same rule.
- Same rule for the whole course page (Bryan, December 9, 2026): in every unit and section, in-body OpenStax references (unit readings under "Free texts and simulators", "Go deeper"/"Going further" notes, worked examples, Try-it hints, labs) are plain text plus the clickable superscript to the numbered Sources entry; only the Sources entry carries the openstax.org link (APA 7, CC BY-NC-SA 4.0, "Access for free at openstax.org."). The Solving Guide PDFs follow it too: each reading is plain text plus a superscript that links to its Sources entry on the online course page. Tool: scripts/calc1-inbody-nolink.py (idempotent).
- Return to the reading spot (Bryan, December 10, 2026): an entry cited more than once labels its back-links ↩¹ ↩² ↩³ (each with its own aria-label); a click on a superscript is remembered (history entry stamped with its #ref id) and the Sources entry it lands on shows a "Back to text" link that opens any closed sections, scrolls to that exact superscript below the sticky header and flashes it; browser Back and an iPad swipe also return. Superscripts and back-links are plain #hash links, so they work without JS; nothing of this prints. Logic: assets/courses.js ("Footnote back-links and Back to text"); styles: assets/courses.css (.crs-return, .crs-flash).
