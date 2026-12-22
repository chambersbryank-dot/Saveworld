"""Dynamics Template+ course config (Dec 16 2026). Read by scripts/tplus.py.
English first (owner, Dec 16 2026): build with TPLUS_LANGS=en until the translation pass."""
import json
import os
from calc2_plus.course import CFG as _C2
from phys1_plus.course import CFG as _P1, UP1, UP1_SLUG, FILM_META, film_who
from .common import T

_here = os.path.dirname(os.path.abspath(__file__))
_man = json.load(open(os.path.join(_here, '..', '..', '..', 'assets', 'data', 'media-manifest.json'), encoding='utf8'))
_fm = json.load(open(os.path.join(_here, '..', 'film_meta.json'), encoding='utf8'))

MIT = 'MIT 2.003SC Engineering Dynamics (Fall 2011), MIT OpenCourseWare'
MIT8 = 'MIT 8.01SC Classical Mechanics (Fall 2016), MIT OpenCourseWare'  # Unit 6 rocket film (Dr. Peter Dourmashkin); ID from ocw.mit.edu resources/19-1
# every film: MIT OpenCourseWare on YouTube, 2.003SC (Prof. J. Kim Vandiver); IDs read from each lecture page on ocw.mit.edu (Dec 16 2026).
# Lecture 4 has no YouTube copy on OCW (archive.org only), so Unit 2 uses Lecture 3; Unit 4 uses Lecture 6, which holds OCW's work–energy example.
# Title, length and upload date come from scripts/courses/film_meta.json (film-posters workflow or a Chief of Staff note);
# a film without its length and date there is not built (tplus never guesses them).
YT = ['ZNVvYg1FOPk', 'd00XI_UTKQo', '63sIgMvBuEQ', 'jROTMB142T0', 'NHedXxUO-Bg', 'GUvoVvXwoOQ', 'Fo-Y6kEMURk', 'YZ9y4zcfCPs',
      'wERH7LtoUuE', 'mB_rrEN_Ltc', '9_d8CQrCYUw', 'wzEqF_UQkks', '7Mv5hT1nugQ']
SRC = {'7Mv5hT1nugQ': MIT8}
# length and upload date still to come from Chief of Staff (asked Dec 16 2026): Unit 6 is built without its film until then
FILMS_PENDING = [fid for fid in YT if not (fid in _fm and _fm[fid].get('seconds') and _fm[fid].get('upload_date'))]
FILMS = {fid: (_fm[fid]['title'], SRC.get(fid, MIT), _fm[fid]['seconds'], _fm[fid]['upload_date'])
         for fid in YT if fid in _fm and _fm[fid].get('seconds') and _fm[fid].get('upload_date')}

_OCW = 'https://ocw.mit.edu/courses/2-003sc-engineering-dynamics-fall-2011/'
WEB = dict(_P1['web'])
PHET = 'PhET Interactive Simulations, University of Colorado Boulder'
_PH = 'https://phet.colorado.edu/en/simulations/'
WEB.update({_PH + k: (PHET, 'n.d.', v, '[Interactive simulation]', '') for k, v in {
    'projectile-motion': 'Projectile motion', 'forces-and-motion-basics': 'Forces and motion: Basics',
    'energy-skate-park': 'Energy skate park', 'collision-lab': 'Collision lab', 'masses-and-springs': 'Masses and springs',
    'pendulum-lab': 'Pendulum lab', 'gravity-and-orbits': 'Gravity and orbits', 'ladybug-motion-2d': 'Ladybug motion 2D',
    'the-moving-man': 'The moving man'}.items()})
WEB.update({
    _OCW: ('Vandiver, J. K., & Gossard, D.', '2011', '2.003SC Engineering dynamics (Fall 2011)', '[Course materials]. MIT OpenCourseWare', 'ccncsa'),
    'https://ocw.mit.edu/courses/8-01sc-classical-mechanics-fall-2016/':
        ('MIT OpenCourseWare', '2016', '8.01SC Classical mechanics (Fall 2016)', '[Course materials]', 'ccncsa'),
    'https://www.fueleconomy.gov/feg/evtech.shtml': ('U.S. Department of Energy & U.S. Environmental Protection Agency', 'n.d.', 'All-electric vehicles', '', ''),
    'https://gracefo.jpl.nasa.gov/mission/overview/': ('NASA Jet Propulsion Laboratory', 'n.d.', 'GRACE-FO mission overview', '', ''),
    'https://www.nasa.gov/international-space-station/space-station-facts-and-figures/': ('NASA', 'n.d.', 'International Space Station facts and figures', '', ''),
    'https://www.nasa.gov/news-release/nasa-confirms-dart-mission-impact-changed-asteroids-motion-in-space/':
        ('NASA', '2022, October 11', 'NASA confirms DART mission impact changed asteroid’s motion in space', '[News release]', ''),
    'https://www.energy.gov/eere/water/how-hydropower-works': ('U.S. Department of Energy', 'n.d.', 'How hydropower works', '', ''),
    'https://www.energy.gov/eere/water/pumped-storage-hydropower': ('U.S. Department of Energy', 'n.d.', 'Pumped storage hydropower', '', ''),
    'https://www.energy.gov/eere/water/types-hydropower-turbines': ('U.S. Department of Energy', 'n.d.', 'Types of hydropower turbines', '', ''),
    'https://www.iris.edu/hq/inclass/animation/224': ('IRIS/EarthScope', 'n.d.', 'Building resonance', '[Animation]', ''),
    'https://www.usgs.gov/publications/preliminary-study-correlation-natural-periods-and-damping-percentages-tall-buildings':
        ('Çelebi, M.', '2022', 'Preliminary study of correlation of natural periods and damping percentages of tall buildings in several countries', '[Publication]. U.S. Geological Survey', ''),
    'https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/rocket-thrust-equation/': ('NASA Glenn Research Center', 'n.d.', 'Rocket thrust equation', '. Beginner’s guide to aeronautics', ''),
    'https://physics.nist.gov/cgi-bin/cuu/Value?gn': ('National Institute of Standards and Technology', 'n.d.', 'CODATA value: Standard acceleration of gravity', '', ''),
    'https://www.osha.gov/hand-power-tools': ('Occupational Safety and Health Administration', 'n.d.', 'Hand and power tools', '', ''),
    'https://phet.colorado.edu/en/simulations/torque': (PHET, 'n.d.', 'Torque', '[Interactive simulation]', ''),
    'https://ocw.mit.edu/courses/2-003sc-engineering-dynamics-fall-2011/resources/kinematics-describing-the-motion-of-particles-and-rigid-bodies/': ('Vandiver, J. K.', '2011', 'Kinematics: describing the motion of particles and rigid bodies', '[Video]. 2.003SC Engineering Dynamics, MIT OpenCourseWare', 'ccncsa'),
    'https://ocw.mit.edu/courses/2-003sc-engineering-dynamics-fall-2011/resources/definition-of-normal-and-tangential-coordinates/': ('Vandiver, J. K.', '2011', 'Definition of normal and tangential coordinates', '[Video]. 2.003SC Engineering Dynamics, MIT OpenCourseWare', 'ccncsa'),
    'https://ocw.mit.edu/courses/2-003sc-engineering-dynamics-fall-2011/resources/lecture-2-newtons-laws-and-describing-the-kinematics-of-particles-1/': ('Vandiver, J. K.', '2011', "Lecture 2: Newton's Laws and Describing the Kinematics of Particles", '[Video]. 2.003SC Engineering Dynamics, MIT OpenCourseWare', 'ccncsa'),
    'https://ocw.mit.edu/courses/2-003sc-engineering-dynamics-fall-2011/resources/example-2b-work-done-equals-the-change-in-kinetic-energy/': ('Vandiver, J. K.', '2011', 'Example 2b-work done equals the change in kinetic energy', '[Video]. 2.003SC Engineering Dynamics, MIT OpenCourseWare', 'ccncsa'),
    'https://ocw.mit.edu/courses/2-003sc-engineering-dynamics-fall-2011/resources/a-review-of-the-principle-of-linear-momentum-and-impulse/': ('Vandiver, J. K.', '2011', 'A review of the principle of linear momentum and impulse', '[Video]. 2.003SC Engineering Dynamics, MIT OpenCourseWare', 'ccncsa'),
    'https://ocw.mit.edu/courses/2-003sc-engineering-dynamics-fall-2011/resources/damped-response-of-spring-mass-dashpot-system-to-initial-conditions/': ('Vandiver, J. K.', '2011', 'Damped response of spring-mass-dashpot system to initial conditions', '[Video]. 2.003SC Engineering Dynamics, MIT OpenCourseWare', 'ccncsa'),
    'https://ocw.mit.edu/courses/2-003sc-engineering-dynamics-fall-2011/resources/angular-momentum-for-rigid-bodies-and-the-mass-moment-of-inertia-matrix-i/': ('Vandiver, J. K.', '2011', 'Angular momentum for rigid bodies and the mass moment of inertia matrix, [I]', '[Video]. 2.003SC Engineering Dynamics, MIT OpenCourseWare', 'ccncsa'),
    'https://ocw.mit.edu/courses/2-003sc-engineering-dynamics-fall-2011/resources/lecture-19-introduction-to-mechanical-vibration-1/': ('Vandiver, J. K.', '2011', 'Lecture 19: Introduction to Mechanical Vibration', '[Video]. 2.003SC Engineering Dynamics, MIT OpenCourseWare', 'ccncsa'),
})

CFG = {
    'page': 'Dynamics.html',
    'base': os.environ.get('TPLUS_BASE', '709fdcefd46914dbe2beabc875ebd0dafceec02e'),  # stage A shell (claude/y2-design-b1); the design is applied after
    'units': 10,
    'book': {'name': 'OpenStax University Physics Volume 1', 'short': 'OpenStax University Physics 1',
             'pages': 'https://openstax.org/books/university-physics-volume-1/pages/', 'details': 'https://openstax.org/details/books/university-physics-volume-1',
             'title': 'University physics volume 1', 'authors': 'Ling, S. J., Sanny, J., Moebs, W., et al.', 'yr': '2016', 'secs': UP1, 'slug': UP1_SLUG},
    'other_books': dict(_P1['other_books']),
    'films': FILMS,
    'films_pending': FILMS_PENDING,
    'film_who': film_who,
    'film_meta': FILM_META,
    'posters': {fid: _man[f'courses/posters/{fid}.webp']['url'] for fid in FILMS if f'courses/posters/{fid}.webp' in _man},
    'web': WEB,
    'and': _C2['and'],
    'refresh': T('Need a refresher? Review {links} in the Dynamics Toolkit.'),
    'toolkit': {
        'id': 'dyn-toolkit',
        'title': T('Dynamics Toolkit'),
        'intro': T('Short refreshers on the units, vectors, free-body diagrams and calculus from Physics I and Calculus that Dynamics uses every week, '
                   'with worked examples and practice you can check on this page. They add to the textbooks and do not replace them: each one links to the section to read.'),
    },
    'how': {
        'lead': T('Every Dynamics problem can be worked with the same six steps. Use them in order, every time: they keep the mechanics honest '
                  'and catch most mistakes before they reach your answer.'),
        'steps': [
            T('Read and sketch: say what the problem asks in your own words, then draw the body or the path, with the axes, the positive direction '
              'and the given positions, speeds and angles marked.'),
            T('List what you know and what you want, each with its unit and sign, and convert to SI units first (km/h to m/s, rpm to rad/s, g to kg).'),
            T('Choose the method: kinematics if only motion is asked; F = ma (and M = Iα) when forces and accelerations are linked at one instant; '
              'work and energy when speeds at two positions are linked; impulse and momentum when a time or an impact is involved.'),
            T('Draw the free-body diagram and the kinetic diagram (ma, and Iα for a rigid body) side by side, and pick coordinates that fit the path: '
              'x–y, normal–tangential or polar.'),
            T('Write the equations with symbols, solve with symbols first, then put in numbers with their units, keeping one or two extra digits until the end.'),
            T('Check: does the answer have the right units, size and sign? Test it a second way: a speed must not depend on mass when only gravity '
              'does work, energy must not appear from nowhere, and a limiting case (zero friction, zero angle) must give the answer you expect.'),
        ],
        'after': T('Every unit adds its own roadmap for its kind of problem, an “Algebra you need” refresher and a “Try it” example with a hint. '
                   'If a vector, unit or calculus step feels rusty, open the Dynamics Toolkit.'),
    },
    'guide': None,  # no guide PDFs on the new Template+ (owner, Dec 15 2026)
}

# the Calculus I master design (scripts/course_ux.py), Dec 16 2026
CFG['ux'] = __import__('ux_courses').UX['dynamics']

# the same fixes as Physics II after Chief of Staff's design review (Dec 16 2026)
CFG['css_v'] = {'courses.css': '20261217a', 'mobile-fix.css': '20261217a'}   # dynamics added to the Calc I course-id lists; same versions as Calc I and Physics II
CFG['spread_ok'] = True      # right answers spread over the option positions
CFG['subs'] = True           # v_G in visible text becomes v<sub>G</sub>, in the page and in the quiz and card banks
# banner ribbon (Chief of Staff's Physics II review, fix 2): the ribbon font has no combining dot (U+0307), and an attribute cannot hold <sub>
CFG['fix_text'] = [('aₜ = v̇', 'aₜ = dv/dt'), ('V_g = mgh', 'T = ½mv²'),
                   # hero title in mixed case, as Calc I (pre-review checklist)
                   ('crs-t-line2">DYNAMICS (ENGR&nbsp;212)', 'crs-t-line2">Dynamics (ENGR&nbsp;212)'),
                   ('crs-t-line2">DYNAMIQUE (ENGR&nbsp;212)', 'crs-t-line2">Dynamique (ENGR&nbsp;212)'),
                   ('crs-t-line2">DINÁMICA (ENGR&nbsp;212)', 'crs-t-line2">Dinámica (ENGR&nbsp;212)'),
                   ('crs-t-line2">DINAMICA (ENGR&nbsp;212)', 'crs-t-line2">Dinamica (ENGR&nbsp;212)')]


# translation pass (owner OK on the English, Dec 20 2026 10:13 HST): the five other languages come from tr_course.py and tr_u1.py … tr_u10.py
from .common import tr as _tr  # noqa: E402
for _k in ('refresh', 'toolkit', 'how'):
    CFG[_k] = _tr(CFG[_k])
