#!/usr/bin/env python3
"""Aerodynamics I (AERO 310): English Template+ content on the approved Calc I design (build plan approved by Bryan, Dec 26 2026).

    NODE_PATH=<folder with katex> python3 scripts/courses/aero1_plus/build.py

Input = Aerodynamics_I.html at BASE, read from git, so a rerun gives the same result. Writes the English page, its ten
quiz/flashcard banks, its formula file and the film metadata. Model: Fluid Mechanics (fluids_plus/build.py). sync() carries every
correction in aero1.py onto the page. The other five languages are untouched until the English is approved.
Then run: python3 scripts/build-critical.py --only Aerodynamics_I.html, and scripts/courses/aero1_plus/checks.py

Film facts (read Dec 26 2026): titles, lengths, video IDs and license ("Creative Commons Attribution-NonCommercial-ShareAlike", no
version) from nptel.ac.in/courses/101105088 and its lesson pages; the IDs were checked against the YouTube titles by the film-posters
workflow (oEmbed). NPTEL gives no upload day, so the year of the course's first run (Jan-Apr 2022) is shown, except where the YouTube
upload date is known (AERO1-002): Lecture 11, uploaded 2021-12-10, and MIT Lecture 12, uploaded 2020-04-27. An exact day is
never guessed. MIT 16.687 Lecture 12 is already on AERO 101 (aero101_watch.py), which gives its length.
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
from aero1_plus.units_1_5 import U as UA  # noqa: E402
from aero1_plus.units_6_10 import U as UB  # noqa: E402
from glossary_dl import glossary_dl, regroup  # noqa: E402
from kx_external import externalize  # noqa: E402
import thermo_plus.wrapup as W  # noqa: E402

PAGE, CID = 'Aerodynamics_I.html', 'aero1'
BASE = 'eba5bd0f1ae543a66e94765953507c020cc138c6'   # origin/main, Dec 26 2026 (#866)
UNITS = {**UA, **UB}
E, FN, T = tplus.E, tplus.FN, tplus.T
CC = W.CC

# ---------------------------------------------------------------- films
FTA = ('Fundamentals of Theoretical and Experimental Aerodynamics (2022), IIT Kharagpur / NPTEL', 'Roy, A.', 'https://nptel.ac.in/courses/101105088')
MIT = 'MIT 16.687 Private Pilot Ground School (IAP 2019), MIT OpenCourseWare'
NPTEL = {FTA[0]: FTA}
FILMS = {
    'WghPUtJ0KlA': ('Lecture 02: Atmosphere', FTA[0], '2022', '32:46'),
    'Q5TwpGaEjWc': ("Lecture 15: Bernoulli's equation and its applications", FTA[0], '2022', '31:26'),
    'buUHYy2azQs': ('Lecture 11: Conservation equations of mass, momentum and energy', FTA[0], '2021', '29:15'),
    'GT9DeUi1OPI': ('Lecture 22: Elementary flows- Doublet and Point Vortex; Vortex sheet', FTA[0], '2022', '39:14'),
    'iFoeOORkAe0': ('Lecture 19: Airfoil Geometry, forces and moments acting on an airfoil', FTA[0], '2022', '32:23'),
    'B6Y7iyDXs88': ("Lecture 23: Kutta condition; Kelvin's circulation theorem; Introduction to thin airfoil theory", FTA[0], '2022', '31:23'),
    'FIxrDu0cz78': ("Lecture 27: Biot Savart Law; Prandtl's lifting line theory", FTA[0], '2022', '30:01'),
    'yzGU_K1NsDA': ('Lecture 17: Boundary layer flow', FTA[0], '2022', '29:57'),
    'VTK2CiOaxGE': ('Lecture 33: Normal shocks', FTA[0], '2022', '35:09'),
    'QoZiv3dYouY': ('Lecture 35: Oblique shock; Prandtl Meyer expansion', FTA[0], '2022', '33:20'),
    '3sB64Au76h0': ('Lecture 12: Aircraft Performance', MIT, '2020', '1:05:32'),
}
SAME = lambda s: {k: s for k in W.LANGS}  # noqa: E731  English pass: the other languages come with the translation
UNIT_FILMS = {
    1: [('WghPUtJ0KlA', 'The atmosphere that aircraft fly in, the subject of this unit’s standard-atmosphere model.')],
    2: [('Q5TwpGaEjWc', 'Bernoulli’s equation and its uses. Check each use against the conditions in this unit’s key concepts.')],
    3: [('buUHYy2azQs', 'The three conservation laws of this unit: mass, momentum and energy.')],
    4: [('GT9DeUi1OPI', 'The doublet, the point vortex and the vortex sheet. Watch the sign of circulation: this course counts clockwise as positive.')],
    5: [('iFoeOORkAe0', 'The shape of an airfoil, and the forces and moments that act on it.')],
    6: [('B6Y7iyDXs88', 'The Kutta condition and Kelvin’s theorem, then the first steps of thin airfoil theory.')],
    7: [('FIxrDu0cz78', 'The Biot–Savart law and the lifting-line model that leads to induced drag.')],
    8: [('yzGU_K1NsDA', 'Flow in the boundary layer, the thin region near a surface where friction acts.')],
    9: [('VTK2CiOaxGE', 'Normal shocks, the starting point for every shock calculation in this unit.'),
        ('QoZiv3dYouY', 'Oblique shocks and Prandtl–Meyer expansions: what happens when supersonic flow turns.')],
    10: [('3sB64Au76h0', 'A pilot’s view of aircraft performance, from a ground-school course.')],
}
# companion lectures, text and a source number only: (title, course, lesson number, length) or (title, url)
MORE = {
    1: ('Lecture 01: Introduction on Aerodynamics-its relevance and applications', FTA, 2111, '29:04'),
    2: ("Lecture 20: Fluid Dynamics and Statics and Bernoulli's Equation", 'https://oyc.yale.edu/physics/phys-200/lecture-20'),
    3: ('Lecture 5: Work-Energy Theorem and Law of Conservation of Energy', 'https://oyc.yale.edu/physics/phys-200/lecture-5'),
    4: ('Lecture 21: Airfoil characteristics; Aerodynamic center; Some more elementary flows', FTA, 2131, '32:00'),
    5: ('Lecture 20: Pressure distribution on an airfoil, Airfoil nomenclature and characteristics', FTA, 2130, '35:11'),
    7: ('Lecture 28: Prandtl lifting theory for finite wings', FTA, 2138, '32:16'),
    8: ("Lecture 18: Boundary Layer (cont'd) & Laminar and turbulent flow", FTA, 2128, '33:18'),
    9: ('Lecture 34: Normal shocks, Mach waves and oblique shocks', FTA, 2144, '35:17'),
}

# ---------------------------------------------------------------- refresher: approved panels plus the earlier courses
REFRESH = {1: ['tk-units', 'tk-prop'], 2: ['tk-units', 'tk-prop'], 3: ['tk-vec', 'tk-units'], 4: ['tk-derivs', 'tk-vec'], 5: ['tk-prop', 'tk-units'],
           6: ['tk-antideriv', 'tk-units'], 7: ['tk-prop', 'tk-vec'], 8: ['tk-prop', 'tk-units'], 9: ['tk-explog', 'tk-units'], 10: ['tk-explog', 'tk-prop']}
P1, C3P, TH = ('Physics I', 'Physics_I.html'), ('Calculus III', 'Calculus_III.html'), ('Thermodynamics', 'Thermodynamics.html')
FL, A1 = ('Fluid Mechanics', 'Fluid_Mechanics.html'), ('AERO 101', 'Intro_to_Aerospace_Engineering.html')
EARLIER = {1: [(P1, 8), (A1, 2)], 2: [(FL, 2), (FL, 3)], 3: [(FL, 4), (TH, 5)], 4: [(C3P, 4), (C3P, 7)], 5: [(A1, 4)], 6: [(C3P, 7)], 7: [(P1, 3), (A1, 4)],
           8: [(FL, 6), (FL, 9)], 9: [(TH, 5), (TH, 7)], 10: [(A1, 5)]}
TOOLKIT = {'id': 'aero1-toolkit', 'title': SAME('Aerodynamics Toolkit'),
           'intro': SAME('Short refreshers on the units, vectors, calculus and scaling from Physics I and Calculus that Aerodynamics I uses every week, with worked examples and practice you can check on this page. They add to the textbooks and do not replace them: each one names the section to read.')}

# ---------------------------------------------------------------- sources: url -> (author, year, title)
UP = 'https://openstax.org/books/university-physics-volume-1/pages/'
OSX = {UP + '14-5-fluid-dynamics': '14.5', UP + '14-6-bernoullis-equation': '14.6', UP + '14-7-viscosity-and-turbulence': '14.7'}
BOOK = 'https://openstax.org/details/books/university-physics-volume-1'
DOE, NASA, PHET, OCW, YALE_A = 'U.S. Department of Energy', 'NASA Glenn Research Center', 'PhET Interactive Simulations, University of Colorado Boulder', 'MIT OpenCourseWare', 'Shankar, R.'
K12, BG = 'https://www.grc.nasa.gov/www/k-12/airplane/', 'https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/'
WEB = {
    'https://ocw.mit.edu/courses/16-100-aerodynamics-fall-2005/': (OCW, '2005', '16.100 Aerodynamics (Fall 2005)'),
    'https://ocw.mit.edu/courses/16-01-unified-engineering-i-ii-iii-iv-fall-2005-spring-2006/': (OCW, '2006', '16.01–16.04 Unified engineering I–IV (Fall 2005–Spring 2006)'),
    'https://oyc.yale.edu/physics/phys-200/lecture-20': (YALE_A, '2006', "Fluid dynamics and statics and Bernoulli's equation [Video lecture]. Open Yale Courses, PHYS 200"),
    'https://oyc.yale.edu/physics/phys-200/lecture-5': (YALE_A, '2006', 'Work-energy theorem and law of conservation of energy [Video lecture]. Open Yale Courses, PHYS 200'),
    'https://science.nasa.gov/mission/mars-2020-perseverance/ingenuity-mars-helicopter/': ('NASA Science', 'n.d.', 'Ingenuity Mars helicopter'),
    'https://www.energy.gov/cmei/systems/how-do-wind-turbines-work': (DOE, 'n.d.', 'How do wind turbines work?'),
    'https://www.epa.gov/regulations-emissions-vehicles-and-engines/regulations-greenhouse-gas-emissions-aircraft': ('U.S. Environmental Protection Agency', '2020', 'Regulations for greenhouse gas emissions from aircraft'),
    'https://www.nasa.gov/aeronautics/how-a-nasa-engineer-created-the-modern-airplane-wing/': ('NASA', '2016', 'How a NASA engineer created the modern airplane wing'),
    'https://www.nasa.gov/centers-and-facilities/armstrong/on-the-winglets-of-innovation-with-nasa-armstrong-2/': ('NASA Armstrong Flight Research Center', '2023, July 17', 'On the winglets of innovation with NASA Armstrong'),
    'https://www.nasa.gov/news-release/nasa-issues-award-for-greener-more-fuel-efficient-airliner-of-future/': ('NASA', '2023, January 18', 'NASA issues award for greener, more fuel-efficient airliner of future'),
    'https://www.nasa.gov/aeronautics/nasa-boeing-new-thin-wing-aircraft/': ('NASA', '2025, April 24', 'NASA, Boeing consider new thin-wing aircraft research focus'),
    'https://www.nasa.gov/stem-content/foilsim/': ('NASA', 'n.d.', 'FoilSim'),
    'https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9':
        ('National Institute of Standards and Technology', 'n.d.', 'NIST guide to the SI, Appendix B.9: Factors for units listed by kind of quantity or field of science'),
    'https://www.osha.gov/fall-protection': ('Occupational Safety and Health Administration', 'n.d.', 'Fall protection'),
    'https://phet.colorado.edu/en/simulations/under-pressure': (PHET, 'n.d.', 'Under pressure'),
    'https://phet.colorado.edu/en/simulations/fluid-pressure-and-flow': (PHET, 'n.d.', 'Fluid pressure and flow'),
    K12 + 'atmosmet.html': (NASA, '2021', 'Earth atmosphere model: Metric units'),
    K12 + 'short.html': (NASA, 'n.d.', 'Beginner’s guide to aeronautics'), K12 + 'bern.html': (NASA, 'n.d.', 'Bernoulli’s equation'), K12 + 'isentrop.html': (NASA, 'n.d.', 'Isentropic flow'),
    K12 + 'mach.html': (NASA, 'n.d.', 'Mach number'), K12 + 'mass.html': (NASA, 'n.d.', 'Conservation of mass'), K12 + 'normal.html': (NASA, 'n.d.', 'Normal shock wave'), K12 + 'reynolds.html': (NASA, 'n.d.', 'Reynolds number'),
    BG + 'boundary-layer/': (NASA, 'n.d.', 'Boundary layer'), BG + 'drag-equation/': (NASA, 'n.d.', 'The drag equation'), BG + 'foiltrn/': (NASA, 'n.d.', 'Lift from flow turning'),
    BG + 'foilw1/': (NASA, 'n.d.', 'Incorrect lift theory'), BG + 'induced-drag-coefficient/': (NASA, 'n.d.', 'Induced drag coefficient'), BG + 'lift-equation/': (NASA, 'n.d.', 'The lift equation'),
    BG + 'lift-to-drag-ratio/': (NASA, 'n.d.', 'Lift to drag ratio'), BG + 'pitot-static-tube-speedometer/': (NASA, 'n.d.', 'Pitot-static tube'), BG + 'prandtl-meyer-angle/': (NASA, 'n.d.', 'Prandtl-Meyer angle'),
}
# the reading named with each unit's quiz answers, already used by that unit
READ = {1: (K12 + 'atmosmet.html', 'NASA Glenn: Earth atmosphere model'), 2: (UP + '14-6-bernoullis-equation', 'OpenStax University Physics Volume 1, 14.6 Bernoulli’s Equation'),
        3: (UP + '14-5-fluid-dynamics', 'OpenStax University Physics Volume 1, 14.5 Fluid Dynamics'), 4: (BG + 'foiltrn/', 'NASA Glenn: Lift from flow turning'),
        5: (BG + 'lift-equation/', 'NASA Glenn: The lift equation'), 6: ('https://ocw.mit.edu/courses/16-100-aerodynamics-fall-2005/', 'MIT OpenCourseWare 16.100 Aerodynamics (Fall 2005)'),
        7: (BG + 'induced-drag-coefficient/', 'NASA Glenn: Induced drag coefficient'), 8: (BG + 'boundary-layer/', 'NASA Glenn: Boundary layer'),
        9: (K12 + 'normal.html', 'NASA Glenn: Normal shock wave'), 10: (BG + 'lift-to-drag-ratio/', 'NASA Glenn: Lift to drag ratio')}


# ---------------------------------------------------------------- the page's own text follows scripts/courses/aero1.py
def sync(s):
    """Every string, table and formula that differs between aero1.py at BASE and aero1.py now, carried onto the page, so the source and
    the page cannot drift apart. Each old piece must be found exactly once in its section. New examples and Lab G are added."""
    import aero1 as new
    ns = {}
    exec(W.git('scripts/courses/aero1.py'), ns)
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
            x = swap(x, src(o), src(u), '<p class="crs-src">Sources: {}</p>') if len(u['planet']['src']) > 1 and len(o['planet']['src']) > 1 else x
            assert u['planet']['src'][:len(o['planet']['src'])] == o['planet']['src']
            for name, url, why in u['res'][len(o['res']):]:
                a, b = x.rsplit('</ul>', 1)
                x = f'{a}<li>{ext(name, url)}: {E(why)} Credit: <bdi dir="ltr">NASA Glenn Research Center</bdi>.</li></ul>{b}'
            return x
        assert all(o[k2] == u[k2] for k2 in ('title', 'weeks', 'summary', 'objectives')) and u['res'][:len(o['res'])] == o['res'], o['id']
        section(f'<section class="crs-unit" id="{u["id"]}"', '</section></details>', unit)
    olds = ns['LABS']
    for o, u in zip(olds, new.LABS):
        def lab(x):
            x = swap(x, E(o['goal']), E(u['goal']), '</strong> {}</p>')
            a = x.index('<figure class="crs-eq"'); b = x.index('</figure>', a) + 9
            x = x[:a] + fig(*u['eq']) + x[b:]
            x = swap(x, lis(o['steps']), lis(u['steps']), '<ol>{}</ol>')
            x = swap(x, rows(o['table']), rows(u['table']))
            x = swap(x, E(o['note']), E(u['note']), '<p class="crs-note">{}</p>')
            x = swap(x, lis(o['calc']), lis(u['calc']), '<ol>{}</ol>')
            x = swap(x, lis(o['home']), lis(u['home']), '<ul>{}</ul>')
            return swap(x, E(o['planet']), E(u['planet']), '</strong> {} ')
        assert all(o[k2] == u[k2] for k2 in ('title', 'week', 'safety', 'sims', 'planet_src')), o['id']
        section(f'<div class="crs-card crs-lab" id="{u["id"]}"', '</section></details>' if u['id'] == olds[-1]['id'] else 'id="lab' + chr(ord(u['id'][-1]) + 1) + '"', lab)
    G, = new.LABS[len(olds):]
    card = (f'<div class="crs-card crs-lab" id="{G["id"]}"><h3>{E(G["title"])}</h3><p class="crs-kicker">Unit 9 · {G["week"]}</p><p><strong>Goal:</strong> {E(G["goal"])}</p>{fig(*G["eq"])}'
            f'<h4>Procedure</h4><ol>{lis(G["steps"])}</ol><h4>Data table</h4><div class="crs-tw"><table class="crs-tbl">{rows(G["table"])}</table></div><p class="crs-note">{E(G["note"])}</p>'
            f'<h4>Sample calculation</h4><ol>{lis(G["calc"])}</ol><div class="crs-safe"><h4>Safety</h4><ul>{lis(G["safety"])}</ul></div><h4>Home or virtual alternative</h4><ul>{lis(G["home"])}</ul>'
            f'<p>{" · ".join(ext(*x) for x in G["sims"])}</p><p class="crs-planet-s"><strong>Planet link:</strong> {E(G["planet"])} {" · ".join(ext(*x) for x in G["planet_src"])}</p></div>')
    a = s.index('id="labF"'); b = s.index('</section></details>', a)
    s = s[:b] + card + s[b:]
    for (_, o), (_, u) in zip(ns['EXAMS'], new.EXAMS, strict=True):
        for p, q in zip(o, u, strict=True):
            assert p[2] == q[2]
            section('<section id="exam"', '</section>', lambda x, p=p, q=q: swap(swap(x, E(p[0]), E(q[0]), '<li><p>{}</p>'), lis(p[1]), lis(q[1]), '<ol>{}</ol>'))

    def sheet(x):
        x = between(x, '<div class="crs-fs">', '</div><h3>Constants</h3>', figs(new.FSHEET))
        return swap(x, rows((['Constant', 'Value'], ns['CONSTANTS'])), rows((['Constant', 'Value'], new.CONSTANTS)))
    section('<section id="formulas">', '</section>', sheet)
    for p, q in zip(ns['GLOSSARY'], new.GLOSSARY, strict=True):
        assert p[0] == q[0]
        section('<section id="glossary">', '</section>', lambda x, p=p, q=q: swap(x, E(p[1]), E(q[1]), '<dd>{}</dd>'))
    s, k = re.subn(r'(Free open textbook\.)(.{0,400}?</p></div>)', lambda m: m[1] + ' It covers the fluid basics used in Units 1 to 3 and part of Unit 8. NASA’s free guides and the lectures carry the rest.' + m[2], s, count=1, flags=re.S)
    assert k == 1
    # the weekly schedule (SCHEDULE) is not shown on the page
    assert s.count('with six labs') >= 1
    return s.replace('with six labs', 'with seven labs')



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
    if a == YALE_A:
        note = ('License: <a href="https://creativecommons.org/licenses/by-nc-sa/3.0/us/" rel="noopener license"><bdi dir="ltr">CC BY-NC-SA 3.0 US</bdi></a>. '
                'Linked for free study only; Saving Planets is not affiliated with or endorsed by Yale University.')
    elif a == OCW:
        note = (f'License: <a href="{CC}" rel="noopener license"><bdi dir="ltr">CC BY-NC-SA 4.0</bdi></a> · <a href="{W.AW.OCW_TERMS}" rel="noopener">Terms of use</a>. '
                'Linked for free study only; Saving Planets is not affiliated with or endorsed by MIT.')
    else:
        note = 'Linked reference; not reproduced here. Listing a source is not an endorsement.'
    return f'{bib(a, y, t, url)} <span class="crs-srcnote">{note}</span>'


def nptel_note(course):
    name, _, url = NPTEL[course]
    return (f'From <bdi lang="en" dir="ltr">{E(name)}</bdi>. License, as stated on the course page: <a href="{url}" rel="noopener license"><bdi dir="ltr">CC BY-NC-SA</bdi></a>. '
            'Linked for free study only; Saving Planets is not affiliated with or endorsed by NPTEL or IIT Kharagpur.')


def film_entry(lang, fid):
    title, series, when, _ = FILMS[fid]
    if series == MIT:
        b = bib('MIT OpenCourseWare', when, title, f'https://www.youtube.com/watch?v={fid}', ' [Video]. YouTube')
        return (f'{b} <span class="crs-srcnote">From <bdi lang="en" dir="ltr">{E(series.rsplit(", ", 1)[0])}</bdi>. License: <a href="{CC}" rel="noopener license"><bdi dir="ltr">CC BY-NC-SA 4.0</bdi></a> · '
                f'<a href="{W.AW.OCW_TERMS}" rel="noopener">Terms of use</a>. Linked for free study only; Saving Planets is not affiliated with or endorsed by MIT.</span>')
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
    """six approved panels, English wording unchanged except the lines that named another course's topics"""
    import copy
    pick = {p['id']: copy.deepcopy(p) for src, ids in ((W.P1, ('tk-units', 'tk-prop', 'tk-vec', 'tk-antideriv')), (C3, ('tk-derivs',)), (W.C2, ('tk-explog',)))
            for p in src if p['id'] in ids}
    pick['tk-derivs']['explain'][0] = SAME('A partial derivative is an ordinary derivative taken while the other variables are held fixed. This course uses it for velocity fields, continuity, the velocity potential and the stream function, so the power, product, quotient and chain rules must be automatic.')
    pick['tk-explog']['explain'] = [
        SAME('eˣ and ln x undo each other. For positive numbers, logarithms turn products into sums and powers into multiples, and ln(a/b) = ln a − ln b. This course uses ln(W_i/W_f) in the Breguet equations.'),
        SAME('To solve for a quantity raised to a power, take the matching root of both sides: p₀/p = r^3.5 gives r = (p₀/p)^(1/3.5). Fractional powers such as T^(3/2) in hover power and Re^0.2 in skin friction follow the same rules.')]
    pick['tk-vec']['explain'][1] = SAME('The dot product A · B = AₓBₓ + A_yB_y = AB cos θ is a single number. Here it gives the flow through a surface, V · n times the area, and circulation, which adds up V · ds around a curve.')
    pick['tk-antideriv']['explain'].append(SAME('The power rule ∫tⁿ dt = tⁿ⁺¹/(n + 1) + C holds for every power except n = −1; the integral of 1/t is ln t, for positive t.'))
    return [pick[k] for k in ('tk-units', 'tk-prop', 'tk-vec', 'tk-derivs', 'tk-antideriv', 'tk-explog')]


LONG = re.compile(r'(?<![A-Za-z])([A-Za-zαρ])_(m,c/4|m,LE|L,max|p,min|p,l|p,u|L=0|SL|true|stall|ideal|n1|n2)(?![A-Za-z0-9])')


def pre(t):
    """subscripts the shared rule would cut short at a comma, an equals sign or a slash"""
    return LONG.sub(r'\1<sub>\2</sub>', t).replace('c_m,c/4/c', 'c<sub>m,c/4</sub>/c')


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
    random.Random(f'Saving Planets Aerodynamics I u{n}').shuffle(slots)
    f, quiz = (lambda t: sub(tplus.sub_text(pre(t)))), []
    for j, ((q, key, a, b, c, why), pos) in enumerate(zip(UNITS[n]['quiz'], slots)):
        opts = [a, b, c]
        random.Random(f'Saving Planets Aerodynamics I u{n} q{j}').shuffle(opts)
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
        if len(MORE[n]) == 4:
            title, course, num, length = MORE[n]
            key, words = f'web:{course[2]}/lesson/{num}', f'{E(title)} ({E(course[0].split(" (")[0])}, IIT Kharagpur / NPTEL, {length})'
            extra[key] = lambda lang, a=MORE[n]: lesson_entry(*a)
        else:
            title, url = MORE[n]
            key, words = 'web:' + url, f'{E(title)} (Fundamentals of Physics I, Open Yale Courses)'
            extra[key] = lambda lang, u=url: web_entry(u)
        o.append('<h3>Companion video lectures</h3><p>This free lecture is on its publisher’s site. Follow the source number to the Sources list, where the link is. No Saving Planets login is needed.</p>'
                 f'<ul class="crs-how"><li><strong>Video <bdi dir="ltr">{n}.{k}</bdi>.</strong> {words}\x04{key}\x04</li></ul>')
    o.append('<h3>Unit refresher glossary</h3>' + glossary_dl([(E(a), E(b)) for a, b in d['gloss']]))
    for j, (q, hint, steps, ans) in enumerate(d['tryit'], 1):
        o.append(f'<div id="u{n}-try{j}" class="crs-card crs-worked crs-tryit"><p class="crs-q"><strong>Try it {n}.{j}.</strong> {E(q)}</p>'
                 f'<details><summary class="btn">Show a hint</summary><p>{E(hint)}</p></details>'
                 '<details><summary class="btn">Show the full solution</summary><ol>' + ''.join(f'<li>{E(x)}</li>' for x in steps) + f'</ol><p class="crs-ans"><strong>Answer:</strong> {E(ans)}</p></details></div>')
    return ''.join(o)


def render(s):
    """formulas in the markup of the site's KaTeX 0.17 stylesheet: KaTeX 0.16 class names base, strut, sizing and accent get their
    katex- prefix, and every class must be in the stylesheet or already used by another course's formula file"""
    import subprocess
    known = set(re.findall(r'\.([A-Za-z][\w-]*)', W.rd('assets/vendor/katex/katex.min.css')))
    for f in (ROOT / 'assets/courses/kx').glob('*.json'):
        x = f.read_text(encoding='utf-8')
        if 'katex-base' in x and not f.name.startswith(PAGE[:-5]):
            known |= {c for v in re.findall(r'class=\\"([^"\\]*)\\"', x) for c in v.split()}
    r = subprocess.run(['node', 'scripts/katex-render.cjs'], cwd=ROOT, input=json.dumps(tplus.TEX), capture_output=True, text=True, check=True)
    out = []
    for t, x in zip(tplus.TEX, json.loads(r.stdout), strict=True):
        x = re.sub(r'(class="(?:[^"]* )?)(base|strut|sizing|accent)(?=[ "])', r'\1katex-\2', x)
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
    s = s.replace('<!-- SPFB:START -->', f'<style id="aero1-check-style">{aero101_bank.CHECK_CSS}</style><!-- SPFB:START -->', 1)
    assert 'aero1-check-style' in s and 'check.js?v=' in s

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
        ref = f'<p class="crs-refresh">Need a refresher? Review {links} in the Aerodynamics Toolkit, or go back to {back}.</p>'
        i = x.index('</p>', x.index('<p class="crs-print-row">')) + 4
        f = W.films('en', n)
        for fid, _ in UNIT_FILMS[n]:   # "Cite this video", APA: the lecturer, as in the Sources list, not the course name
            who = 'MIT OpenCourseWare.' if FILMS[fid][1] == MIT else NPTEL[FILMS[fid][1]][1]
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
    s = s.replace('<!-- OCW:START -->', W.toolkit('en', s, PAN, extra).replace('data-stick="calc"', 'data-stick="aero"') + '<!-- OCW:START -->')
    s = one(r'(<nav class="cux-toc".*?<ol>)', lambda m: m[1] + f'<li><a class="cux-go" href="#{TOOLKIT["id"]}">Aerodynamics Toolkit</a></li>', s)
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
            p.write_text(json.dumps({'title': title, 'author_name': 'MIT OpenCourseWare' if series == MIT else 'NPTEL, IIT Kharagpur', 'width': 480, 'height': 360}, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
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
            m[fid].update(seconds=sec, length=length, source='length: MIT lecture length already on AERO 101' if series == MIT else 'length: course page on nptel.ac.in, Dec 26 2026')
        assert fid in m, fid
    p.write_text(json.dumps(m, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    W.META = m


if __name__ == '__main__':
    film_meta()
    build()
