#!/usr/bin/env python3
"""Aerospace Structures (AERO 330): English Template+ content on the approved Calc I design (dispatch board #871, Dec 27 2026).

    NODE_PATH=<folder with katex> python3 scripts/courses/struct_plus/build.py

Input = Aerospace_Structures.html at BASE, read from git, so a rerun gives the same result. Writes the English page, its ten
quiz/flashcard banks and its formula file. Model: Aircraft Performance (perf_plus/build.py). sync() carries every correction in
struct.py onto the page. The other five languages are untouched until the English is approved.
Then run: python3 scripts/build-critical.py --only Aerospace_Structures.html, and scripts/courses/struct_plus/checks.py

Film facts (read Dec 28 2026): titles and license ("Creative Commons Attribution-NonCommercial-ShareAlike", no version) from the four
course pages on nptel.ac.in, video IDs from their lesson pages; the IDs were checked against the YouTube titles by the film-posters
workflow (oEmbed, run 52340508434). The year cited for each film is that of its YouTube upload date,
read by Chief of Staff in the review of PR #919 (issue #871, Dec 28 2026) and kept in film_meta.json. The year after a course name is its first run:
101105084 Sep-Nov 2020, 101105332 Feb-Apr 2024, 113105106 Jul-Oct 2022, 112103308 Jan-Apr 2022. Lengths are shown only for 112103308,
the one course whose page lists them.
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
from struct_plus.units_1_5 import U as UA  # noqa: E402
from struct_plus.units_6_10 import U as UB  # noqa: E402
from glossary_dl import glossary_dl, regroup  # noqa: E402
from kx_external import externalize  # noqa: E402
import thermo_plus.wrapup as W  # noqa: E402

PAGE, CID = 'Aerospace_Structures.html', 'struct'
BASE = '240f32ccd8fd054e651a7a1e45403d84c47e76b1'   # origin/main, Dec 28 2026 (after #917)
UNITS = {**UA, **UB}
E, FN, T = tplus.E, tplus.FN, tplus.T
CC = W.CC

# ---------------------------------------------------------------- films
ASI = ('Aircraft Structures - I (2020), IIT Kharagpur / NPTEL', 'Ghosh, A.', 'https://nptel.ac.in/courses/101105084')
ASA = ('Aerospace Structural Analysis (2024), IIT Kharagpur / NPTEL', 'Mitra, M.', 'https://nptel.ac.in/courses/101105332')
FFF = ('Fracture, Fatigue and Failure of Materials (2022), IIT Kharagpur / NPTEL', 'Sen, I.', 'https://nptel.ac.in/courses/113105106')
FRP = ('Mechanics of Fiber Reinforced Polymer Composite Structures (2022), IIT Guwahati / NPTEL', 'Chakraborty, D.', 'https://nptel.ac.in/courses/112103308')
NPTEL = {c[0]: c for c in (ASI, ASA, FFF, FRP)}
INST = lambda course: re.search(r'IIT \w+', course[0])[0]  # noqa: E731
FILMS = {
    'smBHK4AQZ9g': ('Lecture 07: Aerodynamic Loads and Load Factors', ASI[0], '2020', None),
    'fcdRQKA8Omg': ('Lecture 09: Shear and Moment on Wing An Aircraft', ASI[0], '2020', None),
    'B3Hkj77SqOE': ('Lecture 16: Bi-directional Bending', ASA[0], '2024', None),
    'yUWoohVkqxs': ('Lecture 13: Torsion of Thin-Walled Closed Cross-Section', ASA[0], '2024', None),
    'lAi4BFjBKLA': ('Lecture 24: Shear Center', ASA[0], '2024', None),
    'ZhIkeCI7WN4': ('Lecture 36: Buckling of Column', ASA[0], '2024', None),
    'VZ0UrXLWb6U': ('Lecture 58: Failure Analysis-Case Study-Comet', FFF[0], '2022', None),
    'X08j9Wl7AMI': ('Lec 11: Evaluation of Elastic Moduli', FRP[0], '2023', '51:33'),
    'jEQzybt5M_k': ('Lecture 42: Fatigue Crack Propagation', FFF[0], '2022', None),
    '5Huoj62ulcg': ('Lec 27: Design Example I', FRP[0], '2023', '1:10:01'),
}
SAME = lambda s: {k: s for k in W.LANGS}  # noqa: E731  English pass: the other languages come with the translation
UNIT_FILMS = {
    1: [('smBHK4AQZ9g', 'Air loads and load factors, the starting point for every limit and ultimate load in this course.')],
    2: [('fcdRQKA8Omg', 'Shear and moment along a wing, the two diagrams of this unit.')],
    3: [('B3Hkj77SqOE', 'The theory of bending about two axes at once, which this unit calls unsymmetric bending.')],
    4: [('yUWoohVkqxs', 'Torsion of thin-walled closed sections, the theory behind this unit’s wing box.')],
    5: [('lAi4BFjBKLA', 'The shear center of open thin-walled beams. Compare it with the channel formula in this unit.')],
    6: [('ZhIkeCI7WN4', 'Euler’s theory of column buckling, the first formula of this unit.')],
    7: [('VZ0UrXLWb6U', 'A case study of the Comet, the early jet airliner, as an example of failure analysis for a pressurized aircraft.')],
    8: [('X08j9Wl7AMI', 'How the stiffness of a ply is worked out from its fibers and matrix.')],
    9: [('jEQzybt5M_k', 'How fatigue cracks grow, the subject of this unit’s Paris law.')],
    10: [('5Huoj62ulcg', 'A worked composite design example. Use it to review Unit 8 before you compare materials for lightweight design.')],
}
# companion lectures, text and a source number only: (title as published, course, lesson number)
MORE = {
    1: ('Lecture 05: Conceptual Structural Details of a Typical Aircraft', ASI, 276182),
    2: ('Lecture 08: Loads From A Symmetric Manoeuvre Of An Aircraft', ASI, 276185),
    3: ('Lecture 30: Skin-Stringer Idealization', ASA, 2444),
    4: ('Lecture 14: Torsion of Thin-Walled Closed Cross-Section', ASA, 2428),
    5: ('Lecture 21: Shear Stresses due to Shear Forces', ASA, 2435),
    6: ('Lecture 39: Buckling of Column with Different Boundary Conditions', ASA, 2453),
    7: ('Lecture 10: Distribution Of Load On The Fuselage', ASI, 276187),
    8: ('Lec 1: Laminate - Introduction', FRP, 134156),
    9: ('Lecture 06: Stress Intensity Factor', FFF, 320993),
}

# ---------------------------------------------------------------- refresher: approved panels plus the earlier courses
REFRESH = {1: ['tk-units', 'tk-prop'], 2: ['tk-antideriv', 'tk-prop'], 3: ['tk-units', 'tk-vec'], 4: ['tk-prop', 'tk-units'], 5: ['tk-vec', 'tk-units'],
           6: ['tk-prop', 'tk-units'], 7: ['tk-units', 'tk-prop'], 8: ['tk-prop', 'tk-units'], 9: ['tk-explog', 'tk-antideriv'], 10: ['tk-explog', 'tk-prop']}
MM, ST, PF, C1 = ('Mechanics of Materials', 'Mechanics_of_Materials.html'), ('Statics', 'Statics.html'), ('Aircraft Performance', 'Aircraft_Performance.html'), ('Calculus I', 'Calculus_I.html')
EARLIER = {1: [(MM, 1), (PF, 9)], 2: [(ST, 9), (ST, 8)], 3: [(MM, 5), (ST, 8)], 4: [(MM, 4), (MM, 6)], 5: [(MM, 6), (ST, 3)], 6: [(MM, 10), (MM, 2)], 7: [(MM, 8), (MM, 1)],
           8: [(MM, 2), (MM, 3)], 9: [(MM, 7), (C1, 10)], 10: [(PF, 6), (MM, 9)]}
TOOLKIT = {'id': 'struct-toolkit', 'title': SAME('Structures Toolkit'),
           'intro': SAME('Short refreshers on the units, vectors, calculus and scaling from Physics I and Calculus that Aerospace Structures uses every week, with worked examples and practice you can check on this page. They add to the textbooks and do not replace them: each one names the section to read.')}

# ---------------------------------------------------------------- sources: url -> (author, year, title)
FAA, PHET, OCW, OSX = 'Federal Aviation Administration', 'PhET Interactive Simulations, University of Colorado Boulder', 'MIT OpenCourseWare', 'https://openstax.org/books/university-physics-volume-1/pages/'
BOOK = 'https://openstax.org/details/books/university-physics-volume-1'
OPEN = {OSX + '12-2-examples-of-static-equilibrium': '12.2 Examples of static equilibrium', OSX + '12-3-stress-strain-and-elastic-modulus': '12.3 Stress, strain, and elastic modulus'}
CH3 = 'https://www.faa.gov/sites/faa.gov/files/05_phak_ch3.pdf'
DOE = 'https://www.energy.gov/sites/prod/files/2020/06/f75/DOR_Vehicle_Lightweighting_FINAL_DRAFT.pdf'
HIC = 'https://www.nasa.gov/directorates/armd/aavp/hicam/'
SWT = 'https://www.nasa.gov/centers-and-facilities/armstrong/nasa-pushes-new-wing-design-to-find-structural-limits/'
WEB = {
    'https://ocw.mit.edu/courses/16-01-unified-engineering-i-ii-iii-iv-fall-2005-spring-2006/': (OCW, '2006', '16.01–16.04 Unified engineering I–IV (Fall 2005–Spring 2006)'),
    'https://ocw.mit.edu/courses/16-20-structural-mechanics-fall-2002/': (OCW, '2002', '16.20 Structural mechanics (Fall 2002)'),
    'https://ocw.mit.edu/courses/3-032-mechanical-behavior-of-materials-fall-2007/': (OCW, '2007', '3.032 Mechanical behavior of materials (Fall 2007)'),
    CH3: (FAA, '2023', 'Pilot’s handbook of aeronautical knowledge, Chapter 3: Aircraft construction'),
    DOE: ('Gotthold, D., Kleinbaum, S., Wu, F., Gibbs, J., & Singh, G.', '2019', 'Vehicle lightweighting program progress status - 2019 (Program Record 20-01)', '. U.S. Department of Energy, Vehicle Technologies Office'),
    SWT: ('Mann, S.', '2026, July 17', 'NASA pushes new wing design to find structural limits', '. NASA'),
    HIC + 'about-hicam/': ('Eichorn, S.', '2026, February 15', 'HiCAM project overview', '. NASA'),
    HIC + 'nasa-hosts-2026-review-on-advanced-composite-manufacturing/': ('NASA', '2026, June 4', 'NASA hosts 2026 review on advanced composite manufacturing'),
    'https://www.nasa.gov/image-article/nasa-boeing-advance-truss-braced-wing-research-in-test/': ('Mann, S.', '2026, April 29', 'NASA, Boeing advance truss-braced wing research in test', '. NASA'),
    'https://www.nasa.gov/directorates/armd/sustainable-aviation/': ('NASA', '2022, February 7', 'Sustainable aviation'),
    'https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9':
        ('National Institute of Standards and Technology', 'n.d.', 'NIST guide to the SI, Appendix B.9: Factors for units listed by kind of quantity or field of science'),
    'https://www.osha.gov/walking-working-surfaces': ('Occupational Safety and Health Administration', 'n.d.', 'Walking-working surfaces'),
    'https://phet.colorado.edu/en/simulations/hookes-law': (PHET, 'n.d.', 'Hooke’s law'),
}
# the reading named with each unit's quiz answers, already used by that unit
_C3, _S3, _S2 = (CH3, 'FAA Pilot’s Handbook of Aeronautical Knowledge, Chapter 3: Aircraft Construction'), (OSX + '12-3-stress-strain-and-elastic-modulus', 'OpenStax University Physics Volume 1, 12.3 Stress, strain and elastic modulus'), (OSX + '12-2-examples-of-static-equilibrium', 'OpenStax University Physics Volume 1, 12.2 Examples of static equilibrium')
READ = {1: _S3, 2: _S2, 3: _S3, 4: _S3, 5: _S2, 6: _S3, 7: _C3, 8: _C3, 9: _C3, 10: ('https://www.nasa.gov/directorates/armd/sustainable-aviation/', 'NASA: Sustainable aviation')}


# ---------------------------------------------------------------- the page's own text follows scripts/courses/struct.py
def sync(s):
    """Every string, table and formula that differs between struct.py at BASE and struct.py now, carried onto the page, so the source and
    the page cannot drift apart. Each old piece must be found exactly once in its section. New examples are added."""
    import importlib.util as _iu
    _s = _iu.spec_from_file_location('struct_course', ROOT / 'scripts/courses/struct.py'); new = _iu.module_from_spec(_s); _s.loader.exec_module(new)   # 'struct' alone is a Python module
    ns = {}
    exec(W.git('scripts/courses/struct.py'), ns)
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
        return W.FN.osx_entry(FN.T['en'], url, OPEN[url], W.BOOKS['up1']['authors'], W.BOOKS['up1']['title'], '2016')
    if url == BOOK:
        return (f'{bib(W.BOOKS["up1"]["authors"], "2016", W.BOOKS["up1"]["title"], url, ". OpenStax")} <span class="crs-srcnote">License: <a href="{CC}" rel="noopener license"><bdi dir="ltr">CC BY-NC-SA 4.0</bdi></a>. '
                '<span lang="en" dir="ltr">Access for free at openstax.org.</span> The course textbook for the physics behind this subject; linked, not reproduced here.</span>')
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


def film_entry(lang, fid):
    title, series, when, _ = FILMS[fid]
    b = bib(NPTEL[series][1], when, title, f'https://www.youtube.com/watch?v={fid}', f' [Video]. NPTEL, {INST(NPTEL[series])}. YouTube')
    return f'{b} <span class="crs-srcnote">{nptel_note(series)}</span>'


def lesson_entry(title, course, num):
    y = re.search(r'\((\d{4})\)', course[0])
    b = bib(course[1], y[1] if y else 'n.d.', title, f'{course[2]}/lesson/{num}', f' [Video]. NPTEL, {INST(course)}')
    return f'{b} <span class="crs-srcnote">{nptel_note(course[0])}</span>'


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
    put('tk-prop', 'explain', 1, 'Examples: wind power', 'Each proportion holds only while everything else stays fixed. Wind power ∝ v³ for a fixed air density and rotor area; gravity ∝ 1/r² outside a planet of fixed mass; a pendulum’s period ∝ √L for small swings; a spring’s period ∝ √m for an ideal spring. In this course, a slender column’s buckling load ∝ 1/L² only at a fixed E, I and end condition.')
    item('tk-prop', 'practice', 0, 0, 'A pendulum is made four times longer. What happens to its period?', 'A pendulum making small swings is made four times longer. What happens to its period?')
    item('tk-prop', 'practice', 2, 0, 'A turbine’s radius doubles. What happens to the wind power it can capture?', 'A turbine’s radius doubles in the same wind, at the same power coefficient. What happens to the wind power it can capture?')
    item('tk-prop', 'practice', 3, 0, 'The mass on a spring is made four times larger. What happens to the period?', 'The mass on an ideal spring is made four times larger. What happens to the period?')
    put('tk-derivs', 'explain', 0, 'A partial derivative', 'To find a best design, write the quantity as a function of the design choice, set its derivative to zero and solve. This course also uses derivatives along a beam: the slope of the moment diagram is the shear, and the slope of the shear diagram is the load per metre.')
    put('tk-vec', 'explain', 1, 'The dot product', 'The dot product A · B = AₓBₓ + A_yB_y = AB cos θ is a single number. A moment is a vector too: this course splits it along the two principal axes of a section, M cos α and M sin α.')
    put('tk-antideriv', 'explain', 0, 'Going the other way', 'Going the other way, v(t) = v₀ + ∫a dt and x(t) = x₀ + ∫v dt, both from time 0 to t; the starting values fix the constant of integration. The area under a velocity–time graph is the displacement.')
    put('tk-antideriv', 'explain', 1, 'Work is the integral', 'For motion along a line, the work of a force is W = ∫Fₓ dx, with Fₓ the part of the force along the line. The same step gives bending moment from shear along a wing. An outside force that slowly stretches an ideal spring from 0 to x is F = kx, so its work is ½kx².')
    pick['tk-antideriv']['explain'].append(SAME('The power rule ∫tⁿ dt = tⁿ⁺¹/(n + 1) + C holds for every power except n = −1. The integral of 1/t is ln|t| + C, and that is where the logarithm in the Breguet range equation comes from.'))
    put('tk-antideriv', 'tex', None, 'v=v_0', 'v=v_0+\\int_0^t a\\,dt,\\quad x=x_0+\\int_0^t v\\,dt,\\quad \\int t^n\\,dt=\\frac{t^{n+1}}{n+1}+C\\;(n\\neq -1),\\quad W=\\int F_x\\,dx')
    put('tk-antideriv', 'textx', None, 'v = v₀', 'v = v₀ + ∫a dt, x = x₀ + ∫v dt, ∫tⁿ dt = tⁿ⁺¹/(n + 1) + C (n ≠ −1), W = ∫Fₓ dx')
    item('tk-antideriv', 'practice', 2, 0, 'Find the work to stretch a spring (k = 50 N/m) from 0 to 0.20 m.', 'Find the work done by an outside force that slowly stretches an ideal spring (k = 50 N/m) from 0 to 0.20 m.')
    pick['tk-explog']['explain'] = [
        SAME('eˣ and ln x undo each other. For positive numbers, logarithms turn products into sums and powers into multiples, and ln(a/b) = ln a − ln b. This course uses them to solve the Breguet range equation for fuel.'),
        SAME('To solve for a quantity raised to a power, take the matching root of both sides: t³ = 8 mm³ gives t = 8^(1/3) = 2 mm. To solve ln(m_i/m_f) = x, use m_i/m_f = e^x.')]
    item('tk-explog', 'practice', 1, 0, 'Write ln(x²√y) as a sum.', 'Write ln(x²√y) as a sum, for x > 0 and y > 0.')
    return [pick[k] for k in ('tk-units', 'tk-prop', 'tk-vec', 'tk-derivs', 'tk-antideriv', 'tk-explog')]


LONG = re.compile(r'([A-Za-zστρΔ])_(IC|allow|root|limit|ult|max|cr|sphere|fuel|landing|land|enclosed)(?![A-Za-z0-9])')


def pre(t):
    """subscripts the shared rule would cut short at a comma"""
    return re.sub(r'(?<=\(L/D\))_max', '<sub>max</sub>', LONG.sub(r'\1<sub>\2</sub>', t))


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
    random.Random(f'Saving Planets Aerospace Structures u{n}').shuffle(slots)
    f, quiz = (lambda t: sub(tplus.sub_text(pre(t)))), []
    for j, ((q, key, a, b, c, why), pos) in enumerate(zip(UNITS[n]['quiz'], slots)):
        opts = [a, b, c]
        random.Random(f'Saving Planets Aerospace Structures u{n} q{j}').shuffle(opts)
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
        if len(MORE[n]) == 3:
            title, course, num = MORE[n]
            key, words = f'web:{course[2]}/lesson/{num}', f'{E(title)} ({E(course[0].split(" (")[0])}, {INST(course)} / NPTEL)'
            extra[key] = lambda lang, a=MORE[n]: lesson_entry(*a)
        o.append('<h3>Companion video lectures</h3><p>This free lecture is on its publisher’s site. Follow the source number to the Sources list, where the link is. No Saving Planets login is needed.</p>'
                 f'<ul class="crs-how"><li><strong>Video <bdi dir="ltr">{n}.{k}</bdi>.</strong> {words}\x04{key}\x04</li></ul>')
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
    s = s.replace('Mᵣₒₒₜ = 1/2ws²', 'Mᵣₒₒₜ = ½ws²')   # banner formula: 1/2ws² could be read as 1/(2ws²)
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
    s = s.replace('<!-- SPFB:START -->', f'<style id="struct-check-style">{aero101_bank.CHECK_CSS}</style><!-- SPFB:START -->', 1)
    assert 'struct-check-style' in s and 'check.js?v=' in s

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
        ref = f'<p class="crs-refresh">Need a refresher? Review {links} in the Structures Toolkit, or go back to {back}.</p>'
        i = x.index('</p>', x.index('<p class="crs-print-row">')) + 4
        f = W.films('en', n).replace('<span class="crs-film-time"><bdi dir="ltr">None</bdi></span>', '')   # most of these courses give no length on NPTEL: none is shown
        for fid, _ in UNIT_FILMS[n]:   # "Cite this video", APA: the lecturer, as in the Sources list, not the course name
            who = NPTEL[FILMS[fid][1]][1]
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
    s = one(r'(<nav class="cux-toc".*?<ol>)', lambda m: m[1] + f'<li><a class="cux-go" href="#{TOOLKIT["id"]}">Structures Toolkit</a></li>', s)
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
            p.write_text(json.dumps({'title': title, 'author_name': f'NPTEL, {INST(NPTEL[series])}', 'width': 480, 'height': 360}, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    fronts = Counter(re.sub(r'\W+', ' ', c['f'].lower()).strip() for d in banks.values() for c in d['cards'])
    qs = Counter(q['q'].lower() for d in banks.values() for q in d['quiz'])
    assert max(fronts.values()) == max(qs.values()) == 1, [k for k, v in (fronts + qs).items() if v > 1]
    print(len(order), 'sources ·', len(FILMS), 'films ·', sum(len(u['tryit']) for u in UNITS.values()), 'Try it cards · 200 questions · 200 flashcards ·', len(seen), 'glossary terms')


def film_meta():
    """lengths from the NPTEL lesson pages into film_meta.json (the poster run reads only the YouTube title)"""
    p = ROOT / 'scripts/courses/film_meta.json'
    m = json.loads(p.read_text(encoding='utf-8'))
    for fid, (_, series, _, length) in FILMS.items():
        if length and m.get(fid) and not m[fid].get('length'):
            sec = 0
            for x in length.split(':'):
                sec = sec * 60 + int(x)
            m[fid].update(seconds=sec, length=length, source='length: course page on nptel.ac.in, Dec 28 2026')
        assert fid in m, fid
    p.write_text(json.dumps(m, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
    W.META = {k: dict(v, length=v.get('length') or 'None') for k, v in m.items()}


if __name__ == '__main__':
    film_meta()
    build()
