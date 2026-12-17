"""Statics Template+ course config (Dec 16 2026). Read by scripts/tplus.py.
English first (owner, Dec 16 2026): build with TPLUS_LANGS=en until the translation pass.
Course book: Engineering Statics: Open and Interactive (Baker & Haynes, 2020, CC BY-NC-SA 4.0), cited by section; section
titles and addresses read from the book's own table of contents (engineeringstatics.org, Dec 16 2026)."""
import json
import os
from calc2_plus.course import CFG as _C2
from phys1_plus.course import FILM_META, film_who
from dynamics_plus.course import WEB as _WD
from .common import T

_here = os.path.dirname(os.path.abspath(__file__))
_man = json.load(open(os.path.join(_here, '..', '..', '..', 'assets', 'data', 'media-manifest.json'), encoding='utf8'))
_fm = json.load(open(os.path.join(_here, '..', 'film_meta.json'), encoding='utf8'))

MIT8 = 'MIT 8.01SC Classical Mechanics (Fall 2016), MIT OpenCourseWare'
# OCW has no statics lecture series on YouTube, so the films are short 8.01SC Classical Mechanics videos; IDs read from each
# resource page on ocw.mit.edu (Dec 16 2026). Units 6, 7, 9 and 10 have no matching 8.01SC video with a YouTube copy.
# Title, length and upload date come from scripts/courses/film_meta.json; a film without them is not built (never guessed).
YT = ['VZm6mxu2xlk', 'XeTsZhYHY_E', 'CfBeCHrQj_U', '9yFkrh7-igc', '1BU28txGAFI', 'ByTlCmDoEnk', 'jM-JYT2j6Yw', 'e548hRYcXlg']
FILMS_PENDING = [fid for fid in YT if not (fid in _fm and _fm[fid].get('seconds') and _fm[fid].get('upload_date'))]
FILMS = {fid: (_fm[fid]['title'], MIT8, _fm[fid]['seconds'], _fm[fid]['upload_date'])
         for fid in YT if fid in _fm and _fm[fid].get('seconds') and _fm[fid].get('upload_date')}

ES = 'https://engineeringstatics.org/'
_SEC = {
    '2.3': ('2D Coordinate Systems & Vectors', 'cartesian-coords-2d.html'), '2.4': ('3D Coordinate Systems & Vectors', 'coordinates-3d.html'),
    '2.5': ('Unit Vectors', 'Chapter_02-unit-vectors.html'), '2.6': ('Vector Addition', 'vector_algebra_2D.html'),
    '2.7': ('Dot Products', 'dot_products_2D.html'), '2.8': ('Cross Products', 'cross-product-math.html'),
    '3.1': ('Equilibrium', 'ch3-intro.html'), '3.2': ('Particles', 'ch3-1d-particles.html'),
    '3.4': ('2D Particle Equilibrium', 'CH03-2d-particles.html'), '3.5': ('3D Particle Equilibrium', 'ch3-3d-particles.html'),
    '4.1': ('Moment of Force', 'moment-of-force.html'), '4.3': ('Varignon’s Theorem', 'varignons-theorem.html'),
    '4.4': ('3D Moments', 'Chapter_04-moments-in-three-dimensions.html'), '4.5': ('Couples', 'Chapter_04-couples.html'),
    '4.6': ('Equivalent Transformations', 'equivalent-tranformations.html'), '4.7': ('Statically Equivalent Systems', 'statically-equivalent-systems.html'),
    '5.2': ('Free-Body Diagrams', 'Chapter_05-free-body-diagrams.html'), '5.3': ('Equations of Equilibrium', 'Chapter_05-equations-of-equilibrium.html'),
    '5.4': ('2D Rigid Body Equilibrium', 'Chapter_05-2d-rigid-body-equilibrium.html'), '5.5': ('3D Rigid Body Equilibrium', 'Chapter_05-3d-rigid-body-equilibrium.html'),
    '5.6': ('Stability and Determinacy', 'Chapter_05-stability-and-determinacy.html'),
    '6.2': ('Interactions between Members', 'Chapter_06-interactions-between-members.html'), '6.3': ('Trusses', 'Chapter_06-trusses.html'), '6.4': ('Method of Joints', 'method-of-joints.html'), '6.5': ('Method of Sections', 'method-of-sections.html'),
    '6.6': ('Frames and Machines', 'frames-and-machines.html'),
    '7.2': ('Center of Gravity', 'Chapter_07-center-of-gravity.html'), '7.4': ('Centroids', 'Chapter_07-centroids.html'), '7.5': ('Centroids using Composite Parts', 'composite-parts.html'),
    '7.8': ('Distributed Loads', 'distributed-loads.html'), '7.9': ('Fluid Statics', 'Chapter_07-fluid-statics.html'),
    '8.1': ('Internal Forces', 'Chapter_08-internal-forces.html'), '8.2': ('Sign Conventions', 'VM_sign_convention.html'), '8.4': ('Shear and Bending Moment Diagrams', 'VM_diagrams.html'),
    '8.5': ('Relations between Loading, Shear and Moment', 'VM_relations.html'),
    '9.1': ('Dry Friction', 'Chapter_09-dry-friction.html'), '9.2': ('Slipping vs. Tipping', 'Chapter_09-slipping-vs--tipping.html'),
    '9.3': ('Wedges', 'Chapter_09-block-and-wedge-friction.html'), '9.5': ('Flexible Belts', 'Chapter_09-flexible-belt-friction.html'),
    '10.2': ('Moments of Inertia of Common Shapes', 'MOI-common-shapes.html'), '10.3': ('Parallel Axis Theorem', 'parallel-axis-theorem-section.html'),
}
NOTES = {k: (f'{k} {t}', ES + u) for k, (t, u) in _SEC.items()}
_BOOK = ('Baker, D. W., & Haynes, W.', '2020')
WEB = dict(_WD)
WEB.update({ES + u: (*_BOOK, f'{k} {t}', '. In Engineering statics: Open and interactive', 'ccncsa') for k, (t, u) in _SEC.items()})
WEB.update({ES + f'Chapter_{n:02d}.html': (*_BOOK, f'Chapter {n}: {t}', '. In Engineering statics: Open and interactive', 'ccncsa') for n, t in {
    2: 'Forces and other vectors', 3: 'Equilibrium of particles', 4: 'Moments and static equivalence', 5: 'Rigid body equilibrium',
    6: 'Equilibrium of structures', 7: 'Centroids and centers of gravity', 8: 'Internal forces', 9: 'Friction', 10: 'Moments of inertia'}.items()})
_O = 'https://ocw.mit.edu/courses/8-01sc-classical-mechanics-fall-2016/resources/'
WEB.update({
    ES: (*_BOOK, 'Engineering statics: Open and interactive', '', 'ccncsa'),
    'https://infrastructurereportcard.org/cat-item/bridges-infrastructure/': ('American Society of Civil Engineers', 'n.d.', 'Bridges', '. Report card for America’s infrastructure', ''),
    'https://ocw.mit.edu/courses/2-001-mechanics-materials-i-fall-2006/': ('MIT OpenCourseWare', '2006', '2.001 Mechanics and materials I (Fall 2006)', '[Course materials]', 'ccncsa'),
    _O + '15-3/': ('Dourmashkin, P.', '2016', '15.4 Momentum of a system of point particles', '[Video]. 8.01SC Classical Mechanics, MIT OpenCourseWare', 'ccncsa'),
    _O + '16-1/': ('Dourmashkin, P.', '2016', '16.2 Momentum diagrams', '[Video]. 8.01SC Classical Mechanics, MIT OpenCourseWare', 'ccncsa'),
    _O + '29-1/': ('Dourmashkin, P.', '2016', '29.2 Moment of inertia of a rod', '[Video]. 8.01SC Classical Mechanics, MIT OpenCourseWare', 'ccncsa'),
    'https://phet.colorado.edu/en/simulations/friction': ('PhET Interactive Simulations, University of Colorado Boulder', 'n.d.', 'Friction', '[Interactive simulation]', ''),
    'https://phet.colorado.edu/en/simulations/hookes-law': ('PhET Interactive Simulations, University of Colorado Boulder', 'n.d.', 'Hooke’s law', '[Interactive simulation]', ''),
    'https://www.energy.gov/eere/wind/floating-offshore-wind-shot': ('U.S. Department of Energy', 'n.d.', 'Floating offshore wind shot', '', ''),
    'https://www.epa.gov/smm/sustainable-management-construction-and-demolition-materials':
        ('U.S. Environmental Protection Agency', 'n.d.', 'Sustainable management of construction and demolition materials', '', ''),
    'https://www.usbr.gov/lc/hooverdam/faqs/damfaqs.html': ('U.S. Bureau of Reclamation', 'n.d.', 'Hoover Dam frequently asked questions', '', ''),
    'https://www.usgs.gov/programs/landslide-hazards': ('U.S. Geological Survey', 'n.d.', 'Landslide Hazards Program', '', ''),
})

_ob = _C2['other_books']
CFG = {
    'page': 'Statics.html',
    'base': os.environ.get('TPLUS_BASE', '4e470856c2'),  # stage A shell for Statics, Mechanics of Materials and Differential Equations; the design is applied after
    'units': 10,
    'book': {'kind': 'notes', 'name': 'Engineering Statics: Open and Interactive', 'short': 'Engineering Statics', 'secs': NOTES},
    'other_books': {   # the OpenStax links already on the page, and the toolkit panels' readings
        'up1': {**_ob['up1'], 'secs': {'1.3': 'Unit Conversion', '1.4': 'Dimensional Analysis', '2.3': 'Algebra of Vectors', '5.7': 'Drawing Free-Body Diagrams'}, 'slug': {}},
        'p2e': {**_ob['p2e'], 'secs': {'5.4': 'Right Triangle Trigonometry', '9.8': 'Solving Systems with Cramer’s Rule'}, 'slug': {'9.8': '9-8-solving-systems-with-cramers-rule'}},
        'c1': {**_ob['c1'], 'secs': {'4.10': 'Antiderivatives'}, 'slug': {}},
    },
    'films': FILMS,
    'films_pending': FILMS_PENDING,
    'film_who': film_who,
    'film_meta': FILM_META,
    'posters': {fid: _man[f'courses/posters/{fid}.webp']['url'] for fid in FILMS if f'courses/posters/{fid}.webp' in _man},
    'web': WEB,
    'and': _C2['and'],
    'refresh': T('Need a refresher? Review {links} in the Statics Toolkit.'),
    'toolkit': {
        'id': 'stat-toolkit',
        'title': T('Statics Toolkit'),
        'intro': T('Short refreshers on the units, trigonometry, vectors, free-body diagrams and algebra from Physics I and Calculus that Statics uses every week, '
                   'with worked examples and practice you can check on this page. They add to the textbooks and do not replace them: each one links to the section to read.'),
    },
    'how': {
        'lead': T('Every statics problem can be worked with the same six steps. Use them in order, every time: they keep the mechanics honest '
                  'and catch most mistakes before they reach your answer.'),
        'steps': [
            T('Read and sketch: say what the problem asks in your own words, then sketch the body or structure with its dimensions, supports and loads.'),
            T('List what you know and what you want, each with its unit, and convert first (kN to N, mm to m, kg to N of weight with W = mg).'),
            T('Isolate the body and draw its free-body diagram: every load, and at each support the reactions it can supply (a roller one force, a pin two, a fixed support two forces and a couple).'),
            T('Choose axes and a moment point: put the moment point where the most unknown forces act, so they drop out of the moment equation.'),
            T('Write ΣF_x = 0, ΣF_y = 0 and ΣM = 0 (six equations in 3D), solve with symbols first, then put in numbers with their units.'),
            T('Check: a second moment equation about another point must also give zero, a negative answer means the force points the other way, '
              'and a two-force member carries its load along its own axis.'),
        ],
        'after': T('Every unit adds its own roadmap for its kind of problem, an “Algebra you need” refresher and a “Try it” example with a hint. '
                   'If a component, a vector or a determinant feels rusty, open the Statics Toolkit.'),
    },
    'guide': None,  # no guide PDFs on the new Template+ (owner, Dec 15 2026)
}

# the Calculus I master design (scripts/course_ux.py), Dec 16 2026
CFG['ux'] = __import__('ux_courses').UX['statics']

# the same fixes as Physics II, Dynamics and Circuits after Chief of Staff's design review (Dec 16 2026)
CFG['css_v'] = {'courses.css': '20261217a', 'mobile-fix.css': '20261217a'}   # statics added to the Calc I course-id lists
CFG['spread_ok'] = True      # right answers spread over the option positions
CFG['subs'] = True           # F_x in visible text becomes F<sub>x</sub>, in the page and in the quiz and card banks
CFG['fix_text'] = [  # hero title in mixed case, as Calc I (pre-review checklist)
    ('crs-t-line2">STATICS (ENGR&nbsp;211)', 'crs-t-line2">Statics (ENGR&nbsp;211)'),
    ('crs-t-line2">STATIQUE (ENGR&nbsp;211)', 'crs-t-line2">Statique (ENGR&nbsp;211)'),
    ('crs-t-line2">ESTÁTICA (ENGR&nbsp;211)', 'crs-t-line2">Estática (ENGR&nbsp;211)'),
    ('crs-t-line2">STATICA (ENGR&nbsp;211)', 'crs-t-line2">Statica (ENGR&nbsp;211)')]


# translation pass (owner OK on the English, Dec 17 00:13 HST): the five other languages come from tr_course.py
from .common import tr as _tr  # noqa: E402
for _k in ('refresh', 'toolkit', 'how'):
    CFG[_k] = _tr(CFG[_k])

# Dec 17 2026 follow-up (owner OK): two original cards repeated a front. Unit 5 card 4 ("Moment about an axis", û·(r × F))
# repeated Unit 3 and Unit 5's own "Moment about an axis: formula" card, so it now gives the sign rule instead; the Italian
# Unit 8 card 2 (center of gravity) was a second "Baricentro" and is now "Centro di gravità".
_LRI, _PDI = '\u2066', '\u2069'
CFG['fix_cards'] = {
    (5, 'en'): {3: ('Moment about an axis: sign', 'M_a > 0: with your right thumb along û, your fingers curl the way the force turns the body.')},
    (5, 'fr'): {3: ('Moment par rapport à un axe : signe', 'M_a > 0 : pouce droit le long de û, les doigts s’enroulent dans le sens où la force fait tourner le corps.')},
    (5, 'es'): {3: ('Momento respecto a un eje: signo', 'M_a > 0: con el pulgar derecho a lo largo de û, los dedos se curvan en el sentido en que la fuerza gira el cuerpo.')},
    (5, 'ar'): {3: ('العزم حول محور: الإشارة', f'{_LRI}M_a > 0{_PDI}: إذا وُضع إبهام اليد اليمنى على امتداد {_LRI}û{_PDI} التفّت الأصابع في الاتجاه الذي تدير فيه القوة الجسم.')},
    (5, 'it'): {3: ('Momento rispetto a un asse: segno', 'M_a > 0: con il pollice destro lungo û, le dita si piegano nel verso in cui la forza fa ruotare il corpo.')},
    (5, 'he'): {3: ('מומנט סביב ציר: סימן', f'{_LRI}M_a > 0{_PDI}: כשאגודל יד ימין לאורך {_LRI}û{_PDI}, האצבעות מתעקלות בכיוון שבו הכוח מסובב את הגוף.')},
    (8, 'it'): {1: ('Centro di gravità', None)},
}
