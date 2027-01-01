"""Mechanics of Materials Template+ course config (Dec 17 2026). Read by scripts/tplus.py.
English first (owner, Dec 17 2026): build with TPLUS_LANGS=en until the translation pass.
Course book: OpenStax University Physics Volume 1 (owner's choice, Dec 17 2026), chapter 12 for stress, strain and elasticity.
Topics it does not cover cite free open course pages in CFG['web']: the MIT 2.001 lecture notes (Fall 2006, CC BY-NC-SA 4.0;
titles read from the course's lecture-notes page, Dec 17 2026) and, where 2.001 has no lecture (shear flow, combined loading,
buckling), chapters of the open textbook Strength of Materials (Lord, Richardson, Davison & Dillard, Virginia Tech Press, 2026,
CC BY-NC-SA 4.0; chapter titles read from its table of contents, Dec 17 2026)."""
import json
import os
from calc2_plus.course import CFG as _C2
from phys1_plus.course import UP1, UP1_SLUG, FILM_META as _FILM_META, film_who as _film_who
from dynamics_plus.course import WEB as _WD
from statics_plus.course import WEB as _WS
from .common import T

_here = os.path.dirname(os.path.abspath(__file__))
_man = json.load(open(os.path.join(_here, '..', '..', '..', 'assets', 'data', 'media-manifest.json'), encoding='utf8'))
_fm = json.load(open(os.path.join(_here, '..', 'film_meta.json'), encoding='utf8'))

# Films: MIT has no mechanics-of-materials lecture series on YouTube. One film per unit from Jeff Hanson's public YouTube
# channel, picked and checked live (public, embeddable) by Chief of Staff, Dec 17 2026 09:46 HST; titles read by oEmbed, length and
# upload date from that note (scripts/courses/film_meta.json). A film without them is not built (never guessed).
HANSON = 'Jeff Hanson'  # the YouTube channel's name; also the author in the film's own citation box
YT = ['_muJSo9l18A', 'P38xMOqvytU', 'nZ-H5URsHUA', 'HTW0PxHw_00', 'eQvCvbse20M', 'Vs9tSeZPoZk', 'q3xpMLFnGeY', '0AbW_guBj5Y', 'vd5tpO3eRdg', 'ai4nS1t7LeY']
FILMS_PENDING = [fid for fid in YT if not (fid in _fm and _fm[fid].get('seconds') and _fm[fid].get('upload_date'))]
FILMS = {fid: (_fm[fid]['title'], HANSON, _fm[fid]['seconds'], _fm[fid]['upload_date'])
         for fid in YT if fid in _fm and _fm[fid].get('seconds') and _fm[fid].get('upload_date')}


def film_who(source):
    if 'Jeff Hanson' in source:
        return 'Hanson, J.', 'YouTube'
    return _film_who(source)


# License: Chief of Staff checked all 10 videos live on YouTube, Dec 17 2026 10:07 HST: none use Creative Commons; all are under the Standard YouTube License.
_YT_TERMS = 'https://www.youtube.com/t/terms'
FILM_META = dict(_FILM_META)
FILM_META['Jeff Hanson'] = dict(
    lic='Standard YouTube License', lic_url=_YT_TERMS, terms_url=_YT_TERMS,
    terms=T('YouTube Terms of Service', 'Conditions d’utilisation de YouTube', 'Términos del servicio de YouTube', 'شروط خدمة YouTube', 'Termini di servizio di YouTube', 'תנאי השימוש של YouTube'),
    vidnote=T('Embedded from the creator’s public YouTube channel for free study; Saving Planets is not affiliated with or endorsed by the creator.',
              'Vidéo intégrée depuis la chaîne YouTube publique de son auteur, pour l’étude gratuite ; Saving Planets n’est ni affilié à l’auteur ni approuvé par lui.',
              'Video insertado desde el canal público de YouTube de su autor, para estudio gratuito; Saving Planets no está afiliado al autor ni cuenta con su respaldo.',
              'فيديو مضمّن من قناة YouTube العامة لصاحبه للدراسة المجانية؛ لا ترتبط Saving Planets بصاحب الفيديو ولا تحظى بتأييده.',
              'Video incorporato dal canale YouTube pubblico dell’autore, per lo studio gratuito; Saving Planets non è affiliato all’autore né da lui approvato.',
              'סרטון משובץ מערוץ YouTube הציבורי של יוצרו ללימוד חינמי; Saving Planets אינה קשורה ליוצר ואינה זוכה לתמיכתו.'))

# MIT 2.001 lecture notes: the resource pages run one number behind the lecture numbers from lecture 12 on (as on OCW).
_M = 'https://ocw.mit.edu/courses/2-001-mechanics-materials-i-fall-2006/'
_MW = ('Socrate, S., Livermore, C., Schmidt, H., & Williams, J. H.', '2006')
MIT = '[Lecture notes]. 2.001 Mechanics and Materials I, MIT OpenCourseWare'
L5 = _M + 'resources/lec5/'      # lecture 5: shear force and bending moment diagrams
L7 = _M + 'resources/lec7/'      # lecture 7: force-deformation relationships and static indeterminacy
L14 = _M + 'resources/lec14/'    # lecture 15: stress-strain-temperature relationships and thin-walled pressure vessels
L15 = _M + 'resources/lec15/'    # lecture 16: stress transformations and principal stress
L17 = _M + 'resources/lec17/'    # lecture 18: failure of materials and examples
L18 = _M + 'resources/lec18/'    # lecture 20: pure bending
L20 = _M + 'resources/lec20/'    # lecture 22: beam deflection
L21 = _M + 'resources/lec21/'    # lecture 23: symmetry, superposition, and statically indeterminate beams
L22 = _M + 'resources/lec22/'    # lecture 24: torsion and twisting
_SB = 'https://engineeringmechanicsoer.github.io/StrengthBook/'
SB10 = _SB + 'Chapter%2010.html'
SB14 = _SB + 'Chapter%2014.html'
SB15 = _SB + 'Chapter%2015.html'
_SBW = ('Lord, J. K., Richardson, A., Davison, S., & Dillard, D. A.', '2026')
SBT = '[Open textbook chapter]. Strength of Materials, Virginia Tech Press'

WEB = dict(_WD)
WEB.update(_WS)
WEB.update({
    _M: ('MIT OpenCourseWare', '2006', '2.001 Mechanics and materials I (Fall 2006)', '[Course materials]', 'ccncsa'),
    L5: (*_MW, 'Lecture 5: Shear force and bending moment diagrams', MIT, 'ccncsa'),
    L7: (*_MW, 'Lecture 7: Force-deformation relationships and static indeterminacy', MIT, 'ccncsa'),
    L14: (*_MW, 'Lecture 15: Stress-strain-temperature relationships and thin-walled pressure vessels', MIT, 'ccncsa'),
    L15: (*_MW, 'Lecture 16: Stress transformations and principal stress', MIT, 'ccncsa'),
    L17: (*_MW, 'Lecture 18: Failure of materials and examples', MIT, 'ccncsa'),
    L18: (*_MW, 'Lecture 20: Pure bending', MIT, 'ccncsa'),
    L20: (*_MW, 'Lecture 22: Beam deflection', MIT, 'ccncsa'),
    L21: (*_MW, 'Lecture 23: Symmetry, superposition, and statically indeterminate beams', MIT, 'ccncsa'),
    L22: (*_MW, 'Lecture 24: Torsion and twisting', MIT, 'ccncsa'),
    _SB: (*_SBW, 'Strength of materials', '[Open textbook]. Virginia Tech Press', 'ccncsa'),
    SB10: (*_SBW, 'Chapter 10: Shear loading in beams', SBT, 'ccncsa'),
    SB14: (*_SBW, 'Chapter 14: Combined loads', SBT, 'ccncsa'),
    SB15: (*_SBW, 'Chapter 15: Columns', SBT, 'ccncsa'),
    # the other sources the Mechanics of Materials page already links (titles from each page or its link text, Dec 17 2026)
    'https://www.energy.gov/sites/prod/files/2015/12/f27/06%20-%20Lightweight%20Materials.pdf': ('U.S. Department of Energy, Vehicle Technologies Office', '2015', 'Lightweight materials (2015 annual merit review)', '', ''),
    # Dec 31 2026: the stage A shell still cites the removed DOE page; map the current official page for the rebuild
    'https://www.energy.gov/cmei/vehicles/materials-technologies': ('U.S. Department of Energy', 'n.d.', 'Materials technologies', '', ''),
    'https://www.energy.gov/eere/articles/wind-turbines-bigger-better': ('U.S. Department of Energy', 'n.d.', 'Wind turbines: The bigger, the better', '', ''),
    'https://www.energy.gov/eere/fuelcells/hydrogen-storage': ('U.S. Department of Energy', 'n.d.', 'Hydrogen storage', '', ''),
    'https://docs.nlr.gov/docs/fy12osti/53581.pdf': ('National Renewable Energy Laboratory', '2012', 'Building state-of-the-art wind technology testing facilities', '(NREL/FS-5000-53581) [Fact sheet]', ''),
    'https://research.fs.usda.gov/treesearch/63853': ('Pasternack, R., Wishnie, M., Clarke, C., et al.', '2022', 'What is the impact of mass timber utilization on climate and forests?', 'Sustainability, 14(2), 758', ''),
    'https://www.nasa.gov/centers-and-facilities/nesc/proving-management-skills-on-the-shell-buckling-knockdown-factor-project/':
        ('NASA Engineering and Safety Center', 'n.d.', 'Proving management skills on the Shell Buckling Knockdown Factor project', '', ''),
    'https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9':
        ('National Institute of Standards and Technology', 'n.d.', 'NIST guide to the SI, appendix B.9: Factors for units listed by kind of quantity or field of science', '(Special Publication 811)', ''),
    'https://ocw.mit.edu/courses/2-002-mechanics-and-materials-ii-spring-2004/':
        ('MIT OpenCourseWare', '2004', '2.002 Mechanics and materials II (Spring 2004)', '[Course materials]', 'ccncsa'),
})

_ob = _C2['other_books']
CFG = {
    'page': 'Mechanics_of_Materials.html',
    'base': os.environ.get('TPLUS_BASE', '4e470856c2'),  # stage A shell for Statics, Mechanics of Materials and Differential Equations; the design is applied after
    'units': 10,
    'book': {'name': 'OpenStax University Physics Volume 1', 'short': 'OpenStax University Physics 1',
             'pages': 'https://openstax.org/books/university-physics-volume-1/pages/', 'details': 'https://openstax.org/details/books/university-physics-volume-1',
             'title': 'University physics volume 1', 'authors': 'Ling, S. J., Sanny, J., Moebs, W., et al.', 'yr': '2016', 'secs': UP1, 'slug': UP1_SLUG},
    'other_books': {   # the toolkit panels' readings, and thermal expansion
        'up1': {**_ob['up1'], 'secs': {'1.3': 'Unit Conversion', '1.4': 'Dimensional Analysis', '5.7': 'Drawing Free-Body Diagrams'}, 'slug': {}},
        'up2': {'short': 'OpenStax University Physics 2', 'pages': 'https://openstax.org/books/university-physics-volume-2/pages/',
                'details': 'https://openstax.org/details/books/university-physics-volume-2', 'title': 'University physics volume 2',
                'authors': 'Ling, S. J., Sanny, J., Moebs, W., et al.', 'yr': '2016', 'secs': {'1.3': 'Thermal Expansion'}},
        'p2e': {**_ob['p2e'], 'secs': {'5.4': 'Right Triangle Trigonometry', '9.8': 'Solving Systems with Cramer’s Rule'}, 'slug': {'9.8': '9-8-solving-systems-with-cramers-rule'}},
        'c1': {**_ob['c1'], 'secs': {'4.10': 'Antiderivatives', '5.5': 'Substitution'}, 'slug': {}},
    },
    'films': FILMS,
    'films_pending': FILMS_PENDING,
    'film_who': film_who,
    'film_meta': FILM_META,
    'posters': {fid: _man[f'courses/posters/{fid}.webp']['url'] for fid in FILMS if f'courses/posters/{fid}.webp' in _man},
    'web': WEB,
    'and': _C2['and'],
    'refresh': T('Need a refresher? Review {links} in the Mechanics of Materials Toolkit.'),
    'toolkit': {
        'id': 'mom-toolkit',
        'title': T('Mechanics of Materials Toolkit'),
        'intro': T('Short refreshers on the units, trigonometry, free-body diagrams and algebra from Physics I, Statics and Calculus that Mechanics of Materials uses every week, '
                   'with worked examples and practice you can check on this page. They add to the textbooks and do not replace them: each one links to the section to read.'),
    },
    'how': {
        'lead': T('Every mechanics of materials problem can be worked with the same six steps. Use them in order, every time: they keep the mechanics honest '
                  'and catch most mistakes before they reach your answer.'),
        'steps': [
            T('Read and sketch: say what the problem asks in your own words, then sketch the member with its dimensions, supports, loads and the material.'),
            T('List what you know and what you want, each with its unit, and convert first: kN to N, mm to m (or keep N and mm, so stress comes out in MPa), GPa to MPa.'),
            T('Find the internal load at the section you care about: cut the member, draw the free-body diagram of one piece, and solve for the axial force, torque, shear and bending moment there.'),
            T('Choose the formula that matches the load and the shape: σ = P/A for axial load, τ = Tρ/J for torsion, σ = My/I for bending, τ = VQ/(It) for transverse shear, σ = pr/t for a thin vessel.'),
            T('If equilibrium leaves more unknowns than equations, add compatibility (how the pieces must deform together) and the force–deformation law, then solve the set.'),
            T('Check: units come out in Pa (or MPa), the stress is below the allowable one or the factor of safety is above 1, and the size makes sense '
              '(steel yields near 250 MPa, so a stress of 25,000 MPa means a lost factor of 10³).'),
        ],
        'after': T('Every unit adds its own roadmap for its kind of problem, an “Algebra you need” refresher and a “Try it” example with a hint. '
                   'If a unit prefix, a free-body diagram or an antiderivative feels rusty, open the Mechanics of Materials Toolkit.'),
    },
    'guide': None,  # no guide PDFs on the new Template+ (owner, Dec 15 2026)
}

# the Calculus I master design (scripts/course_ux.py), Dec 16 2026
CFG['ux'] = __import__('ux_courses').UX['mom']

# Dec 31 2026: Template+ rebuilds from the stage A shell, which still cites DOE's removed lightweight-materials page.
CFG['base_fix'] = [
    ('https://www.energy.gov/eere/vehicles/lightweight-materials-cars-and-trucks',
     'https://www.energy.gov/cmei/vehicles/materials-technologies'),
]
CFG['css_v'] = {'courses.css': '20261217a', 'mobile-fix.css': '20261217a'}   # mom added to the Calc I course-id lists
CFG['spread_ok'] = 'balance'  # right answers spread over the option positions, balanced with the original questions
CFG['subs'] = True            # σ_h in visible text becomes σ<sub>h</sub>, in the page and in the quiz and card banks
CFG['fix_text'] = [  # hero title in mixed case, as Calc I (pre-review checklist)
    ('crs-t-line2">MECHANICS OF MATERIALS (ENGR&nbsp;213)', 'crs-t-line2">Mechanics of Materials (ENGR&nbsp;213)'),
    ('crs-t-line2">RÉSISTANCE DES MATÉRIAUX (ENGR&nbsp;213)', 'crs-t-line2">Résistance des matériaux (ENGR&nbsp;213)'),
    ('crs-t-line2">MECÁNICA DE MATERIALES (ENGR&nbsp;213)', 'crs-t-line2">Mecánica de materiales (ENGR&nbsp;213)'),
    ('crs-t-line2">SCIENZA DELLE COSTRUZIONI (ENGR&nbsp;213)', 'crs-t-line2">Scienza delle costruzioni (ENGR&nbsp;213)')]

# exact fixes to cards that come from the base page: Units 8 and 9 both had a "Superposition" card (pre-review checklist, Dec 17 2026)
CFG['fix_cards'] = {(8, 'en'): {4: ('Superposition of stresses', None)},
                    (8, 'fr'): {4: ('Superposition des contraintes', None)},
                    (8, 'es'): {4: ('Superposición de tensiones', None)},
                    (8, 'ar'): {4: ('تراكب الإجهادات', None)},
                    (8, 'it'): {4: ('Sovrapposizione delle tensioni', None)},
                    (8, 'he'): {4: ('סופרפוזיציה של מאמצים', None)}}

# translation pass (owner OK on the English, Dec 17 10:17 HST): the five other languages come from tr_course.py and tr_u1.py … tr_u10.py
from .common import tr as _tr  # noqa: E402
for _k in ('refresh', 'toolkit', 'how'):
    CFG[_k] = _tr(CFG[_k])
