"""Circuits Template+ course config (Dec 16 2026). Read by scripts/tplus.py.
English first (owner, Dec 16 2026): build with TPLUS_LANGS=en until the translation pass."""
import json
import os
from calc2_plus.course import CFG as _C2
from phys1_plus.course import FILM_META, film_who
from phys2_plus.course import UP2, UP2_SLUG, WEB as _W2
from .common import T

_here = os.path.dirname(os.path.abspath(__file__))
_man = json.load(open(os.path.join(_here, '..', '..', '..', 'assets', 'data', 'media-manifest.json'), encoding='utf8'))
_fm = json.load(open(os.path.join(_here, '..', 'film_meta.json'), encoding='utf8'))

MIT = '6.002 Circuits and Electronics (Spring 2007), MIT OpenCourseWare'
# every film: MIT OpenCourseWare on YouTube, 6.002 (Prof. Anant Agarwal); IDs read from each lecture page on ocw.mit.edu (Dec 16 2026).
# Title, length and upload date come from scripts/courses/film_meta.json (film-posters workflow or a Chief of Staff note);
# a film without its length and date there is not built (tplus never guesses them).
YT = ['AfQxyVuLeCs', '2vHGYdepKLw', 'RsJ1eg7XNVs', 'V0z_f7qxLcY', '2SwT6JnfCq8', 'COdQmA9g9S8', 'TXJIhDHtHSI',
      'ypX20WnHNQw', '-gRXU-O1FY4', '3GdMaDzIUeQ', 'Km9YIdkc2Oo', 'WT-qzgaKeGI', 'wNuBD4PYWvs']
FILMS_PENDING = [fid for fid in YT if not (fid in _fm and _fm[fid].get('seconds') and _fm[fid].get('upload_date'))]
FILMS = {fid: (_fm[fid]['title'], MIT, _fm[fid]['seconds'], _fm[fid]['upload_date'])
         for fid in YT if fid in _fm and _fm[fid].get('seconds') and _fm[fid].get('upload_date')}

_OCW = 'https://ocw.mit.edu/courses/6-002-circuits-and-electronics-spring-2007/'
L3 = _OCW + 'resources/lecture-3/'     # superposition, Thévenin and Norton (Unit 4: no OpenStax section covers them)
L19 = _OCW + 'resources/lecture-19/'   # the op-amp abstraction (Unit 5: no OpenStax section covers it)
WEB = dict(_W2)
WEB.update({
    _OCW: ('Agarwal, A., & Lang, J.', '2007', '6.002 Circuits and electronics (Spring 2007)', '[Course materials]. MIT OpenCourseWare', 'ccncsa'),
    L3: ('Agarwal, A.', '2007', 'Lecture 3: Superposition, Thévenin and Norton', '[Video lecture]. 6.002 Circuits and Electronics, MIT OpenCourseWare', 'ccncsa'),
    L19: ('Agarwal, A.', '2007', 'Lecture 19: The operational amplifier abstraction', '[Video lecture]. 6.002 Circuits and Electronics, MIT OpenCourseWare', 'ccncsa'),
})
# the other lecture pages and sources the Circuits page already links (titles read from each page, Dec 16 2026)
WEB.update({_OCW + 'resources/' + k: ('Agarwal, A.', '2007', v, '[Video lecture]. 6.002 Circuits and Electronics, MIT OpenCourseWare', 'ccncsa') for k, v in {
    'lecture-2/': 'Lecture 2: Basic circuit analysis method', 'lecture-12/': 'Lecture 12: Capacitors and first-order systems',
    'lecture-15-part-1/': 'Lecture 15: Second-order systems (part 1)', 'lecture-16/': 'Lecture 16: Sinusoidal steady state',
    'lecture-22/': 'Lecture 22: Energy and power'}.items()})
WEB.update({
    'https://phet.colorado.edu/en/simulations/circuit-construction-kit-ac-virtual-lab':
        ('PhET Interactive Simulations, University of Colorado Boulder', 'n.d.', 'Circuit construction kit: AC – Virtual lab', '[Interactive simulation]', ''),
    'https://afdc.energy.gov/fuels/electricity-stations': ('U.S. Department of Energy, Alternative Fuels Data Center', 'n.d.', 'Electric vehicle charging stations', '', ''),
    'https://newscenter.lbl.gov/2025/01/15/berkeley-lab-report-evaluates-increase-in-electricity-demand-from-data-centers/':
        ('Lawrence Berkeley National Laboratory', '2025, January 15', 'Berkeley Lab report evaluates increase in electricity demand from data centers', '[News release]', ''),
    'https://www.eia.gov/energyexplained/solar/photovoltaics-and-electricity.php': ('U.S. Energy Information Administration', 'n.d.', 'Photovoltaics and electricity', '', ''),
    'https://www.eia.gov/todayinenergy/detail.php?id=67925': ('U.S. Energy Information Administration', '2026, August 7', 'Battery storage capacity averaged 70% growth over the last three years', '. Today in Energy', ''),
    'https://www.energy.gov/sites/prod/files/guide_to_energy_efficient_lighting.pdf': ('U.S. Department of Energy', '2010', 'Guide to energy-efficient lighting', '(DOE/EE-0344)', ''),
    'https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9':
        ('National Institute of Standards and Technology', 'n.d.', 'NIST guide to the SI, appendix B.9: Factors for units listed by kind of quantity or field of science', '(Special Publication 811)', ''),
    'https://textbooks.math.gatech.edu/ila/': ('Margalit, D., & Rabinoff, J.', 'n.d.', 'Interactive linear algebra', '. Georgia Institute of Technology', ''),
})

_ob = _C2['other_books']
CFG = {
    'page': 'Circuits.html',
    'base': os.environ.get('TPLUS_BASE', '709fdcefd46914dbe2beabc875ebd0dafceec02e'),  # stage A shell (claude/y2-design-b1); the design is applied after
    'units': 10,
    'book': {'name': 'OpenStax University Physics Volume 2', 'short': 'OpenStax University Physics 2',
             'pages': 'https://openstax.org/books/university-physics-volume-2/pages/', 'details': 'https://openstax.org/details/books/university-physics-volume-2',
             'title': 'University physics volume 2', 'authors': 'Ling, S. J., Sanny, J., Moebs, W., et al.', 'yr': '2016', 'secs': UP2, 'slug': UP2_SLUG},
    'other_books': {   # the toolkit panels' readings
        'c1': {**_ob['c1'], 'secs': {'1.5': 'Exponential and Logarithmic Functions', '3.3': 'Differentiation Rules'}, 'slug': {}},
        'p2e': {**_ob['p2e'], 'secs': {'3.1': 'Complex Numbers', '5.4': 'Right Triangle Trigonometry', '9.8': 'Solving Systems with Cramer’s Rule'},
                'slug': {'9.8': '9-8-solving-systems-with-cramers-rule'}},
        'up1': {**_ob['up1'], 'secs': {'1.3': 'Unit Conversion'}, 'slug': {}},
        'a2e': {'short': 'OpenStax Algebra and Trigonometry 2e', 'pages': 'https://openstax.org/books/algebra-and-trigonometry-2e/pages/',
                'details': 'https://openstax.org/details/books/algebra-and-trigonometry-2e', 'title': 'Algebra and trigonometry 2e',
                'authors': 'Abramson, J., et al.', 'yr': '2021', 'secs': {'2.5': 'Quadratic Equations'}},
    },
    'films': FILMS,
    'films_pending': FILMS_PENDING,
    'film_who': film_who,
    'film_meta': FILM_META,
    'posters': {fid: _man[f'courses/posters/{fid}.webp']['url'] for fid in FILMS if f'courses/posters/{fid}.webp' in _man},
    'web': WEB,
    'and': _C2['and'],
    'refresh': T('Need a refresher? Review {links} in the Circuits Toolkit.'),
    'toolkit': {
        'id': 'circ-toolkit',
        'title': T('Circuits Toolkit'),
        'intro': T('Short refreshers on the units, algebra, complex numbers and calculus from Physics and Calculus that Circuits uses every week, '
                   'with worked examples and practice you can check on this page. They add to the textbooks and do not replace them: each one links to the section to read.'),
    },
    'how': {
        'lead': T('Every circuit problem can be worked with the same six steps. Use them in order, every time: they keep the analysis honest '
                  'and catch most mistakes before they reach your answer.'),
        'steps': [
            T('Read and redraw: say what the problem asks in your own words, then redraw the circuit neatly, label every element, '
              'and mark the nodes, the reference (ground) node and the polarity of every source.'),
            T('List what you know and what you want, each with its unit, and convert prefixes first (kΩ to Ω, mA to A, µF to F, mH to H).'),
            T('Choose the method: Ohm’s law and dividers for a single loop or pair of nodes; node voltages when there are few nodes; mesh currents '
              'when there are few loops; Thévenin or superposition to simplify; differential equations for a switch event; phasors for a steady sine wave.'),
            T('Label the unknowns with directions and polarities (the passive sign convention), and write one equation for each unknown: KCL at nodes, KVL around meshes.'),
            T('Solve with symbols first where you can, then put in numbers with their units, keeping one or two extra digits until the end.'),
            T('Check: does the answer have the right units, size and sign? Test it a second way: the powers of all elements must add to zero, '
              'the currents into every node must add to zero, and a limiting case (a capacitor open at DC, an inductor shorted at DC, t → ∞) must give the answer you expect.'),
        ],
        'after': T('Every unit adds its own roadmap for its kind of problem, an “Algebra you need” refresher and a “Try it” example with a hint. '
                   'If a unit prefix, a determinant or a complex number feels rusty, open the Circuits Toolkit.'),
    },
    'guide': None,  # no guide PDFs on the new Template+ (owner, Dec 15 2026)
}

# the Calculus I master design (scripts/course_ux.py), Dec 16 2026
CFG['ux'] = __import__('ux_courses').UX['circuits']

# the same fixes as Physics II and Dynamics after Chief of Staff's design review (Dec 16 2026)
CFG['css_v'] = {'courses.css': '20261217a', 'mobile-fix.css': '20261217a'}   # circuits added to the Calc I course-id lists
CFG['spread_ok'] = 'balance'  # right answers spread over the option positions; Dec 17: balanced with the original questions (pre-review checklist)
CFG['subs'] = True           # V_th in visible text becomes V<sub>th</sub>, in the page and in the quiz and card banks
CFG['fix_text'] = [  # hero title in mixed case, as Calc I (pre-review checklist)
    ('crs-t-line2">CIRCUITS (ENGR&nbsp;214)', 'crs-t-line2">Circuits (ENGR&nbsp;214)'),
    ('crs-t-line2">CIRCUITOS (ENGR&nbsp;214)', 'crs-t-line2">Circuitos (ENGR&nbsp;214)'),
    ('crs-t-line2">CIRCUITI (ENGR&nbsp;214)', 'crs-t-line2">Circuiti (ENGR&nbsp;214)')]

# translation pass (owner OK on the English, Dec 20 2026 10:13 HST): the five other languages come from tr_course.py and tr_u1.py … tr_u10.py
from .common import tr as _tr  # noqa: E402
for _k in ('refresh', 'toolkit', 'how'):
    CFG[_k] = _tr(CFG[_k])
