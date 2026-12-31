#!/usr/bin/env python3
"""Numerical Methods (MATH 340): English Template+ content on the approved Calc I design (dispatch board #871, Dec 27 2026).

    NODE_PATH=<folder with katex> python3 scripts/courses/numerics_plus/build.py

Input = Numerical_Methods.html at BASE, read from git, so a rerun gives the same result. Writes the English page, its ten
quiz/flashcard banks and its formula file. Model: Aerospace Structures (struct_plus/build.py). sync() carries every correction in
numerics.py onto the page. The other five languages are untouched until the English is approved.
Then run: python3 scripts/build-critical.py --only Numerical_Methods.html, and scripts/courses/numerics_plus/checks.py

Film facts (read Dec 28 2026): titles, lecturers and licenses from the lecture pages on nptel.ac.in/courses/127106019 ("Creative Commons
Attribution-NonCommercial-ShareAlike", no version) and ocw.mit.edu (CC BY-NC-SA 4.0); IDs checked against the YouTube titles by the
film-posters workflow (oEmbed, run 52345992579). Lengths and upload years were read on each film's YouTube page. YouTube gave the exact day
for the films of Units 1 and 2 (June 8 2021) and an age for the others; the exact days of those eight come from the review of #921.
The NPTEL course first ran in July 2019 (its statistics page).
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
from numerics_plus.units_1_5 import U as UA  # noqa: E402
from numerics_plus.units_6_10 import U as UB  # noqa: E402
from glossary_dl import glossary_dl, regroup  # noqa: E402
from kx_external import externalize  # noqa: E402
import thermo_plus.wrapup as W  # noqa: E402

PAGE, CID = 'Numerical_Methods.html', 'numerics'
BASE = '51a60d426da47e4e947854b8009acd0ee2a4e730'   # origin/main, Dec 28 2026 (after #920)
UNITS = {**UA, **UB}
E, FN, T = tplus.E, tplus.FN, tplus.T
CC = W.CC

# ---------------------------------------------------------------- films
NME = ('Numerical Methods for Engineers (2019), IIT Madras / NPTEL', 'Kaisare, N.', 'https://nptel.ac.in/courses/127106019')
M10 = 'MIT 10.34 Numerical Methods Applied to Chemical Engineering (Fall 2015), MIT OpenCourseWare'
M85 = 'MIT 18.085 Computational Science and Engineering I (Fall 2008), MIT OpenCourseWare'
OCW10, OCW85 = 'https://ocw.mit.edu/courses/10-34-numerical-methods-applied-to-chemical-engineering-fall-2015/', 'https://ocw.mit.edu/courses/18-085-computational-science-and-engineering-i-fall-2008/'
NPTEL = {NME[0]: NME}
INST = lambda course: re.search(r'IIT \w+', course[0])[0]  # noqa: E731
FILMS = {
    'V47ZaeafhyY': ('Truncation and Round-Off Errors', NME[0], '2021', '9:19'),
    'd_EIF3gU2Vk': ('Newton-Raphson Method', NME[0], '2021', '15:09'),
    'p87RngYBt-o': ('Gauss Elimination', NME[0], '2021', '28:20'),
    'qWuiOkO9-AA': ('Gauss Siedel Method', NME[0], '2019', '13:10'),
    'qK3G4Ve-kwE': ('Linear Regression in One Variable', NME[0], '2019', '26:03'),
    'DiRB0nz7ZLs': ('Numerical Differentiation Formula and Analysis', NME[0], '2019', '18:11'),
    'DyOS2BuHL3A': ("Simpson's Rules for Integration", NME[0], '2021', '21:48'),
    'RAURKRDB3Ic': ('Higher order RK Methods', NME[0], '2019', '12:39'),
    'UZiEFO3J8mE': ('Session 22: Partial Differential Equations 1', M10, '2017', '49:33'),
    'SejxqXAlSec': ('Session 11: Unconstrained Optimization; Newton-Raphson and Trust Region Methods', M10, '2017', '53:29'),
}
WHO = {'UZiEFO3J8mE': 'Green, W.', 'SejxqXAlSec': 'Swan, J.'}   # MIT lecturers, by film; NPTEL films use the course's lecturer
who = lambda fid: WHO.get(fid) or NPTEL[FILMS[fid][1]][1]  # noqa: E731
EXACT = {'V47ZaeafhyY': '2021-06-08', 'd_EIF3gU2Vk': '2021-06-08', 'p87RngYBt-o': '2021-06-08', 'qWuiOkO9-AA': '2019-08-09', 'qK3G4Ve-kwE': '2019-08-30',
         'DiRB0nz7ZLs': '2019-09-12', 'DyOS2BuHL3A': '2021-06-08', 'RAURKRDB3Ic': '2019-09-26', 'UZiEFO3J8mE': '2017-08-17', 'SejxqXAlSec': '2017-08-17'}   # the first two read on YouTube; the other eight are the uploadDate values from the review of #921
SAME = lambda s: {k: s for k in W.LANGS}  # noqa: E731  English pass: the other languages come with the translation
UNIT_FILMS = {
    1: [('V47ZaeafhyY', 'The two kinds of error in this unit, side by side.')],
    2: [('d_EIF3gU2Vk', 'Newton’s method, called Newton-Raphson in this lecture. Compare it with bisection and the secant method in this unit.')],
    3: [('p87RngYBt-o', 'Gaussian elimination worked through on a small system.')],
    4: [('qWuiOkO9-AA', 'The Gauss–Seidel method (spelled “Siedel” in the title). Watch how each new value is used at once.')],
    5: [('qK3G4Ve-kwE', 'Fitting a straight line to data by least squares, the method behind this unit’s CO₂ fit.')],
    6: [('DiRB0nz7ZLs', 'Difference formulas for derivatives and how their errors are analyzed.')],
    7: [('DyOS2BuHL3A', 'Simpson’s rules for integration, the step up from the trapezoidal rule.')],
    8: [('RAURKRDB3Ic', 'Runge–Kutta methods of higher order, including the idea behind RK4.')],
    9: [('UZiEFO3J8mE', 'A graduate lecture that introduces partial differential equations and how they are solved numerically. Harder than this unit; watch it after the worked examples.')],
    10: [('SejxqXAlSec', 'A graduate lecture on finding minima without constraints. Harder than this unit; its Newton-Raphson part matches Try it 10.2.')],
}
# companion lectures, text and a source number only: (title as published, lecturer, year, course name, page, place)
_N = lambda t, k: (t, 'Kaisare, N.', '2019', NME[0], f'{NME[2]}/lesson/{k}', 'NPTEL, IIT Madras')  # noqa: E731
MORE = {
    1: _N('Floating Point in Binary system', 301949),
    2: ('Session 7: Solutions of Nonlinear Equations; Newton-Raphson Method', 'Swan, J.', '2015', M10, OCW10 + 'resources/session-7-solutions-of-nonlinear-equations-newton-raphson-method/', 'MIT OpenCourseWare'),
    3: ('Lecture 3: Solving a Linear System', 'Strang, G.', '2008', M85, OCW85 + 'resources/lecture-3-solving-a-linear-system/', 'MIT OpenCourseWare'),
    4: _N('Gauss Siedel vs. Jacobi Methods', 301967),
    5: ('Lecture 11: Least Squares (part 2)', 'Strang, G.', '2008', M85, OCW85 + 'resources/lecture-11-least-squares-part-2/', 'MIT OpenCourseWare'),
    6: _N('Truncation vs. Round-Off Errors', 377873),
    7: ('Session 13: ODE-IVP and Numerical Integration 1', 'Green, W.', '2015', M10, OCW10 + 'resources/session-13-ode-ivp-and-numerical-integration-1/', 'MIT OpenCourseWare'),
    8: _N("Stability Analysis of Euler's Methods", 377897),
}

# ---------------------------------------------------------------- refresher: approved panels plus the earlier courses
REFRESH = {1: ['tk-sig', 'tk-derivs'], 2: ['tk-derivs', 'tk-explog'], 3: ['tk-det', 'tk-sig'], 4: ['tk-explog', 'tk-det'], 5: ['tk-explog', 'tk-prop'],
           6: ['tk-derivs', 'tk-prop'], 7: ['tk-antideriv', 'tk-prop'], 8: ['tk-antideriv', 'tk-explog'], 9: ['tk-prop', 'tk-derivs'], 10: ['tk-derivs', 'tk-explog']}
C1, C2, C3P, LA, DE, IP = ('Calculus I', 'Calculus_I.html'), ('Calculus II', 'Calculus_II.html'), ('Calculus III', 'Calculus_III.html'), ('Linear Algebra', 'Linear_Algebra.html'), ('Differential Equations', 'Differential_Equations.html'), ('Intro to Programming', 'Intro_to_Programming.html')
EARLIER = {1: [(C2, 6), (IP, 6)], 2: [(C1, 4), (C1, 7)], 3: [(LA, 2), (LA, 3)], 4: [(LA, 8), (LA, 9)], 5: [(LA, 6), (C2, 6)], 6: [(C1, 4), (C2, 6)], 7: [(C1, 10), (C2, 1)],
           8: [(DE, 1), (DE, 8)], 9: [(DE, 9), (DE, 8)], 10: [(C3P, 4), (LA, 8)]}
TOOLKIT = {'id': 'numerics-toolkit', 'title': SAME('Numerical Methods Toolkit'),
           'intro': SAME('Short refreshers on significant figures, scaling, derivatives, integrals, logarithms and determinants that Numerical Methods uses every week, with worked examples and practice you can check on this page. They add to the textbooks and do not replace them: each one names the section to read.')}

# ---------------------------------------------------------------- sources: url -> (author, year, title)
PHET, OCW = 'PhET Interactive Simulations, University of Colorado Boulder', 'MIT OpenCourseWare'
BOOK = 'https://openstax.org/details/books/calculus-volume-2'
CALC = 'Strang, G., Herman, E., et al.'
OPEN = {'https://openstax.org/books/calculus-volume-1/pages/4-9-newtons-method': ('4.9 Newton’s method', 'Calculus volume 1'),
        'https://openstax.org/books/calculus-volume-2/pages/3-6-numerical-integration': ('3.6 Numerical integration', 'Calculus volume 2')}
O330, O2086 = 'https://ocw.mit.edu/courses/18-330-introduction-to-numerical-analysis-spring-2012/', 'https://ocw.mit.edu/courses/2-086-numerical-computation-for-mechanical-engineers-fall-2014/'
PH = 'https://phet.colorado.edu/en/simulations/'
GML = 'NOAA Global Monitoring Laboratory'
GISS = 'NASA Goddard Institute for Space Studies'
WEB = {
    O330: (OCW, '2012', '18.330 Introduction to numerical analysis (Spring 2012)'),
    O2086: (OCW, '2014', '2.086 Numerical computation for mechanical engineers (Fall 2014)'),
    OCW10: (OCW, '2015', '10.34 Numerical methods applied to chemical engineering (Fall 2015)'),
    'https://www.emc.ncep.noaa.gov/emc/pages/numerical_forecast_systems/gfs.php': ('NOAA Environmental Modeling Center', 'n.d.', 'Global Forecast System (GFS)'),
    'https://www.noaa.gov/news-release/noaa-completes-upgrade-to-weather-and-climate-supercomputer-system': ('NOAA', '2023, August 10', 'NOAA completes upgrade to weather and climate supercomputer system'),
    'https://gml.noaa.gov/ccgg/trends/': (GML, 'n.d.', 'Trends in atmospheric carbon dioxide (Mauna Loa CO₂ monthly mean data)'),
    'https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_annmean_mlo.txt': (GML, '2026', 'Mauna Loa annual mean CO₂ data [Data set]'),
    'https://www.usgs.gov/mission-areas/water-resources/science/modflow-and-related-programs': ('U.S. Geological Survey, Water Resources Mission Area', '2022, March 3', 'MODFLOW and related programs'),
    'https://www.giss.nasa.gov/tools/modelE/': (GISS, 'n.d.', 'GISS Earth System Model: ModelE'),
    'https://data.giss.nasa.gov/gistemp/': ('GISTEMP Team', '2026', 'GISS surface temperature analysis (GISTEMP), version 4 [Data set]', f'. {GISS}'),
    'https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9':
        ('National Institute of Standards and Technology', 'n.d.', 'NIST guide to the SI, Appendix B.9: Factors for units listed by kind of quantity or field of science'),
    'https://www.osha.gov/walking-working-surfaces': ('Occupational Safety and Health Administration', 'n.d.', 'Walking-working surfaces'),
    PH + 'least-squares-regression': (PHET, 'n.d.', 'Least-squares regression'), PH + 'curve-fitting': (PHET, 'n.d.', 'Curve fitting'),
    PH + 'calculus-grapher': (PHET, 'n.d.', 'Calculus grapher'), PH + 'projectile-motion': (PHET, 'n.d.', 'Projectile motion'),
}
# the reading named with each unit's quiz answers, already used by that unit
_M330, _M2086, _M10 = (O330, 'MIT OpenCourseWare 18.330 Introduction to Numerical Analysis (Spring 2012)'), (O2086, 'MIT OpenCourseWare 2.086 Numerical Computation for Mechanical Engineers (Fall 2014)'), (OCW10, 'MIT OpenCourseWare 10.34 Numerical Methods Applied to Chemical Engineering (Fall 2015)')
READ = {1: _M330, 2: ('https://openstax.org/books/calculus-volume-1/pages/4-9-newtons-method', 'OpenStax Calculus Volume 1, 4.9 Newton’s method'), 3: _M2086, 4: _M330, 5: (PH + 'least-squares-regression', 'PhET: Least-Squares Regression'), 6: _M330,
        7: ('https://openstax.org/books/calculus-volume-2/pages/3-6-numerical-integration', 'OpenStax Calculus Volume 2, 3.6 Numerical integration'), 8: _M10, 9: _M2086, 10: _M10}


# ---------------------------------------------------------------- the page's own text follows scripts/courses/numerics.py
def sync(s):
    """Every string, table and formula that differs between numerics.py at BASE and numerics.py now, carried onto the page, so the source and
    the page cannot drift apart. Each old piece must be found exactly once in its section. New examples are added."""
    import numerics as new
    ns = {}
    exec(W.git('scripts/courses/numerics.py'), ns)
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
    if url in OPEN:   # OpenStax: author, license and the access line, as on the other courses
        return W.FN.osx_entry(FN.T['en'], url, OPEN[url][0], CALC, OPEN[url][1], '2016')
    if url == BOOK:
        return (f'{bib(CALC, "2016", "Calculus volume 2", url, ". OpenStax")} <span class="crs-srcnote">License: <a href="{CC}" rel="noopener license"><bdi dir="ltr">CC BY-NC-SA 4.0</bdi></a>. '
                '<span lang="en" dir="ltr">Access for free at openstax.org.</span> The course textbook for the calculus behind this subject; linked, not reproduced here.</span>')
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
    return (f'From <bdi lang="en" dir="ltr">{E(re.sub(", MIT OpenCourseWare$", "", series))}</bdi>. License: <a href="{CC}" rel="noopener license"><bdi dir="ltr">CC BY-NC-SA 4.0</bdi></a> · <a href="{W.AW.OCW_TERMS}" rel="noopener">Terms of use</a>. '
            'Linked for free study only; Saving Planets is not affiliated with or endorsed by MIT.')


note_of = lambda series: nptel_note(series) if series in NPTEL else mit_note(series)  # noqa: E731


def film_entry(lang, fid):
    title, series, when, _ = FILMS[fid]
    place = f'NPTEL, {INST(NPTEL[series])}' if series in NPTEL else 'MIT OpenCourseWare'
    return f'{bib(who(fid), when, title, f"https://www.youtube.com/watch?v={fid}", f" [Video]. {place}. YouTube")} <span class="crs-srcnote">{note_of(series)}</span>'


def lesson_entry(title, author, year, series, url, place):
    return f'{bib(author, year, title, url, f" [Video]. {place}")} <span class="crs-srcnote">{note_of(series)}</span>'


# ---------------------------------------------------------------- the shared helpers, given this course's data
W.FILMS = {k: v[:3] for k, v in FILMS.items()}
W.UNIT_FILMS = {n: [(f, SAME(t)) for f, t in v] for n, v in UNIT_FILMS.items()}
W.TOOLKIT = TOOLKIT
W.film_entry = film_entry
W.BASE, W.PAGE = BASE, PAGE
W.META = {k: dict(v, length=v.get('length') or 'None') for k, v in W.META.items()}
W.BOOKS['p2e'] = dict(W.BOOKS['p2e'], secs={**W.BOOKS['p2e']['secs'], '9.8': 'Solving Systems with Cramer’s Rule'}, slug={**(W.BOOKS['p2e'].get('slug') or {}), '9.8': '9-8-solving-systems-with-cramers-rule'})
W.BOOKS['up1'] = dict(W.BOOKS['up1'], authors='Moebs, W., Ling, S. J., & Sanny, J.')   # the book's own author order


def panels():
    """six approved panels as this course's own copy (no shared toolkit file is changed). The lines that name another course's topics are
    replaced, and so are the lines TOOLKIT-001 found without their conditions, so that this new page does not repeat them."""
    import copy
    pick = {p['id']: copy.deepcopy(p) for src, ids in ((W.CH1, ('tk-sig',)), (W.P1, ('tk-prop', 'tk-antideriv')), (C3, ('tk-derivs', 'tk-det')), (W.C2, ('tk-explog',)))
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
    put('tk-prop', 'explain', 1, 'Examples: wind power', 'Each proportion holds only while everything else stays fixed. Wind power ∝ v³ for a fixed air density and rotor area; gravity ∝ 1/r² outside a planet of fixed mass; a pendulum’s period ∝ √L for small swings; a spring’s period ∝ √m for an ideal spring. In this course, the error of a second-order method ∝ h² once h is small: halve h and the error falls to about 1/4.')
    item('tk-prop', 'practice', 0, 0, 'A pendulum is made four times longer. What happens to its period?', 'A pendulum making small swings is made four times longer. What happens to its period?')
    item('tk-prop', 'practice', 2, 0, 'A turbine’s radius doubles. What happens to the wind power it can capture?', 'A turbine’s radius doubles in the same wind, at the same power coefficient. What happens to the wind power it can capture?')
    item('tk-prop', 'practice', 3, 0, 'The mass on a spring is made four times larger. What happens to the period?', 'The mass on an ideal spring is made four times larger. What happens to the period?')
    put('tk-derivs', 'explain', 0, 'A partial derivative', 'The derivative f′(x) is the slope of the tangent line. This course uses it in Newton’s method, in Taylor series and to find minima, and it is what the difference formulas in Unit 6 estimate.')
    put('tk-det', 'explain', 0, 'A 2 × 2 determinant is ad', 'A 2 × 2 determinant is ad − bc. A square system Ax = b has exactly one solution when the determinant of A is not 0. A small determinant is not a test of accuracy, though: use the condition number for that.')
    put('tk-antideriv', 'explain', 0, 'Going the other way', 'Going the other way, v(t) = v₀ + ∫a dt and x(t) = x₀ + ∫v dt, both from time 0 to t; the starting values fix the constant of integration. The area under a velocity–time graph is the displacement.')
    put('tk-antideriv', 'explain', 1, 'Work is the integral', 'For motion along a line, the work of a force is W = ∫Fₓ dx, with Fₓ the part of the force along the line. The integration rules in Unit 7 estimate integrals like this one from separate values. An outside force that slowly stretches an ideal spring from 0 to x is F = kx, so its work is ½kx².')
    pick['tk-antideriv']['explain'].append(SAME('The power rule ∫tⁿ dt = tⁿ⁺¹/(n + 1) + C holds for every power except n = −1. The integral of 1/t is ln|t| + C, and that is where the logarithm in exponential decay comes from.'))
    put('tk-antideriv', 'tex', None, 'v=v_0', 'v=v_0+\\int_0^t a\\,dt,\\quad x=x_0+\\int_0^t v\\,dt,\\quad \\int t^n\\,dt=\\frac{t^{n+1}}{n+1}+C\\;(n\\neq -1),\\quad W=\\int F_x\\,dx')
    put('tk-antideriv', 'textx', None, 'v = v₀', 'v = v₀ + ∫a dt, x = x₀ + ∫v dt, ∫tⁿ dt = tⁿ⁺¹/(n + 1) + C (n ≠ −1), W = ∫Fₓ dx')
    item('tk-antideriv', 'practice', 2, 0, 'Find the work to stretch a spring (k = 50 N/m) from 0 to 0.20 m.', 'Find the work done by an outside force that slowly stretches an ideal spring (k = 50 N/m) from 0 to 0.20 m.')
    pick['tk-explog']['explain'] = [
        SAME('eˣ and ln x undo each other. For positive numbers, logarithms turn products into sums and powers into multiples, and ln(a/b) = ln a − ln b. This course uses them to count iterations and to fit exponential data with a straight line.'),
        SAME('To solve for a quantity raised to a power, take the matching root of both sides: t³ = 8 gives t = 8^(1/3) = 2. To solve for an exponent, take logarithms: 0.5ⁿ = 0.001 gives n = ln 0.001/ln 0.5 = 9.97.')]
    item('tk-explog', 'practice', 1, 0, 'Write ln(x²√y) as a sum.', 'Write ln(x²√y) as a sum, for x > 0 and y > 0.')
    pick['tk-sig']['read'] = '1.6'   # University Physics Volume 1, Significant figures
    return [pick[k] for k in ('tk-sig', 'tk-prop', 'tk-derivs', 'tk-antideriv', 'tk-explog', 'tk-det')]


LONG = re.compile(r'([A-Za-zστρΔεκ])_(rel|mach|opt|max|min|GS|ii|ij|xx|yy|cr)(?![A-Za-z0-9])')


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
    random.Random(f'Saving Planets Numerical Methods u{n}').shuffle(slots)
    f, quiz = (lambda t: sub(tplus.sub_text(pre(t)))), []
    for j, ((q, key, a, b, c, why), pos) in enumerate(zip(UNITS[n]['quiz'], slots)):
        opts = [a, b, c]
        random.Random(f'Saving Planets Numerical Methods u{n} q{j}').shuffle(opts)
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
    for a, b in {'eᵣₑₗ = |x̃-x|/|x|': 'eᵣₑₗ = |x̃ − x|/|x|', "xₙ₊₁ = xₙ-(f(xₙ))/(f'(xₙ))": 'xₙ₊₁ = xₙ − f(xₙ)/f′(xₙ)', 'A^TA c = A^Ty': 'AᵀAc = Aᵀy',
                 'yₙ₊₁ = yₙ+hf(tₙ': 'yₙ₊₁ = yₙ + h f(tₙ, yₙ)', 'r = (αΔ t)/(Δ x²)≤1/2': 'r = αΔt/Δx² ≤ ½'}.items():   # banner formulas: one was cut off, the others read badly as plain text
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
    s = s.replace('<!-- SPFB:START -->', f'<style id="numerics-check-style">{aero101_bank.CHECK_CSS}</style><!-- SPFB:START -->', 1)
    assert 'numerics-check-style' in s and 'check.js?v=' in s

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
        ref = f'<p class="crs-refresh">Need a refresher? Review {links} in the Numerical Methods Toolkit, or go back to {back}.</p>'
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
    s = one(r'(<nav class="cux-toc".*?<ol>)', lambda m: m[1] + f'<li><a class="cux-go" href="#{TOOLKIT["id"]}">Numerical Methods Toolkit</a></li>', s)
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
    s = s.replace('Solving systems with cramer’s rule', 'Solving systems with Cramer’s rule')
    (ROOT / PAGE).write_text(s, encoding='utf-8')
    (ROOT / f'assets/courses/{CID}').mkdir(exist_ok=True)
    for n, d in banks.items():
        (ROOT / f'assets/courses/{CID}/u{n}.en.json').write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    for fid, (title, series, *_) in FILMS.items():
        p = ROOT / f'assets/courses/watch-meta/{fid}.json'
        if not p.exists():
            p.write_text(json.dumps({'title': title, 'author_name': f'NPTEL, {INST(NPTEL[series])}' if series in NPTEL else 'MIT OpenCourseWare', 'width': 480, 'height': 360}, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    fronts = Counter(re.sub(r'\W+', ' ', c['f'].lower()).strip() for d in banks.values() for c in d['cards'])
    qs = Counter(q['q'].lower() for d in banks.values() for q in d['quiz'])
    assert max(fronts.values()) == max(qs.values()) == 1, [k for k, v in (fronts + qs).items() if v > 1]
    print(len(order), 'sources ·', len(FILMS), 'films ·', sum(len(u['tryit']) for u in UNITS.values()), 'Try it cards · 200 questions · 200 flashcards ·', len(seen), 'glossary terms')


def film_meta():
    """lengths and exact upload days into film_meta.json (the poster run reads only the title)"""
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
