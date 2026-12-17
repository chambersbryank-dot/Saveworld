"""Physics II Template+ course config (Dec 16 2026). Read by scripts/tplus.py.
English first (owner, Dec 16 2026): build with TPLUS_LANGS=en until the translation pass."""
import json
import os
from calc2_plus.course import CFG as _C2
from phys1_plus.course import CFG as _P1, UP1, UP1_SLUG, FILM_META, film_who
from .common import T

_here = os.path.dirname(os.path.abspath(__file__))
_man = json.load(open(os.path.join(_here, '..', '..', '..', 'assets', 'data', 'media-manifest.json'), encoding='utf8'))
_fm = json.load(open(os.path.join(_here, '..', 'film_meta.json'), encoding='utf8'))

YALE = 'PHYS 201 Fundamentals of Physics II (Spring 2010), Open Yale Courses'
# every film: YaleCourses on YouTube, PHYS 201 (Prof. R. Shankar); IDs from each lecture page on oyc.yale.edu (Dec 16 2026).
# Title, length and upload date come from scripts/courses/film_meta.json (film-posters workflow or a Chief of Staff note);
# a film without its length and date there is not built (tplus never guesses them).
YT = ['NK-BxowMIfg', 'xnSc_OWpCuY', 'e9c5Wpu4WSI', 'Hlj5vGOSQlY', 'uA_hXjJ2Ts8', 'FLzJ2_DfNX0', 'BvHqgbIVulc', 'HXRjSfre6kc',
      'kb97TivvK50', 'd8AIoU8vtzo', 'EYYNRubHIno', 'FYDLG_A2P1I', 'cS83YUpcEsY', 'yINtzw63Knc', 'JJZkjMRcTD4']
FILMS = {fid: (_fm[fid]['title'], YALE, _fm[fid]['seconds'], _fm[fid]['upload_date'])
         for fid in YT if fid in _fm and _fm[fid].get('seconds') and _fm[fid].get('upload_date')}

UP2 = {
    '5.1': 'Electric Charge', '5.2': 'Conductors, Insulators, and Charging by Induction', '5.3': 'Coulomb’s Law', '5.4': 'Electric Field',
    '5.5': 'Calculating Electric Fields of Charge Distributions', '5.6': 'Electric Field Lines', '5.7': 'Electric Dipoles',
    '6.1': 'Electric Flux', '6.2': 'Explaining Gauss’s Law', '6.3': 'Applying Gauss’s Law', '6.4': 'Conductors in Electrostatic Equilibrium',
    '7.1': 'Electric Potential Energy', '7.2': 'Electric Potential and Potential Difference', '7.3': 'Calculations of Electric Potential',
    '7.4': 'Determining Field from Potential', '7.5': 'Equipotential Surfaces and Conductors',
    '8.1': 'Capacitors and Capacitance', '8.2': 'Capacitors in Series and in Parallel', '8.3': 'Energy Stored in a Capacitor', '8.4': 'Capacitor with a Dielectric',
    '9.1': 'Electrical Current', '9.3': 'Resistivity and Resistance', '9.4': 'Ohm’s Law', '9.5': 'Electrical Energy and Power',
    '10.1': 'Electromotive Force', '10.2': 'Resistors in Series and Parallel', '10.3': 'Kirchhoff’s Rules', '10.4': 'Electrical Measuring Instruments', '10.5': 'RC Circuits',
    '10.6': 'Household Wiring and Electrical Safety',
    '11.2': 'Magnetic Fields and Lines', '11.3': 'Motion of a Charged Particle in a Magnetic Field', '11.4': 'Magnetic Force on a Current-Carrying Conductor',
    '11.5': 'Force and Torque on a Current Loop', '11.6': 'The Hall Effect', '11.7': 'Applications of Magnetic Forces and Fields',
    '12.1': 'The Biot–Savart Law', '12.2': 'Magnetic Field Due to a Thin Straight Wire', '12.3': 'Magnetic Force between Two Parallel Currents',
    '12.4': 'Magnetic Field of a Current Loop', '12.5': 'Ampère’s Law', '12.6': 'Solenoids and Toroids', '12.7': 'Magnetism in Matter',
    '13.1': 'Faraday’s Law', '13.2': 'Lenz’s Law', '13.3': 'Motional Emf', '13.4': 'Induced Electric Fields', '13.5': 'Eddy Currents', '13.6': 'Electric Generators and Back Emf',
    '14.1': 'Mutual Inductance', '14.2': 'Self-Inductance and Inductors', '14.3': 'Energy in a Magnetic Field', '14.4': 'RL Circuits',
    '14.5': 'Oscillations in an LC Circuit', '14.6': 'RLC Series Circuits',
    '15.1': 'AC Sources', '15.2': 'Simple AC Circuits', '15.3': 'RLC Series Circuits with AC', '15.4': 'Power in an AC Circuit',
    '15.5': 'Resonance in an AC Circuit', '15.6': 'Transformers',
    '16.1': 'Maxwell’s Equations and Electromagnetic Waves', '16.2': 'Plane Electromagnetic Waves', '16.3': 'Energy Carried by Electromagnetic Waves',
    '16.4': 'Momentum and Radiation Pressure', '16.5': 'The Electromagnetic Spectrum',
}
# OpenStax drops the apostrophe in its page names (5-3-coulombs-law)
UP2_SLUG = {k: k.replace('.', '-') + '-' + v.lower().replace('’', '').replace('è', 'e').replace(' ', '-').replace(',', '')
            for k, v in UP2.items() if '’' in v or 'è' in v}

WEB = dict(_P1['web'])
PHET = 'PhET Interactive Simulations, University of Colorado Boulder'
_PH = 'https://phet.colorado.edu/en/simulations/'
WEB.update({_PH + k: (PHET, 'n.d.', v, '[Interactive simulation]', '') for k, v in {
    'bending-light': 'Bending light', 'capacitor-lab-basics': 'Capacitor lab: Basics', 'charges-and-fields': 'Charges and fields',
    'circuit-construction-kit-ac': 'Circuit construction kit: AC', 'circuit-construction-kit-dc': 'Circuit construction kit: DC',
    'coulombs-law': 'Coulomb’s law', 'faradays-electromagnetic-lab': 'Faraday’s electromagnetic lab', 'faradays-law': 'Faraday’s law',
    'generator': 'Generator', 'magnet-and-compass': 'Magnet and compass', 'magnets-and-electromagnets': 'Magnets and electromagnets',
    'ohms-law': 'Ohm’s law', 'resistance-in-a-wire': 'Resistance in a wire'}.items()})
# Open Yale Courses PHYS 201 was recorded in spring 2010 (oyc.yale.edu lecture pages; audio files under courses/spring10)
_OYC = 'https://oyc.yale.edu/physics/phys-201/lecture-'
WEB.update({_OYC + k: ('Shankar, R.', '2010', v, '[Lecture]. PHYS 201 Fundamentals of Physics II, Open Yale Courses', 'ccncsa3') for k, v in {
    '2': 'Lecture 2: Electric fields', '3': 'Lecture 3: Gauss’s law I', '5': 'Lecture 5: The electric potential and conservation of energy',
    '11': 'Lecture 11: Lenz’s and Faraday’s laws', '14': 'Lecture 14: Maxwell’s equations and electromagnetic waves I'}.items()})
WEB.update({
    'https://oyc.yale.edu/physics/phys-201': ('Shankar, R.', '2010', 'PHYS 201: Fundamentals of physics II', '[Course materials]. Open Yale Courses', 'ccncsa3'),
    'https://ocw.mit.edu/courses/8-02-physics-ii-electricity-and-magnetism-spring-2019/':
        ('MIT OpenCourseWare', '2019', '8.02 Physics II: Electricity and magnetism (Spring 2019)', '[Course materials]', 'ccncsa'),
    'https://www.energy.gov/eere/solar/how-does-solar-work': ('U.S. Department of Energy', 'n.d.', 'How does solar work?', '', ''),
    'https://www.energy.gov/eere/water/how-hydropower-works': ('U.S. Department of Energy', 'n.d.', 'How hydropower works', '', ''),
    'https://www.energy.gov/eere/wind/how-do-wind-turbines-work': ('U.S. Department of Energy', 'n.d.', 'How do wind turbines work?', '', ''),
    'https://www.eia.gov/tools/faqs/faq.php?id=105&amp;t=3': ('U.S. Energy Information Administration', '2023',
        'How much electricity is lost in electricity transmission and distribution in the United States?', '', ''),
    'https://www.eia.gov/energyexplained/electricity/delivery-to-consumers.php': ('U.S. Energy Information Administration', 'n.d.',
        'Electricity explained: Delivery to consumers', '', ''),
    'https://www.fueleconomy.gov/feg/evtech.shtml': ('U.S. Department of Energy & U.S. Environmental Protection Agency', 'n.d.', 'All-electric vehicles', '', ''),
    'https://www.ngdc.noaa.gov/geomag/faqgeom.shtml': ('NOAA National Centers for Environmental Information', 'n.d.', 'Geomagnetism frequently asked questions', '', ''),
    'https://www.ngdc.noaa.gov/geomag/calculators/magcalc.shtml': ('NOAA National Centers for Environmental Information', 'n.d.', 'Magnetic field calculators', '', ''),
    'https://www.swpc.noaa.gov/phenomena/geomagnetic-storms': ('NOAA Space Weather Prediction Center', 'n.d.', 'Geomagnetic storms', '', ''),
    'https://www.swpc.noaa.gov/phenomena/coronal-mass-ejections': ('NOAA Space Weather Prediction Center', 'n.d.', 'Coronal mass ejections', '', ''),
    'https://landsat.gsfc.nasa.gov/satellites/landsat-9/landsat-9-instruments/': ('NASA Goddard Space Flight Center', 'n.d.', 'Landsat 9 instruments', '', ''),
    'https://science.nasa.gov/ems/': ('NASA Science', 'n.d.', 'Tour of the electromagnetic spectrum', '', ''),
    'https://www.osha.gov/electrical': ('Occupational Safety and Health Administration', 'n.d.', 'Electrical: Overview', '', ''),
})

# Chief of Staff facts review, Dec 16 2026: fixes to the page's own English text (the translation pass carries them into the other five)
BASE_FIX = [
    ('<span class="crs-ok">Actually:</span> They show force direction; a moving charge can leave a curved line.</p>',
     '<span class="crs-ok">Actually:</span> They show the direction of the force. A moving charge’s velocity need not point along the force, so it can drift off a curved field line.</p>'),
    ('Every field line that leaves the planet comes back to it.</p>', 'With no magnetic charges, magnetic field lines have no starting or ending points.</p>'),
    ('An RC circuit charges as V = V₀(1 − e^(−t/RC)); the time constant is τ = RC.', 'An RC circuit charges as V = ε(1 − e^(−t/RC)); the time constant is τ = RC.'),
    ('<p class="crs-eqtext" dir="ltr">V_C=V₀(1-e^(-t/RC))</p>', '<p class="crs-eqtext" dir="ltr">V_C=ε(1-e^(-t/RC))</p>'),
    ('<figcaption>Charging curve; ln(1 − V_C/V₀) = −t/RC is a straight line</figcaption>', '<figcaption>Charging curve; ln(1 − V_C/ε) = −t/RC is a straight line</figcaption>'),
    ('Real resistance damps them (an RLC circuit, Unit 9).', 'Real resistance damps them (an RLC circuit, OpenStax 14.6).'),
    ('<li>Household AC is sinusoidal; meters read RMS values, with V_rms = V₀/√2.</li>',
     '<li>Household AC is sinusoidal: in the United States it alternates at 60 Hz, and much of Europe uses 50 Hz '
     '(<a href="https://openstax.org/books/university-physics-volume-2/pages/15-1-ac-sources" rel="noopener">OpenStax UP2, 15.1 AC sources</a>). Meters read RMS values, with V_rms = V₀/√2.</li>'),
    ('Find the resonant frequency of the RLC circuit above.', 'Find the resonant frequency of the circuit in Example 9.1.'),
    ('Going from a denser medium, beyond the critical angle all light reflects.', 'Going from a higher-n medium into a lower-n one, beyond the critical angle all light reflects.'),
    ('Angle beyond which light is totally reflected inside a denser medium.', 'Angle beyond which light is totally reflected inside the medium with the higher index of refraction.'),
    ('Capacitors smooth power in electric cars, solar inverters and the grid; the same C = κε₀A/d sets their size. <a href="https://www.fueleconomy.gov/feg/evtech.shtml" rel="noopener">FuelEconomy.gov (DOE/EPA): All-electric vehicles</a></p>',
     'Capacitors smooth power in electric cars, solar inverters and the grid; the same C = κε₀A/d sets their size. <a href="https://openstax.org/books/university-physics-volume-2/pages/8-1-capacitors-and-capacitance" rel="noopener">OpenStax UP2, 8.1 Capacitors and capacitance</a></p>'),
]
TEX_FIX = [(r'V_C=V_0\left(1-e^{-t/RC}\right)', r'V_C=\varepsilon\left(1-e^{-t/RC}\right)')]

CFG = {
    'page': 'Physics_II.html',
    'base': os.environ.get('TPLUS_BASE', '709fdcefd46914dbe2beabc875ebd0dafceec02e'),  # stage A shell (claude/y2-design-b1); the design is applied after
    'units': 10,
    'book': {'name': 'OpenStax University Physics Volume 2', 'short': 'OpenStax University Physics 2',
             'pages': 'https://openstax.org/books/university-physics-volume-2/pages/', 'details': 'https://openstax.org/details/books/university-physics-volume-2',
             'title': 'University physics volume 2', 'authors': 'Ling, S. J., Sanny, J., Moebs, W., et al.', 'yr': '2016', 'secs': UP2, 'slug': UP2_SLUG},
    'other_books': {
        **_P1['other_books'],
        'v1': {'short': 'OpenStax University Physics 1', 'pages': 'https://openstax.org/books/university-physics-volume-1/pages/',
               'details': 'https://openstax.org/details/books/university-physics-volume-1', 'title': 'University physics volume 1',
               'authors': 'Ling, S. J., Sanny, J., Moebs, W., et al.', 'yr': '2016', 'secs': UP1, 'slug': UP1_SLUG},
        'v3': {'name': 'OpenStax University Physics Volume 3', 'short': 'OpenStax University Physics 3', 'pages': 'https://openstax.org/books/university-physics-volume-3/pages/',
               'details': 'https://openstax.org/details/books/university-physics-volume-3', 'title': 'University physics volume 3',
               'authors': 'Ling, S. J., Sanny, J., Moebs, W., et al.', 'yr': '2016',
               'secs': {'1.3': 'Refraction', '1.4': 'Total Internal Reflection', '1.7': 'Polarization', '2.4': 'Thin Lenses'}},
    },
    'films': FILMS,
    'film_who': film_who,
    'film_meta': FILM_META,
    'posters': {fid: _man[f'courses/posters/{fid}.webp']['url'] for fid in FILMS if f'courses/posters/{fid}.webp' in _man},
    'web': WEB,
    'and': _C2['and'],
    'refresh': T('Need a refresher? Review {links} in the Physics II Toolkit.'),
    'toolkit': {
        'id': 'phys2-toolkit',
        'title': T('Physics II Toolkit'),
        'intro': T('Short refreshers on the vectors, units and calculus from Physics I and Calculus that Physics II uses every week, with worked examples '
                   'and practice you can check on this page. They add to the textbooks and do not replace them: each one links to the section to read.'),
    },
    'how': {
        'lead': T('Every Physics II problem can be worked with the same six steps. Use them in order, every time: they keep the physics honest '
                  'and catch most mistakes before they reach your answer.'),
        'steps': [
            T('Read and sketch: say what the problem asks in your own words, then draw the charges, wires, loops or circuit, with the directions and the '
              'signs of the charges marked.'),
            T('List what you know and what you want, each with its unit and sign, and convert to SI units first (µC to C, cm to m, mT to T).'),
            T('Choose the law: Coulomb or superposition for point charges, Gauss or Ampère when there is symmetry, Kirchhoff’s rules for circuits, '
              'F = qv × B or F = IL × B for magnetic forces, Faraday’s law when a flux changes.'),
            T('Set up before you compute: pick the Gaussian surface or Ampèrian loop, the direction to walk around each circuit loop, or the area '
              'vector for the flux, and write the equation with symbols.'),
            T('Solve with symbols first, then put in numbers with their units, and keep one or two extra digits until the end.'),
            T('Check: does the answer have the right units, size and sign? Test it a second way: far from a charge distribution with net '
              'charge Q ≠ 0 the field must look like kQ/r², the currents into a junction must add to zero, and the direction must agree with Lenz’s law or the right-hand rule.'),
        ],
        'after': T('Every unit adds its own roadmap for its kind of problem, an “Algebra you need” refresher and a “Try it” example with a hint. '
                   'If a vector, unit or calculus step feels rusty, open the Physics II Toolkit.'),
    },
    'base_fix': BASE_FIX,
    'tex_fix': TEX_FIX,
    'guide': None,  # no guide PDFs on the new Template+ (owner, Dec 15 2026)
}

# the Calculus I master design (scripts/course_ux.py), Dec 16 2026
CFG['ux'] = __import__('ux_courses').UX['phys2']

# Chief of Staff review, Dec 16 2026 (fixes 2–4; fix 1 is the shared course-id lists in assets/courses.css and assets/mobile-fix.css)
CFG['css_v'] = {'courses.css': '20261216f', 'mobile-fix.css': '20261216d'}   # the same stylesheet versions as Calc I (pre-review checklist)
CFG['spread_ok'] = True      # right answers spread over the option positions in the quiz banks
CFG['subs'] = True           # X_L in visible text becomes X<sub>L</sub>; the banks get the same, shown by check.js and print-unit.js
# banner ribbon: U+20D7 (combining arrow) is not in the ribbon font, and an attribute cannot hold <sub>
CFG['fix_text'] = [('F⃗ = qE⃗', 'F = qE'), ('X_L = ω L', 'V₂/V₁ = N₂/N₁'),
                   # hero title in mixed case, as Calc I (Chief of Staff review, fix 1)
                   ('crs-t-line2">PHYSICS II + LAB (PHYS&nbsp;210)', 'crs-t-line2">Physics II + Lab (PHYS&nbsp;210)'),
                   ('crs-t-line2">PHYSIQUE II + TP (PHYS&nbsp;210)', 'crs-t-line2">Physique II + TP (PHYS&nbsp;210)'),
                   ('crs-t-line2">FÍSICA II + LABORATORIO (PHYS&nbsp;210)', 'crs-t-line2">Física II + Laboratorio (PHYS&nbsp;210)'),
                   ('crs-t-line2">FISICA II + LABORATORIO (PHYS&nbsp;210)', 'crs-t-line2">Fisica II + Laboratorio (PHYS&nbsp;210)')]

