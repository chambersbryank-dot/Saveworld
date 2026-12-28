#!/usr/bin/env python3
"""Spacecraft Design (AERO 430): English Template+ content on the approved Calc I design (dispatch board #871, Dec 28 2026).

    NODE_PATH=<folder with katex> python3 scripts/courses/scdesign_plus/build.py

Input = Spacecraft_Design.html at BASE, read from git, so a rerun gives the same result. Writes the English page, its ten
quiz/flashcard banks and its formula file. Model: Orbital Mechanics (orbit_plus/build.py). sync() carries every correction in
scdesign.py onto the page. The other five languages are untouched until the English is approved.
Then run: python3 scripts/build-critical.py --only Spacecraft_Design.html, and scripts/courses/scdesign_plus/checks.py

Film facts (read Dec 28 2026): titles and channels from YouTube's oEmbed service; years from the ages that the search results gave.
The JPL film's length was read on YouTube; the others show none. NPTEL and MIT lecture titles are from the publishers' own pages.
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
from scdesign_plus.units_1_5 import U as UA  # noqa: E402
from scdesign_plus.units_6_10 import U as UB  # noqa: E402
from glossary_dl import glossary_dl, regroup  # noqa: E402
from kx_external import externalize  # noqa: E402
import thermo_plus.wrapup as W  # noqa: E402

PAGE, CID = 'Spacecraft_Design.html', 'scdesign'
BASE = '3e35bbc1422d9de62068709a7cc7dc5411af0f0d'   # origin/main, Dec 28 2026 (after #930)
UNITS = {**UA, **UB}
E, FN, T = tplus.E, tplus.FN, tplus.T
CC = W.CC

# ---------------------------------------------------------------- films
SE = ('Space Environment and its Effects on Orbital Spacecrafts (2026), IIT Kanpur / NPTEL', 'Chakrabarty, S.', 'https://nptel.ac.in/courses/101104796')
SA = ('Satellite Attitude Dynamics and Control (2019), IIT Kharagpur / NPTEL', 'Sinha, M.', 'https://nptel.ac.in/courses/101105077')
SC = ('Satellite Communication (2017), IIT Kharagpur / NPTEL', 'Bandyopadhyay, K. K.', 'https://nptel.ac.in/courses/117105131')
RP = ('Rocket Propulsion (2020), IIT Madras / NPTEL', 'Ramamurthi, K., & Ramakrishna, P. A.', 'https://nptel.ac.in/courses/101106082')
ASE = ('Aircraft Systems Engineering (Fall 2005), MIT OpenCourseWare', 'Moser, T.', 'https://ocw.mit.edu/courses/16-885j-aircraft-systems-engineering-fall-2005/')
NPTEL = {c[0]: c for c in (SE, SA, SC, RP)}
INST = lambda course: re.search(r'IIT \w+', course[0])[0]  # noqa: E731
_BTS = ' — Behind the Spacecraft: Europa Clipper'
FILMS = {
    'xOuoW9xvexI': ('NASA Job: Systems Engineer' + _BTS, 'NASA 360', '2024', None),
    'ozdt9z7V4xY': ("Orbiting in the Danger Zone - Behind the Scenes of the Van Allen Probes' Final Maneuver", 'NASA Video', '2019', None),
    '7sa96nLa5QQ': ('Meet Europa Clipper’s Solar Array ‘Wings’', 'NASA Jet Propulsion Laboratory', '2024', '1:28'),
    'ch3xKyjDhy4': ('Future of Energy: Inside NASA’s SABERS Battery Tech | Rocco Viggiano, Ph.D.', 'NASA Glenn Research Center', '2025', None),
    'H0vbO-jAGj0': ('NASA | TIRS TVAC1 Opening the Vacuum Chamber', 'NASA Goddard', '2011', None),
    'k2jN_26m8LM': ('Lec 5 | MIT 16.885J Aircraft Systems Engineering, Fall 2005', ASE[0], '2005', None),
    'lpqpHYopLHY': ('NASA Job: Interplanetary Navigation Engineer' + _BTS, 'NASA 360', '2024', None),
    'a2kmldH83Oo': ('Lecture 65: Satellite Attitude Control using Magnetic Torquer (Contd.)', SA[0], '2019', None),
    'Ri2ZwFK5Uz8': ('NASA Job: Communications Systems Engineer' + _BTS, 'NASA 360', '2024', None),
    'xHCMcB5ii3g': ('NASA | GPM Enters Thermal Vacuum Chamber', 'NASA Goddard', '2012', None),
}
who = lambda fid: {**NPTEL, ASE[0]: ASE}[FILMS[fid][1]][1] if FILMS[fid][1] in {*NPTEL, ASE[0]} else FILMS[fid][1]  # noqa: E731
EXACT = {}   # only ages were shown, not exact days
SAME = lambda s: {k: s for k in W.LANGS}  # noqa: E731  English pass: the other languages come with the translation
UNIT_FILMS = {
    1: [('xOuoW9xvexI', 'Valeria Salazar, a NASA systems engineer, on bringing together the hundreds of components of Europa Clipper.')],
    2: [('ozdt9z7V4xY', 'NASA’s Van Allen Probes spent more than six years inside the radiation belts. The film goes behind the scenes of their final orbit change.')],
    3: [('7sa96nLa5QQ', 'Engineers unfold Europa Clipper’s solar arrays in a clean room, one wing at a time.')],
    4: [('ch3xKyjDhy4', 'A NASA Glenn researcher on solid-state batteries, one possible successor to the lithium-ion cells in this unit.')],
    5: [('H0vbO-jAGj0', 'Landsat 8’s thermal instrument comes out of the chamber after its first round of thermal vacuum testing.')],
    6: [('k2jN_26m8LM', 'Tom Moser, who worked on the design, explains the Space Shuttle orbiter’s structure and thermal protection. A full-length MIT class.')],
    7: [('lpqpHYopLHY', 'Sarah Elizabeth McCandless navigates Europa Clipper on its way to Jupiter.')],
    8: [('a2kmldH83Oo', 'Part of a series on magnetic torquers from IIT Kharagpur. Harder than this unit; watch it after the worked examples.')],
    9: [('Ri2ZwFK5Uz8', 'Dipak Srinivasan, lead communications engineer for Europa Clipper, on keeping in touch with a spacecraft near Jupiter.')],
    10: [('xHCMcB5ii3g', 'The Global Precipitation Measurement satellite moves into a thermal vacuum chamber in November 2012.')],
}
# companion lectures, text and a source number only: (title as published, lecturer, year, course name, page, place)
_N = lambda c, t, k, y: (t, c[1], y, c[0], f'{c[2]}/lesson/{k}', 'NPTEL, ' + INST(c))  # noqa: E731
MORE = {
    1: ('Lecture 21: Systems Engineering for Space Shuttle Payloads', 'Lavoie, A.', '2005', ASE[0], ASE[2] + 'resources/lecture-21/', 'MIT OpenCourseWare'),
    2: _N(SE, 'Lec. 43: Single Event Effects, Single Event Upset (SEU), Single Event Latch-Up (SEL), Single Event Burnout (SEB) and Single Event Gate Rupture (SEGR)', 365902, '2026'),
    4: _N(SE, 'Lec. 9: Satellite Segments, Space segments, Mechanical Main Frames, Mechanisms, Propulsion System, Electrical Main Frame and Power System', 276651, '2026'),
    5: _N(SE, 'Lec. 8: Satellite Segments, Space segments, Mechanical Main Frames, Structures and Thermal Control System', 276650, '2026'),
    7: _N(RP, 'Velocity Requirements', 276426, '2020'),
    9: _N(SC, 'Lecture 11: Link Budget – 1', 107009, '2017'),
    10: _N(SE, 'Lec. 52: System reliability, Subsystems in series and Redundant Subsystems', 365911, '2026'),
}

# ---------------------------------------------------------------- refresher: approved panels plus the earlier courses
REFRESH = {1: ['tk-units', 'tk-prop'], 2: ['tk-units', 'tk-prop'], 3: ['tk-vec', 'tk-prop'], 4: ['tk-units', 'tk-prop'], 5: ['tk-prop', 'tk-units'],
           6: ['tk-prop', 'tk-units'], 7: ['tk-explog', 'tk-units'], 8: ['tk-units', 'tk-vec'], 9: ['tk-explog', 'tk-prop'], 10: ['tk-explog', 'tk-prop']}
OM, CI, TH, AS, FD, PS, DY, PR, P2 = ('Orbital Mechanics', 'Orbital_Mechanics.html'), ('Circuits', 'Circuits.html'), ('Thermodynamics', 'Thermodynamics.html'), ('Aerospace Structures', 'Aerospace_Structures.html'), ('Flight Dynamics & Controls', 'Flight_Dynamics_Controls.html'), ('Probability & Statistics', 'Probability_Statistics.html'), ('Dynamics', 'Dynamics.html'), ('Propulsion', 'Propulsion.html'), ('Physics II', 'Physics_II.html')
EARLIER = {1: [(PS, 1), (AS, 1)], 2: [(OM, 1), (OM, 7)], 3: [(CI, 2), (P2, 10)], 4: [(CI, 1), (TH, 1)], 5: [(TH, 3), (TH, 4)], 6: [(AS, 1), (DY, 10)], 7: [(OM, 6), (PR, 9)],
           8: [(FD, 10), (DY, 8)], 9: [(P2, 10), (CI, 10)], 10: [(PS, 2), (PS, 10)]}
TOOLKIT = {'id': 'scdesign-toolkit', 'title': SAME('Spacecraft Design Toolkit'),
           'intro': SAME('Short refreshers on the units, scaling, vectors and logarithms that Spacecraft Design uses every week, with worked examples and practice you can check on this page. They add to the textbooks and do not replace them: each one names the section to read.')}

# ---------------------------------------------------------------- sources: url -> (author, year, title)
PHET, OCW = 'PhET Interactive Simulations, University of Colorado Boulder', 'MIT OpenCourseWare'
OPEN, BOOK = {}, None   # no OpenStax reading in the units; the toolkit names its own
PH, SOA = 'https://phet.colorado.edu/en/simulations/', 'https://www.nasa.gov/smallsat-institute/sst-soa/'
SEH, L9, EC = 'https://www.nasa.gov/reference/systems-engineering-handbook/', 'https://science.nasa.gov/mission/landsat-9/', 'https://science.nasa.gov/mission/europa-clipper/'
WEB = {
    'https://ocw.mit.edu/courses/16-851-satellite-engineering-fall-2003/': (OCW, '2003', '16.851 Satellite Engineering (Fall 2003)'),
    SEH: ('National Aeronautics and Space Administration', '2016', 'NASA systems engineering handbook (NASA/SP-2016-6105 Rev 2)'),
    SOA: ('NASA Small Spacecraft Systems Virtual Institute', '2026, May', 'State-of-the-art of small spacecraft technology'),
    SOA + 'power-subsystems/': ('NASA Small Spacecraft Systems Virtual Institute', '2026, May 7', '3.0 Power. In State-of-the-art of small spacecraft technology'),
    SOA + 'thermal-control/': ('NASA Small Spacecraft Systems Virtual Institute', '2026, May 7', '7.0 Thermal control. In State-of-the-art of small spacecraft technology'),
    L9: ('NASA Science', '2026, September 17', 'Landsat 9'),
    'https://www.usgs.gov/landsat-missions/landsat-9': ('U.S. Geological Survey', 'n.d.', 'Landsat 9'),
    'https://science.nasa.gov/missions/landsat/landsat-9-completes-test-simulating-harsh-space-environment/': ('Ramsayer, K.', '2021', 'Landsat 9 completes test simulating harsh space environment', '. NASA Goddard Space Flight Center'),
    EC: ('NASA Science', 'n.d.', 'Europa Clipper'),
    EC + 'earth-flyby/': ('NASA Science', '2026, December 4', 'Earth flyby: Ways to participate'),
    'https://science.nasa.gov/mission/pace/': ('NASA Science', 'n.d.', 'PACE: Plankton, Aerosol, Cloud, ocean Ecosystem'),
    'https://physics.nist.gov/cgi-bin/cuu/Value?sigma': ('National Institute of Standards and Technology', 'n.d.', 'CODATA value: Stefan-Boltzmann constant'),
    'https://www.osha.gov/walking-working-surfaces': ('Occupational Safety and Health Administration', 'n.d.', 'Walking-working surfaces'),
    PH + 'blackbody-spectrum': (PHET, 'n.d.', 'Blackbody spectrum'), PH + 'circuit-construction-kit-dc': (PHET, 'n.d.', 'Circuit construction kit: DC'),
}
# the reading named with each unit's quiz answers, already used by that unit
_H, _S = (SEH, 'NASA Systems Engineering Handbook'), (SOA, 'NASA Small Spacecraft Technology State of the Art')
_P, _T = (SOA + 'power-subsystems/', 'NASA Small Spacecraft Technology State of the Art: Power'), (SOA + 'thermal-control/', 'NASA Small Spacecraft Technology State of the Art: Thermal Control')
READ = {1: _H, 2: (L9, 'NASA Science: Landsat 9'), 3: _P, 4: _P, 5: _T, 6: _S, 7: _S, 8: _S, 9: _S, 10: _H}


# ---------------------------------------------------------------- the page's own text follows scripts/courses/scdesign.py
def sync(s):
    """Every string, table and formula that differs between scdesign.py at BASE and scdesign.py now, carried onto the page, so the source and
    the page cannot drift apart. Each old piece must be found exactly once in its section. New examples are added."""
    import scdesign as new
    ns = {}
    old9 = 'https://landsat.gsfc.nasa.gov/satellites/landsat-9/landsat-9-overview/'   # NASA now redirects this address to science.nasa.gov
    assert old9 in s
    s = s.replace(old9, L9)
    exec(W.git('scripts/courses/scdesign.py').replace(old9, L9), ns)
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

    def sheet(x):
        x = between(x, '<div class="crs-fs">', '</div><h3>Constants</h3>', figs(new.FSHEET))
        return swap(x, rows((['Constant', 'Value'], ns['CONSTANTS'])), rows((['Constant', 'Value'], new.CONSTANTS)))
    section('<section id="formulas">', '</section>', sheet)
    for p, q in zip(ns['GLOSSARY'], new.GLOSSARY, strict=True):
        assert p[0] == q[0]
        section('<section id="glossary">', '</section>', lambda x, p=p, q=q: swap(x, E(p[1]), E(q[1]), '<dd>{}</dd>'))
    assert all(ns[k2] == getattr(new, k2) for k2 in ('TAGLINE', 'DESC', 'COURSE_PLANET', 'PREREQS', 'STUDY', 'LAB_GEAR', 'LAB_INTRO', 'RUBRIC', 'WEIGHTS'))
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
    return (f'From <bdi lang="en" dir="ltr">{E(name)}</bdi>. License, as stated on the course page: <a href="{url}" rel="noopener license"><bdi dir="ltr">CC BY-NC-SA</bdi></a>. '
            'Linked for free study only; Saving Planets is not affiliated with or endorsed by NPTEL or ' + INST(NPTEL[course]) + '.')


def mit_note(series):
    return (f'From <bdi lang="en" dir="ltr">{E(series)}</bdi>. License: <a href="{CC}" rel="noopener license"><bdi dir="ltr">CC BY-NC-SA 4.0</bdi></a> · <a href="{W.AW.OCW_TERMS}" rel="noopener">Terms of use</a>. '
            'Linked for free study only; Saving Planets is not affiliated with or endorsed by MIT.')


def nasa_note(series):
    return f'Published by <bdi lang="en" dir="ltr">{E(series)}</bdi>. Linked for free study only; NASA does not endorse Saving Planets.'


note_of = lambda series: nptel_note(series) if series in NPTEL else mit_note(series) if series == ASE[0] else nasa_note(series)  # noqa: E731


def film_entry(lang, fid):
    title, series, when, _ = FILMS[fid]
    place = f'NPTEL, {INST(NPTEL[series])}. ' if series in NPTEL else 'MIT OpenCourseWare. ' if series == ASE[0] else ''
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
    """four approved panels as this course's own copy (no shared toolkit file is changed). The lines that name another course's topics are
    replaced, and so are the lines TOOLKIT-001 found without their conditions, so that this new page does not repeat them."""
    import copy
    pick = {p['id']: copy.deepcopy(p) for src, ids in ((W.P1, ('tk-units', 'tk-prop', 'tk-vec')), (W.C2, ('tk-explog',)))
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
    put('tk-prop', 'explain', 1, 'Examples: wind power', 'Each proportion holds only while everything else stays fixed. Wind power ∝ v³ for a fixed air density and rotor area; gravity ∝ 1/r² outside a planet of fixed mass; a pendulum’s period ∝ √L for small swings; a spring’s period ∝ √m for an ideal spring. In this course, sunlight ∝ 1/r² and radiated heat ∝ T⁴: twice as far from the Sun means a quarter of the sunlight, and twice the temperature means 16 times the heat.')
    item('tk-prop', 'practice', 0, 0, 'A pendulum is made four times longer. What happens to its period?', 'A pendulum making small swings is made four times longer. What happens to its period?')
    item('tk-prop', 'practice', 2, 0, 'A turbine’s radius doubles. What happens to the wind power it can capture?', 'A turbine’s radius doubles in the same wind, at the same power coefficient. What happens to the wind power it can capture?')
    item('tk-prop', 'practice', 3, 0, 'The mass on a spring is made four times larger. What happens to the period?', 'The mass on an ideal spring is made four times larger. What happens to the period?')
    put('tk-vec', 'explain', 1, 'The dot product', 'The dot product A · B = AₓBₓ + A_yB_y = AB cos θ is a single number. In this course, cos θ sets how much sunlight a tilted solar array collects.')
    pick['tk-explog']['explain'] = [
        SAME('eˣ and ln x undo each other. For positive numbers, logarithms turn products into sums and powers into multiples, and ln(a/b) = ln a − ln b. This course uses them in the rocket equation, in reliability and, with base 10, in decibels.'),
        SAME('To solve for a quantity raised to a power, take the matching root of both sides: r³ = 8 gives r = 8^(1/3) = 2. To solve ln(m₀/m_f) = x, use m₀/m_f = e^x. In base 10, 10 log₁₀ 100 = 20, so a power ratio of 100 is 20 dB.')]
    item('tk-explog', 'practice', 1, 0, 'Write ln(x²√y) as a sum.', 'Write ln(x²√y) as a sum, for x > 0 and y > 0.')
    return [pick[k] for k in ('tk-units', 'tk-prop', 'tk-vec', 'tk-explog')]


LONG = re.compile(r'([A-Za-zστρΔεκ])_(alloc|est|abs|avg|tot|sp|min|max|dry)(?![A-Za-z0-9])')


def pre(t):
    """subscripts the shared rule would cut short at a comma"""
    return LONG.sub(r'\1<sub>\2</sub>', t)


def sub(t):
    """raw underscore subscripts that the shared rule leaves alone: x_(ab), V_θ2, C_p,max, (ṁV)_out"""
    t = re.sub(r'(?<=[A-Za-zΑ-ω)])_\(([^()<>]{1,12})\)', r'<sub>\1</sub>', t)
    t = re.sub(r'(?<=[A-Za-zΑ-ω])_(θ\d?|∞)', r'<sub>\1</sub>', t)
    return re.sub(r'(?<=[)\u0307ṁ])_(out|in)\b', r'<sub>\1</sub>', t)


def sub_page(s, f=sub):
    b = s.index('<main'); c = s.index('</main>')
    parts = re.split(r'(<(?:script|style|template|annotation|svg)\b.*?</(?:script|style|template|annotation|svg)>|<[^>]*>)', s[b:c], flags=re.S)
    return s[:b] + ''.join(p if i % 2 else f(p) for i, p in enumerate(parts)) + s[c:]


def bank(n, label):
    slots = list(range(4)) * 5
    random.Random(f'Saving Planets Spacecraft Design u{n}').shuffle(slots)
    f, quiz = (lambda t: sub(tplus.sub_text(pre(t)))), []
    for j, ((q, key, a, b, c, why), pos) in enumerate(zip(UNITS[n]['quiz'], slots)):
        opts = [a, b, c]
        random.Random(f'Saving Planets Spacecraft Design u{n} q{j}').shuffle(opts)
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
        o.append('<h3>Companion video lectures</h3><p>This free lecture is on its publisher’s site. Follow the source number to the Sources list, where the link is. No Saving Planets login is needed.</p>'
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
        x = re.sub(r'(class="(?:[^"]* )?)(base|strut|sizing|accent|vbox|thinbox|inner|fix)(?=[ "])', r'\1katex-\2', x)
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
    s = s.replace('<!-- SPFB:START -->', f'<style id="scdesign-check-style">{aero101_bank.CHECK_CSS}</style><!-- SPFB:START -->', 1)
    assert 'scdesign-check-style' in s and 'check.js?v=' in s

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
        ref = f'<p class="crs-refresh">Need a refresher? Review {links} in the Spacecraft Design Toolkit, or go back to {back}.</p>'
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
    s = one(r'(<nav class="cux-toc".*?<ol>)', lambda m: m[1] + f'<li><a class="cux-go" href="#{TOOLKIT["id"]}">Spacecraft Design Toolkit</a></li>', s)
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
            p.write_text(json.dumps({'title': title, 'author_name': f'NPTEL, {INST(NPTEL[series])}' if series in NPTEL else 'MIT OpenCourseWare' if series == ASE[0] else series, 'width': 480, 'height': 360}, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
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
