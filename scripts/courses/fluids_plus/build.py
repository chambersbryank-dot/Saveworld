#!/usr/bin/env python3
"""Fluid Mechanics (ENGR 330): English Template+ content on the approved Calc I design (build plan approved Dec 25 2026).

    NODE_PATH=<folder with katex> python3 scripts/courses/fluids_plus/build.py

Input = Fluid_Mechanics.html at BASE, read from git, so a rerun gives the same result. Writes the English page, its ten
quiz/flashcard banks, its formula file and the film metadata. Model: Thermodynamics (thermo_plus/wrapup.py), whose player,
toolkit and source-numbering helpers are reused here. The other five languages are untouched until the English is approved.
Then run: python3 scripts/build-critical.py --only Fluid_Mechanics.html

Film facts (read Dec 25 2026): video IDs, titles, lengths and license ("Creative Commons Attribution-NonCommercial-ShareAlike",
no version given) from each lecture's page on nptel.ac.in; the Yale lecture from Physics I. Dates: NPTEL pages give no upload
day, so only the year of the course's first run is shown (course statistics: 112105269 Jan-Apr 2017, 112105206 Jul-Sep 2016;
105105203 from noc20-ce30, Jan-Apr 2020). An exact day is never guessed.
Fluid Machines: NPTEL now lists S. Chakraborty (2021 rerun), but the 2016 videos are S. K. Som's (named on the lecture's own
YouTube thumbnail and on the earlier runs' course pages), so he is the author cited.
"""
import html
import importlib.util
import json
import random
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import urlparse

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path[:0] = [str(ROOT / 'scripts'), str(ROOT / 'scripts' / 'courses')]
import tplus  # noqa: E402
from calc3_plus.toolkit import PANELS as C3  # noqa: E402
from fluids_plus.units_1_5 import U as UA  # noqa: E402
from fluids_plus.units_6_10 import U as UB  # noqa: E402
from glossary_dl import glossary_dl, regroup  # noqa: E402
from kx_external import externalize  # noqa: E402
import thermo_plus.wrapup as W  # noqa: E402

PAGE, CID = 'Fluid_Mechanics.html', 'fluids'
BASE = 'cab45d64897269e4214b09f848d82da7b935af57'   # origin/main, Dec 25 2026 (#861)
UNITS = {**UA, **UB}
E, FN, T = tplus.E, tplus.FN, tplus.T
CC = W.CC

# ---------------------------------------------------------------- films
IFM = ('Introduction to Fluid Mechanics (2017), IIT Kharagpur / NPTEL', 'Chakraborty, S.', 'https://nptel.ac.in/courses/112105269')
MACH = ('Fluid Machines (2016), IIT Kharagpur / NPTEL', 'Som, S. K.', 'https://nptel.ac.in/courses/112105206')
HYDR = ('Hydraulic Engineering (2020), IIT Kharagpur / NPTEL', 'Afzal, M. S.', 'https://nptel.ac.in/courses/105105203')
IFE = ('Introduction to Fluid Mechanics and Fluid Engineering, IIT Kharagpur / NPTEL', 'Chakraborty, S.', 'https://nptel.ac.in/courses/112105183')
NPTEL = {c[0]: c for c in (IFM, MACH, HYDR, IFE)}
# id: (title on the publisher's lecture page, course, year or date, length)
FILMS = {
    'G3BWMmhAZt8': ('Lecture 7: Viscosity, Newtonian fluid', IFM[0], '2017', '31:00'),
    'HrB6yZheVCU': ('Lecture 12: Surface Tension (Part I)', IFM[0], '2017', '30:14'),
    'GLwShVSxUuw': ('Lecture 14: Governing equation of fluid statics', IFM[0], '2017', '35:08'),
    '5fTOGW5CJ3w': ('Lecture 16: Force on a surface immersed in fluid (Part I)', IFM[0], '2017', '33:51'),
    'lfXDJKKPGfY': ("20. Fluid Dynamics and Statics and Bernoulli's Equation", W.YALE, '2008-09-23', '1:12:31'),
    'q3Xm0lNDyn8': ('Lecture 32: Bernoulli’s equation (Part I)', IFM[0], '2017', '32:41'),
    '-zD7-rK82Ts': ('Lecture 41: Reynolds Transport Theorem (RTT)', IFM[0], '2017', '41:01'),
    'yxT6qTCt_M8': ('Lecture 45: Application of RTT: Conservation of linear momentum', IFM[0], '2017', '37:14'),
    'NFIGtFqyiXY': ('Lecture 29: Stream Function', IFM[0], '2017', '20:45'),
    'PazPlQe6fLQ': ('Lecture 51: Navier-Stokes equation (Part I)', IFM[0], '2017', '43:49'),
    'upPRVzGdLkQ': ('Lecture 59: Principle of Similarity and Dynamical Analysis (Part I)', IFM[0], '2017', '32:14'),
    'ylP9UZTK6X4': ('Lecture 55: Pipe Flow (Part I)', IFM[0], '2017', '33:51'),
    '8X9nLf7qrbk': ('Lecture 22: Matching of Pump and System Characteristics', MACH[0], '2016', '29:04'),
    '0RinzIakgKk': ('Lecture 23: Diffuser and Cavitation', MACH[0], '2016', '27:42'),
    'VmFQ-HSLltg': ('Lecture 17: Boundary Layer Theory', HYDR[0], '2020', '32:48'),
    'CAZNIuQTE-0': ('Lecture 28: Introduction to Open Channel Flow and Uniform Flow', HYDR[0], '2020', '29:56'),
    'miSsmykAhZA': ('Lecture 34: Non-uniform flow and hydraulic jump', HYDR[0], '2020', '31:22'),
}
SAME = lambda s: {k: s for k in W.LANGS}  # noqa: E731  English pass: the other languages come with the translation
UNIT_FILMS = {
    1: [('G3BWMmhAZt8', 'What viscosity is and what makes a fluid Newtonian: the idea behind τ = μ du/dy in this unit.'),
        ('HrB6yZheVCU', 'Surface tension, the property behind this unit’s capillary-rise and droplet problems.')],
    2: [('GLwShVSxUuw', 'The equation that governs a fluid at rest. This unit uses it as dp/dz = −ρg and p = p₀ + ρgh.'),
        ('5fTOGW5CJ3w', 'The pressure force on a surface under water, which is what every gate and dam wall must resist.')],
    3: [('lfXDJKKPGfY', 'Pressure in a fluid, the hydraulic press, Archimedes’ principle, continuity and Bernoulli’s equation. The first half is also a good review of Unit 2.'),
        ('q3Xm0lNDyn8', 'The first of three lectures on Bernoulli’s equation. Watch for the conditions it needs, listed in this unit’s key concepts.')],
    4: [('-zD7-rK82Ts', 'The Reynolds transport theorem, which carries the laws for a fixed mass over to a control volume.'),
        ('yxT6qTCt_M8', 'The theorem applied to linear momentum: the basis for the forces on plates, vanes, bends and nozzles.')],
    5: [('NFIGtFqyiXY', 'The stream function, which describes a two-dimensional incompressible flow with a single quantity.'),
        ('PazPlQe6fLQ', 'The first of four lectures on the Navier–Stokes equation, the central equation of this unit.')],
    6: [('upPRVzGdLkQ', 'Similarity between a model and the real thing, and why matching dimensionless groups makes model tests useful.')],
    7: [('ylP9UZTK6X4', 'The first of four lectures on pipe flow, the subject of this unit’s friction and head-loss problems.')],
    8: [('8X9nLf7qrbk', 'Head and power curves of a centrifugal pump, the system curve, and how a change of speed moves the operating point.'),
        ('0RinzIakgKk', 'The diffuser of a centrifugal pump, cavitation, and net positive suction head.')],
    9: [('VmFQ-HSLltg', 'The boundary layer, the thin region near a wall where friction drag begins.')],
    10: [('CAZNIuQTE-0', 'Open channels and uniform flow, the setting for Manning’s equation.'),
         ('miSsmykAhZA', 'Flow whose depth changes along the channel, and the hydraulic jump.')],
}
# companion lectures: text and a source number only (title, course, lesson number, length on nptel.ac.in)
MORE = {
    1: ('Lecture 9: Non-Newtonian fluids', IFM, 87745, '30:18'), 2: ('Lecture 19: Stability of solid bodies in fluid (Part II)', IFM, 87755, '27:41'),
    3: ("Lecture 38: Application of Bernoulli's equation (Part I)", IFM, 87774, '34:59'), 4: ('Lecture 49: Application of RTT: Conservation of angular momentum', IFM, 87785, '32:21'),
    5: ('Some Exact Solutions of Navier Stokes Equation', IFE, 86785, '58:38'), 6: ('Lecture 60: Principle of Similarity and Dynamical Analysis (Part II)', IFM, 87796, '26:07'),
    7: ('Lecture 57: Pipe Flow (Part III)', IFM, 87793, '42:03'), 8: ('Lecture 21: Characteristics of a Centrifugal Pump', MACH, 86917, '21:55'),
    9: ('Flow past Immersed Bodies (Contd.)', IFE, 86796, '59:20'), 10: ('Lecture 35: Non-uniform flow and hydraulic jump (Contd.)', HYDR, 23306, '28:36'),
}

# ---------------------------------------------------------------- refresher: approved panels plus the earlier courses
REFRESH = {1: ['tk-units', 'tk-prop'], 2: ['tk-antideriv', 'tk-units'], 3: ['tk-units', 'tk-prop'], 4: ['tk-vec', 'tk-units'], 5: ['tk-derivs', 'tk-antideriv'],
           6: ['tk-prop', 'tk-units'], 7: ['tk-explog', 'tk-prop'], 8: ['tk-prop', 'tk-units'], 9: ['tk-prop', 'tk-vec'], 10: ['tk-explog', 'tk-derivs']}
P1, C3P, TH = ('Physics I', 'Physics_I.html'), ('Calculus III', 'Calculus_III.html'), ('Thermodynamics', 'Thermodynamics.html')
EARLIER = {1: [(P1, 8)], 2: [(P1, 3), (P1, 8)], 3: [(P1, 4), (TH, 5)], 4: [(P1, 5), (P1, 6)], 5: [(C3P, 3), (C3P, 7)], 6: [(P1, 1)], 7: [(P1, 8), (TH, 5)],
           8: [(TH, 1), (TH, 5)], 9: [(P1, 3), (P1, 4)], 10: [(P1, 4), (P1, 5)]}
TOOLKIT = {'id': 'fluids-toolkit', 'title': SAME('Fluid Mechanics Toolkit'),
           'intro': SAME('Short refreshers on the units, vectors, calculus and scaling from Physics I and Calculus that Fluid Mechanics uses every week, with worked examples and practice you can check on this page. They add to the textbooks and do not replace them: each one names the section to read.')}

# ---------------------------------------------------------------- sources: url -> (author, year, title, note)
UP = 'https://openstax.org/books/university-physics-volume-1/pages/'
OSX = {UP + '14-1-fluids-density-and-pressure': '14.1', UP + '14-2-measuring-pressure': '14.2', UP + '14-4-archimedes-principle-and-buoyancy': '14.4',
       UP + '14-5-fluid-dynamics': '14.5', UP + '14-6-bernoullis-equation': '14.6', UP + '14-7-viscosity-and-turbulence': '14.7'}
BOOK = 'https://openstax.org/details/books/university-physics-volume-1'
DOE, NASA, PHET, OCW = 'U.S. Department of Energy', 'NASA Glenn Research Center', 'PhET Interactive Simulations, University of Colorado Boulder', 'MIT OpenCourseWare'
WEB = {
    'https://ocw.mit.edu/courses/2-06-fluid-dynamics-spring-2013/': (OCW, '2013', '2.06 Fluid dynamics (Spring 2013)'),
    'https://ocw.mit.edu/courses/1-060-engineering-mechanics-ii-spring-2006/': (OCW, '2006', '1.060 Engineering mechanics II (Spring 2006)'),
    'https://ocw.mit.edu/courses/2-25-advanced-fluid-mechanics-fall-2013/': (OCW, '2013', '2.25 Advanced fluid mechanics (Fall 2013)'),
    'https://www.energy.gov/eere/water/how-hydropower-works': (DOE, 'n.d.', 'How hydropower works'),
    'https://www.energy.gov/eere/water/types-hydropower-plants': (DOE, 'n.d.', 'Types of hydropower plants'),
    'https://www.energy.gov/eere/water/pumped-storage-hydropower': (DOE, 'n.d.', 'Pumped storage hydropower'),
    'https://www.energy.gov/eere/water/marine-energy-basics': (DOE, 'n.d.', 'Marine energy basics'),
    'https://www.energy.gov/cmei/water/marine-energy-resource-assessment-and-characterization': (DOE, 'n.d.', 'Marine energy resource assessment and characterization'),
    'https://www.energy.gov/eere/iedo/pump-systems': (DOE, 'n.d.', 'Pump systems'),
    'https://www.energy.gov/eere/wind/how-do-wind-turbines-work': (DOE, 'n.d.', 'How do wind turbines work?'),
    'https://www.epa.gov/watersense/fix-leak-week': ('U.S. Environmental Protection Agency', 'n.d.', 'Fix a Leak Week'),
    'https://oceanservice.noaa.gov/education/tutorial_currents/05conveyor1.html': ('NOAA National Ocean Service', 'n.d.', 'Currents: Thermohaline circulation'),
    'https://www.osha.gov/walking-working-surfaces': ('Occupational Safety and Health Administration', 'n.d.', 'Walking-working surfaces'),
    'https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9':
        ('National Institute of Standards and Technology', 'n.d.', 'NIST guide to the SI, Appendix B.9: Factors for units listed by kind of quantity or field of science'),
    'https://www.grc.nasa.gov/www/k-12/airplane/conmo.html': (NASA, 'n.d.', 'Conservation of momentum'),
    'https://www.grc.nasa.gov/www/k-12/airplane/airsim.html': (NASA, 'n.d.', 'Similarity parameters'),
    'https://www.grc.nasa.gov/www/k-12/airplane/dragsphere.html': (NASA, 'n.d.', 'Drag of a sphere'),
    'https://www.grc.nasa.gov/www/k-12/airplane/boundlay.html': (NASA, 'n.d.', 'Boundary layer'),
    'https://phet.colorado.edu/en/simulations/density': (PHET, 'n.d.', 'Density'),
    'https://phet.colorado.edu/en/simulations/buoyancy': (PHET, 'n.d.', 'Buoyancy'),
    'https://phet.colorado.edu/en/simulations/under-pressure': (PHET, 'n.d.', 'Under pressure'),
    'https://phet.colorado.edu/en/simulations/fluid-pressure-and-flow': (PHET, 'n.d.', 'Fluid pressure and flow'),
}
# the reading named with each unit's quiz answers, already used by that unit
READ = {1: (UP + '14-7-viscosity-and-turbulence', 'OpenStax University Physics Volume 1, 14.7 Viscosity and Turbulence'),
        2: (UP + '14-4-archimedes-principle-and-buoyancy', 'OpenStax University Physics Volume 1, 14.4 Archimedes’ Principle and Buoyancy'),
        3: (UP + '14-6-bernoullis-equation', 'OpenStax University Physics Volume 1, 14.6 Bernoulli’s Equation'),
        4: ('https://ocw.mit.edu/courses/2-06-fluid-dynamics-spring-2013/', 'MIT OpenCourseWare 2.06 Fluid Dynamics (Spring 2013)'),
        5: ('https://ocw.mit.edu/courses/2-06-fluid-dynamics-spring-2013/', 'MIT OpenCourseWare 2.06 Fluid Dynamics (Spring 2013)'),
        6: ('https://www.grc.nasa.gov/www/k-12/airplane/airsim.html', 'NASA Glenn: Similarity parameters'),
        7: ('https://ocw.mit.edu/courses/1-060-engineering-mechanics-ii-spring-2006/', 'MIT OpenCourseWare 1.060 Engineering Mechanics II (Spring 2006)'),
        8: ('https://ocw.mit.edu/courses/1-060-engineering-mechanics-ii-spring-2006/', 'MIT OpenCourseWare 1.060 Engineering Mechanics II (Spring 2006)'),
        9: ('https://www.grc.nasa.gov/www/k-12/airplane/boundlay.html', 'NASA Glenn: Boundary layer'),
        10: ('https://ocw.mit.edu/courses/1-060-engineering-mechanics-ii-spring-2006/', 'MIT OpenCourseWare 1.060 Engineering Mechanics II (Spring 2006)')}

def more_sources(x, o, u):
    """sources added after BASE to a unit's planet card: one more link at the end of its Sources line (English and translations)"""
    old, new = o['planet']['src'], u['planet']['src']
    assert new[:len(old)] == old, u['id']
    for title, url in new[len(old):]:
        last = f'href="{E(old[-1][1])}"'
        a = x.index('crs-planet'); i = x.index(last, a); i = x.index('</a>', i) + 4
        x = x[:i] + f' · <a href="{E(url)}" rel="noopener">{E(title)}</a>' + x[i:]
    return x


# ---------------------------------------------------------------- the page's own text follows scripts/courses/fluids.py
def sync(s):
    """Every string, table and formula that differs between fluids.py at BASE and fluids.py now, carried onto the page,
    so the source and the page cannot drift apart. Asserts that each old piece is found exactly once in its section."""
    import fluids as new
    from types import SimpleNamespace
    ns = {}
    exec(W.git('scripts/courses/fluids.py'), ns)
    old = SimpleNamespace(**{k: ns[k] for k in ('UNITS', 'LABS', 'EXAMS', 'FORMULAS', 'GLOSSARY')})
    spec = importlib.util.spec_from_file_location('tex_plain_mod', ROOT / 'scripts/tex-plain.py')
    tp = importlib.util.module_from_spec(spec); spec.loader.exec_module(tp)
    lis = lambda xs: ''.join(f'<li>{E(x)}</li>' for x in xs)  # noqa: E731
    math = lambda t: f'<div class="crs-math">{tplus.tex_slot(t)}</div>'  # noqa: E731
    figs = lambda eqs: ''.join(f'<figure class="crs-eq">{math(t)}<p class="crs-eqtext" dir="ltr">{E(tp.tex_plain(t))}</p><figcaption>{E(c)}</figcaption></figure>' for t, c in eqs)  # noqa: E731
    rows = lambda t: ('<thead><tr>' + ''.join(f'<th scope="col">{E(h)}</th>' for h in t[0]) + '</tr></thead><tbody>'  # noqa: E731
                      + ''.join('<tr>' + ''.join(f'<td>{E(c)}</td>' for c in r) + '</tr>' for r in t[1]) + '</tbody>')

    def section(start, end, f):
        nonlocal s
        a = s.index(start); b = s.index(end, a)
        s = s[:a] + f(s[a:b]) + s[b:]

    def swap(x, a, b, wrap='{}'):
        if a == b:
            return x
        a, b = wrap.format(a), wrap.format(b)
        assert x.count(a) == 1, (x.count(a), a[:120])
        return x.replace(a, b)

    def between(x, a, b, body):
        i = x.index(a) + len(a)
        return x[:i] + body + x[x.index(b, i):]

    for o, u in zip(old.UNITS, new.UNITS, strict=True):
        def unit(x):
            x = swap(x, lis(o['concepts']), lis(u['concepts']))
            if o['eqs'] != u['eqs']:
                x = between(x, '<h3>Key equations</h3>', '<h3>Worked examples', figs(u['eqs']))
            for p, q in zip(o['worked'], u['worked'], strict=True):
                x = swap(x, E(p['q']), E(q['q']), '</strong> {}</p>')
                x = swap(x, lis(p['steps']), lis(q['steps']), '<ol>{}</ol>')
                x = swap(x, E(p['a']), E(q['a']), '</strong> {}</p>')
            for p, q in zip(o['practice'], u['practice'], strict=True):
                x = swap(x, E(p[0]), E(q[0]), '<li><p>{}</p>')
                x = swap(x, E(p[1]), E(q[1]), '</summary><p>{}</p>')
            for p, q in zip(o['misc'], u['misc'], strict=True):
                x = swap(x, E(p[1]), E(q[1]), '</span> {}</p>')
            for p, q in zip(o['planet']['text'], u['planet']['text'], strict=True):
                x = swap(x, E(p), E(q), '<p>{}</p>')
            x = more_sources(x, o, u)
            return x
        assert all(o[k] == u[k] for k in ('title', 'weeks', 'summary', 'objectives', 'res')), o['id']
        section(f'<section class="crs-unit" id="{u["id"]}"', '</section></details>', unit)
    for o, u in zip(old.LABS, new.LABS, strict=True):
        def lab(x):
            x = swap(x, E(o['goal']), E(u['goal']), '</strong> {}</p>')
            if o['eq'] != u['eq']:
                x = between(x, '</p><figure', '<h4>Procedure</h4>', '\x02').replace('<figure\x02', figs([u['eq']]))
            x = swap(x, lis(o['steps']), lis(u['steps']), '<ol>{}</ol>')
            x = swap(x, rows(o['table']), rows(u['table']))
            x = swap(x, E(o['note']), E(u['note']), '<p class="crs-note">{}</p>')
            return swap(x, lis(o['calc']), lis(u['calc']), '<ol>{}</ol>')
        assert all(o[k] == u[k] for k in ('title', 'week', 'safety', 'home', 'sims', 'planet')), o['id']
        section(f'<div class="crs-card crs-lab" id="{u["id"]}"', '<p class="crs-planet-s">', lab)
    for (_, o), (_, u) in zip(old.EXAMS, new.EXAMS, strict=True):
        for p, q in zip(o, u, strict=True):
            assert p[1:] == q[1:]
            section('<section id="exam"', '</section>', lambda x, p=p, q=q: swap(x, E(p[0]), E(q[0]), '<li><p>{}</p>'))
    if old.FORMULAS != new.FORMULAS:
        section('<section id="formulas">', '</section>', lambda x: between(x, '<div class="crs-fs">', '</div><h3>Constants</h3>', ''.join(map(math, new.FORMULAS))))
    for p, q in zip(old.GLOSSARY, new.GLOSSARY, strict=True):
        assert p[0] == q[0]
        section('<section id="glossary">', '</section>', lambda x, p=p, q=q: swap(x, E(p[1]), E(q[1]), '<dd>{}</dd>'))
    return s


def one(pat, rep, s, n=1, flags=re.S):
    s, k = re.subn(pat, rep, s, flags=flags)
    assert k == n, (k, pat[:80])
    return s


def bib(author, year, title, url, kind=''):
    dot = '' if title.endswith('?') and not kind else '.'
    return f'<span class="crs-bib"><bdi lang="en" dir="ltr">{E(author)}{"" if author.endswith(".") else "."} ({year}). <i>{E(title)}</i>{kind}{dot} <a href="{E(url)}" rel="noopener">{E(url)}</a></bdi></span>'


def web_entry(url):
    if url in OSX or url == BOOK:
        if url == BOOK:
            b, note = bib('Moebs, W., Ling, S. J., & Sanny, J.', '2016', 'University physics volume 1', url).replace('</i>.', '</i>. OpenStax.'), 'Linked as the course textbook; not reproduced here.'
            return f'{b} <span class="crs-srcnote">License: <a href="{CC}" rel="noopener license"><bdi dir="ltr">CC BY-NC-SA 4.0</bdi></a>. <span lang="en" dir="ltr">Access for free at openstax.org.</span> {note}</span>'
        sec, B = OSX[url], W.BOOKS['up1']
        return FN.osx_entry(FN.T['en'], url, FN.sentence_case(f'{sec} {B["secs"][sec]}'), B['authors'], B['title'], B.get('yr', '2016'))
    a, y, t = WEB[url]
    if a == OCW:
        note = (f'License: <a href="{CC}" rel="noopener license"><bdi dir="ltr">CC BY-NC-SA 4.0</bdi></a> · <a href="{W.AW.OCW_TERMS}" rel="noopener">Terms of use</a>. '
                'Linked for free study only; Saving Planets is not affiliated with or endorsed by MIT.')
    else:
        note = 'Linked reference; not reproduced here. Listing a source is not an endorsement.'
    return f'{bib(a, y, t, url)} <span class="crs-srcnote">{note}</span>'


def nptel_note(course):
    name, _, url = NPTEL[course]
    return (f'From <bdi lang="en" dir="ltr">{E(name)}</bdi>. License, as stated on the course page: <a href="{url}" rel="noopener license"><bdi dir="ltr">CC BY-NC-SA</bdi></a>. '
            'Linked for free study only; Saving Planets is not affiliated with or endorsed by NPTEL or IIT Kharagpur.')


yale_entry = W.film_entry


def film_entry(lang, fid):
    title, series, when, _ = FILMS[fid]
    if series == W.YALE:
        return yale_entry(lang, fid)
    b = bib(NPTEL[series][1], when, title, f'https://www.youtube.com/watch?v={fid}', ' [Video]. NPTEL, IIT Kharagpur. YouTube')
    return f'{b} <span class="crs-srcnote">{nptel_note(series)}</span>'


def lesson_entry(title, course, num, length):
    y = re.search(r'\((\d{4})\)', course[0])
    b = bib(course[1], y[1] if y else 'n.d.', title, f'{course[2]}/lesson/{num}', f' [Video, {length}]. NPTEL, IIT Kharagpur')
    return f'{b} <span class="crs-srcnote">{nptel_note(course[0])}</span>'


# ---------------------------------------------------------------- the shared helpers, given this course's data
W.FILMS = {k: v[:3] for k, v in FILMS.items()}
W.UNIT_FILMS = {n: [(f, SAME(t)) for f, t in v] for n, v in UNIT_FILMS.items()}
W.TOOLKIT = TOOLKIT
W.film_entry = film_entry
W.BASE, W.PAGE = BASE, PAGE
W.BOOKS['up1'] = dict(W.BOOKS['up1'], authors='Moebs, W., Ling, S. J., & Sanny, J.')   # the book's own author order


def panels():
    """six approved panels, English wording unchanged except three lines that named another course's topics"""
    import copy
    pick = {p['id']: copy.deepcopy(p) for src, ids in ((W.P1, ('tk-units', 'tk-prop', 'tk-vec', 'tk-antideriv')), (C3, ('tk-derivs',)), (W.C2, ('tk-explog',)))
            for p in src if p['id'] in ids}
    pick['tk-derivs']['explain'][0] = SAME('A partial derivative is an ordinary derivative taken while the other variables are held fixed. This course uses it for velocity fields, continuity and the Navier–Stokes equations, so the power, product, quotient and chain rules must be automatic.')
    pick['tk-explog']['explain'] = [
        SAME('eˣ and ln x undo each other. Logarithms turn products into sums and powers into multiples. That is how the friction-factor formulas in Unit 7, which hold log₁₀, are worked out.'),
        SAME('To solve for a quantity raised to a power, take the matching root of both sides: y³ = q²/g gives y = (q²/g)^(1/3). Fractional powers such as R^(2/3) in Manning’s equation follow the same rules.')]
    pick['tk-vec']['explain'][1] = SAME('The dot product A · B = AₓBₓ + A_yB_y = AB cos θ is a single number. Here it gives work, W = F · d, and the flow through a surface, V · n times the area.')
    return [pick[k] for k in ('tk-units', 'tk-prop', 'tk-vec', 'tk-derivs', 'tk-antideriv', 'tk-explog')]


def overlay(pages):
    """KaTeX 0.16 writes class overlay (the strokes of \\not and accents); the site's 0.17 stylesheet names it katex-overlay"""
    return {k: s.replace('<span class="overlay"', '<span class="katex-overlay"') for k, s in pages.items()}


def sub(t):
    """raw underscore subscripts that the shared rule leaves alone: x_(ab), V_θ2, C_p,max, (ṁV)_out"""
    t = re.sub(r'(?<=[A-Za-zΑ-ω)])_\(([^()<>]{1,12})\)', r'<sub>\1</sub>', t)
    t = re.sub(r'(?<=[A-Za-zΑ-ω])_(θ\d?|∞)', r'<sub>\1</sub>', t)
    return re.sub(r'(?<=[)\u0307ṁ])_(out|in)\b', r'<sub>\1</sub>', t)


def sub_page(s):
    b = s.index('<main'); c = s.index('</main>')
    parts = re.split(r'(<(?:script|style|template|annotation|svg)\b.*?</(?:script|style|template|annotation|svg)>|<[^>]*>)', s[b:c], flags=re.S)
    return s[:b] + ''.join(p if i % 2 else sub(p) for i, p in enumerate(parts)) + s[c:]


def bank(n, label):
    slots = list(range(4)) * 5
    random.Random(f'Saving Planets Fluids u{n}').shuffle(slots)
    f, quiz = (lambda t: sub(tplus.sub_text(t))), []
    for j, ((q, key, a, b, c, why), pos) in enumerate(zip(UNITS[n]['quiz'], slots)):
        opts = [a, b, c]
        random.Random(f'Saving Planets Fluids u{n} q{j}').shuffle(opts)
        opts.insert(pos, key)
        assert len({o.strip().casefold() for o in opts}) == 4, (n, q)
        quiz.append(dict(type='mc', topic=label, q=f(q), opts=[f(o) for o in opts], ok=pos, why=f(why), src=READ[n][0], srcName=READ[n][1]))
    cards = [dict(f=f(a), b=f(b)) for a, b in UNITS[n]['cards']]
    assert len(quiz) == len(cards) == 20 and Counter(q['ok'] for q in quiz) == {i: 5 for i in range(4)}
    return dict(quiz=quiz, cards=cards)


def content(n, extra):
    d = UNITS[n]
    title, course, num, length = MORE[n]
    key = f'web:{course[2]}/lesson/{num}'
    extra[key] = lambda lang, a=MORE[n]: lesson_entry(*a)
    k = len(UNIT_FILMS[n]) + 1
    o = ['<h3>Companion video lectures</h3><p>This free lecture is on its publisher’s site. Follow the source number to the Sources list, where the link is. No Saving Planets login is needed.</p>'
         f'<ul class="crs-how"><li><strong>Video <bdi dir="ltr">{n}.{k}</bdi>.</strong> {E(title)} ({E(course[0].split(" (")[0].split(", IIT")[0])}, IIT Kharagpur / NPTEL, {length})\x04{key}\x04</li></ul>',
         '<h3>Unit refresher glossary</h3>' + glossary_dl([(E(a), E(b)) for a, b in d['gloss']])]
    for j, (q, hint, steps, ans) in enumerate(d['tryit'], 1):
        o.append(f'<div id="u{n}-try{j}" class="crs-card crs-worked crs-tryit"><p class="crs-q"><strong>Try it {n}.{j}.</strong> {E(q)}</p>'
                 f'<details><summary class="btn">Show a hint</summary><p>{E(hint)}</p></details>'
                 '<details><summary class="btn">Show the full solution</summary><ol>' + ''.join(f'<li>{E(x)}</li>' for x in steps) + f'</ol><p class="crs-ans"><strong>Answer:</strong> {E(ans)}</p></details></div>')
    return ''.join(o)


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
    s = s.replace('<!-- SPFB:START -->', f'<style id="fluids-check-style">{aero101_bank.CHECK_CSS}</style><!-- SPFB:START -->', 1)
    assert 'fluids-check-style' in s and 'check.js?v=' in s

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
        ref = f'<p class="crs-refresh">Need a refresher? Review {links} in the Fluid Mechanics Toolkit, or go back to {back}.</p>'
        i = x.index('</p>', x.index('<p class="crs-print-row">')) + 4
        f = W.films('en', n)
        for fid, _ in UNIT_FILMS[n]:   # "Cite this video", APA: the lecturer, as in the Sources list, not the course name
            who = 'Shankar, R.' if FILMS[fid][1] == W.YALE else NPTEL[FILMS[fid][1]][1]
            f = one(r'(id="cite-apa-' + re.escape(fid) + r'"[^>]*>)[^<]*?\. (?=\(\d{4})', lambda m: m[1] + who + ' ', f)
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
    s = s.replace('<!-- OCW:START -->', W.toolkit('en', s, PAN, extra).replace('data-stick="calc"', 'data-stick="water"') + '<!-- OCW:START -->')
    s = one(r'(<nav class="cux-toc".*?<ol>)', lambda m: m[1] + f'<li><a class="cux-go" href="#{TOOLKIT["id"]}">Fluid Mechanics Toolkit</a></li>', s)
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
        if parsed.hostname in ('creativecommons.org', 'www.creativecommons.org'):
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

    s = overlay(W.render({'en': s}))['en']
    s = regroup(sub_page(tplus.sub_html(tplus.lazy_katex(s))))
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
            p.write_text(json.dumps({'title': title, 'author_name': 'NPTEL, IIT Kharagpur', 'width': 480, 'height': 360}, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    fronts = Counter(re.sub(r'\W+', ' ', c['f'].lower()).strip() for d in banks.values() for c in d['cards'])
    qs = Counter(q['q'].lower() for d in banks.values() for q in d['quiz'])
    assert max(fronts.values()) == max(qs.values()) == 1, [k for k, v in (fronts + qs).items() if v > 1]
    print(len(order), 'sources ·', len(FILMS), 'films ·', sum(len(u['tryit']) for u in UNITS.values()), 'Try it cards · 200 questions · 200 flashcards ·', len(seen), 'glossary terms')


def film_meta():
    """lengths from the NPTEL lesson pages into film_meta.json (the poster run reads only the YouTube title)"""
    p = ROOT / 'scripts/courses/film_meta.json'
    m = json.loads(p.read_text(encoding='utf-8'))
    for fid, (_, series, _, length) in FILMS.items():
        if m.get(fid) and not m[fid].get('length'):
            sec = 0
            for x in length.split(':'):
                sec = sec * 60 + int(x)
            m[fid].update(seconds=sec, length=length, source='length: lesson page on nptel.ac.in, Dec 25 2026')
        elif fid not in m:
            m[fid] = dict(title=FILMS[fid][0], channel='YaleCourses', seconds=4351, upload_date='2008-09-23', length=length, read='2026-12-25', source='Physics I (phys1_plus/course.py)')
    p.write_text(json.dumps(m, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    W.META = m


if __name__ == '__main__':
    film_meta()
    build()
