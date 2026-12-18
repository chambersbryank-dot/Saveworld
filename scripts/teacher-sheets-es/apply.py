"""Run from the repo root: python3 scripts/teacher-sheets-es/apply.py <Page> '<json list of Spanish keywords>'.
Build data/teacher-sheets/es/<Page>.json from the English Tes data and the Spanish strings file (one string per line,
in walk order). Dec 18, 2026."""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from strings import walk, put
EXT = {   # English extension text for the sheets whose English Tes edition predates rule E21 (url from the Arabic edition)
 'Webb_2024_YR4': {'notes': "Optional, after the exit task: students browse NASA's free list of citizen science projects and pick one about space that is open to anyone online, such as classifying galaxies. Ask: what can people do that a telescope's computer cannot?",
                   'line': 'NASA Science: Citizen Science, a free list of NASA projects anyone can join. For the optional extension in the lesson plan.', 'url': 'https://science.nasa.gov/citizen-science/'},
 'Coral_Reef_Watch': {'notes': "Optional, after the exit task: students open NOAA Coral Reef Watch's free 5 km heat-stress maps and find the current alert level for one reef region. Ask: how many weeks of heat stress does the map show there, and what would that mean for the corals?",
                      'line': 'NOAA Coral Reef Watch 5 km daily heat-stress products, free maps with no account needed. For the optional extension in the lesson plan.', 'url': 'https://coralreefwatch.noaa.gov/product/5km/'},
 'Sargassum_Watch': {'notes': "Optional, after the exit task: students open the University of South Florida's Sargassum Watch System page and look at a recent map or bulletin of sargassum in the Atlantic. Ask: what does the map show, and what can it not tell you about tomorrow's beaches?",
                     'line': 'University of South Florida Sargassum Watch System, with free sargassum maps and bulletins. For the optional extension in the lesson plan.', 'url': 'https://optics.marine.usf.edu/projects/saws.html'},
}
def prepare(page):
    import importlib.util   # the approved English Tes text: English data with the Tes overrides applied
    spec = importlib.util.spec_from_file_location('tsp', 'scripts/teacher-sheet-v2-pdf.py'); P = importlib.util.module_from_spec(spec); spec.loader.exec_module(P)
    d, _ = P.tes_data(page + '.html', json.load(open(f'data/teacher-sheets/en/{page}.json', encoding='utf8')))
    if 'student_pages' in d:
        for k in ('tasks', 'answers', 'data_table', 'tasks_intro'): d.pop(k, None)
    d.pop('review', None)                      # the Spanish edition has not been reviewed by a person yet
    if 'extension' not in d: d['extension'] = dict(EXT[page])
    d['extension_required'] = True
    return d
def num_it(s):   # numbers-only cells: 4,320 × 2,041 -> 4.320 × 2.041; 4.5 -> 4,5
    return re.sub(r'\d[\d,]*\.?\d*', lambda m: m.group(0).replace(',', '\u0000').replace('.', ',').replace('\u0000', '.'), s)
if __name__ == '__main__':
    page, keywords = sys.argv[1], json.loads(sys.argv[2])
    d = prepare(page)
    items = list(walk(d))
    it = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), f'{page}.es.txt'), encoding='utf8').read().rstrip('\n').split('\n')
    if len(it) != len(items): raise SystemExit(f'{page}: {len(it)} Spanish lines for {len(items)} strings')
    for (p, en), t in zip(items, it): put(d, p, t)
    # numbers-only strings the walk skipped
    def fix(o):
        if isinstance(o, dict): return {k: (v if k in ('src', 'url', 'page', 'slug', 'license_url', 'version') else fix(v)) for k, v in o.items()}
        if isinstance(o, list): return [fix(v) for v in o]
        if isinstance(o, str) and re.fullmatch(r'[\d\s,.×÷=+\-−–()°%]+', o) and re.search(r'\d,\d{3}|\d\.\d', o): return num_it(o)
        return o
    d = fix(d)
    SLUG = {'Webb_2024_YR4': 'james-webb-telescope-infrared-asteroid-lesson', 'Coral_Reef_Watch': 'coral-reef-watch-satellite-heat-stress-lesson',
            'Sargassum_Watch': 'sargassum-seaweed-belt-satellite-tracking-lesson', 'Copernicus_Marine': 'copernicus-marine-ocean-forecast-grid-lesson'}
    d['lang'] = 'es'; d['slug'] = SLUG[page] + '-es'
    d['site_links'] = [[t, 'es/' + u] for t, u, *_ in d['site_links']]
    d['keywords'] = keywords
    if not d.get('endorse_note'):   # the English sheet used the builder's English default
        d['endorse_note'] = 'Esta ficha no ha sido revisada ni respaldada por la NOAA, la NASA ni las organizaciones NGSS y Common Core.'
    js = json.dumps(d, ensure_ascii=False)   # labelled figures: the Spanish drawings (scripts/teacher-sheet-figs-es.py)
    for f in ('fig-pixels.png', 'fig-hotspot-weeks.png', 'fig-brightbig.png', 'fig-mirrors.png', 'fig-tape-blank.png', 'fig-tape-answer.png'):
        js = js.replace(f'/{page}/{f}', f'/{page}/es/{f}')
    d = json.loads(js)
    # The Spanish rock-model caption is longer than the English one. The figure is wider (scripts/teacher-sheet-figs-es.py)
    # and the sheet shows it a little larger so the caption keeps the same size on the page and is not clipped.
    if page == 'Webb_2024_YR4':
        for sp in d.get('student_pages', []):
            for b in sp.get('blocks', []):
                fig = b.get('fig') or {}
                if str(fig.get('src', '')).endswith('fig-brightbig.png'): fig['w'] = 67
    # Spanish layout trims (same as the Italian edition) (Dec 18, 2026): Webb's prep line about calculators repeats the Materials row; dropped so the
    # optional extension stays on the plan page instead of spilling onto a page of its own.
    if page == 'Webb_2024_YR4': d['prep'] = [p for p in d['prep'] if not p.startswith('Comprobad que cada alumno')]
    # Coral: the prep line pointing to the live heat-stress map repeats the optional extension (rule E21), so it is dropped.
    if page == 'Coral_Reef_Watch': d['prep'] = [p for p in d['prep'] if not p.startswith('Opcional: abrid el mapa')]
    out = f'data/teacher-sheets/es/{page}.json'
    import os; os.makedirs(os.path.dirname(out), exist_ok=True)
    json.dump(d, open(out, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print('wrote', out, len(items), 'strings')
