# Notes

## Created credit

Anything this site creates is credited “Created by the Founder, Co-Founder and SI”. SI is never written as AI. The Co-Founder is the person the About page calls the Co-founder. Use this line on a new film, a new created picture, and any new credit. Older cards keep the credit they already show until that card is replaced.

- French: Créé par le fondateur, la cofondatrice et SI
- Spanish: Creado por el fundador, la cofundadora y SI
- Italian: Creato dal fondatore, dalla cofondatrice e da SI
- Arabic: من إعداد المؤسس والمؤسِّسة المشاركة وSI
- Hebrew: נוצר על ידי המייסד, המייסדת השותפה ו-SI

The homepage hero video uses this credit. The shared footer line is the year, Saving Planets, and the same credit.

## OER Commons

Only a complete individual course goes to OER Commons. Never list the undergraduate studies hub there.

## Course depth bar

AERO 101 is the template standard for a course. A course at this depth includes explanations, instructor notes, a teacher guide, practice, quizzes, a midterm and a final, a self-assessment rubric, labs, a study guide, and openly licensed videos.

## Study video player

Every video on a study or course page uses the Plyr player: speed, cite (APA and MLA), a credit line with the license, and youtube-nocookie. Captions, an interactive transcript, text and PDF downloads, and chapter marks are included only when they come from a real caption source. If a timed transcript cannot be retrieved, the player says so and those controls are omitted. Do not invent captions, chapter times, or a publication date.

Muted autoplay, about five seconds after load, is only for the one featured film on a page. Every other film stays a poster until it is chosen. Posters and the player script load lazily. A page must not autoplay a stack of films.

On a course page, the film that introduces a unit is the first thing inside that unit, open, in the full player. Any further films for that unit sit in Watch and Learn directly under it, also open, with a count and a poster for each. They are not left inside Go Deeper. A unit with no fitting, openly licensed film does not get a filler.

## Unit quiz and flashcards

A unit quiz is a retrieval check beside the worked examples, not a replacement for them. The count follows the research, not a guess. Roediger and Karpicke (2006), Psychological Science 17(3), 249–255, doi:10.1111/j.1467-9280.2006.01693.x, found that testing improved long-term retention more than restudying. They did not prescribe a count of 20. Dunlosky, Rawson, Marsh, Nathan and Willingham (2013), Psychological Science in the Public Interest 14(1), 4–58, doi:10.1177/1529100612453266, rate practice testing and distributed practice as high utility. The Anki manual uses a default of 20 new cards a day because a higher new-card load becomes an overwhelming review (https://docs.ankiweb.net/faqs/anki-is-not-showing-me-all-my-cards and https://docs.ankiweb.net/manual/deck-options). A unit deck of 20 to 30 cards is one to two days of that default. MIT OpenCourseWare problem sets are fewer, longer multi-part problems. Twenty short questions, about 15 minutes, is one sitting. Twenty to thirty cards, about 8 minutes, is the matching deck.

Each AERO 101 unit therefore has 20 questions and 20 to 30 cards. Every item is copied from that unit’s page: the existing self-check, the worked examples, the practice answers, the stated corrections of myths, and the key concepts. No figure is invented. The question file loads only when Start is pressed. Results stay in this browser under the key `sp-check:` plus the course id. Nothing is sent to a server.

The quiz is one question at a time: a start screen with the count and the time, a progress bar, feedback, then the next question. The results screen shows the score, the percent, the time, a topic breakdown, and every miss with the answer that was given, the correct answer, a short explanation and a source link. Retry missed only, and Retake shuffled, are both there, and so is Print / Save results (a local text file and the browser print dialog). Question order and answer order are shuffled. Items are multiple choice, true or false, or a number that accepts a comma or a dot, within a tolerance.

Flashcards use the same shape. Start, then one card: flip, then Know it or Still learning. The mark buttons stay hidden until the card is flipped. The end screen shows known against still learning, the percent, and every Still learning card with its answer. Review missed only, and Restart shuffled, follow.

Keyboard, a live region and visible focus are required. Reduced motion skips the fade and the auto-advance; Next is the only way forward. Arabic and Hebrew run right to left. Address is French vous, Spanish tú, Italian tu, Arabic singular and Hebrew plural.

## AERO 101 section line and unit rows

Under Prerequisites, AERO 101 uses one centered line of small text links: Expand Sections, Collapse Sections, Download, and For Instructors. Download opens a compact popover with the four existing targets, unchanged: the PDF study guide, the editable study guide (.docx), the Canvas cartridge, and the Google Classroom zip. Address follows the site rule: French vous, Spanish tú, Italian tu, Arabic singular, Hebrew plural.

Units is a centered heading. Each unit is one slim row: a clear water-crystal button that hugs the unit title (the same glass as the Explore solutions chip, not the space purple), then the week (`Wk 1`, `Wk 3–4`, and the translated short form) and the unit’s own one-sentence summary. That sentence is moved from the old units table and from the lead under the film, not written again and not invented. The row is the summary of the unit. Clicking it, or pressing Enter or Space, opens or closes that unit in place. `aria-expanded` follows the open state. Expand Sections and Collapse Sections open or close every section, including the units. When a unit opens, its featured film is still the first study block, with muted autoplay only on that featured film. Other films stay posters until chosen. Nothing else in the unit is removed.

## Pranjay light glass (homepage pilot, pending sitewide)

The six homepages (English, French, Spanish, Arabic, Italian, Hebrew) use the approved Pranjay light glass. The field is #ebebeb. The top nav is a light translucent bar, feathered at the bottom so the beach footage shows through it. Its menus are light panels: near-black Inter labels on Latin pages, Noto Sans Arabic and Noto Sans Hebrew on those homepages, a line icon at the end of each row, a lighter pill on hover or focus, and a hairline between rows. Arabic and Hebrew stay right to left. Credits, captions, and “facts checked” lines stay plain small text.

Homepage background motion: the weekly rotation is paused. `HOME_THEMES` is false in the homepage chooser (and in scripts/build-hero-themes.py). While it is false, every week plays only the beach portion of the original hero in assets/videos/home-beach.webm and home-beach.mp4 (poster home-beach.jpg). That portion is waves on the sand, 1280×546. The Earth-from-orbit frames, the forest canopy, and the Wangerooge clip are not in this file. The loop is 0.958 seconds at 24 frames per second. A crossfade joins two matching moments of that beach shot, and the last frame is the opening frame. The Vision heading, paragraph, and Explore solutions button sit low on the hero, over the sand and the breaking waves, with equal space between the lesson-plan button and the credit. The hero tagline adds a second sentence that links the free self-study STEM courses to Undergraduate Studies. The floating Donate / Help button uses the same type, weight, and padding as Ways to help and hugs its own words. The hero title sits below the nav: its padding is the live nav height (--spn-h) plus a gap, and an open desktop dropdown is included in that height. There is no forest, Earth, moon, Saturn, or rocket frame. The old shared hero file is unchanged and still used on other pages. The moon, Earth, and Saturn themes stay in the assets and in assets/hero-themes.js, and they stay off unless that flag is set back to true (`data-home-themes="on"`). Reduced motion holds one beach frame. The picture sits behind the title and feathers up through the translucent nav, and down into the light field. No other page uses this treatment until a sitewide rollout.

Homepage buttons, including Explore All Solutions, are one liquid-glass pill: translucent fill, blur and saturate, a white rim, an inner highlight, and a soft shadow. Padding is equal on every side and the gap matches it. Donate, in the nav and as the floating control, uses that same glass with green text that pulses between #0a5c28 and #0e6b32, both clear of 4.5:1 on white. The homepage search field uses the page color #ebebeb. Typed text is Montserrat (Noto on the Arabic and Hebrew homepages) in #171717. The placeholder is #3a3a3a, which clears 4.5:1 on #ebebeb. The Search button is the same liquid-glass control, with .7em padding on every side and a visible focus ring. The floating Donate / Help button uses the same 1.1rem type and .7em padding on every side as those glass buttons. The page leaves space under the footer and beside the hero credit so the button does not cover links on a 375, 390, or 430 wide phone. The pulse stops when the visitor asks for reduced motion. The solution cards and the footer panel use the same light glass as the top bar. Footer links are plain text, not pills and not plates: the Contact, About, and Policy columns, the language row, the social row, and the rows under them. They underline on hover and focus. Focus shows a 3px water-blue outline.

The homepage TES count is the live author listing, not a guess: TES search for author 33962329 reported numFound 183 on Nov 28, 2026 (https://www.tes.com/resources/search/?authorId=33962329). The Nov 16 milestone on About stays 32, the count recorded that day. Real numbers from the field, re-read on each organization’s own page on Nov 28, 2026: The Ocean Cleanup, 70M+ kilograms of trash removed (https://theoceancleanup.com/); Seabin, 33.8M items captured, labeled Live, Sydney Harbour, since 2020 (https://seabin.io/); Globe at Night, 332197 total observations (https://globeatnight.org/). Each figure keeps its source link and the date it was checked.

Share and Help spread the word stay light-glass text buttons on the homepage. X, Facebook, LinkedIn and Email are larger marks in each platform’s color (X black, Facebook #0866FF, LinkedIn #0A66C2, email the water blue #0a4f78) on light liquid-glass circles, with a small lift and glow on hover. The name stays in the aria-label. The same circles apply on every page. WhatsApp and Reddit are not on the bar. Copy link stays a text button.

Project Rawane is archived. The page stays up, with a short note and noindex, and it is out of the sitemaps. Its solutions stay on Space, Space Disposal, Planetary Defense, or Space Weather, including the ones that used to appear only in that collection. Project-R.html still redirects to the archived page.

## One shared style

To adopt the template, a page adds `class="pranjay"` on the body and the shared footer markup (`footer-v2.css` and `footer-v2.js`). Footer, stickers, the hub heading with Back to top, scroll-margin, and the glass controls all live in `assets/pranjay.css`. A page keeps only the critical-CSS copy of the rules that reserve space before that file arrives, and that copy matches the shared rule. The homepage is the reference for type, glass, and the nav. Solutions keeps the newer approved pieces that the homepage now shares too: the clear footer, the footer Earth, the themed stickers, and the single filter row. The Solutions body Earth stays on Solutions.

A hub section (`.sp-hub`, or `.sol-hub` on Solutions) is a two-column grid: the heading in column one, `p.sol-top` (Back to top) in column two on the same row, and the cards across both columns. Arabic and Hebrew put the pill on the start side because the grid follows direction. `scroll-margin-top` uses the live nav height `--spn-h`. On Solutions the margin subtracts the card-band padding so the heading, not the padding, sits just under the nav. A jump click forces the hubs visible, reads their height, then scrolls, because `content-visibility: auto` would otherwise land on the 520px estimate.

Footer links and column titles have no field plates. They sit in the same size and weight, in even columns, with a halo of `#ebebeb` at `0 0 2px` and `0 0 6px`, and darker ink (`#031820` on links, `#171717` on titles). Underline appears on hover and focus. Focus keeps the 3px water-blue outline. The footer Earth stays at opacity .4 on desktop and .32 on a phone.

The New solution tag on a Solutions card is one shared rule, `.new-badge` and `.status-badge.status-new` together. It sits on the top-left of the card image, tipped 22.5 degrees, in the same glass, and it bleeds past the corner. Arabic and Hebrew mirror it to the top-right. The homepage and Solutions are the master template for the rest of the site.

Ways to Help (`body.pranjay.help-page`) and the Donate verification list (`body.pranjay.checks-page`) use this same stylesheet, the shared footer, the formula title engraving, and the body Earth at the same strength. Hub sections carry `data-stick` for their subject, and a repeating gutter tile runs the full length of the page. Back to top sits on the heading row. On Ways to Help the NASA photographs stay, in a strip under the title, with their own credits. The floating Help/Donate button stays off both pages. Donate links are unchanged. On the French, Spanish, Italian, Hebrew, and Arabic pages, the hub summary lines, the “how this works” heading, the intro, and the two section lines under the jump headings are in that language. Organization descriptions stay in English.

About (`body.pranjay.about-page`) uses the same stylesheet, footer, formula title engraving, body Earth, and gutter tile. The Earth starts under the photo strip, as it does on Ways to Help. Each of the twelve sections keeps its heading, with Back to top on that row. The NASA photographs stay in the strip, with their credits. The four “what makes us different” cards, the team cards, and the source cards use the light card field so the text stays readable. The floating Help/Donate button stays off. Nothing on the page was removed except that button.

Big Questions (`body.pranjay.bq-page`) uses the same stylesheet, footer, formula title engraving, body Earth, and gutter tile. The beach photograph stays under the title. Topic chips, the search field, and the two jump buttons are glass. Each question stays in the list, on a light card. Back to top sits on the three visible section headings. The hidden “Questions” heading stays hidden, with no pill. The floating Help/Donate button stays off.

Upcoming Launches (`body.pranjay.ul-page`) uses the same stylesheet, footer, body Earth, and gutter tile. The canvas launch illustration stays, with its pause control and its own illustration credit, and the title stays light on that art. The schedule card and the “how each launch saves the world” card use the light field. Back to top sits on each of the three headings. Section stickers use the space set. The floating Help/Donate button stays off. Launch data and links are unchanged. The launch picker and the next-launch card keep a reserved height so the schedule does not jump when the feed arrives, and the inlined Montserrat face on these pages uses optional so a late font does not move the page.

Learn, Play & Learn, the Kids Planet Map, and the Teacher Guide (`body.pranjay.edu-page`) use the same stylesheet, footer, formula engraving, body Earth, and gutter tile. The photo strip sits under the title, the way it does on About, and each photograph keeps its credit. Teacher Sheets keeps the video hero, with the title light on that video. Back to top sits on each section heading. Topic cards on Teacher Sheets use the light field. The floating Help/Donate button stays off. Hero photographs that sit in the first screen are no longer lazy-loaded, and they ask for a size that fits the strip.

Myth vs Fact (`body.pranjay.myth-page`) uses the same stylesheet, footer, formula engraving, body Earth, and gutter tile. The photographs sit in a row under the title, with each credit kept. Each myth stays in its card, on the light field, with Back to top on the heading row. The floating Help/Donate button stays off. Nothing on the page was removed except that button.

## Science stickers

The shared template in `assets/pranjay.css` (`body.pranjay`) paints faint formula and strand stickers behind the content. They are absolutely positioned, `pointer-events: none`, and empty CSS generated content, so assistive technology does not hear them. Positions and angles are a fixed hand-picked list, not script randomness, so the page does not shift. No two stickers that sit next to each other share an angle. Arabic and Hebrew keep the same formulas readable and mirror the layout: the horizontal position flips and the angle is negated. Phones keep fewer of them. On Solutions the box is reserved in `#sol-pranjay-crit` so the late stylesheet does not move anything when the art arrives.

Choose a set with `data-stick` on the `body.pranjay` element, or on a section that has `class="sp-stick"`:

- `general` is the default mix: E = mc² and Euler’s identity, e^(iπ) + 1 = 0.
- `space` is orbital mechanics only: Kepler’s third law T² ∝ a³, the vis-viva equation v² = GM(2/r − 1/a), escape velocity v = √(2GM/r), and Δv = vₑ ln(m₀/m_f).
- `water` is fluids: the incompressible Navier–Stokes equation, Bernoulli’s equation p + ½ρv² + ρgh = constant, the Knudsen salinity relation S‰ = 1.80655 Cl‰, and H₂O.
- `land` is the biological carbon cycle: photosynthesis 6CO₂ + 6H₂O → C₆H₁₂O₆ + 6O₂ and respiration C₆H₁₂O₆ + 6O₂ → 6CO₂ + 6H₂O.
- `life` is DNA and RNA strands, the base pairs A–T and G–C, A–U, and ATP + H₂O → ADP + Pᵢ.
- `aero` is lift L = ½ C_L ρ v² S, drag D = ½ C_D ρ v² S, and thrust T = ṁ vₑ + (pₑ − p₀) Aₑ.
- `chem` is PV = nRT and CH₄ + 2O₂ → CO₂ + 2H₂O.

Only real formulas go in a set. The homepage already themes each section between the hero and the footer (water, land, and space domains, the solution cards, and a general mix everywhere else). Solutions themes each hub from its subject: water hubs, the forest hub, and the space hubs. Do not add `data-stick` to those pages. The section rules are already the theme.

On Solutions, `main#directory::after` also paints a run of the same formulas, plus DNA/RNA strands beside the forest hub, down the full page. They sit in the side gutters and in the gaps between hubs, behind the cards, each one themed to the hub at that height and at its own angle. That layer stays on phones so a long stretch of the directory is never bare.

A later page that is not one of those inherits the stickers by adding `class="pranjay"` and either `data-stick` on the body or `class="sp-stick"` plus `data-stick` on the section. If `pranjay.css` is deferred, copy the absolute `::before` shell into that page’s critical CSS so the box exists before the pictures arrive.

Standing rule for education and course pages, when each page is restyled onto this template: the stickers on that page use formulas from that page’s topic only. An orbital-mechanics page shows orbital mechanics and nothing else. Where a free lesson teaches the working of that equation, the sticker may be a link instead of a plain watermark. Use NASA Glenn, MIT OpenCourseWare, Khan Academy, or OpenStax, and only a page that really teaches that equation. A plain sticker stays in the CSS pseudo-element. A linked sticker is a real anchor, out of flow, so it does not shift the page:

```html
<a class="sp-stick-link" href="https://www.grc.nasa.gov/www/k-12/airplane/lifteq.html" aria-label="Lift equation, free lesson at NASA Glenn" style="--x:12%;--y:40%;--a:-18deg">
  <span aria-hidden="true">L = ½ C_L ρ v² S</span>
</a>
```

The visible formula is hidden from assistive technology. The `aria-label` is the accessible name. The link is in tab order, and focus draws a water-blue outline. Put the anchor in the HTML from the start. If the stylesheet is deferred, repeat the absolute `a.sp-stick-link` rule in the critical CSS so the link never takes a line of its own.

The ten solution hubs (Earth Observation, Forests, Lakes, Ocean, Planetary Defense, Polar, Rivers, Space, Space Disposal, and Space Weather), in all six languages, use `body.pranjay.hub-page`. The photo strip stays, on the light field, with the Earth watermark and a Back to top pill on each section heading. Stickers follow the hub: water on Ocean, Lakes, Rivers, and Polar; land on Forests; space on Earth Observation, Planetary Defense, Space, Space Disposal, and Space Weather. The individual solution pages under those hubs use `body.pranjay.soln-page` in all six languages. The photo strip stays on the light field, with a Back to top pill on each section heading. Stickers follow the hub: water on Ocean, Lakes, Rivers, and Polar; land on Forests; space on Earth Observation, Planetary Defense, Space, Space Disposal, and Space Weather. Donate buttons, shields, and the learning text stay. Voyages and the GLOBE review share that same layout, so they use it too. Project Rawane does not sit under one of the ten hubs, and it is not on this template.

Press, Privacy, Terms, Accessibility, the editorial policy, and the corrections policy use `body.pranjay.pol-page` in all six languages. Press, Privacy, and the editorial policy keep their photo strip. Terms, Accessibility, and the corrections policy are text pages on the same light field. None of these pages carries a formula sticker. The shared stylesheet is a normal stylesheet link on these pages and on the hubs, so the first paint already has the light field.

Contact and Careers (`body.pranjay.info-page`) use the same light field in all six languages. Contact keeps its photo strip and its department cards, now on the light card field. Careers keeps the photo strip, the pay note, and the job list. Kids.html stays a redirect to Play and Learn. The link, the refresh, and the beacon stay. The fallback link sits on the light field. There is no Hebrew Kids.html in the repo. On a phone, the Upcoming Launches pause button and the illustration credit sit under the title, in the page flow, so the button no longer covers the credit.

Undergraduate Studies and every page that loads `courses.css` (all six languages) use `body.pranjay.crs-page`. The field, type, Earth watermark, and light cards match the other template pages. The track names and their descriptions, the four-year plan, the vetting checkmarks, the Plyr film, and the quiz and flashcard flow stay. A disclosure heading keeps its chevron. Its Back to top pill sits on that same row, outside the summary, so the pill is not a second control inside the disclosure. The older end-of-section “back to top” line was the same link and was removed. The floating course Back to top stays, in the light glass. Topic stickers are only on the aerospace path and the courses whose formulas already exist: aerodynamics, aircraft performance, propulsion, the aerospace introduction, sustainable aviation, and flight dynamics use the aero set; orbital mechanics and spacecraft design use the space set; fluid mechanics uses the water set; thermodynamics and general chemistry use the chemistry set. Calculus, structures, heat transfer, statics, dynamics, circuits, programming, and the other math and engineering courses have no sticker set, because none of the existing sets is their subject. Linked stickers, one formula each, point at a page that teaches that equation: lift and drag on Aerodynamics I (NASA Glenn), thrust on Propulsion (NASA Glenn), lift on Introduction to Aerospace Engineering (NASA Glenn), Bernoulli on Fluid Mechanics (NASA Glenn), the ideal gas law on Thermodynamics and General Chemistry I (OpenStax Chemistry 2e), and Kepler on Orbital Mechanics (OpenStax Astronomy 2e).
