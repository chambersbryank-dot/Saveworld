#!/usr/bin/env python3
"""Propulsion (AERO 410): English Template+ content on the approved Calc I design (dispatch board #871, Dec 28 2026).

    NODE_PATH=<folder with katex> python3 scripts/courses/prop_plus/build.py

Input = Propulsion.html at BASE, read from git, so a rerun gives the same result. The page has 13 units and is not made by
scripts/courses/prop.py (an older 10-unit source), so the corrections live in text.py and the new practice in units_1_6.py and units_7_13.py.
Writes the English page, its thirteen quiz/flashcard banks and its formula file. The other five languages are untouched until the English is approved.
The published unit numbers and ids stay (reading order 1-4, 11, 5-7, 12, 8-10, 13): Formula Help, Student Questions, Learn Rocket Propulsion
and the five translations all name them. Content files count units in reading order; OLD maps that to the published number.
Then run: python3 scripts/build-critical.py --only Propulsion.html, and scripts/courses/prop_plus/checks.py

Films: the page's own 16, with the credits, lengths and dates it already had. Titles and channels read again on Dec 28 2026 (YouTube oEmbed): all 16 match.
"""
import copy
import html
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
import orbit_plus.build as O  # noqa: E402  the previous course's builder: shared helpers only
from prop_plus import text as X  # noqa: E402
from prop_plus.units_1_6 import OLD, U as UA  # noqa: E402
from prop_plus.units_7_13 import U as UB  # noqa: E402
from glossary_dl import glossary_dl, regroup  # noqa: E402
from kx_external import externalize  # noqa: E402

W, E, CC, one, bib = O.W, tplus.E, O.CC, O.one, O.bib
PAGE, CID = 'Propulsion.html', 'prop'
BASE = '4ac7a9ed6d70'   # origin/main, Dec 28 2026 (after #927)
UNITS = {OLD[n]: d for n, d in {**UA, **UB}.items()}   # keyed by the published number
SAME = O.SAME

REFRESH = {1: ['tk-units', 'tk-prop'], 2: ['tk-explog', 'tk-units'], 3: ['tk-explog', 'tk-units'], 4: ['tk-units', 'tk-prop'], 11: ['tk-explog', 'tk-prop'], 5: ['tk-prop', 'tk-units'], 6: ['tk-units', 'tk-explog'],
           7: ['tk-units', 'tk-prop'], 12: ['tk-explog', 'tk-vec'], 8: ['tk-explog', 'tk-units'], 9: ['tk-explog', 'tk-units'], 10: ['tk-units', 'tk-prop'], 13: ['tk-explog', 'tk-prop']}
TH, FL, PH, AP, AE, CH, MM, DY, OR = (('Thermodynamics', 'Thermodynamics.html'), ('Fluid Mechanics', 'Fluid_Mechanics.html'), ('Physics I', 'Physics_I.html'), ('Aircraft Performance', 'Aircraft_Performance.html'), ('Aerodynamics I', 'Aerodynamics_I.html'),
                                      ('General Chemistry I', 'General_Chemistry_I.html'), ('Mechanics of Materials', 'Mechanics_of_Materials.html'), ('Dynamics', 'Dynamics.html'), ('Orbital Mechanics', 'Orbital_Mechanics.html'))
EARLIER = {1: [(FL, 4), (DY, 6)], 2: [(TH, 9), (TH, 7)], 3: [(AE, 9), (TH, 5)], 4: [(TH, 9), (TH, 5)], 11: [(FL, 8), (TH, 7)], 5: [(FL, 4), (AE, 3)], 6: [(AP, 6), (CH, 2)],
           7: [(PH, 5), (DY, 5)], 12: [(MM, 8), (MM, 1)], 8: [(AE, 9), (CH, 4)], 9: [(OR, 6), (DY, 6)], 10: [(AP, 10), (CH, 5)], 13: [(DY, 10), (PH, 8)]}
TOOLKIT = {'id': 'prop-toolkit', 'title': SAME('Propulsion Toolkit'),
           'intro': SAME('Short refreshers on the units, scaling, vectors, powers and logarithms that Propulsion uses every week, with worked examples and practice you can check on this page. They add to the textbooks and do not replace them: each one names the section to read.')}

# ---------------------------------------------------------------- sources: url -> (author, year, title[, more])
GRC, OCW, NIST, OSX = 'NASA Glenn Research Center', 'MIT OpenCourseWare', 'National Institute of Standards and Technology', 'https://openstax.org/books/university-physics-volume-'
K12, G1 = 'https://www.grc.nasa.gov/www/k-12/airplane/', 'https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/'
M50, M512 = 'https://ocw.mit.edu/courses/16-50-introduction-to-propulsion-systems-spring-2012/', 'https://ocw.mit.edu/courses/16-512-rocket-propulsion-fall-2005/'
V1, V2 = ('Moebs, W., Ling, S. J., & Sanny, J.', 'University physics volume 1'), ('Ling, S. J., Moebs, W., & Sanny, J.', 'University physics volume 2')
OPEN = {OSX + '2/pages/2-introduction': ('Chapter 2: The kinetic theory of gases', *V2), OSX + '2/pages/3-introduction': ('Chapter 3: The first law of thermodynamics', *V2),
        OSX + '2/pages/4-introduction': ('Chapter 4: The second law of thermodynamics', *V2), OSX + '1/pages/14-introduction': ('Chapter 14: Fluid mechanics', *V1),
        OSX + '1/pages/1-7-solving-problems-in-physics': ('1.7 Solving problems in physics', *V1), OSX + '1/pages/1-4-dimensional-analysis': ('1.4 Dimensional analysis', *V1),
        OSX + '1/pages/12-3-stress-strain-and-elastic-modulus': ('12.3 Stress, strain, and elastic modulus', *V1), OSX + '1/pages/15-1-simple-harmonic-motion': ('15.1 Simple harmonic motion', *V1)}
SP811 = 'https://www.nist.gov/pml/special-publication-811/'
WEB = {
    K12 + 'isentrop.html': (GRC, 'n.d.', 'Isentropic flow'),
    G1 + 'ideal-rocket-equation/': (GRC, 'n.d.', 'Ideal rocket equation'),
    'https://www.grc.nasa.gov/www/k-12/BGP/index.html': (GRC, 'n.d.', 'Beginner’s guide to propulsion'),
    M50: (OCW, '2012', '16.50 Introduction to propulsion systems (Spring 2012)'), M50 + 'pages/syllabus/': (OCW, '2012', 'Syllabus. In 16.50 Introduction to propulsion systems (Spring 2012)'),
    M512: (OCW, '2005', '16.512 Rocket propulsion (Fall 2005)'), M512 + 'pages/syllabus/': (OCW, '2005', 'Syllabus. In 16.512 Rocket propulsion (Fall 2005)'),
    'https://ntrs.nasa.gov/citations/19680010362': ('McBride, J. F.', '1968', 'Exploring in aerospace rocketry. 6: Solid-propellant rocket systems', ' (NASA TM X-52393). NASA Lewis Research Center'),
    'https://ntrs.nasa.gov/citations/19740012324': ('Sforzini, R. H.', '1972', 'Design and performance analysis of solid-propellant rocket motors using a simplified computer program', ' (NASA CR-129025). Auburn University'),
    'https://ntrs.nasa.gov/citations/20210021068': ('Henderson, B. S., & Huff, D. L.', '2021', 'A history of jet noise research at the National Aeronautics and Space Administration', '. The Journal of the Acoustical Society of America, 150(2)'),
    'https://oyc.yale.edu/physics/phys-200': ('Shankar, R.', '2006', 'PHYS 200: Fundamentals of physics I', '. Open Yale Courses'),
    'https://oyc.yale.edu/physics/phys-200/lecture-8': ('Shankar, R.', '2006', 'Lecture 8: Dynamics of a multiple-body system and law of conservation of momentum', '. In PHYS 200: Fundamentals of physics I. Open Yale Courses'),
    'https://oyc.yale.edu/physics/phys-200/lecture-23': ('Shankar, R.', '2006', 'Lecture 23: The second law of thermodynamics and Carnot’s engine', '. In PHYS 200: Fundamentals of physics I. Open Yale Courses'),
    'https://ocw.tudelft.nl/courses/spacecraft-technology/subjects-st/2-rocket-onboard-propulsion/': ('Cervone, A.', 'n.d.', '2. Rocket & onboard propulsion', '. In Spacecraft technology. TU Delft OpenCourseWare'),
    'https://ocw.mit.edu/courses/16-00-introduction-to-aerospace-engineering-and-design-spring-2003/pages/syllabus/': (OCW, '2003', 'Syllabus. In 16.00 Introduction to aerospace engineering and design (Spring 2003)'),
    'https://ocw.mit.edu/courses/16-01-unified-engineering-i-ii-iii-iv-fall-2005-spring-2006/pages/fluid-mechanics/': (OCW, '2006', 'Fluid mechanics. In 16.01–16.04 Unified engineering I, II, III, & IV (Fall 2005–Spring 2006)'),
    SP811 + 'nist-guide-si-chapter-4-two-classes-si-units-and-si-prefixes': (NIST, 'n.d.', 'NIST guide to the SI, chapter 4: The two classes of SI units and the SI prefixes'),
    SP811 + 'nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9': (NIST, 'n.d.', 'NIST guide to the SI, Appendix B.9: Factors for units listed by kind of quantity or field of science'),
    'https://physics.nist.gov/cgi-bin/cuu/Value?gn': (NIST, 'n.d.', 'CODATA value: Standard acceleration of gravity'),
    G1 + 'earth-atmosphere-equation-metric/': (GRC, 'n.d.', 'Earth atmosphere model: Metric units'),
    G1 + 'rocket-thrust-equation/': (GRC, 'n.d.', 'Rocket thrust equation'), G1 + 'thrust-equations-summary/': (GRC, 'n.d.', 'Thrust equations summary'),
    K12 + 'turbfan.html': (GRC, 'n.d.', 'Turbofan thrust'), K12 + 'specimp.html': (GRC, 'n.d.', 'Specific impulse'), K12 + 'brayton.html': (GRC, 'n.d.', 'Brayton thermodynamic cycle'),
    'https://www.grc.nasa.gov/WWW/K-12/BGP/centrf.html': (GRC, '2021, May 13', 'Centrifugal compressors'), 'https://www.grc.nasa.gov/WWW/BGH/wcora.html': (GRC, 'n.d.', 'Corrected airflow per area'),
    'https://www1.grc.nasa.gov/wp-content/uploads/2018PE-STARC-ABL-Turbine-control-Connolly-6.2018-5010.pdf': ('Connolly, J. W., Chapman, J. W., Stalcup, E. J., Hunker, K. R., Chicatelli, A. K., & Thomas, G. L.', '2018', 'Modeling and control design for a turboelectric single aisle aircraft propulsion system', ' (AIAA 2018-5010). AIAA/IEEE Electric Aircraft Technologies Symposium'),
    'https://www.nasa.gov/directorates/armd/aavp/hytec/': ('NASA', '2026, February 16', 'Hybrid Thermally Efficient Core project'),
    'https://www.nasa.gov/reference/space-launch-system-rs-25-core-stage-engine/': ('NASA', '2026, March 24', 'SLS (Space Launch System) RS-25 core stage engine'),
    'https://science.nasa.gov/mission/dart/': ('NASA Science', 'n.d.', 'Double Asteroid Redirection Test (DART)'),
    'https://www.energy.gov/cmei/fuels/sustainable-aviation-fuels': ('U.S. Department of Energy', 'n.d.', 'Sustainable aviation fuels'),
    'https://phet.colorado.edu/en/simulations/gas-properties': ('PhET Interactive Simulations, University of Colorado Boulder', 'n.d.', 'Gas properties'),
    'https://www.osha.gov/walking-working-surfaces': ('Occupational Safety and Health Administration', 'n.d.', 'Walking-working surfaces'),
}
TUD, YALE_T = 'https://ocw.tudelft.nl/courses/', 'https://oyc.yale.edu/terms'
_T, _S, _B = (K12 + 'turbfan.html', 'NASA Glenn: Turbofan thrust'), (K12 + 'specimp.html', 'NASA Glenn: Specific impulse'), (K12 + 'brayton.html', 'NASA Glenn: Brayton cycle')
_H, _N, _DOE = ('https://www.nasa.gov/directorates/armd/aavp/hytec/', 'NASA: Hybrid Thermally Efficient Core project'), (G1 + 'thrust-equations-summary/', 'NASA Glenn: Thrust equations summary'), ('https://www.energy.gov/cmei/fuels/sustainable-aviation-fuels', 'U.S. Department of Energy: Sustainable Aviation Fuels')
READ = {1: _T, 2: _B, 3: (K12 + 'isentrop.html', 'NASA Glenn: Isentropic flow'), 4: _B, 11: ('https://www.grc.nasa.gov/WWW/BGH/wcora.html', 'NASA Glenn: Corrected airflow per area'), 5: _T, 6: _H, 7: _S,
        12: ('https://ntrs.nasa.gov/citations/19680010362', 'NASA TM X-52393: Solid-propellant rocket systems'), 8: _N, 9: (G1 + 'ideal-rocket-equation/', 'NASA Glenn: Ideal rocket equation'), 10: _DOE,
        13: ('https://ntrs.nasa.gov/citations/20210021068', 'NASA: A history of jet noise research')}


def web_entry(url):
    if url in OPEN:
        return W.FN.osx_entry(W.FN.T['en'], url, *OPEN[url], '2016')
    a, y, t, *more = WEB[url]
    lic = f'License: <a href="{CC}" rel="noopener license"><bdi dir="ltr">CC BY-NC-SA 4.0</bdi></a>'
    if a == OCW:
        note = f'{lic} · <a href="{W.AW.OCW_TERMS}" rel="noopener">Terms of use</a>. Linked for free study only; Saving Planets is not affiliated with or endorsed by MIT.'
    elif urlparse(url).hostname == 'oyc.yale.edu':
        note = f'License: <a href="https://creativecommons.org/licenses/by-nc-sa/3.0/us/" rel="noopener license"><bdi dir="ltr">CC BY-NC-SA 3.0 US</bdi></a> · <a href="{YALE_T}" rel="noopener">Terms of use</a>. Linked for free study only; Saving Planets is not affiliated with or endorsed by this university.'
    elif url.startswith(TUD):
        note = f'{lic}. Linked for free study only; Saving Planets is not affiliated with or endorsed by this university.'
    else:
        note = 'Linked reference; not reproduced here. Listing a source is not an endorsement.'
    return f'{bib(a, y, t, url, *more)} <span class="crs-srcnote">{note}</span>'


# ---------------------------------------------------------------- pieces
def sub(t):
    """ṁ_e, ṁ_corr and (ṁV)_e, which the shared rules leave alone"""
    return re.sub(r'(?<=[\u1e41\u0307)])_(corr|fan|core|[a-z0])(?![a-z0-9])', r'<sub>\1</sub>', O.sub(t))


def panels():
    """five approved panels as this course's own copy, minus the calculus one; lines about orbits are replaced"""
    pick = {p['id']: copy.deepcopy(p) for p in O.panels() if p['id'] != 'tk-derivs'}

    def put(pid, i, starts, new):
        assert pick[pid]['explain'][i]['en'].startswith(starts), (pid, i, pick[pid]['explain'][i]['en'])
        pick[pid]['explain'][i] = SAME(new)
    put('tk-prop', 1, 'Each proportion holds', 'Each proportion holds only while everything else stays fixed. Wind power ∝ v³ for a fixed air density and rotor area; a spring’s period ∝ √m for an ideal spring. In this course, thrust ∝ ṁ at fixed speeds, ideal exhaust speed ∝ √(T₀/M), with M the molar mass, for the same γ and pressure ratio, and jet noise power ∝ V⁸ for the same jet.')
    put('tk-vec', 1, 'The dot product', 'The dot product A · B = AₓBₓ + A_yB_y = AB cos θ is a single number. In this course, a thrust F turned by a small angle δ keeps F cos δ along the rocket and gains F sin δ sideways.')
    pick['tk-explog']['explain'] = [
        SAME('eˣ and ln x undo each other. For positive numbers, logarithms turn products into sums and powers into multiples, and ln(a/b) = ln a − ln b. This course uses them in the rocket equation, the Breguet range equation and decibels, which use log₁₀.'),
        SAME('To solve ln(m₀/m_f) = x, use m₀/m_f = e^x. Gas formulas raise a pressure ratio to a power that is not a whole number: for γ = 1.4, 10^((γ − 1)/γ) = 10^0.2857 = 1.93. To undo a power, use its reciprocal: if T₀/T = 1.8, then p₀/p = 1.8^3.5 = 7.82.')]
    return [pick[k] for k in ('tk-units', 'tk-prop', 'tk-vec', 'tk-explog')]


def bank(n, label):
    slots = list(range(4)) * 5
    random.Random(f'Saving Planets Propulsion u{n}').shuffle(slots)
    f, quiz = (lambda t: sub(tplus.sub_text(O.pre(t)))), []
    for j, ((q, key, a, b, c, why), pos) in enumerate(zip(UNITS[n]['quiz'], slots)):
        opts = [a, b, c]
        random.Random(f'Saving Planets Propulsion u{n} q{j}').shuffle(opts)
        opts.insert(pos, key)
        assert len({o.strip().casefold() for o in opts}) == 4, (n, q)
        quiz.append(dict(type='mc', topic=label, q=f(q), opts=[f(o) for o in opts], ok=pos, why=f(why), src=READ[n][0], srcName=READ[n][1]))
    cards = [dict(f=f(a), b=f(b)) for a, b in UNITS[n]['cards']]
    assert len(quiz) == len(cards) == 20 and Counter(q['ok'] for q in quiz) == {i: 5 for i in range(4)}
    return dict(quiz=quiz, cards=cards)


def content(n, extra=None):
    d = UNITS[n]
    o = ['<h3>Unit refresher glossary</h3>' + glossary_dl([(E(a), E(b)) for a, b in d['gloss']])]
    for j, (q, hint, steps, ans) in enumerate(d['tryit'], 1):
        o.append(f'<div id="u{n}-try{j}" class="crs-card crs-worked crs-tryit"><p class="crs-q"><strong>Try it {n}.{j}.</strong> {E(q)}</p>'
                 f'<details><summary class="btn">Show a hint</summary><p>{E(hint)}</p></details>'
                 '<details><summary class="btn">Show the full solution</summary><ol>' + ''.join(f'<li>{E(x)}</li>' for x in steps) + f'</ol><p class="crs-ans"><strong>Answer:</strong> {E(ans)}</p></details></div>')
    return ''.join(o)


def figure(tex, cap):
    return f'<figure class="crs-eq"><div class="crs-math">{tplus.tex_slot(tex)}</div><p class="crs-eqtext" dir="ltr">{E(X.EQTEXT[tex])}</p><figcaption>{cap}</figcaption></figure>'


FIG = re.compile(r'<figure class="crs-eq"><div class="crs-math">(?:(?!</figure>).)*?<annotation encoding="application/x-tex">(.*?)</annotation>(?:(?!</figure>).)*?<figcaption>(.*?)</figcaption></figure>', re.S)
lis = lambda xs: ''.join(f'<li>{E(x)}</li>' for x in xs)  # noqa: E731


def swap(x, a, b):
    assert x.count(a) == 1, (x.count(a), a[:140])
    return x.replace(a, b)


def unit_text(n, x, summary_only=False):
    """corrections from text.py, on the unit's own HTML"""
    for a, b in X.KEY_SWAP.get(n, []) + X.OBJ_SWAP.get(n, []) + X.SWAP.get(n, []):
        x = swap(x, a, b)
    if n in X.OBJ:
        x = one(r'(<ul class="crs-obj">).*?(</ul>)', lambda m: m[1] + lis(X.OBJ[n]) + m[2], x)
    if n in X.KEY:
        x = one(r'(<ul class="crs-key">).*?(</ul>)', lambda m: m[1] + lis(X.KEY[n]) + m[2], x)
    if n in X.KEY_ADD:
        x = one(r'(<ul class="crs-key">.*?)(</ul>)', lambda m: m[1] + lis(X.KEY_ADD[n]) + m[2], x)
    a = x.index('<h3>Key equations</h3>') + len('<h3>Key equations</h3>')
    b = a + len(re.match(r'(?:<figure class="crs-eq">(?:(?!</figure>).)*</figure>)+', x[a:], re.S)[0])
    eqs = [(html.unescape(t), c) for t, c in FIG.findall(x[a:b])]
    assert len(eqs) == x[a:b].count('<figure class="crs-eq">')
    eqs = [(t, E(c)) for t, c in X.EQS[n]] if n in X.EQS else eqs + [(t, E(c)) for t, c in X.EQ_ADD.get(n, [])]
    x = x[:a] + ''.join(figure(*q) for q in eqs) + x[b:]
    for (u, k), (q, steps, ans) in X.EX.items():
        if u != n:
            continue
        card = (f'<div class="crs-card crs-worked"><p class="crs-q"><strong>Example {n}.{k}</strong> {E(q)}</p><details><summary class="btn">Show the steps</summary>'
                f'<ol>{lis(steps)}</ol><p class="crs-ans"><strong>Answer:</strong> {E(ans)}</p></details></div>')
        if f'<strong>Example {n}.{k}</strong>' in x:
            x = one(rf'<div class="crs-card crs-worked"><p class="crs-q"><strong>Example {n}\.{k}</strong>.*?</details></div>', lambda m: card, x)
        else:
            x = swap(x, '<h3>Practice problems</h3>', card + '<h3>Practice problems</h3>')
    return x, eqs


def films(n, x, lang='en', vid='Video'):
    """the page's own films: caption with a video number and a source number; credit, license and terms move to the Sources list"""
    ids = re.findall(r'<figure class="crs-film[^>]*data-id="([^"]+)"', x)
    for k, fid in enumerate(ids, 1):
        a = x.index(f'data-id="{fid}"'); b = x.index('</figure>', a); f = x[a:b]
        title = re.search(r'<span class="crs-film-title">(<bdi.*?</bdi>)</span>', f)[1]
        apa = re.search(r'id="cite-apa-[^"]*"[^>]*>(.*?)</p>', f)[1]
        who, when = re.match(r'(.*?)\.? \(((?:19|20)\d\d[^)]*)\)\. ', apa).groups()
        # a lecturer or a publisher is the author; the course name goes to the note
        series, who = who, {'Open Yale Courses, PHYS 200 Fundamentals of Physics (Ramamurti Shankar)': 'Shankar, R.', 'TU Delft, Introduction to Aeronautical Engineering': 'Delft-X Aero',
                            'NPTEL, IIT Bombay, Turbomachinery Aerodynamics (Prof. Bhaskar Roy, Prof. A. M. Pradeep)': 'Roy, B., & Pradeep, A. M.'}.get(who, who)
        credit = re.search(r'<span class="crs-film-credit">(.*?)</span></figcaption>', f, re.S)[1]
        g = one(r'<figcaption>.*?</figcaption>', lambda m: f'<figcaption><span class="crs-film-title"><span class="crs-cap-n">{vid} <bdi dir="ltr">{n}.{k}</bdi>.</span> {title}\x04film:{fid}\x04</span></figcaption>', f)
        if who != series:
            g = one(r'(id="cite-apa-[^"]*"[^>]*>).*?\.? (?=\((?:19|20)\d\d)', lambda m: m[1] + who + ' ', g)
        x = x[:a] + g + x[b:]
        c = x.index('</figure>', a); d = x.index('<p class="crs-src">', c); e = x.index('</p>', d) + 4
        tail = re.search(r'Linked for free study only;[^<]*', x[d:e])[0].strip() if lang == 'en' else ''
        plain = re.sub(r'<p><a href="https://www\.youtube\.com/watch[^>]*>(.*?)</a>', r'<p><span lang="en" dir="ltr">\1</span>', x[c:d])
        assert plain != x[c:d]
        x = x[:c] + plain + x[e:]
        url = f'https://www.youtube.com/watch?v={fid}'
        name = html.unescape(re.sub(r'<[^>]+>', '', title))
        frm = f'From <bdi lang="en" dir="ltr">{series}</bdi>. ' if who != series else ''
        src = f'{bib(who, when, name, url, " [Video]. YouTube")} <span class="crs-srcnote">{frm}{credit.strip()} {tail}</span>'
        if lang == 'en':   # the other languages translate the note of this entry
            FILM_SRC[fid] = src
    return x, len(ids)


def sync(s):
    """the page at BASE with every correction from text.py; the translations are compared with it (tplus_i18n.py)"""
    for a, b in X.PAGE_SWAP:
        s = swap(s, a, b)
    sheet = []
    for n in UNITS:
        a = s.index(f'<section class="crs-unit" id="u{n}"'); b = s.index('</section></details>', a)
        x, eqs = unit_text(n, s[a:b]); sheet += eqs
        s = s[:a] + x + s[b:]
        if n in X.SUMMARY:   # the line under the closed unit
            s = one(rf'(<h2 id="u{n}-h">(?:(?!</h2>).)*</h2></div><span class="crs-umeta">).*?(</span></summary>)', lambda m: m[1] + E(X.SUMMARY[n]) + m[2], s)

    # outcomes table follows the objectives
    a = s.index('<section id="outcomes">'); b = s.index('</section>', a); x = s[a:b]
    for n, l in X.OBJ_SWAP.items():
        for p, q in l:
            x = swap(x, p, q)
    for n, l in X.OBJ.items():
        x, k = re.subn(rf'(?:<tr><td>[^<]*</td><td>Unit {n}</td></tr>)+', ''.join(f'<tr><td>{E(o)}</td><td>Unit {n}</td></tr>' for o in l), x)
        assert k == 1
    s = s[:a] + x + s[b:]

    # labs: formulas with a correct plain-text line; formula sheet: every key formula once, with its name
    a = s.index('<section id="lab">'); b = s.index('</section></details>', a)
    x, k = FIG.subn(lambda m: figure(html.unescape(m[1]), m[2]), s[a:b]); assert k == 6
    s = s[:a] + x + s[b:]
    a = s.index('<div class="crs-fs">', s.index('<section id="formulas">')); b = s.index('<h3>Constants</h3>', a)
    seen, figs = set(), []
    for t, c in sheet:
        key = X.EQTEXT[t].replace(' ', '')
        if key not in seen and 'e_batt' not in key and '120/43' not in key:   # the two sample ratios are not formulas
            seen.add(key); figs.append(figure(t, c))
    s = s[:a] + '<div class="crs-fs">' + ''.join(figs) + '</div>' + s[b:]
    for a, b in (('Each link is a free public source. Listing a source is not an endorsement.', 'Each one is a free public source, linked in the Sources list. Listing a source is not an endorsement.'),
                 ('Each free link is a short catch-up:', 'Each of these is a free, short catch-up:')):
        s = s.replace(a, b)
    return s


def build():
    s, extra, PAN = W.git(PAGE), {}, panels()
    calc = W.rd('Calculus_I.html')
    for name in ('courses.css', 'mobile-fix.css', 'courses.js', 'course-ux.css', 'course-ux.js', 'print-unit.css', 'print-unit.js', 'check.js'):
        m = re.search(r'/' + re.escape(name) + r'\?v=([\w.-]+)', calc)
        if m and name != 'courses.css':   # courses.css: this page already has the newer version from the senior design pass
            s = re.sub(r'(/' + re.escape(name) + r'\?v=)[\w.-]+', lambda x: x[1] + m[1], s)
    import aero101_bank
    if '.crs-quizapp' not in s[:s.index('<main')]:
        s = s.replace('<!-- SPFB:START -->', f'<style id="prop-check-style">{aero101_bank.CHECK_CSS}</style><!-- SPFB:START -->', 1)
    s = sync(s)

    short = {p['id']: p['short']['en'] for p in PAN}
    banks, nf = {}, 0
    for n in UNITS:
        a = s.index(f'<section class="crs-unit" id="u{n}"'); b = s.index('</section></details>', a)
        x = s[a:b]
        label = html.unescape(re.sub(r'<[^>]+>', '', re.search(rf'<h2 id="u{n}-h">(.*?)</h2>', s, re.S)[1])).split(': ', 1)[-1].strip()
        banks[n] = bank(n, label)
        x, k = films(n, x); nf += k
        links = ' and '.join(f'<a href="#{i}">{E(short[i])}</a>' for i in REFRESH[n])
        back = ' and '.join(f'<a href="{p}#u{u}">{c}, Unit {u}</a>' for (c, p), u in EARLIER[n])
        ref = f'<p class="crs-refresh">Need a refresher? Review {links} in the Propulsion Toolkit, or go back to {back}.</p>'
        i = x.index('</p>', x.index('<p class="crs-print-row">')) + 4
        x = x[:i] + ref + x[i:]
        x = swap(x, '<h3>Practice problems</h3>', content(n) + '<h3>Practice problems</h3>')
        s = s[:a] + x + s[b:]

    # course glossary: the 30 terms already there plus the unit terms
    a = s.index('<dl class="crs-gl">', s.index('<section id="glossary">')); b = s.index('</dl>', a)
    terms = {html.unescape(t).casefold() for t in re.findall(r'<dt>(.*?)</dt>', s[a:b])}
    new = []
    for n in UNITS:
        for t, m in UNITS[n]['gloss']:
            assert t.casefold() not in terms, t
            terms.add(t.casefold()); new.append(f'<dt>{E(t)}</dt><dd>{E(m)}</dd>')
    s = s[:b] + ''.join(new) + s[b:]

    # toolkit before the course tools and first in the outline; Sources last
    assert s.count('<!-- OCW:START -->') == 1
    s = s.replace('<!-- OCW:START -->', W.toolkit('en', s, PAN, extra).replace('data-stick="calc"', 'data-stick="aero"') + '<!-- OCW:START -->')
    s = one(r'(<nav class="cux-toc".*?<ol>)', lambda m: m[1] + f'<li><a class="cux-go" href="#{TOOLKIT["id"]}">Propulsion Toolkit</a></li>', s)
    s = one(r'(<li><a class="cux-go" href="#rubric">[^<]*</a></li>)(</ol></nav>)', r'\1<li><a href="#sources">Sources</a></li>\2', s)

    # every off-site link in the text becomes its words plus a source number (the film player keeps its own Play link)
    a = s.index('<main'); b = s.index('<div class="cux-ribbon cux-ribbon-bottom"')

    def off(m):
        if 'crs-film-poster' in m[0]:
            return m[0]
        url, words = html.unescape(m[1]), m[2]
        p = urlparse(url)
        if p.scheme == 'https' and p.hostname == 'www.savingplanets.com':
            return m[0]
        if p.hostname in ('creativecommons.org', 'www.creativecommons.org'):
            return words
        if 'osx:' + url in extra:   # already a source of the toolkit
            return f'{words}\x04osx:{url}\x04'
        extra['web:' + url] = lambda lang, u=url: web_entry(u)
        lang = '' if '<bdi' in words else ' lang="en"'
        return (f'<span{lang}>{words}</span>' if lang else words) + f'\x04web:{url}\x04'
    main = re.sub(r'<a\b(?=[^>]*\bhref="(https?://[^"]+)")[^>]*>(.*?)</a>', off, s[a:b], flags=re.S)
    box = ('<section class="sp-hub sp-stick crs-sources" id="sources" role="doc-endnotes" aria-labelledby="sources-h" data-pagefind-ignore><h2 id="sources-h">Sources</h2>'
           '<p>References for this course, in the order they first appear. Linked lectures and readings remain under their own terms. Saving Planets original course material is licensed '
           f'<a rel="license noopener" href="{CC}">CC BY-NC-SA 4.0</a>.</p><ol class="crs-sources-list"></ol></section>')
    s = s[:a] + main + box + s[b:]
    s, order, gone = W.renumber(s, 'en', extra)
    assert not gone and nf == 16

    s = render(s)
    s = regroup(O.sub_page(tplus.sub_html(O.sub_page(tplus.lazy_katex(s), O.pre)), sub))
    s = externalize({'en': s}, PAGE)['en']
    assert '\x04' not in s and '\x01' not in s
    s, k = re.subn(r'(<!-- CRSREL:END -->)</div>(<section class="sp-hub sp-stick crs-sources".*?</section>)', r'\1\2</div>', s, flags=re.S)
    assert k == 1
    (ROOT / PAGE).write_text(s, encoding='utf-8')
    for n, d in banks.items():
        (ROOT / f'assets/courses/{CID}/u{n}.en.json').write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    fronts = Counter(re.sub(r'\W+', ' ', c['f'].lower()).strip() for d in banks.values() for c in d['cards'])
    qs = Counter(q['q'].lower() for d in banks.values() for q in d['quiz'])
    assert max(fronts.values()) == max(qs.values()) == 1, [k for k, v in (fronts + qs).items() if v > 1]
    print(len(order), 'sources ·', nf, 'films ·', sum(len(u['tryit']) for u in UNITS.values()), 'Try it cards · 260 questions · 260 flashcards ·', len(terms), 'glossary terms')


# the shared toolkit helper, given this course's data
W.TOOLKIT, W.BASE, W.PAGE = TOOLKIT, BASE, PAGE
FILM_SRC = {}
film_entry = W.film_entry = lambda lang, fid: FILM_SRC[fid]  # noqa: E731
pre = O.pre
sub_page = lambda s, f=sub: O.sub_page(s, f)  # noqa: E731


def render(s):
    O.PAGE = PAGE
    return O.render(s)

if __name__ == '__main__':
    build()
