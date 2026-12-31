// Build assets/data/solutions.json from sitemap-en.xml + per-page <meta name="sp:..."> tags.
// sitemap.xml is a sitemap index (PR #206); page URLs are in sitemap-en.xml.
// Run via: node build-search-index.js   (it calls this file), or directly: node build-stats.js
//
// Per-page metadata (in <head>):
//   <meta name="sp:category" content="ocean|lakes|rivers|forests|space|planetary-defense|space-weather|earth-observation|project-r">
//   <meta name="sp:type" content="hub|solution">
//   <meta name="sp:added" content="YYYY-MM-DD">   (optional) release batch date; newest batch within 7 days = New this week
//   <meta name="sp:classification" content="natural|corporate|agency|nonprofit">   (solutions)
//   <meta name="sp:status" content="active|horizon">   horizon = no confirmed contract/funding yet
//   <meta name="sp:item" content="name|classification|status">   a solution presented as a section of a hub; repeatable
//   <meta name="sp:stat" content="label|value|unit|kind|sourceUrl">   kind = impact (summable) or fact; repeatable
// Upcoming missions are read from [data-mission] elements (data-launch / data-arrival in the future).
// Horizon pages are counted separately and their impact numbers are never summed.
const fs = require('fs');
const decodeEnt = s => s.replace(/&quot;/g,'"').replace(/&#0?39;|&#x27;|&apos;/g,"'").replace(/&lt;/g,'<').replace(/&gt;/g,'>').replace(/&nbsp;/g,' ').replace(/&amp;/g,'&');
const path = require('path');
const { readEnglishSitemap } = require('./scripts/sitemap-pages.js');

const CATEGORIES = { ocean: 'Ocean', lakes: 'Lakes', rivers: 'Rivers', forests: 'Forests', space: 'Space',
  'planetary-defense': 'Planetary Defense', 'polar': 'Polar', 'space-weather': 'Space Weather & Shields',
  'earth-observation': 'Earth Observation', 'project-r': 'Project Rawane' };
const SKIP = ['Solutions.html', 'Search.html', '404.html', 'Project-R.html', 'index.html', 'About.html', 'Contact.html', 'Amazing_Facts.html', 'Ways_to_Help.html', 'Press.html', 'Myth_vs_Fact.html', 'Rawanes_Mission_Log.html', 'Community.html', 'Find_a_Cleanup.html'];
// Pages another worker owns and that cannot carry tags yet. Remove an entry once the page has its own sp: tags.
const FALLBACK = {
  'CO2M.html': { category: 'earth-observation', type: 'solution', classification: 'agency', status: 'active' },
  'Mission_Blue_Hope_Spots.html': { category: 'ocean', type: 'solution', classification: 'nonprofit', status: 'active' }
};
// Oct 14: common sp:category spellings mapped to the canonical keys (Coral_Gardeners/Project_Seagrass used "oceans" and were silently skipped).
const CATEGORY_ALIASES = { oceans: 'ocean', lake: 'lakes', river: 'rivers', forest: 'forests', deforestation: 'forests', 'earth_observation': 'earth-observation', 'planetary_defense': 'planetary-defense', 'space_weather': 'space-weather', 'project-rawane': 'project-r' };


// ---- Project R nav dropdown (single source: solutions.json "projectRMenu") ----
// Hubs shown, in order. Items come from elements on each hub page carrying
//   id="anchor" data-menu-item="Name|active|horizon"   (attribute order: id first)
// and are listed alphabetically. The HTML is written into every page between
// <!-- PROJECT-R-MENU:START --> and <!-- PROJECT-R-MENU:END -->.
const PROJECT_R_HUBS = [['Planetary_Defense.html', 'Planetary Defense'], ['Space_Disposal.html', 'Space Disposal'], ['Space_Weather.html', 'Space Weather & Shields']]; // alphabetical by hub name
const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/"/g, '&quot;');
function buildProjectRMenu(warnings) {
  return PROJECT_R_HUBS.filter(([f]) => fs.existsSync(f)).map(([file, name]) => {
    const html = fs.readFileSync(file, 'utf8');
    const items = [...html.matchAll(/id="([^"]+)" data-menu-item="([^"|]+)\|(active|horizon)"/g)]
      .map(m => ({ name: m[2].replace(/&amp;/g, '&'), anchor: m[1], href: `${file}#${m[1]}`, status: m[3] }))
      .sort((a, b) => a.name.localeCompare(b.name, 'en', { sensitivity: 'base' }));
    if (!items.length) warnings.push(`${file}: no data-menu-item entries for the Project R menu`);
    return { hub: name, href: file, items };
  });
}
function menuHtml(menu) {
  const groups = menu.map(g => `<li class="menu-group"><a class="menu-hub" href="${g.href}">${esc(g.hub)}</a><ul>` +
    g.items.map(i => `<li><a href="${i.href}">${esc(i.name)}${i.status === 'horizon' ? ' <span class="menu-tag" aria-hidden="true">horizon</span><span class="visually-hidden">, on the horizon</span>' : ''}</a></li>`).join('') + '</ul></li>').join('');
  // Project Rawane is a plain top-nav link (no dropdown); menu data still recorded in solutions.json.
  return '<li><a href="Project-Rawane.html">Project Rawane</a></li>';
}
// Language switcher (EN · FR · ES · العربية), appended inside the PROJECT-R-MENU block of every English page so it
// survives regeneration. Links to the translated page when fr/<page> etc. exists, else that language's Project Rawane.
// Translated pages get their own switcher from scripts/i18n-build.py.
const I18N_LANGS = [['fr', 'FR', 'Français'], ['es', 'ES', 'Español'], ['ar', 'العربية', 'العربية'], ['it', 'IT', 'Italiano']];
function langSwitch(f) {
  return '<li class="lang-switch" aria-label="Language"><a href="' + f + '" hreflang="en" lang="en" aria-current="true" title="English">EN</a>' +
    I18N_LANGS.map(([l, label, name]) => '<span aria-hidden="true"> · </span><a href="' + l + '/' + (fs.existsSync(l + '/' + f) ? f : 'Project-Rawane.html') +
      '" hreflang="' + l + '" lang="' + l + '" title="' + name + '">' + label + '</a>').join('') + '</li>';
}
function writeProjectRMenu(menu) {
  const html = menuHtml(menu); let n = 0;
  const re = /<!-- PROJECT-R-MENU:START -->[\s\S]*?<!-- PROJECT-R-MENU:END -->/;
  fs.readdirSync('.').filter(f => f.endsWith('.html') && !/^(?:google|yandex_)[0-9a-f]+.html$/.test(f)).forEach(f => {
    const src = fs.readFileSync(f, 'utf8'); if (!re.test(src)) return;
    const next = src.replace(re, `<!-- PROJECT-R-MENU:START -->${html}${langSwitch(f)}<!-- PROJECT-R-MENU:END -->`);
    if (next !== src) { fs.writeFileSync(f, next); n++; }
  });
  return n;
}

// ---- Solutions nav dropdown (every hub + every solution page, alphabetical within hub) ----
// Items = <h3><a href="Page.html">Name</a> card titles on each hub page. Written into every page
// between <!-- SOLUTIONS-MENU:START --> and <!-- SOLUTIONS-MENU:END -->.
const SOLUTIONS_HUBS = [['Earth_Observation.html', 'Earth Observation'], ['Deforestation.html', 'Forests'], ['Lakes.html', 'Lakes'], ['Oceans.html', 'Ocean'], ['Planetary_Defense.html', 'Planetary Defense'], ['Polar.html', 'Polar'], ['Rivers.html', 'Rivers'], ['Space.html', 'Space'], ['Space_Disposal.html', 'Space Disposal'], ['Space_Weather.html', 'Space Weather'], ['Project-Rawane.html', 'Project Rawane']];
// Display order: Project Rawane first, then hubs alphabetically (Rawane is computed last so it only lists pages not under another hub).
// Project Rawane lists only pages not already under another hub (e.g. Voyages Outward).
function buildSolutionsMenu() {
  const listed = new Set();
  return SOLUTIONS_HUBS.filter(([f]) => fs.existsSync(f)).map(([file, name]) => {
    const html = fs.readFileSync(file, 'utf8'), seen = new Set(file === 'Project-Rawane.html' ? listed : []);
    const items = [...html.matchAll(/<h3><a href="([A-Za-z0-9_.-]+\.html)">([^<]+)<\/a>/g)]
      .filter(m => m[1] !== file && !seen.has(m[1]) && seen.add(m[1]) && listed.add(m[1]))
      .map(m => ({ href: m[1], name: m[2].replace(/^(Saving Moons|Natural Debris Solution): /, '').replace(/&amp;/g, '&').replace(/&#x27;|&#39;/g, "'") }))
      .sort((a, b) => a.name.localeCompare(b.name, 'en', { sensitivity: 'base' }));
    return { hub: name, href: file, items };
  }).sort((a, b) => (b.href === 'Project-Rawane.html') - (a.href === 'Project-Rawane.html'));
}
function writeSolutionsMenu(menu) {
  // Groups are packed in order into 4 balanced columns (li.menu-col) so the desktop panel can scroll vertically.
  const group = g => `<li class="menu-group"><a class="menu-hub" href="${g.href}">${esc(g.hub)}</a><ul>` +
    g.items.map(i => `<li><a href="${i.href}">${esc(i.name).replace(/'/g, '&#x27;')}</a></li>`).join('') + '</ul></li>';
  const COLS = 4, total = menu.reduce((n, g) => n + g.items.length + 1.5, 0), cols = [[]];
  let acc = 0;
  menu.forEach(g => { const w = g.items.length + 1.5; if (acc > 0 && acc + w / 2 > total / COLS * cols.length && cols.length < COLS) cols.push([]); cols[cols.length - 1].push(g); acc += w; });
  const html = cols.map(c => `<li class="menu-col"><ul>${c.map(group).join('')}</ul></li>`).join('');
  const re = /<!-- SOLUTIONS-MENU:START -->[\s\S]*?<!-- SOLUTIONS-MENU:END -->/; let n = 0;
  fs.readdirSync('.').filter(f => f.endsWith('.html') && !/^(?:google|yandex_)[0-9a-f]+.html$/.test(f)).forEach(f => {
    const src = fs.readFileSync(f, 'utf8'); if (!re.test(src)) return;
    const next = src.replace(re, `<!-- SOLUTIONS-MENU:START -->${html}<!-- SOLUTIONS-MENU:END -->`);
    if (next !== src) { fs.writeFileSync(f, next); n++; }
  });
  return n;
}

function build() {
  const sitemap = readEnglishSitemap();
  const files = [...sitemap.matchAll(/<loc>([^<]+)<\/loc>/g)].filter(m => !/\/(fr|es|ar|it|he)\//.test(m[1])) // translations (i18n) are not re-collected
   .map(m => path.basename(m[1].trim()))
    .filter(f => f.endsWith('.html') && !/^(?:google|yandex_)[0-9a-f]+.html$/.test(f) && !SKIP.includes(f) && fs.existsSync(f));
  const now = Date.now();
  const warnings = [];
  const pages = [];
  for (const file of files) {
    const html = fs.readFileSync(file, 'utf8');
    const metas = {};
    for (const m of html.matchAll(/<meta name="sp:([a-z]+)" content="([^"]*)">/g)) (metas[m[1]] = metas[m[1]] || []).push(m[2].replace(/&#x27;|&#39;/g, "'").replace(/&amp;/g, '&').replace(/&quot;/g, '"'));
    const one = k => (metas[k] || [])[0];
    let meta = { category: one('category'), type: one('type'), classification: one('classification'), status: one('status') || 'active' };
    if (meta.category && CATEGORY_ALIASES[meta.category]) { warnings.push(`${file}: sp:category "${meta.category}" normalized to "${CATEGORY_ALIASES[meta.category]}"`); meta.category = CATEGORY_ALIASES[meta.category]; }
    if (!meta.category && FALLBACK[file]) { meta = Object.assign({}, FALLBACK[file]); warnings.push(`${file}: no sp: tags, using FALLBACK in build-stats.js`); }
    if (!meta.category || !CATEGORIES[meta.category]) { warnings.push(`${file}: missing or unknown sp:category, skipped`); continue; }
    if (!meta.type) warnings.push(`${file}: missing sp:type`);
    if (meta.type === 'solution' && !meta.classification) warnings.push(`${file}: missing sp:classification`);
    const title = decodeEnt(((html.match(/<h1[^>]*>(.*?)<\/h1>/s) || [])[1] || file).replace(/<[^>]+>/g, '').trim());
    const stats = (metas.stat || []).map(s => { const [label, value, unit, kind, sourceUrl] = s.split('|'); return { label, value: isNaN(+value) ? value : +value, unit, kind, sourceUrl }; });
    stats.forEach(s => { if (!/^https?:\/\//.test(s.sourceUrl || '')) warnings.push(`${file}: stat "${s.label}" has no source URL`); });
    const missions = [];
    for (const m of html.matchAll(/<[^>]*data-mission="([^"]+)"[^>]*>/g)) {
      const tag = m[0];
      const get = a => (tag.match(new RegExp(a + '="([^"]+)"')) || [])[1];
      const dates = [['launch', get('data-launch')], ['arrival', get('data-arrival')]].filter(d => d[1]);
      const next = dates.find(d => new Date(d[1]).getTime() > now);
      missions.push({ name: m[1], upcoming: !!next || !dates.length && /no earlier|NET|launch/i.test(get('data-status') || ''), next: next ? { event: next[0], date: next[1] } : null });
    }
    // Oct 15: one entry per page (no duplicates). Hub sections that present a sub-solution/mission
    // (<meta name="sp:item" content="name|classification|status">) are listed under that page's "sections",
    // so the solution count counts pages (matching the Solutions directory), not sections.
    const sections = (metas.item || []).map(it => { const [name, classification, status] = it.split('|');
      return { title: decodeEnt(name), classification, status: status || 'active' }; });
    const entry = Object.assign({ url: file, title }, meta, { stats, missions });
    if (sections.length) entry.sections = sections;
    // Oct 15: release batch date (<meta name="sp:added" content="YYYY-MM-DD">) drives the New this week strip + Changelog (scripts/build-new.py)
    if (/^\d{4}-\d{2}-\d{2}$/.test(one('added') || '')) entry.added = one('added');
    if (!pages.some(p => p.url === file)) pages.push(entry);
  }
  function agg(list) {
    const sol = list.filter(p => p.type === 'solution');
    const active = sol.filter(p => p.status !== 'horizon');
    const by = {};
    active.forEach(p => { by[p.classification] = (by[p.classification] || 0) + 1; });
    const impact = {};
    active.forEach(p => p.stats.filter(s => s.kind === 'impact' && typeof s.value === 'number').forEach(s => {
      const k = s.unit; impact[k] = impact[k] || { unit: k, total: 0, pages: [] }; impact[k].total += s.value; impact[k].pages.push(p.url);
    }));
    return { solutions: active.length, horizon: sol.length - active.length, hubs: list.filter(p => p.type === 'hub').length,
      byClassification: by, upcomingMissions: list.reduce((n, p) => n + p.missions.filter(m => m.upcoming).length, 0),
      impactTotals: Object.values(impact) };
  }
  const categories = {};
  // Oct 24 (founder-approved): category totals must add up to the headline count, so each category's "solutions" counts every
  // solution page in it, horizon ones included (LignoSat in Project Rawane, PRELUDE in Space). "horizon" still says how many
  // of those are on the horizon (their label stays); horizonIncluded marks that they are inside "solutions", not on top of it.
  Object.keys(CATEGORIES).forEach(c => { const l = pages.filter(p => p.category === c); if (!l.length) return;
    const a = agg(l); a.solutions += a.horizon; a.horizonIncluded = true; categories[c] = Object.assign({ name: CATEGORIES[c] }, a); });
  const solutionsMenu = buildSolutionsMenu();
  const projectRMenu = PROJECT_R_HUBS.map(([f, name]) => { const g = solutionsMenu.find(x => x.href === f); return { hub: name, href: f, items: g ? g.items : [] }; });
  if (!projectRMenu.length) buildProjectRMenu(warnings);
  const site = Object.assign({ categories: Object.keys(categories).length }, agg(pages));
  // Oct 14: the canonical solution/hub count is the Solutions.html directory (one card per solution, one section per hub),
  // so newer pages without sp: tags are still counted. Tag-based totals are kept as taggedSolutions.
  if (fs.existsSync('Solutions.html')) {
    const dir = fs.readFileSync('Solutions.html', 'utf8');
    const cards = (dir.match(/<article class="card sol-card/g) || []).length, hubs = (dir.match(/<section class="card-band sol-hub"/g) || []).length;
    if (cards) { site.taggedSolutions = site.solutions + site.horizon; if (cards !== site.taggedSolutions) warnings.push(`Solutions.html has ${cards} cards but solutions.json has ${site.taggedSolutions} unique solution pages`); site.solutions = cards; site.horizon = 0;
      // Oct 17: the homepage breakdown must add up to the headline count, so it counts every tagged solution (horizon ones too) when the directory count is used.
      const byAll = {}; pages.filter(p => p.type === 'solution').forEach(p => { const k = p.classification || 'other'; byAll[k] = (byAll[k] || 0) + 1; });
      site.byClassification = byAll; const sum = Object.values(byAll).reduce((a, b) => a + b, 0);
      if (sum !== cards) warnings.push(`byClassification sums to ${sum} but Solutions.html has ${cards} cards`); }
    if (hubs) site.hubs = hubs;
  }
  const catSum = Object.values(categories).reduce((n, c) => n + c.solutions, 0);
  if (catSum !== site.solutions) warnings.push(`category totals sum to ${catSum} but the headline count is ${site.solutions}`);
  const out = { generated: new Date().toISOString(), projectRMenu, solutionsMenu, site, categories, pages };
  fs.mkdirSync('assets/data', { recursive: true });
  fs.writeFileSync('assets/data/solutions.json', JSON.stringify(out, null, 1) + '\n');
  console.log(`solutions.json: ${out.site.solutions} active solutions, ${out.site.horizon} on the horizon, ${out.site.hubs} hubs, ${out.site.upcomingMissions} upcoming missions, ${pages.length} pages.`);
  if (process.argv.includes('--data-only')) { warnings.length = 0; return out; }
  const menuPages = writeProjectRMenu(projectRMenu);
  console.log(`Project R menu: ${projectRMenu.reduce((n, g) => n + g.items.length, 0)} items in ${projectRMenu.length} hubs; ${menuPages} pages updated.`);
  const solPages = writeSolutionsMenu(solutionsMenu);
  console.log(`Solutions menu: ${solutionsMenu.reduce((n, g) => n + g.items.length, 0)} items in ${solutionsMenu.length} hubs; ${solPages} pages updated.`);
  warnings.forEach(w => console.warn('WARN ' + w));
  return out;
}
module.exports = build;
if (require.main === module) build();
