#!/usr/bin/env python3
"""Orbital Mechanics (AERO 340): English Template+ content on the approved Calc I design (dispatch board #871, Dec 27 2026).

    NODE_PATH=<folder with katex> python3 scripts/courses/orbit_plus/build.py

Input = Orbital_Mechanics.html at BASE, read from git, so a rerun gives the same result. Writes the English page, its ten
quiz/flashcard banks and its formula file. Model: Probability & Statistics (probstat_plus/build.py). sync() carries every correction in
orbit.py onto the page. The other five languages are untouched until the English is approved.
Then run: python3 scripts/build-critical.py --only Orbital_Mechanics.html, and scripts/courses/orbit_plus/checks.py

Film facts (read Dec 28 2026): titles, lecturers and licenses from the lecture pages on nptel.ac.in ("Creative Commons
Attribution-NonCommercial-ShareAlike", no version); IDs checked against the YouTube titles by the film-posters workflow (oEmbed, run
52359351331). Lengths and ages were read on each film's YouTube page: 15 years (2011) for the NASA STI film, whose page says it was
released in 1989; 12 years (2014) for the other two NASA films; 6 years (2020) for Space Flight Mechanics; 4 years (2022) for Rocket Propulsion.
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
from calc3_plus.toolkit import PANELS as C3  # noqa: E402
from orbit_plus.units_1_5 import U as UA  # noqa: E402
from orbit_plus.units_6_10 import U as UB  # noqa: E402
from glossary_dl import glossary_dl, regroup  # noqa: E402
from kx_external import externalize  # noqa: E402
import thermo_plus.wrapup as W  # noqa: E402

PAGE, CID = 'Orbital_Mechanics.html', 'orbit'
BASE = 'ca870fa89da9ab4be5771e0e8c2b962327c2d7b2'   # origin/main, Dec 28 2026 (after #921)
UNITS = {**UA, **UB}
E, FN, T = tplus.E, tplus.FN, tplus.T
CC = W.CC

# ---------------------------------------------------------------- films
SF = ('Space Flight Mechanics (2020), IIT Kharagpur / NPTEL', 'Sinha, M.', 'https://nptel.ac.in/courses/101105083')
RP = ('Rocket Propulsion (2020), IIT Madras / NPTEL', 'Ramamurthi, K., & Ramakrishna, P. A.', 'https://nptel.ac.in/courses/101106082')
NPTEL = {SF[0]: SF, RP[0]: RP}
NASA = {'NASA STI Program', 'NASA Goddard', 'NASA Video'}   # YouTube channels
INST = lambda course: re.search(r'IIT \w+', course[0])[0]  # noqa: E731
FILMS = {
    'Am7EwmxBAW8': ('Space Flight: The Application of Orbital Mechanics', 'NASA STI Program', '2011', '36:04'),
    'KL16p2au8tc': ('Lecture 12: Classical Orbital Elements / Parameters', SF[0], '2020', '51:13'),
    'ykRBGvDkq1A': ("Lecture 22: Kepler's Equation", SF[0], '2020', '34:35'),
    '2Sa4C-_GT6E': ('Lecture 79: Trajectory Transfer', SF[0], '2020', '36:43'),
    'erCXCkhpLmE': ('Lecture 98: Non Coplanar Transfer', SF[0], '2020', '25:14'),
    'oiV_hRgkmuM': ('#6 Rocket Equation & Staging of Rockets | Rocket Propulsion', RP[0], '2022', '55:01'),
    '1bkAJETqDJY': ('Lecture 64: General Orbit Perturbation Theory (Contd.)', SF[0], '2020', '27:49'),
    'YP0et8l_bvY': ("NASA | Peeling Back Landsat's Layers of Data", 'NASA Goddard', '2014', '2:56'),
    'eRhJCBPvVco': ('Lecture 90: Patched Conic Section Method for Interplanetary Transfer', SF[0], '2020', '41:43'),
    'IOwv1j-fUbo': ('Space Debris in Motion', 'NASA Video', '2014', '2:19'),
}
who = lambda fid: NPTEL[FILMS[fid][1]][1] if FILMS[fid][1] in NPTEL else FILMS[fid][1]  # noqa: E731
EXACT = {}   # YouTube showed ages, not exact days
SAME = lambda s: {k: s for k in W.LANGS}  # noqa: E731  English pass: the other languages come with the translation
UNIT_FILMS = {
    1: [('Am7EwmxBAW8', 'A NASA primer on orbits made for college physics students, released in 1989. It previews many ideas in this course.')],
    2: [('KL16p2au8tc', 'The classical orbital elements: how six numbers describe an orbit.')],
    3: [('ykRBGvDkq1A', 'Kepler’s equation, one of several lectures on it in this course from IIT Kharagpur.')],
    4: [('2Sa4C-_GT6E', 'The first of a set of lectures on moving from one orbit to another.')],
    5: [('erCXCkhpLmE', 'Transfers between orbits that do not share a plane. Harder than this unit; watch it after the worked examples.')],
    6: [('oiV_hRgkmuM', 'The rocket equation and why rockets drop their stages.')],
    7: [('1bkAJETqDJY', 'Part of a long series on orbit perturbations, the small forces this unit describes. Much harder than this unit.')],
    8: [('YP0et8l_bvY', 'Landsat circles Earth every 99 minutes and covers it in 16 days. The film then shows what its image layers reveal.')],
    9: [('eRhJCBPvVco', 'The patched-conic method for trips to other planets.')],
    10: [('IOwv1j-fUbo', 'An animation of human-made objects in orbit, from NASA’s Orbital Debris Program Office. It dates from 2014, so today’s numbers are higher.')],
}
# companion lectures, text and a source number only: (title as published, lecturer, year, course name, page, place)
_S = lambda t, k: (t, SF[1], '2020', SF[0], f'{SF[2]}/lesson/{k}', 'NPTEL, IIT Kharagpur')  # noqa: E731
_R = lambda t, k: (t, RP[1], '2020', RP[0], f'{RP[2]}/lesson/{k}', 'NPTEL, IIT Madras')  # noqa: E731
MORE = {
    1: _R('Rotational Frame of Reference and Orbital Velocities', 276425),
    2: _S('Lecture 13 : Classical Orbital Elements / Parameters (Contd.)', 276902),
    3: _S('Lecture 19 : Kepler’s Equation / Kepler’s Problem', 326246),
    4: _S('Lecture 80 : Trajectory Transfer (Contd.)', 366058),
    5: _S('Lecture 95 : Interception in non-coplanar Orbit', 366073),
    6: _R('Velocity Requirements', 276426),
    7: _S('Lecture 47 : General Perturbation Theory', 366025),
    9: _S('Lecture 99 : Sphere of Influence', 366077),
}

# ---------------------------------------------------------------- refresher: approved panels plus the earlier courses
REFRESH = {1: ['tk-units', 'tk-prop'], 2: ['tk-vec', 'tk-units'], 3: ['tk-derivs', 'tk-prop'], 4: ['tk-units', 'tk-prop'], 5: ['tk-vec', 'tk-units'],
           6: ['tk-explog', 'tk-units'], 7: ['tk-units', 'tk-derivs'], 8: ['tk-prop', 'tk-units'], 9: ['tk-prop', 'tk-units'], 10: ['tk-units', 'tk-prop']}
PH1, DY, C1, C2, C3P, LA, DE, NU = ('Physics I', 'Physics_I.html'), ('Dynamics', 'Dynamics.html'), ('Calculus I', 'Calculus_I.html'), ('Calculus II', 'Calculus_II.html'), ('Calculus III', 'Calculus_III.html'), ('Linear Algebra', 'Linear_Algebra.html'), ('Differential Equations', 'Differential_Equations.html'), ('Numerical Methods', 'Numerical_Methods.html')
EARLIER = {1: [(PH1, 7), (DY, 3)], 2: [(C2, 7), (PH1, 6)], 3: [(NU, 2), (C2, 7)], 4: [(DY, 4), (PH1, 7)], 5: [(C3P, 1), (LA, 1)], 6: [(DY, 6), (PH1, 5)], 7: [(DE, 7), (PH1, 6)],
           8: [(PH1, 2), (LA, 3)], 9: [(PH1, 7), (DY, 5)], 10: [(PH1, 4), (DY, 5)]}
TOOLKIT = {'id': 'orbit-toolkit', 'title': SAME('Orbital Mechanics Toolkit'),
           'intro': SAME('Short refreshers on the units, scaling, vectors, derivatives and logarithms that Orbital Mechanics uses every week, with worked examples and practice you can check on this page. They add to the textbooks and do not replace them: each one names the section to read.')}

# ---------------------------------------------------------------- sources: url -> (author, year, title)
PHET, OCW = 'PhET Interactive Simulations, University of Colorado Boulder', 'MIT OpenCourseWare'
BOOK = 'https://openstax.org/details/books/university-physics-volume-1'
UP = 'https://openstax.org/books/university-physics-volume-1/pages/'
OPEN = {UP + '13-5-keplers-laws-of-planetary-motion': ('13.5 Kepler’s laws of planetary motion', 'University physics volume 1'),
        UP + '13-4-satellite-orbits-and-energy': ('13.4 Satellite orbits and energy', 'University physics volume 1'),
        UP + '9-7-rocket-propulsion': ('9.7 Rocket propulsion', 'University physics volume 1')}
PH = 'https://phet.colorado.edu/en/simulations/'
BSF, L9 = 'https://science.nasa.gov/learn/basics-of-space-flight/', 'https://science.nasa.gov/mission/landsat-9/'
O346, O1607 = 'https://ocw.mit.edu/courses/16-346-astrodynamics-fall-2008/', 'https://ocw.mit.edu/courses/16-07-dynamics-fall-2009/'
WEB = {
    O346: (OCW, '2008', '16.346 Astrodynamics (Fall 2008)'),
    O1607: (OCW, '2009', '16.07 Dynamics (Fall 2009)'),
    BSF: ('NASA Science', 'n.d.', 'Basics of space flight'),
    BSF + 'chapter5-1/': ('NASA Science', '2026, November 6', 'Chapter 5: Planetary orbits. In Basics of space flight'),
    'https://eyes.nasa.gov/apps/solar-system/': ('NASA Jet Propulsion Laboratory', 'n.d.', 'NASA’s eyes on the solar system'),
    'https://orbitaldebris.jsc.nasa.gov/': ('NASA Johnson Space Center', 'n.d.', 'NASA orbital debris program office'),
    L9: ('NASA Science', '2026, September 17', 'Landsat 9'),
    'https://www.nesdis.noaa.gov/our-satellites/currently-flying/geostationary-satellites': ('NOAA National Environmental Satellite, Data, and Information Service', 'n.d.', 'Geostationary satellites'),
    'https://www.nasa.gov/headquarters/library/find/bibliographies/space-debris/': ('NASA Headquarters Library', '2023, November 3', 'Space debris'),
    'https://www.fcc.gov/document/fcc-adopts-new-5-year-rule-deorbiting-satellites-0': ('Federal Communications Commission', '2022, September 30', 'FCC adopts new ‘5-year rule’ for deorbiting satellites (Report and Order FCC-22-74)'),
    'https://science.nasa.gov/mission/dart/': ('NASA Science', 'n.d.', 'Double Asteroid Redirection Test (DART)'),
    'https://www.nasa.gov/news-release/nasa-confirms-dart-mission-impact-changed-asteroids-motion-in-space/': ('NASA', '2022, October 11', 'NASA confirms DART mission impact changed asteroid’s motion in space'),
    'https://www.nasa.gov/science-research/planetary-science/nasas-dart-data-validates-kinetic-impact-as-planetary-defense-method/': ('NASA', '2023', 'NASA’s DART data validates kinetic impact as planetary defense method'),
    'https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/rocket-thrust/': ('NASA Glenn Research Center', 'n.d.', 'Rocket thrust'),
    'https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9':
        ('National Institute of Standards and Technology', 'n.d.', 'NIST guide to the SI, Appendix B.9: Factors for units listed by kind of quantity or field of science'),
    'https://www.osha.gov/walking-working-surfaces': ('Occupational Safety and Health Administration', 'n.d.', 'Walking-working surfaces'),
    PH + 'gravity-and-orbits': (PHET, 'n.d.', 'Gravity and orbits'), PH + 'keplers-laws': (PHET, 'n.d.', 'Kepler’s laws'), PH + 'my-solar-system': (PHET, 'n.d.', 'My solar system'),
}
# the reading named with each unit's quiz answers, already used by that unit
_K, _E, _B, _B5 = (UP + '13-5-keplers-laws-of-planetary-motion', 'OpenStax University Physics Volume 1, 13.5 Kepler’s laws of planetary motion'), (UP + '13-4-satellite-orbits-and-energy', 'OpenStax University Physics Volume 1, 13.4 Satellite orbits and energy'), (BSF, 'NASA: Basics of Space Flight'), (BSF + 'chapter5-1/', 'NASA Basics of Space Flight, Chapter 5: Planetary orbits')
READ = {1: _K, 2: _E, 3: _K, 4: _B, 5: _B, 6: (UP + '9-7-rocket-propulsion', 'OpenStax University Physics Volume 1, 9.7 Rocket propulsion'), 7: _B5, 8: (L9, 'NASA Science: Landsat 9'), 9: _B, 10: ('https://orbitaldebris.jsc.nasa.gov/', 'NASA Orbital Debris Program Office')}


# ---------------------------------------------------------------- the page's own text follows scripts/courses/orbit.py
def sync(s):
    """Every string, table and formula that differs between orbit.py at BASE and orbit.py now, carried onto the page, so the source and
    the page cannot drift apart. Each old piece must be found exactly once in its section. New examples are added."""
    import orbit as new
    ns = {}
    exec(W.git('scripts/courses/orbit.py'), ns)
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
    if url == BOOK:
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


def nasa_note(series):
    return f'Published by <bdi lang="en" dir="ltr">{E(series)}</bdi>. Linked for free study only; NASA does not endorse Saving Planets.'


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
    """six approved panels as this course's own copy (no shared toolkit file is changed). The lines that name another course's topics are
    replaced, and so are the lines TOOLKIT-001 found without their conditions, so that this new page does not repeat them."""
    import copy
    pick = {p['id']: copy.deepcopy(p) for src, ids in ((W.P1, ('tk-units', 'tk-prop', 'tk-vec', 'tk-antideriv')), (C3, ('tk-derivs',)), (W.C2, ('tk-explog',)))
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
    put('tk-prop', 'explain', 1, 'Examples: wind power', 'Each proportion holds only while everything else stays fixed. Wind power ∝ v³ for a fixed air density and rotor area; gravity ∝ 1/r² outside a planet of fixed mass; a pendulum’s period ∝ √L for small swings; a spring’s period ∝ √m for an ideal spring. In this course, an orbit’s period ∝ a^1.5 around the same central body: make a four times larger and T is eight times longer.')
    item('tk-prop', 'practice', 0, 0, 'A pendulum is made four times longer. What happens to its period?', 'A pendulum making small swings is made four times longer. What happens to its period?')
    item('tk-prop', 'practice', 2, 0, 'A turbine’s radius doubles. What happens to the wind power it can capture?', 'A turbine’s radius doubles in the same wind, at the same power coefficient. What happens to the wind power it can capture?')
    item('tk-prop', 'practice', 3, 0, 'The mass on a spring is made four times larger. What happens to the period?', 'The mass on an ideal spring is made four times larger. What happens to the period?')
    put('tk-derivs', 'explain', 0, 'A partial derivative', 'The derivative f′(x) is the slope of the tangent line. This course uses it in Newton’s method for Kepler’s equation, where the derivative of E − e sin E is 1 − e cos E.')
    put('tk-vec', 'explain', 1, 'The dot product', 'The dot product A · B = AₓBₓ + A_yB_y = AB cos θ is a single number. In this course, the angle between two velocities sets the cost of a plane change through |A − B|² = A² + B² − 2AB cos θ.')
    put('tk-antideriv', 'explain', 0, 'Going the other way', 'Going the other way, v(t) = v₀ + ∫a dt and x(t) = x₀ + ∫v dt, both from time 0 to t; the starting values fix the constant of integration. The area under a velocity–time graph is the displacement.')
    put('tk-antideriv', 'explain', 1, 'Work is the integral', 'For motion along a line, the work of a force is W = ∫Fₓ dx, with Fₓ the part of the force along the line. An outside force that slowly stretches an ideal spring from 0 to x is F = kx, so its work is ½kx².')
    pick['tk-antideriv']['explain'].append(SAME('The power rule ∫tⁿ dt = tⁿ⁺¹/(n + 1) + C holds for every power except n = −1. The integral of 1/t is ln|t| + C, and that is where the logarithm in the rocket equation comes from.'))
    put('tk-antideriv', 'tex', None, 'v=v_0', 'v=v_0+\\int_0^t a\\,dt,\\quad x=x_0+\\int_0^t v\\,dt,\\quad \\int t^n\\,dt=\\frac{t^{n+1}}{n+1}+C\\;(n\\neq -1),\\quad W=\\int F_x\\,dx')
    put('tk-antideriv', 'textx', None, 'v = v₀', 'v = v₀ + ∫a dt, x = x₀ + ∫v dt, ∫tⁿ dt = tⁿ⁺¹/(n + 1) + C (n ≠ −1), W = ∫Fₓ dx')
    item('tk-antideriv', 'practice', 2, 0, 'Find the work to stretch a spring (k = 50 N/m) from 0 to 0.20 m.', 'Find the work done by an outside force that slowly stretches an ideal spring (k = 50 N/m) from 0 to 0.20 m.')
    pick['tk-explog']['explain'] = [
        SAME('eˣ and ln x undo each other. For positive numbers, logarithms turn products into sums and powers into multiples, and ln(a/b) = ln a − ln b. This course uses them in the rocket equation.'),
        SAME('To solve for a quantity raised to a power, take the matching root of both sides: r³ = 8 gives r = 8^(1/3) = 2. To solve ln(m_i/m_f) = x, use m_i/m_f = e^x.')]
    item('tk-explog', 'practice', 1, 0, 'Write ln(x²√y) as a sum.', 'Write ln(x²√y) as a sum, for x > 0 and y > 0.')
    return [pick[k] for k in ('tk-units', 'tk-prop', 'tk-vec', 'tk-derivs', 'tk-explog')]   # tk-antideriv is not used in this course


LONG = re.compile(r'([A-Za-zστρΔεκ])_(esc|circ|sid|Sun|SS|sp|day|sat|pass|repeat|revisit|min|max)(?![A-Za-z0-9])')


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
    random.Random(f'Saving Planets Orbital Mechanics u{n}').shuffle(slots)
    f, quiz = (lambda t: sub(tplus.sub_text(pre(t)))), []
    for j, ((q, key, a, b, c, why), pos) in enumerate(zip(UNITS[n]['quiz'], slots)):
        opts = [a, b, c]
        random.Random(f'Saving Planets Orbital Mechanics u{n} q{j}').shuffle(opts)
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
    for a, b in {'S = 1/1/T₁-1/T₂': 'S = 1/(1/T₁ − 1/T₂)', 'a = r₁+r₂/2': 'a = (r₁ + r₂)/2', 'r̈ = -μ/r³r': 'r̈ = −μr/r³', 'v² = μ(2/r-1/a)': 'v² = μ(2/r − 1/a)'}.items():   # banner formulas: the first two were wrong without their brackets
        n = 0
        for x in dict.fromkeys((a, a.replace("'", '&#x27;'), a.replace("'", '&#39;'))):
            n += s.count(x); s = s.replace(x, b)
        assert n, a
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
    s = s.replace('<!-- SPFB:START -->', f'<style id="orbit-check-style">{aero101_bank.CHECK_CSS}</style><!-- SPFB:START -->', 1)
    assert 'orbit-check-style' in s and 'check.js?v=' in s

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
        ref = f'<p class="crs-refresh">Need a refresher? Review {links} in the Orbital Mechanics Toolkit, or go back to {back}.</p>'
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
    s = one(r'(<nav class="cux-toc".*?<ol>)', lambda m: m[1] + f'<li><a class="cux-go" href="#{TOOLKIT["id"]}">Orbital Mechanics Toolkit</a></li>', s)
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
