#!/usr/bin/env python3
"""Sustainable Aviation (AERO 470): English Template+ content on the approved Calc I design (dispatch board #871, Dec 28 2026).

    NODE_PATH=<folder with katex> python3 scripts/courses/sustain_plus/build.py

Input = Sustainable_Aviation.html at BASE, read from git, so a rerun gives the same result. Writes the English page, its ten
quiz/flashcard banks and its formula file. Model: Avionics (avionics_plus/build.py). sync() carries every correction in
sustain.py onto the page. The other five languages are untouched until the English is approved.
Then run: python3 scripts/build-critical.py --only Sustainable_Aviation.html, and scripts/courses/sustain_plus/checks.py

Film facts (read Dec 28 2026): titles and channels from YouTube's oEmbed service; years from the ages that the search results gave, or
from the course on NPTEL. No lengths were read, so none is shown.
"""
import html
import importlib.util
import json
import random
import re
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import urlparse

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path[:0] = [str(ROOT / 'scripts'), str(ROOT / 'scripts' / 'courses')]
import tplus  # noqa: E402
from sustain_plus.units_1_5 import U as UA  # noqa: E402
from sustain_plus.units_6_10 import U as UB  # noqa: E402
from glossary_dl import glossary_dl, regroup  # noqa: E402
from kx_external import externalize  # noqa: E402
import thermo_plus.wrapup as W  # noqa: E402

PAGE, CID = 'Sustainable_Aviation.html', 'sustain'
BASE = 'ecbe532e332aad71d4f0ad9ae97007ea8b9f68bf'   # origin/main, Dec 28 2026 (after #938)
UNITS = {**UA, **UB}
E, FN, T = tplus.E, tplus.FN, tplus.T
CC = W.CC

# ---------------------------------------------------------------- films
JP = ('Jet Aircraft Propulsion (2015), IIT Bombay / NPTEL', 'Roy, B., & Pradeep, A. M.', 'https://nptel.ac.in/courses/101101002')
HE = ('Hydrogen Energy: Production, Storage, Transportation and Safety (2022), IIT Bombay / NPTEL', 'Sharma, P.', 'https://nptel.ac.in/courses/103101215')
NPTEL = {c[0]: c for c in (JP, HE)}
INST = lambda course: re.search(r'IIT \w+', course[0])[0]  # noqa: E731
FILMS = {
    'duiYdTJ3qlg': ('How Aircraft Emissions Impact Climate and Air Quality | Microsoft Academic Research Exchange', 'Microsoft Learn', '2026', None),
    'DrCX_mawAmk': ('How to calculate your carbon footprint from flying', 'Nick Breeze ClimateGenn', '2016', None),
    'Wqh_ihyKpQY': ('Brace Yourself for TTBW Low-Speed, High-Lift Ground Effects Testing', 'NASA Video', '2022', None),
    'uZ-76AytLMI': ('Mod-01 Lec-05 Turbofan, Turbo-prop and Turboshaft engines', JP[0], '2015', None),
    'gClhGPIXdVE': ('Turning Plants, Fats and Farm Waste into Jet fuel', 'CSIRO', '2024', None),
    'IvNUglZL3d4': ('Launchpad: Contrails', 'NASA eClips - ARCHIVE', '2009', None),
    'CkBhPWFM1uk': ('Physics, Engineering Design and the X-57 Maxwell Electric Airplane', 'NASA Video', '2018', None),
    'NPe2G8AU_LI': ('Lecture 43: Liquid State Hydrogen Storage', HE[0], '2022', None),
    'iDea0NmHgmI': ('FAA Noise Policy Review - Aviation Noise Basics - Noise Metrics Part 1', 'Federal Aviation Administration', '2023', None),
    'GHsrGC6ZvwA': ('Expanding NASA Aeronautics Research for Sustainable Aviation', 'NASA Video', '2023', None),
}
who = lambda fid: NPTEL[FILMS[fid][1]][1] if FILMS[fid][1] in NPTEL else FILMS[fid][1]  # noqa: E731
EXACT = {}   # only ages were shown, not exact days
SAME = lambda s: {k: s for k in W.LANGS}  # noqa: E731  English pass: the other languages come with the translation
UNIT_FILMS = {
    1: [('duiYdTJ3qlg', 'Ling Lim of Manchester Metropolitan University explains how aircraft emissions affect the climate and the air we breathe.')],
    2: [('DrCX_mawAmk', 'Hugh Hunt of Cambridge University works out the carbon footprint of a flight, one step at a time.')],
    3: [('Wqh_ihyKpQY', 'NASA tests a model of a long, thin wing held up by a truss, in the conditions of takeoff and landing.')],
    4: [('uZ-76AytLMI', 'How turbofans, turboprops and turboshafts work, in a class from IIT Bombay. Full length; watch it after the worked examples.')],
    5: [('gClhGPIXdVE', 'CSIRO, Australia’s national science agency, on making jet fuel from plants, fats and farm waste.')],
    6: [('IvNUglZL3d4', 'A short NASA film on what contrails are and why scientists study them.')],
    7: [('CkBhPWFM1uk', 'NASA on the physics and design choices behind the X-57. The project ended in 2023 without a flight, but its lessons on batteries and motors are public.')],
    8: [('NPe2G8AU_LI', 'How hydrogen is stored as a very cold liquid, in a class from IIT Bombay. Full length; watch it after the worked examples.')],
    9: [('iDea0NmHgmI', 'The Federal Aviation Administration explains how aircraft noise is measured.')],
    10: [('GHsrGC6ZvwA', 'NASA on the research it is doing toward cleaner aircraft.')],
}
# companion lectures on YouTube, text and a source number only: (title as published, channel, year, channel, page, place)
_Y = lambda t, c, y, k: (t, c, y, c, f'https://www.youtube.com/watch?v={k}', 'YouTube')  # noqa: E731
MORE = {
    3: _Y('Range of Jet Airplane, Aerospace Engineering Lecture 42', 'Dr Ganguli', '2024', '2aNPjjSKQvE'),
    5: _Y('ACT-SAF Series #5 - Fuel conversion processes', 'ICAO Environment', '2024', '2OT9MdiJEYQ'),
    7: _Y('NASA’s X-57: Learn How Electric is the Shape of Things to Come', 'Smithsonian National Air and Space Museum', '2017', '6FYn6O5t1L4'),
    8: _Y('RAeS Lecture: Hydrogen Electric Power as a Solution for Green Aviation', 'Royal Aeronautical Society', '2025', 'kdScLHzjOIc'),
    9: _Y('Lecture 21- Understanding Emissions of Airports', 'IIT Roorkee July 2018', '2023', 'mhm4HPFwOPs'),
    10: _Y('Panel - Decarbonizing Aviation', 'MIT Energy Conference 2020', '2020', 'IqYJVsQLFLo'),
}

# ---------------------------------------------------------------- refresher: approved panels plus the earlier courses
REFRESH = {1: ['tk-units', 'tk-prop'], 2: ['tk-units', 'tk-prop'], 3: ['tk-explog', 'tk-prop'], 4: ['tk-prop', 'tk-units'], 5: ['tk-prop', 'tk-units'],
           6: ['tk-prop', 'tk-units'], 7: ['tk-units', 'tk-prop'], 8: ['tk-units', 'tk-prop'], 9: ['tk-explog', 'tk-units'], 10: ['tk-explog', 'tk-prop']}
AP, PR, TH, HT, GC = ('Aircraft Performance', 'Aircraft_Performance.html'), ('Propulsion', 'Propulsion.html'), ('Thermodynamics', 'Thermodynamics.html'), ('Heat Transfer', 'Heat_Transfer.html'), ('Intro to Aerospace Engineering', 'Intro_to_Aerospace_Engineering.html')
EARLIER = {1: [(PR, 6), (GC, 10)], 2: [(AP, 6), (GC, 5)], 3: [(AP, 6), (AP, 2)], 4: [(PR, 1), (PR, 5)], 5: [(PR, 6), (PR, 10)], 6: [(HT, 10), (GC, 2)], 7: [(AP, 10), (PR, 10)],
           8: [(PR, 10), (TH, 2)], 9: [(PR, 13), (AP, 7)], 10: [(AP, 10), (PR, 10)]}
TOOLKIT = {'id': 'sustain-toolkit', 'title': SAME('Sustainable Aviation Toolkit'),
           'intro': SAME('Short refreshers on the units, scaling and logarithms that Sustainable Aviation uses every week, with worked examples and practice you can check on this page. They add to the textbooks and do not replace them: each one names the section to read.')}

# ---------------------------------------------------------------- sources: url -> (author, year, title)
PHET, OCW = 'PhET Interactive Simulations, University of Colorado Boulder', 'MIT OpenCourseWare'
OPEN, BOOK = {}, None   # no OpenStax reading in the units; the toolkit names its own
NASA = 'National Aeronautics and Space Administration'
EIA, AFDC, SFNP = 'https://www.eia.gov/environment/emissions/co2_vol_mass.php', 'https://afdc.energy.gov/fuels/sustainable-aviation-fuel', 'https://www.nasa.gov/aeronautics/sustainable-flight-national-partnership/'
DLR, TTBW = 'https://www.nasa.gov/news-release/nasa-dlr-study-finds-sustainable-aviation-fuel-can-reduce-contrails/', 'https://www.nasa.gov/image-article/nasa-boeing-advance-truss-braced-wing-research-in-test/'
HYB, LEAD = 'https://www.nasa.gov/directorates/rtmd/nasa-ge-hybrid-electric-flight/', 'https://www.epa.gov/regulations-emissions-vehicles-and-engines/regulations-lead-emissions-aircraft'
WEB = {
    EIA: ('U.S. Energy Information Administration', '2024, September 18', 'Carbon dioxide emissions coefficients by fuel'),
    AFDC: ('U.S. Department of Energy, Alternative Fuels Data Center', 'n.d.', 'Sustainable aviation fuel'),
    SFNP: (NASA, '2025, February 6', 'Sustainable Flight National Partnership'),
    'https://www.nasa.gov/aeronautics/nasa-boeing-new-thin-wing-aircraft/': (NASA, '2025, April 24', 'NASA, Boeing consider new thin-wing aircraft research focus'),
    TTBW: (NASA, '2026, April 29', 'NASA, Boeing advance truss-braced wing research in test'),
    DLR: (NASA, '2021, June 17', 'NASA-DLR study finds sustainable aviation fuel can reduce contrails'),
    HYB: (NASA, '2026, July 20', 'NASA, GE Aerospace work enables hybrid-electric flight demonstration'),
    LEAD: ('U.S. Environmental Protection Agency', '2026, May 8', 'Regulations for lead emissions from aircraft'),
    'https://www.easa.europa.eu/en/domains/environment/icao-carbon-offsetting-and-reduction-scheme-international-aviation-corsia': ('European Union Aviation Safety Agency', 'n.d.', 'ICAO Carbon Offsetting and Reduction Scheme for International Aviation (CORSIA)'),
    'https://physics.nist.gov/cgi-bin/cuu/Value?gn': ('National Institute of Standards and Technology', 'n.d.', 'CODATA value: standard acceleration of gravity'),
    'https://www.osha.gov/walking-working-surfaces': ('Occupational Safety and Health Administration', 'n.d.', 'Walking-working surfaces'),
    'https://phet.colorado.edu/en/simulations/greenhouse-effect': (PHET, 'n.d.', 'Greenhouse effect'),
}
# the reading named with each unit's quiz answers, already used by that unit
_E, _S, _D = (EIA, 'EIA: Carbon dioxide emissions coefficients'), (SFNP, 'NASA: Sustainable Flight National Partnership'), (AFDC, 'DOE: Sustainable aviation fuel')
READ = {1: _E, 2: _S, 3: (TTBW, 'NASA: Truss-braced wing research'), 4: _S, 5: _D, 6: (DLR, 'NASA: SAF can reduce contrails'), 7: (HYB, 'NASA: Hybrid-electric flight demonstration'), 8: _S, 9: (LEAD, 'EPA: Lead emissions from aircraft'), 10: _S}


# ---------------------------------------------------------------- the page's own text follows scripts/courses/sustain.py
def sync(s):
    """Every string, table and formula that differs between sustain.py at BASE and sustain.py now, carried onto the page, so the source and
    the page cannot drift apart. Each old piece must be found exactly once in its section. New examples are added."""
    import sustain as new
    ns = {}
    exec(W.git('scripts/courses/sustain.py'), ns)
    spec = importlib.util.spec_from_file_location('tex_plain_mod', ROOT / 'scripts/tex-plain.py')
    tp = importlib.util.module_from_spec(spec); spec.loader.exec_module(tp)
    lis = lambda xs: ''.join(f'<li>{E(x)}</li>' for x in xs)  # noqa: E731
    text = lambda t: new.EQTEXT.get(t) or tp.tex_plain(t)  # noqa: E731
    fig = lambda t, c: f'<figure class="crs-eq"><div class="crs-math">{tplus.tex_slot(t)}</div><p class="crs-eqtext" dir="ltr">{E(text(t))}</p><figcaption>{E(c)}</figcaption></figure>'  # noqa: E731
    figs = lambda eqs: ''.join(fig(t, c) for t, c in eqs)  # noqa: E731
    head = lambda h: '<thead><tr>' + ''.join(f'<th scope="col">{E(x)}</th>' for x in h) + '</tr></thead>'  # noqa: E731
    rows = lambda t: head(t[0]) + '<tbody>' + ''.join('<tr>' + ''.join(f'<td>{E(c)}</td>' for c in r) + '</tr>' for r in t[1]) + '</tbody>'  # noqa: E731
    ext = lambda n, u: f'<a href="{E(u)}" rel="noopener">{E(n)}</a>'  # noqa: E731

    def section(start, end, f):
        nonlocal s
        a = s.index(start); b = s.index(end, a)
        s = s[:a] + f(s[a:b]) + s[b:]

    def swap(x, a, b, wrap='{}'):
        if a == b:
            return x
        a, b = wrap.format(a), wrap.format(b)
        assert x.count(a) == 1, (x.count(a), a[:140])
        return x.replace(a, b)

    def between(x, a, b, body):
        i = x.index(a) + len(a)
        return x[:i] + body + x[x.index(b, i):]

    for o, u in zip(ns['UNITS'], new.UNITS, strict=True):
        n, k = u['id'][1:], len(o['worked'])

        def unit(x):
            x = swap(x, lis(o['concepts']), lis(u['concepts']))
            x = between(x, '<h3>Key equations</h3>', '<h3>Worked examples', figs(u['eqs']))
            for p, q in zip(o['worked'], u['worked']):
                x = swap(x, E(p['q']), E(q['q']), '</strong> {}</p>')
                x = swap(x, lis(p['steps']), lis(q['steps']), '<ol>{}</ol>')
                x = swap(x, E(p['a']), E(q['a']), '</strong> {}</p>')
            more = ''.join(f'<div class="crs-card crs-worked"><p class="crs-q"><strong>Example {n}.{j}</strong> {E(q["q"])}</p><details><summary class="btn">Show the steps</summary>'
                           f'<ol>{lis(q["steps"])}</ol><p class="crs-ans"><strong>Answer:</strong> {E(q["a"])}</p></details></div>' for j, q in enumerate(u['worked'][k:], k + 1))
            x = swap(x, '<h3>Practice problems</h3>', more + '<h3>Practice problems</h3>')
            for p, q in zip(o['practice'], u['practice'], strict=True):
                x = swap(x, E(p[0]), E(q[0]), '<li><p>{}</p>')
                x = swap(x, E(p[1]), E(q[1]), '</summary><p>{}</p>')
            for p, q in zip(o['misc'], u['misc'], strict=True):
                x = swap(x, E(p[0]), E(q[0]), 'Myth:</span> {}</p>')
                x = swap(x, E(p[1]), E(q[1]), '</span> {}</p>')
            for p, q in zip(o['planet']['text'], u['planet']['text'], strict=True):
                x = swap(x, E(p), E(q), '<p>{}</p>')
            src = lambda v: ' · '.join(ext(*y) for y in v['planet']['src'])  # noqa: E731
            x = swap(x, src(o), src(u), '<p class="crs-src">Sources: {}</p>')
            for p, q in zip(o['res'], u['res'], strict=True):
                x = swap(x, f'{ext(*p[:2])}: {E(p[2])}', f'{ext(*q[:2])}: {E(q[2])}', '<li>{} Credit')
            return x
        assert all(o[k2] == u[k2] for k2 in ('title', 'weeks', 'summary', 'objectives')), o['id']
        section(f'<section class="crs-unit" id="{u["id"]}"', '</section></details>', unit)
    olds = ns['LABS']
    assert [L['id'][-1] for L in olds] == list('ABCDEF')
    for o, u in zip(olds, new.LABS, strict=True):
        def lab(x):
            x = swap(x, E(o['title']), E(u['title']), '<h3>{}</h3>')
            x = swap(x, E(o['goal']), E(u['goal']), '</strong> {}</p>')
            a = x.index('<figure class="crs-eq"'); b = x.index('</figure>', a) + 9
            x = x[:a] + fig(*u['eq']) + x[b:]
            x = swap(x, lis(o['steps']), lis(u['steps']), '<ol>{}</ol>')
            x = swap(x, rows(o['table']), rows(u['table']))
            x = swap(x, E(o['note']), E(u['note']), '<p class="crs-note">{}</p>')
            x = swap(x, lis(o['calc']), lis(u['calc']), '<ol>{}</ol>')
            x = swap(x, lis(o['home']), lis(u['home']), '<ul>{}</ul>')
            pl = lambda v: E(v['planet']) + ' ' + ' · '.join(ext(*y) for y in v['planet_src'])  # noqa: E731
            return swap(x, pl(o), pl(u), '</strong> {}</p>')
        assert all(o[k2] == u[k2] for k2 in ('week', 'safety', 'sims')), o['id']
        section(f'<div class="crs-card crs-lab" id="{u["id"]}"', '</section></details>' if u['id'] == olds[-1]['id'] else 'id="lab' + chr(ord(u['id'][-1]) + 1) + '"', lab)
    for (_, o), (_, u) in zip(ns['EXAMS'], new.EXAMS, strict=True):
        for p, q in zip(o, u, strict=True):
            # one exam item at a time: question, steps and answer change together
            pack = lambda v: f'<li><p>{E(v[0])}</p><details><summary class="btn">Show full solution</summary><ol>{lis(v[1])}</ol><p class="crs-ans"><strong>Answer:</strong> {E(v[2])}</p>'  # noqa: E731
            section('<section id="exam"', '</section>', lambda x, p=p, q=q: swap(x, pack(p), pack(q)))

    old_need, need = (' '.join(E(x) for x in v) for v in (ns['PREREQS'], new.PREREQS))
    s = swap(s, old_need, need, '<b>Prerequisites:</b> {}</p>')

    def sheet(x):
        x = between(x, '<div class="crs-fs">', '</div><h3>Constants</h3>', figs(new.FSHEET))
        return swap(x, rows((['Constant', 'Value'], ns['CONSTANTS'])), rows((['Constant', 'Value'], new.CONSTANTS)))
    section('<section id="formulas">', '</section>', sheet)
    for p, q in zip(ns['GLOSSARY'], new.GLOSSARY, strict=True):
        assert p[0] == q[0]
        section('<section id="glossary">', '</section>', lambda x, p=p, q=q: swap(x, E(p[1]), E(q[1]), '<dd>{}</dd>'))
    assert all(ns[k2] == getattr(new, k2) for k2 in ('TAGLINE', 'DESC', 'COURSE_PLANET', 'STUDY', 'LAB_GEAR', 'LAB_INTRO', 'RUBRIC', 'WEIGHTS'))
    return s


def one(pat, rep, s, n=1, flags=re.S):
    s, k = re.subn(pat, rep, s, flags=flags)
    assert k == n, (k, pat[:80])
    return s


def bib(author, year, title, url, kind=''):
    dot = '' if title.endswith('?') and not kind else '.'
    return f'<span class="crs-bib"><bdi lang="en" dir="ltr">{E(author)}{"" if author.endswith(".") else "."} ({year}). <i>{E(title)}</i>{kind}{dot} <a href="{E(url)}" rel="noopener">{E(url)}</a></bdi></span>'


def web_entry(url):
    if url in OPEN:   # OpenStax: authors, license and the access line, as on the other courses
        return W.FN.osx_entry(FN.T['en'], url, OPEN[url][0], 'Moebs, W., Ling, S. J., & Sanny, J.', OPEN[url][1], '2016')
    if BOOK and url == BOOK:
        return (f'{bib("Moebs, W., Ling, S. J., & Sanny, J.", "2016", "University physics volume 1", url, ". OpenStax")} <span class="crs-srcnote">License: <a href="{CC}" rel="noopener license"><bdi dir="ltr">CC BY-NC-SA 4.0</bdi></a>. '
                '<span lang="en" dir="ltr">Access for free at openstax.org.</span> The course textbook; linked, not reproduced here.</span>')
    a, y, t, *pub = WEB[url]
    if a == OCW:
        note = (f'License: <a href="{CC}" rel="noopener license"><bdi dir="ltr">CC BY-NC-SA 4.0</bdi></a> · <a href="{W.AW.OCW_TERMS}" rel="noopener">Terms of use</a>. '
                'Linked for free study only; Saving Planets is not affiliated with or endorsed by MIT.')
    else:
        note = 'Linked reference; not reproduced here. Listing a source is not an endorsement.'
    return f'{bib(a, y, t, url, *pub)} <span class="crs-srcnote">{note}</span>'


def nptel_note(course):
    name, _, url = NPTEL[course]
    if url.endswith('.pdf'):   # this course's own page names no license
        return (f'From <bdi lang="en" dir="ltr">{E(name)}</bdi> (<a href="{url}" rel="noopener">course outline</a>). '
                'Linked for free study only; Saving Planets is not affiliated with or endorsed by NPTEL or ' + INST(NPTEL[course]) + '.')
    return (f'From <bdi lang="en" dir="ltr">{E(name)}</bdi>. License, as stated on the course page: <a href="{url}" rel="noopener license"><bdi dir="ltr">CC BY-NC-SA</bdi></a>. '
            'Linked for free study only; Saving Planets is not affiliated with or endorsed by NPTEL or ' + INST(NPTEL[course]) + '.')


def nasa_note(series):
    if 'NASA' in series:
        return f'Published by <bdi lang="en" dir="ltr">{E(series)}</bdi>. Linked for free study only; NASA does not endorse Saving Planets.'
    if series.startswith('Federal'):
        return f'Published by the <bdi lang="en" dir="ltr">{E(series)}</bdi>. Linked for free study only; the FAA does not endorse Saving Planets.'
    return f'Published on the YouTube channel <bdi lang="en" dir="ltr">{E(series)}</bdi>. Linked for free study only; its makers do not endorse Saving Planets.'


note_of = lambda series: nptel_note(series) if series in NPTEL else nasa_note(series)  # noqa: E731


def film_entry(lang, fid):
    title, series, when, _ = FILMS[fid]
    place = f'NPTEL, {INST(NPTEL[series])}. ' if series in NPTEL else ''
    return f'{bib(who(fid), when, title, f"https://www.youtube.com/watch?v={fid}", f" [Video]. {place}YouTube")} <span class="crs-srcnote">{note_of(series)}</span>'


def lesson_entry(title, author, year, series, url, place):
    return f'{bib(author, year, title, url, f" [Video]. {place}")} <span class="crs-srcnote">{note_of(series)}</span>'


# ---------------------------------------------------------------- the shared helpers, given this course's data
W.FILMS = {k: v[:3] for k, v in FILMS.items()}
W.UNIT_FILMS = {n: [(f, SAME(t)) for f, t in v] for n, v in UNIT_FILMS.items()}
W.TOOLKIT = TOOLKIT
W.film_entry = film_entry
W.BASE, W.PAGE = BASE, PAGE
W.META = {k: dict(v, length=v.get('length') or 'None') for k, v in W.META.items()}
W.BOOKS['up1'] = dict(W.BOOKS['up1'], authors='Moebs, W., Ling, S. J., & Sanny, J.')   # the book's own author order


def panels():
    """three approved panels as this course's own copy (no shared toolkit file is changed). The lines that name another course's topics are
    replaced, and so are the lines TOOLKIT-001 found without their conditions, so that this new page does not repeat them."""
    import copy
    pick = {p['id']: copy.deepcopy(p) for src, ids in ((W.P1, ('tk-units', 'tk-prop')), (W.C2, ('tk-explog',)))
            for p in src if p['id'] in ids}

    def put(pid, where, i, old, new):
        """replace one English line, which must still read as expected"""
        box = pick[pid][where]
        assert (box[i]['en'] if where == 'explain' else box).startswith(old), (pid, where, i)
        if where == 'explain':
            box[i] = SAME(new)
        else:
            pick[pid][where] = new

    def item(pid, kind, i, j, old, new):
        row = list(pick[pid][kind][i])
        assert row[j]['en'] == old, (pid, kind, i, j, row[j]['en'])
        row[j] = SAME(new); pick[pid][kind][i] = tuple(row) if isinstance(pick[pid][kind][i], tuple) else row
    put('tk-prop', 'explain', 1, 'Examples: wind power', 'Each proportion holds only while everything else stays fixed. Wind power ∝ v³ for a fixed air density and rotor area; gravity ∝ 1/r² outside a planet of fixed mass; a pendulum’s period ∝ √L for small swings; a spring’s period ∝ √m for an ideal spring. In this course, CO₂ ∝ fuel burned, and induced drag ∝ 1/AR at a fixed lift coefficient and span efficiency: twice the aspect ratio means half the induced drag.')
    item('tk-prop', 'practice', 0, 0, 'A pendulum is made four times longer. What happens to its period?', 'A pendulum making small swings is made four times longer. What happens to its period?')
    item('tk-prop', 'practice', 2, 0, 'A turbine’s radius doubles. What happens to the wind power it can capture?', 'A turbine’s radius doubles in the same wind, at the same power coefficient. What happens to the wind power it can capture?')
    item('tk-prop', 'practice', 3, 0, 'The mass on a spring is made four times larger. What happens to the period?', 'The mass on an ideal spring is made four times larger. What happens to the period?')
    pick['tk-explog']['explain'] = [
        SAME('eˣ and ln x undo each other. For positive numbers, logarithms turn products into sums and powers into multiples, and ln(a/b) = ln a − ln b. This course uses them for fuel burn, for doubling times and, with base 10, for decibels.'),
        SAME('To solve for a quantity raised to a power, take the matching root of both sides: r³ = 8 gives r = 8^(1/3) = 2. To solve for an unknown power, take logarithms: 1.03ⁿ = 2 gives n = ln 2/ln 1.03 = 0.69315/0.029559 = 23.4. In base 10, 10 log₁₀ 2 = 3.01, so doubling the sound power adds about 3 dB.')]
    item('tk-explog', 'practice', 1, 0, 'Write ln(x²√y) as a sum.', 'Write ln(x²√y) as a sum, for x > 0 and y > 0.')
    return [pick[k] for k in ('tk-units', 'tk-prop', 'tk-explog')]


LONG = re.compile(r'([A-Za-zηρΔṁ]|m\u0307)_(CO₂|H₂O|H₂|fuel|pax|seats|batt|jet|saved|core|bypass|Di|D0|th|L|D|f)(?![A-Za-z0-9₀-₉])')


def pre(t):
    """subscripts the shared rule would cut short at a comma"""
    return LONG.sub(r'\1<sub>\2</sub>', t)


def sub(t):
    """raw underscore subscripts that the shared rule leaves alone: x_(ab), V_θ2, C_p,max, (ṁV)_out"""
    t = re.sub(r'(?<=[A-Za-zΑ-ω)])_\(([^()<>]{1,12})\)', r'<sub>\1</sub>', t)
    t = re.sub(r'(?<=[A-Za-zΑ-ω])_(θ\d?|∞|λ)', r'<sub>\1</sub>', t)
    return re.sub(r'(?<=[)\u0307ṁĖ])_(out|in|st|g)\b', r'<sub>\1</sub>', t)


def sub_page(s, f=sub):
    b = s.index('<main'); c = s.index('</main>')
    parts = re.split(r'(<(?:script|style|template|annotation|svg)\b.*?</(?:script|style|template|annotation|svg)>|<[^>]*>)', s[b:c], flags=re.S)
    return s[:b] + ''.join(p if i % 2 else f(p) for i, p in enumerate(parts)) + s[c:]


def bank(n, label):
    slots = list(range(4)) * 5
    random.Random(f'Saving Planets Sustainable Aviation u{n}').shuffle(slots)
    f, quiz = (lambda t: sub(tplus.sub_text(pre(t)))), []
    for j, ((q, key, a, b, c, why), pos) in enumerate(zip(UNITS[n]['quiz'], slots)):
        opts = [a, b, c]
        random.Random(f'Saving Planets Sustainable Aviation u{n} q{j}').shuffle(opts)
        opts.insert(pos, key)
        assert len({o.strip().casefold() for o in opts}) == 4, (n, q)
        quiz.append(dict(type='mc', topic=label, q=f(q), opts=[f(o) for o in opts], ok=pos, why=f(why), src=READ[n][0], srcName=READ[n][1]))
    cards = [dict(f=f(a), b=f(b)) for a, b in UNITS[n]['cards']]
    assert len(quiz) == len(cards) == 20 and Counter(q['ok'] for q in quiz) == {i: 5 for i in range(4)}
    return dict(quiz=quiz, cards=cards)


def content(n, extra):
    d, o = UNITS[n], []
    if n in MORE:
        k = len(UNIT_FILMS[n]) + 1
        title, _, _, series, url, place = MORE[n]
        key = 'web:' + url
        extra[key] = lambda lang, a=MORE[n]: lesson_entry(*a)
        o.append('<h3>Companion video lectures</h3><p>This free video is on YouTube. Follow the source number to the Sources list, where the link is. No Saving Planets login is needed.</p>'
                 f'<ul class="crs-how"><li><strong>Video <bdi dir="ltr">{n}.{k}</bdi>.</strong> {E(title)} ({E(series.split(" (")[0])}, {E(place)})\x04{key}\x04</li></ul>')
    o.append('<h3>Unit refresher glossary</h3>' + glossary_dl([(E(a), E(b)) for a, b in d['gloss']]))
    for j, (q, hint, steps, ans) in enumerate(d['tryit'], 1):
        o.append(f'<div id="u{n}-try{j}" class="crs-card crs-worked crs-tryit"><p class="crs-q"><strong>Try it {n}.{j}.</strong> {E(q)}</p>'
                 f'<details><summary class="btn">Show a hint</summary><p>{E(hint)}</p></details>'
                 '<details><summary class="btn">Show the full solution</summary><ol>' + ''.join(f'<li>{E(x)}</li>' for x in steps) + f'</ol><p class="crs-ans"><strong>Answer:</strong> {E(ans)}</p></details></div>')
    return ''.join(o)


def render(s):
    """formulas in the markup of the site's KaTeX 0.17 stylesheet: KaTeX 0.16 class names base, strut, sizing, accent and the
    four that place the stroke of ≠ get their katex- prefix, and every class must be in the stylesheet or already used by another course's formula file"""
    import subprocess
    known = set(re.findall(r'\.([A-Za-z][\w-]*)', W.rd('assets/vendor/katex/katex.min.css')))
    known.add('nobreak')   # part of ≠; carries no style in KaTeX
    for f in (ROOT / 'assets/courses/kx').glob('*.json'):
        x = f.read_text(encoding='utf-8')
        if 'katex-base' in x and not f.name.startswith(PAGE[:-5]):
            known |= {c for v in re.findall(r'class=\\"([^"\\]*)\\"', x) for c in v.split()}
    r = subprocess.run(['node', 'scripts/katex-render.cjs'], cwd=ROOT, input=json.dumps(tplus.TEX), capture_output=True, text=True, check=True)
    out = []
    for t, x in zip(tplus.TEX, json.loads(r.stdout), strict=True):
        x = re.sub(r'(class="(?:[^"]* )?)(base|strut|sizing|accent|vbox|thinbox|inner|fix|overline)(?=[ "])', r'\1katex-\2', x)
        new = {c for v in re.findall(r'class="([^"]*)"', x) for c in v.split()} - known
        assert not new, (new, t)
        out.append(x)
    return re.sub(r'\x01EQ(\d+)\x01', lambda m: out[int(m[1])], s)


def build():
    s, extra, PAN = W.git(PAGE), {}, panels()
    s = sync(s)
    # shared files at Calculus I's versions; film player, quiz app and its styles; no video-text.css (not on Calculus I)
    calc = W.rd('Calculus_I.html')
    for name in ('courses.css', 'mobile-fix.css', 'courses.js', 'course-ux.css', 'course-ux.js', 'print-unit.css', 'print-unit.js'):
        m = re.search(r'/' + re.escape(name) + r'\?v=([\w.-]+)', calc)
        if m:
            s = re.sub(r'(/' + re.escape(name) + r'\?v=)[\w.-]+', lambda x: x[1] + m[1], s)
    s = one(r'<link rel="preload" as="style" href="[^"]*video-text\.css[^"]*"[^>]*><noscript class="crit-ns"><link rel="stylesheet" href="[^"]*video-text\.css[^"]*"></noscript>', '', s)
    s = one(r'(assets/courses\.js\?v=[^"]+" defer></script>)', r'\1<script src="assets/courses/nasa-film.js?v=20261209a" defer></script>', s)
    ver = re.search(r'/check\.js\?v=([\w.-]+)', calc)[1]
    s = s.replace('<!-- SPFB-JS:START -->', f'<script src="assets/courses/check.js?v={ver}" defer></script><!-- SPFB-JS:START -->', 1)
    import aero101_bank
    s = s.replace('<!-- SPFB:START -->', f'<style id="sustain-check-style">{aero101_bank.CHECK_CSS}</style><!-- SPFB:START -->', 1)
    assert 'sustain-check-style' in s and 'check.js?v=' in s

    short = {p['id']: p['short']['en'] for p in PAN}
    banks = {}
    for n in range(1, 11):
        a = s.index(f'<section class="crs-unit" id="u{n}"')
        b = s.index('</section></details>', a)
        x = s[a:b]
        label = html.unescape(re.sub(r'<[^>]+>', '', re.search(rf'<h2 id="u{n}-h">(.*?)</h2>', s, re.S)[1])).split(': ', 1)[1]
        banks[n] = bank(n, label)
        x = re.sub(r'<div class="crs-lec">.*?</div>', '', x, flags=re.S)
        src = f'assets/courses/{CID}/u{n}.en.json'
        controls = (f'<h3>Flashcards</h3><div class="crs-deck" data-unit="u{n}" data-src="{src}"><p class="crs-start-lead">20 flashcards</p><button type="button" class="btn crs-btn crs-go">Start</button></div>'
                    f'<h3>Self-check quiz</h3><div class="crs-quizapp" data-unit="u{n}" data-src="{src}"><p class="crs-start-lead">20 questions</p><button type="button" class="btn crs-btn crs-go">Start</button></div>')
        x = one(r'<h3>Flashcards</h3><div class="crs-fc"[^>]*>.*?</div><h3>Self-check quiz</h3><form\b[^>]*>.*?</form>', lambda m: controls, x)
        links = ' and '.join(f'<a href="#{i}">{E(short[i])}</a>' for i in REFRESH[n])
        back = ' and '.join(f'<a href="{p}#u{u}">{c}, Unit {u}</a>' for (c, p), u in EARLIER[n])
        ref = f'<p class="crs-refresh">Need a refresher? Review {links} in the Sustainable Aviation Toolkit, or go back to {back}.</p>'
        i = x.index('</p>', x.index('<p class="crs-print-row">')) + 4
        f = W.films('en', n).replace('<span class="crs-film-time"><bdi dir="ltr">None</bdi></span>', '')   # most of these courses give no length on NPTEL: none is shown
        for fid, _ in UNIT_FILMS[n]:   # "Cite this video", APA: the lecturer, as in the Sources list, not the course name
            f = one(r'(id="cite-apa-' + re.escape(fid) + r'"[^>]*>)[^<]*?\. (?=\(\d{4})', lambda m: m[1] + who(fid) + ' ', f)
        x = x[:i] + ref + f + x[i:]
        assert x.count('<h3>Practice problems</h3>') == 1
        x = x.replace('<h3>Practice problems</h3>', content(n, extra) + '<h3>Practice problems</h3>')
        s = s[:a] + x + s[b:]

    # course glossary: the 20 terms already there plus the unit terms
    a = s.index('<section id="glossary">'); a = s.index('<dl class="crs-gl">', a); b = s.index('</dl>', a)
    have = {html.unescape(t).casefold() for t in re.findall(r'<dt>(.*?)</dt>', s[a:b])}
    new, seen = [], set(have)
    for n in UNITS:
        for t, m in UNITS[n]['gloss']:
            assert t.casefold() not in seen, t
            seen.add(t.casefold()); new.append(f'<dt>{E(t)}</dt><dd>{E(m)}</dd>')
    s = s[:b] + ''.join(new) + s[b:]

    # toolkit before the course tools and first in the outline; Sources last
    assert s.count('<!-- OCW:START -->') == 1
    s = s.replace('<!-- OCW:START -->', W.toolkit('en', s, PAN, extra).replace('data-stick="calc"', 'data-stick="aero"') + '<!-- OCW:START -->')
    s = one(r'(<nav class="cux-toc".*?<ol>)', lambda m: m[1] + f'<li><a class="cux-go" href="#{TOOLKIT["id"]}">Sustainable Aviation Toolkit</a></li>', s)
    s = one(r'(<li><a class="cux-go" href="#rubric">[^<]*</a></li>)(</ol></nav>)', r'\1<li><a href="#sources">Sources</a></li>\2', s)

    # every off-site link in the text becomes its words plus a source number (the film player keeps its own Play link)
    a = s.index('<main'); b = s.index('<div class="cux-ribbon cux-ribbon-bottom"')

    def off(m):
        if 'crs-film-poster' in m[0]:
            return m[0]
        url, words = html.unescape(m[1]), m[2]
        parsed = urlparse(url)
        if parsed.scheme == 'https' and parsed.hostname == 'www.savingplanets.com':
            return m[0]
        if parsed.hostname in ('creativecommons.org', 'www.creativecommons.org', 'www.usa.gov'):
            return words
        extra['web:' + url] = lambda lang, u=url: web_entry(u)
        lang = '' if '<bdi' in words else ' lang="en"'
        return (f'<span{lang}>{words}</span>' if lang else words) + f'\x04web:{url}\x04'
    main = re.sub(r'<a\b(?=[^>]*\bhref="(https?://[^"]+)")[^>]*>(.*?)</a>', off, s[a:b], flags=re.S)
    box = ('<section class="sp-hub sp-stick crs-sources" id="sources" role="doc-endnotes" aria-labelledby="sources-h" data-pagefind-ignore><h2 id="sources-h">Sources</h2>'
           '<p>References for this course, in the order they first appear. Linked lectures and readings remain under their own terms. Saving Planets original course material is licensed '
           f'<a rel="license noopener" href="{CC}">CC BY-NC-SA 4.0</a>.</p><ol class="crs-sources-list"></ol></section>')
    s = s[:a] + main + box + s[b:]
    s, order, gone = W.renumber(s, 'en', extra)
    assert not gone

    s = render(s)
    s = regroup(sub_page(tplus.sub_html(sub_page(tplus.lazy_katex(s), pre))))
    s = externalize({'en': s}, PAGE)['en']
    assert '\x04' not in s and '\x01' not in s
    # Sources goes inside the .crs container, as on Calculus I: outside it the shared text rules miss it and it shows in bold.
    s, k = re.subn(r'(<!-- CRSREL:END -->)</div>(<section class="sp-hub sp-stick crs-sources".*?</section>)', r'\1\2</div>', s, flags=re.S)
    assert k == 1
    (ROOT / PAGE).write_text(s, encoding='utf-8')
    (ROOT / f'assets/courses/{CID}').mkdir(exist_ok=True)
    for n, d in banks.items():
        (ROOT / f'assets/courses/{CID}/u{n}.en.json').write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    for fid, (title, series, *_) in FILMS.items():
        p = ROOT / f'assets/courses/watch-meta/{fid}.json'
        if not p.exists():
            p.write_text(json.dumps({'title': title, 'author_name': f'NPTEL, {INST(NPTEL[series])}' if series in NPTEL else series, 'width': 480, 'height': 360}, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    fronts = Counter(re.sub(r'\W+', ' ', c['f'].lower()).strip() for d in banks.values() for c in d['cards'])
    qs = Counter(q['q'].lower() for d in banks.values() for q in d['quiz'])
    assert max(fronts.values()) == max(qs.values()) == 1, [k for k, v in (fronts + qs).items() if v > 1]
    print(len(order), 'sources ·', len(FILMS), 'films ·', sum(len(u['tryit']) for u in UNITS.values()), 'Try it cards · 200 questions · 200 flashcards ·', len(seen), 'glossary terms')


def film_meta():
    """lengths, read on YouTube, into film_meta.json (the poster run reads only the title)"""
    p = ROOT / 'scripts/courses/film_meta.json'
    m = json.loads(p.read_text(encoding='utf-8'))
    for fid, (_, series, _, length) in FILMS.items():
        if length and m.get(fid) and not m[fid].get('length'):
            sec = 0
            for x in length.split(':'):
                sec = sec * 60 + int(x)
            m[fid].update(seconds=sec, length=length, source='length: YouTube page, Dec 28 2026')
        assert fid in m, fid
        if fid in EXACT:
            m[fid]['upload_date'] = EXACT[fid]
    p.write_text(json.dumps(m, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    W.META = {k: dict(v, length=v.get('length') or 'None') for k, v in m.items()}


if __name__ == '__main__':
    film_meta()
    build()
