#!/usr/bin/env bash
# Run AFTER: gh auth refresh -s project,workflow
set -e
OWNER=chambersbryank-dot
NUM=$(gh project create --owner $OWNER --title "Saving Planets Roadmap" --format json --jq .number)
gh project link $NUM --owner $OWNER --repo chambersbryank-dot/Saveworld
gh project item-create $NUM --owner $OWNER --title 'Design and professional look: Image-led hero per hub' --body 'Area: Design and professional look

**Image-led hero per hub.** A full-bleed image instead of a wall of text. *Benchmark:* https://www.nasa.gov/. *Pages:* Oceans, Rivers, Lakes, Deforestation, Space. *Effort:* M. *Impact:* Medium.'
gh project item-create $NUM --owner $OWNER --title 'Design and professional look: Hopeful data on the homepage' --body 'Area: Design and professional look

**Hopeful data on the homepage**, framed like WWF'\''s "Nearly half of species are stable or increasing." *Benchmark:* https://www.worldwildlife.org/. *Pages:* homepage Scoreboard. *Effort:* S. *Impact:* Medium.'
gh project item-create $NUM --owner $OWNER --title 'Accessibility and ease of use: Remove the hard-coded `aria-expanded` from `<summary>`' --body 'Area: Accessibility and ease of use

**Remove the hard-coded `aria-expanded` from `<summary>`.** The `<details>` element already announces its state, and the duplicate can go stale. *Benchmark:* BBC Bitesize, https://www.bbc.co.uk/bitesize (3 skip/navigation aids found in its HTML). *Pages:* the shared header. *Effort:* S. *Impact:* Medium.'
gh project item-create $NUM --owner $OWNER --title 'Accessibility and ease of use: List view for pins that dont map' --body 'Area: Accessibility and ease of use

**List view for pins that don'\''t map.** Show the 12 unpinned solutions in the "Map as a list" view and label them "Worldwide" or "From Orbit". The UI strings for this exist; whether they render is unverified. *Benchmark:* https://ourworldindata.org/co2-and-greenhouse-gas-emissions (table and chart views of the same data). *Pages:* World_Map. *Effort:* S. *Impact:* Medium.'
gh project item-create $NUM --owner $OWNER --title 'Accessibility and ease of use: Keyboard and touch alternatives for drag-and-drop' --body 'Area: Accessibility and ease of use

**Keyboard and touch alternatives for drag-and-drop**, verified on an iPad. "Tap a part, then tap its spot" exists; test it with VoiceOver. *Benchmark:* https://climatekids.nasa.gov/. *Pages:* Satellite_Explorer. *Effort:* S–M. *Impact:* Medium.'
gh project item-create $NUM --owner $OWNER --title 'Search, discovery and navigation: Search with facets and suggestions' --body 'Area: Search, discovery and navigation

**Search with facets and suggestions** (hub, grade, type: fact, lesson or solution). *Benchmark:* https://drawdown.org/solutions. *Pages:* Search. *Effort:* M. *Impact:* Medium–high.'
gh project item-create $NUM --owner $OWNER --title 'Search, discovery and navigation: Related content on every solution page:' --body 'Area: Search, discovery and navigation

**Related content on every solution page:** "Teach this", "Fact", "Myth" and "On the map" links. *Benchmark:* https://education.nationalgeographic.org/. *Pages:* all 142 solution pages. *Effort:* M. *Impact:* Medium.'
gh project item-create $NUM --owner $OWNER --title 'Performance and SEO: Add `defer` to site.js' --body 'Area: Performance and SEO

**Add `defer` to site.js** so it stops blocking rendering. *Benchmark:* https://www.apple.com/. *Pages:* all of them. *Effort:* S. *Impact:* Medium.'
gh project item-create $NUM --owner $OWNER --title 'Performance and SEO: Lighten Solutions.html' --body 'Area: Performance and SEO

**Lighten Solutions.html** (147 KB of HTML, 142 images). Paginate it or load the cards progressively. *Benchmark:* https://drawdown.org/solutions. *Pages:* Solutions. *Effort:* M. *Impact:* Medium.'
gh project item-create $NUM --owner $OWNER --title 'Performance and SEO: Richer structured data:' --body 'Area: Performance and SEO

**Richer structured data:** LearningResource or Course schema on the lesson and teacher pages (educationalLevel, inLanguage). *Benchmark:* https://www.khanacademy.org/khan-for-educators (URL verified, but its content is rendered by JavaScript and couldn'\''t be inspected). *Pages:* Teachers, Lesson_Builder, Amazing_Facts. *Effort:* S. *Impact:* Medium.'
gh project item-create $NUM --owner $OWNER --title 'Performance and SEO: Add a `<lastmod>` to every sitemap URL' --body 'Area: Performance and SEO

**Add a `<lastmod>` to every sitemap URL** so search engines see what'\''s new. *Pages:* sitemap.xml. *Effort:* S. *Impact:* Low–medium.'
gh project item-create $NUM --owner $OWNER --title 'Content and trust: Show "Sources checked on [date]"' --body 'Area: Content and trust

**Show "Sources checked on [date]"** on every solution and fact. *Benchmark:* https://ourworldindata.org/co2-and-greenhouse-gas-emissions. *Pages:* solution pages, Amazing_Facts, Myth_vs_Fact. *Effort:* M. *Impact:* Medium–high.'
gh project item-create $NUM --owner $OWNER --title 'Content and trust: Teacher and pilot proof:' --body 'Area: Content and trust

**Teacher and pilot proof:** publish real classroom stories only after collecting them. *Benchmark:* https://www.pbslearningmedia.org/. *Pages:* Teachers, About, Press. *Effort:* M. *Impact:* Medium.'
gh project item-create $NUM --owner $OWNER --title 'Education center (going beyond the benchmarks): Ready-made unit kits' --body 'Area: Education center (going beyond the benchmarks)

**Ready-made unit kits** (a 5-day unit per hub: slides, worksheet, quiz, answer key). *Benchmark:* https://www.pbslearningmedia.org/ (collections). *Pages:* Teachers, Lesson_Builder. *Effort:* L. *Impact:* High.'
gh project item-create $NUM --owner $OWNER --title 'Education center (going beyond the benchmarks): Live-data lessons:' --body 'Area: Education center (going beyond the benchmarks)

**Live-data lessons:** turn the launch tracker, space weather and map into "today'\''s data" class starters. No other benchmark I checked combines live launch feeds with solution lessons. *Benchmark:* https://climatekids.nasa.gov/. *Pages:* Artemis_II#launches, Space_Weather, World_Map, Lesson_Builder. *Effort:* M. *Impact:* High.'
gh project item-create $NUM --owner $OWNER --title 'Education center (going beyond the benchmarks): Quizzes and printable answer keys' --body 'Area: Education center (going beyond the benchmarks)

**Quizzes and printable answer keys** for Amazing Facts and Myth vs Fact. *Benchmark:* https://www.bbc.co.uk/bitesize. *Pages:* Amazing_Facts, Myth_vs_Fact. *Effort:* S–M. *Impact:* Medium–high.'
gh project item-create $NUM --owner $OWNER --title 'Education center (going beyond the benchmarks): Grade labels on every fact and tool' --body 'Area: Education center (going beyond the benchmarks)

**Grade labels on every fact and tool** (Teachers and Kids_Map currently show no grade text). *Benchmark:* https://education.nationalgeographic.org/. *Pages:* Teachers, Kids_Map, Amazing_Facts. *Effort:* S. *Impact:* Medium.'
gh project item-create $NUM --owner $OWNER --title 'Multilingual: Language-aware lessons:' --body 'Area: Multilingual

**Language-aware lessons:** let the Lesson Builder export bilingual handouts, a strength none of the English-only benchmarks I checked has. *Pages:* Lesson_Builder in all 5 languages. *Effort:* M. *Impact:* High.'
gh project item-create $NUM --owner $OWNER --title 'Multilingual: Native-speaker review' --body 'Area: Multilingual

**Native-speaker review**, especially Arabic RTL in the interactive tools. Translation quality and RTL layout weren'\''t verified. *Benchmark:* https://www.apple.com/ (the only benchmark homepage with hreflang). *Pages:* ar/ and fr/es/it versions of the interactive tools. *Effort:* M. *Impact:* Medium–high.'
gh project item-create $NUM --owner $OWNER --title 'Multilingual: Localize the share images and credits' --body 'Area: Multilingual

**Localize the share images and credits** (see Top 10 #7 and #8). *Effort:* S–M.'
gh project item-create $NUM --owner $OWNER --title 'Engagement: Weekly Brief signup at the end of every lesson and fact' --body 'Area: Engagement

**Weekly Brief signup at the end of every lesson and fact**, with a clear promise. *Benchmark:* https://www.worldwildlife.org/. *Pages:* solution pages, education pages. *Effort:* S. *Impact:* Medium.'
gh project item-create $NUM --owner $OWNER --title 'Engagement: One signature action' --body 'Area: Engagement

**One signature action**, e.g. "Adopt a solution" or "Run a cleanup lesson", with a classroom certificate. *Benchmark:* https://www.worldwildlife.org/. *Pages:* Ways_to_Help, Find_a_Cleanup, Teachers. *Effort:* M. *Impact:* Medium–high.'
gh project item-create $NUM --owner $OWNER --title 'Engagement: Follow-on-X prompts linking to @SISavingPlanets' --body 'Area: Engagement

**Follow-on-X prompts linking to @SISavingPlanets.** The X link wasn'\''t present on the homepage in my earlier crawl today; I didn'\''t re-check it this pass. *Pages:* footer, Rawanes_Mission_Log. *Effort:* S. *Impact:* Low–medium.'
echo "Roadmap: https://github.com/users/$OWNER/projects/$NUM"
