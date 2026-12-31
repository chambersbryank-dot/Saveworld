"""Physics I Template+ course config (Dec 13 2026). Read by scripts/tplus.py."""
import json
import os
from calc2_plus.course import CFG as _C2
from .common import T

_here = os.path.dirname(os.path.abspath(__file__))
_man = json.load(open(os.path.join(_here, '..', '..', '..', 'assets', 'data', 'media-manifest.json'), encoding='utf8'))

F16 = 'MIT 8.01SC Classical Mechanics (Fall 2016), MIT OpenCourseWare'
YALE = 'PHYS 200 Fundamentals of Physics I (Fall 2006), Open Yale Courses'
# every film: MIT OpenCourseWare YouTube playlist PLUl4u3cNGP61qDex7XslwNJ-xxxEFzMNV (8.01SC) or the YaleCourses playlist PLFE3074A4CB751B2B (PHYS 200, Prof. R. Shankar);
# titles, lengths and upload dates read from YouTube Dec 13 2026
FILMS = {
    'YdyhDdXaSP4': ('1.5 Instantaneous Velocity in 1D', F16, 339, '2017-06-02'),
    'H7xmTMQ265s': ('2.4 Integration', F16, 1353, '2017-06-02'),
    'pb5hUGBjS3A': ('P.1.3 Worked Example: Braking Car', F16, 407, '2017-06-02'),
    '83NmtaE7fEk': ('3.4 Projectile Motion', F16, 372, '2017-06-02'),
    'PQfYJ2TjpEU': ('PS.1.2 Shooting the apple solution', F16, 619, '2017-06-02'),
    'emrHcqEvXpw': ('9.1 Uniform Circular Motion', F16, 229, '2017-06-02'),
    '89SjJv30kGU': ("4.1 Newton's First and Second Laws", F16, 256, '2017-06-02'),
    'mLLUgcvQLgY': ('6.2 Static Friction', F16, 199, '2017-06-02'),
    'ofgusnhQ07Q': ('11.2 Worked Example - Car on a Banked Turn', F16, 457, '2017-06-02'),
    'd9ugFckUBcg': ('20.2 Work by a Constant Force', F16, 224, '2017-06-02'),
    'TF93gm1_O8M': ('20.5 Work-Kinetic Energy Theorem', F16, 116, '2017-06-02'),
    'z5JfWSocZUQ': ('24.1 Mechanical Energy and Energy Conservation', F16, 356, '2017-06-02'),
    'YLDRzy8Dcgo': ('26.1 Momentum in Collisions', F16, 251, '2017-06-02'),
    '6-7BOpZ2k04': ('27.1 Worked Example: Elastic 1D Collision', F16, 633, '2017-06-02'),
    'uua2hbbp7h4': ('19.4 Rocket Problem 4 - Solution', F16, 330, '2017-06-02'),
    '1BU28txGAFI': ('30.4 Torque', F16, 124, '2017-06-02'),
    'r2Qb0vsxa8Y': ('29.4 Parallel Axis Theorem', F16, 251, '2017-06-02'),
    'DSk8HTcB7x0': ('34.1 Torque Causes Angular Momentum to Change - Point Particle', F16, 179, '2017-06-02'),
    'NiCMMn12CIs': ('5.1 Universal Law of Gravitation', F16, 415, '2017-06-02'),
    't2PkbsWjG80': ('23.5 Potential Energy of Gravitation', F16, 460, '2017-06-02'),
    'KTaIPz6oC9U': ("7. Kepler's Laws", YALE, 4330, '2008-09-22'),
    'Zz-9UVpYcJI': ('17. Simple Harmonic Motion', YALE, 4439, '2008-09-23'),
    'rCP_-Wuikwo': ("7.4 Hooke's Law", F16, 360, '2017-06-02'),
    'lfXDJKKPGfY': ("20. Fluid Dynamics and Statics and Bernoulli's Equation", YALE, 4351, '2008-09-23'),
}


def film_who(source):
    if 'Open Yale Courses' in source:
        return 'Shankar, R.', 'YaleCourses'
    return 'MIT OpenCourseWare', 'YouTube'


FILM_META = {
    'Open Yale Courses': dict(
        lic='CC BY-NC-SA 3.0', lic_url='https://creativecommons.org/licenses/by-nc-sa/3.0/us/', terms_url='https://oyc.yale.edu/terms',
        terms=T('Open Yale Courses terms of use', 'Conditions d’utilisation d’Open Yale Courses', 'Condiciones de uso de Open Yale Courses', 'شروط استخدام Open Yale Courses', 'Condizioni d’uso di Open Yale Courses', 'תנאי השימוש של Open Yale Courses'),
        vidnote=T('Linked for free study only; Saving Planets is not affiliated with or endorsed by Yale.',
                  'Lien proposé pour l’étude gratuite uniquement ; Saving Planets n’est ni affilié à Yale ni approuvé par elle.',
                  'Enlazado solo para estudio gratuito; Saving Planets no está afiliado a Yale ni cuenta con su respaldo.',
                  'الرابط للدراسة المجانية فقط؛ Saving Planets غير تابعة لجامعة ييل ولا تحظى بتزكيتها.',
                  'Collegato solo per lo studio gratuito; Saving Planets non è affiliata a Yale né approvata da essa.',
                  'מקושר ללימוד חינמי בלבד; Saving Planets אינה קשורה לייל ואינה מאושרת על ידה.')),
}

OCW = 'https://ocw.mit.edu/courses/8-01sc-classical-mechanics-fall-2016/'
CC = 'ccncsa'
_PH = ('PhET Interactive Simulations, University of Colorado Boulder', 'n.d.')
_NASA = 'NASA'


def _ph(title):
    return (_PH[0], _PH[1], title, '[Interactive simulation]', '')


WEB = {
    OCW: ('MIT OpenCourseWare', '2016', '8.01SC Classical mechanics (Fall 2016)', '[Course materials]', CC),
    OCW + 'resources/19-1/': ('MIT OpenCourseWare', '2016', '19.2 Rocket problem 2 - Momentum diagrams', '[Video lecture page]', CC),
    OCW + 'resources/3-3/': ('MIT OpenCourseWare', '2016', '3.4 Projectile motion', '[Video lecture page]', CC),
    OCW + 'resources/34/': ('MIT OpenCourseWare', '2016', '34.1 Torque causes angular momentum to change - point particle', '[Video lecture page]', CC),
    'https://oyc.yale.edu/physics/phys-200': ('Shankar, R.', '2006', 'PHYS 200: Fundamentals of physics I', '[Course materials]', 'ccncsa3'),
    'https://oyc.yale.edu/physics/phys-200/lecture-2': ('Shankar, R.', '2006', 'PHYS 200, Lecture 2: Vectors in multiple dimensions', '[Lecture]', 'ccncsa3'),
    'https://oyc.yale.edu/physics/phys-200/lecture-3': ('Shankar, R.', '2006', 'PHYS 200, Lecture 3: Newton’s laws of motion', '[Lecture]', 'ccncsa3'),
    'https://oyc.yale.edu/physics/phys-200/lecture-5': ('Shankar, R.', '2006', 'PHYS 200, Lecture 5: Work-energy theorem and law of conservation of energy', '[Lecture]', 'ccncsa3'),
    'https://oyc.yale.edu/physics/phys-200/lecture-7': ('Shankar, R.', '2006', 'PHYS 200, Lecture 7: Kepler’s laws', '[Lecture]', 'ccncsa3'),
    'https://oyc.yale.edu/physics/phys-200/lecture-17': ('Shankar, R.', '2006', 'PHYS 200, Lecture 17: Simple harmonic motion', '[Lecture]', 'ccncsa3'),
    'https://oyc.yale.edu/physics/phys-200/lecture-20': ('Shankar, R.', '2006', 'PHYS 200, Lecture 20: Fluid dynamics and statics and Bernoulli’s equation', '[Lecture]', 'ccncsa3'),
    'https://phet.colorado.edu/en/simulations/balancing-act': _ph('Balancing act'),
    'https://phet.colorado.edu/en/simulations/buoyancy': _ph('Buoyancy'),
    'https://phet.colorado.edu/en/simulations/collision-lab': _ph('Collision lab'),
    'https://phet.colorado.edu/en/simulations/energy-skate-park': _ph('Energy skate park'),
    'https://phet.colorado.edu/en/simulations/forces-and-motion-basics': _ph('Forces and motion: Basics'),
    'https://phet.colorado.edu/en/simulations/gravity-and-orbits': _ph('Gravity and orbits'),
    'https://phet.colorado.edu/en/simulations/keplers-laws': _ph('Kepler’s laws'),
    'https://phet.colorado.edu/en/simulations/masses-and-springs': _ph('Masses and springs'),
    'https://phet.colorado.edu/en/simulations/moving-man': _ph('The moving man'),
    'https://phet.colorado.edu/en/simulations/pendulum-lab': _ph('Pendulum lab'),
    'https://phet.colorado.edu/en/simulations/projectile-motion': _ph('Projectile motion'),
    'https://phet.colorado.edu/en/simulations/the-ramp': _ph('The ramp'),
    'https://phet.colorado.edu/en/simulations/under-pressure': _ph('Under pressure'),
    'https://phet.colorado.edu/en/simulations/vector-addition': _ph('Vector addition'),
    'https://afdc.energy.gov/vehicles/electric-basics-ev': ('U.S. Department of Energy, Alternative Fuels Data Center', 'n.d.', 'All-electric vehicles', '', ''),
    'https://gracefo.jpl.nasa.gov/': ('NASA Jet Propulsion Laboratory', 'n.d.', 'GRACE-FO', '', ''),
    'https://landsat.gsfc.nasa.gov/satellites/landsat-9/': ('NASA Goddard Space Flight Center', 'n.d.', 'Landsat 9', '', ''),
    'https://nssdc.gsfc.nasa.gov/planetary/factsheet/earthfact.html': ('NASA Space Science Data Coordinated Archive', 'n.d.', 'Earth fact sheet', '', ''),
    'https://physics.nist.gov/cuu/Constants/': ('National Institute of Standards and Technology', 'n.d.', 'Fundamental physical constants', '', ''),
    'https://science.nasa.gov/mission/dart/': ('NASA', 'n.d.', 'Double Asteroid Redirection Test (DART)', '', ''),
    'https://sealevel.nasa.gov/missions/sentinel-6': ('NASA Sea Level Change Portal', 'n.d.', 'Sentinel-6/Jason-CS', '', ''),
    'https://www.bipm.org/en/committees/jc/jcgm/publications': ('Bureau International des Poids et Mesures', 'n.d.', 'JCGM publications', '', ''),
    'https://www.energy.gov/eere/vehicles/vehicle-technologies-office': ('U.S. Department of Energy', 'n.d.', 'Vehicle Technologies Office', '', ''),
    'https://www.energy.gov/eere/wind/how-do-wind-turbines-work': ('U.S. Department of Energy', 'n.d.', 'How do wind turbines work?', '', ''),
    'https://www.esa.int/Space_Safety/Space_Debris': ('European Space Agency', 'n.d.', 'Space debris', '', ''),
    'https://www.nasa.gov/missions/dart/nasa-study-asteroids-orbit-shape-changed-after-dart-impact/': ('NASA', 'n.d.', 'NASA study: Asteroid’s orbit, shape changed after DART impact', '', ''),
    'https://www.nist.gov/pml/owm/metric-si/si-units': ('National Institute of Standards and Technology', 'n.d.', 'SI units', '', ''),
    'https://www.osha.gov/': ('U.S. Department of Labor, Occupational Safety and Health Administration', 'n.d.', 'OSHA', '', ''),
}

UP1 = {'1.1': 'The Scope and Scale of Physics', '1.2': 'Units and Standards', '1.3': 'Unit Conversion', '1.4': 'Dimensional Analysis', '1.5': 'Estimates and Fermi Calculations', '1.6': 'Significant Figures', '1.7': 'Solving Problems in Physics', '2.1': 'Scalars and Vectors', '2.2': 'Coordinate Systems and Components of a Vector', '2.3': 'Algebra of Vectors', '2.4': 'Products of Vectors', '3.1': 'Position, Displacement, and Average Velocity', '3.2': 'Instantaneous Velocity and Speed', '3.3': 'Average and Instantaneous Acceleration', '3.4': 'Motion with Constant Acceleration', '3.5': 'Free Fall', '3.6': 'Finding Velocity and Displacement from Acceleration', '4.1': 'Displacement and Velocity Vectors', '4.2': 'Acceleration Vector', '4.3': 'Projectile Motion', '4.4': 'Uniform and Nonuniform Circular Motion', '4.5': 'Relative Motion in One and Two Dimensions', '5.1': 'Forces', '5.2': "Newton's First Law", '5.3': "Newton's Second Law", '5.4': 'Mass and Weight', '5.5': 'Newton’s Third Law', '5.6': 'Common Forces', '5.7': 'Drawing Free-Body Diagrams', '6.1': 'Solving Problems with Newton’s Laws', '6.2': 'Friction', '6.3': 'Centripetal Force', '6.4': 'Drag Force and Terminal Speed', '7.1': 'Work', '7.2': 'Kinetic Energy', '7.3': 'Work-Energy Theorem', '7.4': 'Power', '8.1': 'Potential Energy of a System', '8.2': 'Conservative and Non-Conservative Forces', '8.3': 'Conservation of Energy', '8.4': 'Potential Energy Diagrams and Stability', '8.5': 'Sources of Energy', '9.1': 'Linear Momentum', '9.2': 'Impulse and Collisions', '9.3': 'Conservation of Linear Momentum', '9.4': 'Types of Collisions', '9.5': 'Collisions in Multiple Dimensions', '9.6': 'Center of Mass', '9.7': 'Rocket Propulsion', '10.1': 'Rotational Variables', '10.2': 'Rotation with Constant Angular Acceleration', '10.3': 'Relating Angular and Translational Quantities', '10.4': 'Moment of Inertia and Rotational Kinetic Energy', '10.5': 'Calculating Moments of Inertia', '10.6': 'Torque', '10.7': 'Newton’s Second Law for Rotation', '10.8': 'Work and Power for Rotational Motion', '11.1': 'Rolling Motion', '11.2': 'Angular Momentum', '11.3': 'Conservation of Angular Momentum', '11.4': 'Precession of a Gyroscope', '12.1': 'Conditions for Static Equilibrium', '12.2': 'Examples of Static Equilibrium', '12.3': 'Stress, Strain, and Elastic Modulus', '12.4': 'Elasticity and Plasticity', '13.1': "Newton's Law of Universal Gravitation", '13.2': "Gravitation Near Earth's Surface", '13.3': 'Gravitational Potential Energy and Total Energy', '13.4': 'Satellite Orbits and Energy', '13.5': "Kepler's Laws of Planetary Motion", '13.6': 'Tidal Forces', '13.7': "Einstein's Theory of Gravity", '14.1': 'Fluids, Density, and Pressure', '14.2': 'Measuring Pressure', '14.3': "Pascal's Principle and Hydraulics", '14.4': 'Archimedes’ Principle and Buoyancy', '14.5': 'Fluid Dynamics', '14.6': 'Bernoulli’s Equation', '14.7': 'Viscosity and Turbulence', '15.1': 'Simple Harmonic Motion', '15.2': 'Energy in Simple Harmonic Motion', '15.3': 'Comparing Simple Harmonic Motion and Circular Motion', '15.4': 'Pendulums', '15.5': 'Damped Oscillations', '15.6': 'Forced Oscillations'}
UP1_SLUG = {'5.2': '5-2-newtons-first-law', '5.3': '5-3-newtons-second-law', '5.5': '5-5-newtons-third-law', '6.1': '6-1-solving-problems-with-newtons-laws', '10.7': '10-7-newtons-second-law-for-rotation', '13.1': '13-1-newtons-law-of-universal-gravitation', '13.2': '13-2-gravitation-near-earths-surface', '13.5': '13-5-keplers-laws-of-planetary-motion', '13.7': '13-7-einsteins-theory-of-gravity', '14.3': '14-3-pascals-principle-and-hydraulics', '14.6': '14-6-bernoullis-equation'}


_ob = _C2['other_books']
_HOW2 = _C2['how']['steps']

CFG = {
    'page': 'Physics_I.html',
    'base': os.environ.get('TPLUS_BASE', 'origin/main'),
    'units': 8,
    'book': {'name': 'OpenStax University Physics Volume 1', 'short': 'OpenStax University Physics 1',
             'pages': 'https://openstax.org/books/university-physics-volume-1/pages/', 'details': 'https://openstax.org/details/books/university-physics-volume-1',
             'title': 'University physics volume 1', 'authors': 'Ling, S. J., Sanny, J., Moebs, W., et al.', 'yr': '2016', 'secs': UP1, 'slug': UP1_SLUG},
    'other_books': {
        'c1': {**_ob['c1'], 'secs': {'3.3': 'Differentiation Rules', '3.6': 'The Chain Rule', '4.10': 'Antiderivatives'}, 'slug': {}},
        'p2e': {**_ob['p2e'], 'secs': {'5.1': 'Angles', '5.4': 'Right Triangle Trigonometry'}, 'slug': {}},
        'a2e': {'short': 'OpenStax Algebra and Trigonometry 2e', 'pages': 'https://openstax.org/books/algebra-and-trigonometry-2e/pages/',
                'details': 'https://openstax.org/details/books/algebra-and-trigonometry-2e', 'title': 'Algebra and trigonometry 2e',
                'authors': 'Abramson, J., et al.', 'yr': '2021', 'secs': {'2.5': 'Quadratic Equations'}},
    },
    'films': FILMS,
    'film_who': film_who,
    'film_meta': FILM_META,
    'posters': {fid: _man[f'courses/posters/{fid}.webp']['url'] for fid in FILMS if f'courses/posters/{fid}.webp' in _man},
    'web': WEB,
    'and': _C2['and'],
    'refresh': T('Need a refresher? Review {links} in the Physics I Toolkit below.',
                 'Besoin d’un rappel ? Révisez {links} dans la boîte à outils de Physique I ci-dessous.',
                 '¿Necesitas un repaso? Revisa {links} en la caja de herramientas de Física I más abajo.',
                 'تحتاج إلى مراجعة؟ راجع {links} في عُدّة الفيزياء 1 أدناه.',
                 'Ti serve un ripasso? Rivedi {links} nella cassetta degli attrezzi di Fisica I qui sotto.',
                 'צריכים רענון? חזרו על {links} בארגז הכלים של פיזיקה 1 למטה.'),
    'toolkit': {
        'id': 'phys1-toolkit',
        'title': T('Physics I Toolkit', 'Boîte à outils de Physique I', 'Caja de herramientas de Física I', 'عُدّة الفيزياء 1', 'Cassetta degli attrezzi di Fisica I', 'ארגז הכלים של פיזיקה 1'),
        'intro': T('Short refreshers on the algebra, trigonometry, vectors and calculus that Physics I uses every week, with worked examples and practice you can check on this page. They add to the textbooks and do not replace them: each panel ends with the matching OpenStax section.',
                   'De courts rappels sur l’algèbre, la trigonométrie, les vecteurs et le calcul que la Physique I utilise chaque semaine, avec des exemples corrigés et des exercices vérifiables sur cette page. Ils complètent les manuels sans les remplacer : chaque panneau se termine par la section OpenStax correspondante.',
                   'Repasos breves del álgebra, la trigonometría, los vectores y el cálculo que la Física I usa cada semana, con ejemplos resueltos y práctica que puedes comprobar en esta página. Complementan los libros de texto, no los sustituyen: cada panel termina con la sección de OpenStax correspondiente.',
                   'مراجعات قصيرة للجبر وحساب المثلثات والمتجهات والتفاضل والتكامل التي تستخدمها الفيزياء 1 كل أسبوع، مع أمثلة محلولة وتمارين يمكنك التحقق منها في هذه الصفحة. وهي تُكمل الكتب الدراسية ولا تحل محلها: ينتهي كل لوح بقسم OpenStax المقابل.',
                   'Brevi ripassi di algebra, trigonometria, vettori e calcolo che Fisica I usa ogni settimana, con esempi svolti ed esercizi che puoi verificare in questa pagina. Integrano i libri di testo senza sostituirli: ogni pannello termina con la sezione OpenStax corrispondente.',
                   'רענונים קצרים באלגברה, בטריגונומטריה, בווקטורים ובחשבון שפיזיקה 1 משתמשת בהם בכל שבוע, עם דוגמאות פתורות ותרגול שאפשר לבדוק בעמוד הזה. הם משלימים את ספרי הלימוד ואינם מחליפים אותם: כל לוח מסתיים בסעיף המתאים של OpenStax.'),
    },
    'how': {
        'lead': T('Every Physics I problem can be worked with the same six steps. Use them in order, every time: they keep the physics honest and catch most mistakes before they reach your answer.',
                  'Chaque problème de Physique I se traite avec les mêmes six étapes. Suivez-les dans l’ordre, à chaque fois : elles gardent la physique rigoureuse et attrapent la plupart des erreurs avant qu’elles n’atteignent votre réponse.',
                  'Todo problema de Física I se puede resolver con los mismos seis pasos. Úsalos en orden, siempre: mantienen la física en orden y atrapan la mayoría de los errores antes de que lleguen a tu respuesta.',
                  'يمكن حل كل مسألة في الفيزياء 1 بالخطوات الست نفسها. اتبعها بالترتيب في كل مرة: فهي تحفظ دقة الفيزياء وتكشف معظم الأخطاء قبل أن تصل إلى إجابتك.',
                  'Ogni problema di Fisica I si risolve con gli stessi sei passi. Usali in ordine, ogni volta: mantengono la fisica corretta e intercettano la maggior parte degli errori prima che arrivino alla risposta.',
                  'כל בעיה בפיזיקה 1 אפשר לפתור באותם שישה שלבים. השתמשו בהם לפי הסדר, בכל פעם: הם שומרים על פיזיקה נקייה ותופסים את רוב הטעויות לפני שהן מגיעות לתשובה.'),
        'steps': [
            T('Read and sketch: say what the problem asks in your own words, then draw the situation with the axes and the positive direction, and a free-body diagram for any force problem.',
              'Lire et schématiser : reformulez la question avec vos mots, puis dessinez la situation avec les axes et le sens positif, et un diagramme des forces pour tout problème de forces.',
              'Lee y dibuja: di con tus palabras qué pide el problema y dibuja la situación con los ejes y el sentido positivo, y un diagrama de cuerpo libre en todo problema de fuerzas.',
              'اقرأ وارسم: صُغ المطلوب بكلماتك، ثم ارسم الموقف مع المحاور والاتجاه الموجب، وارسم مخطط الجسم الحر في كل مسألة قوى.',
              'Leggi e disegna: riformula la domanda con parole tue, poi disegna la situazione con gli assi e il verso positivo, e un diagramma di corpo libero per ogni problema di forze.',
              'קראו ושרטטו: נסחו במילים שלכם מה נשאל, ואז שרטטו את המצב עם הצירים והכיוון החיובי, ותרשים גוף חופשי בכל בעיית כוחות.'),
            _HOW2[1],
            T('Choose the principle: the kinematic equations, Newton’s second law ΣF = ma, conservation of energy, conservation of momentum, or torque and angular momentum. Each unit’s roadmap lists the steps that come next.',
              'Choisir le principe : les équations de la cinématique, la deuxième loi de Newton ΣF = ma, la conservation de l’énergie, la conservation de la quantité de mouvement, ou le moment de force et le moment cinétique. La feuille de route de chaque unité donne la suite.',
              'Elige el principio: las ecuaciones de la cinemática, la segunda ley de Newton ΣF = ma, la conservación de la energía, la conservación del momento lineal, o el momento de fuerza y el momento angular. La hoja de ruta de cada unidad da los pasos siguientes.',
              'اختر المبدأ: معادلات الحركة، أو قانون نيوتن الثاني ΣF = ma، أو حفظ الطاقة، أو حفظ الزخم، أو العزم والزخم الزاوي. تعرض خريطة طريق كل وحدة الخطوات التالية.',
              'Scegli il principio: le equazioni della cinematica, la seconda legge di Newton ΣF = ma, la conservazione dell’energia, la conservazione della quantità di moto, oppure momento torcente e momento angolare. Il percorso di ogni unità indica i passi successivi.',
              'בחרו עיקרון: משוואות הקינמטיקה, החוק השני של ניוטון ΣF = ma, שימור אנרגיה, שימור תנע, או מומנט כוח ותנע זוויתי. מפת הדרכים של כל יחידה מפרטת את השלבים הבאים.'),
            T('Set up before you compute: write the equation with symbols, convert everything to SI units, and check that you have as many equations as unknowns.',
              'Poser avant de calculer : écrivez l’équation avec des symboles, convertissez tout en unités SI et vérifiez que vous avez autant d’équations que d’inconnues.',
              'Plantea antes de calcular: escribe la ecuación con símbolos, convierte todo a unidades del SI y comprueba que tienes tantas ecuaciones como incógnitas.',
              'جهّز المسألة قبل الحساب: اكتب المعادلة بالرموز، وحوّل كل شيء إلى وحدات النظام الدولي، وتأكد أن عدد المعادلات يساوي عدد المجاهيل.',
              'Imposta prima di calcolare: scrivi l’equazione con i simboli, converti tutto in unità SI e verifica di avere tante equazioni quante incognite.',
              'הכינו לפני שמחשבים: כתבו את המשוואה בסמלים, המירו הכול ליחידות SI ובדקו שיש לכם מספר משוואות כמספר הנעלמים.'),
            T('Compute with symbols first and put the numbers in on the last line, keeping three significant figures.',
              'Calculer d’abord avec les symboles et ne mettre les nombres qu’à la dernière ligne, en gardant trois chiffres significatifs.',
              'Calcula primero con símbolos y sustituye los números en la última línea, conservando tres cifras significativas.',
              'احسب بالرموز أولًا ثم عوّض بالأرقام في السطر الأخير مع الاحتفاظ بثلاثة أرقام معنوية.',
              'Calcola prima con i simboli e inserisci i numeri nell’ultima riga, tenendo tre cifre significative.',
              'חשבו תחילה בסמלים והציבו את המספרים בשורה האחרונה, תוך שמירה על שלוש ספרות משמעותיות.'),
            T('Check: are the units right, is the size believable, and do the sign and direction make sense? Test it a second way, such as energy instead of forces, or a limiting case such as no friction.',
              'Vérifier : les unités sont-elles bonnes, l’ordre de grandeur vraisemblable, le signe et le sens cohérents ? Testez autrement, par exemple avec l’énergie plutôt que les forces, ou dans un cas limite comme l’absence de frottement.',
              'Comprueba: ¿las unidades son correctas, el tamaño es creíble y el signo y el sentido tienen sentido? Pruébalo de otra forma, por ejemplo con energía en lugar de fuerzas, o con un caso límite como la ausencia de rozamiento.',
              'تحقّق: هل الوحدات صحيحة والمقدار معقول والإشارة والاتجاه منطقيان؟ اختبرها بطريقة ثانية، كاستخدام الطاقة بدل القوى، أو حالة حدّية مثل انعدام الاحتكاك.',
              'Verifica: le unità sono giuste, l’ordine di grandezza è credibile, segno e verso hanno senso? Controlla in un secondo modo, per esempio con l’energia invece delle forze, o con un caso limite come l’assenza di attrito.',
              'בדקו: האם היחידות נכונות, הגודל סביר, והסימן והכיוון הגיוניים? בדקו בדרך נוספת, למשל באנרגיה במקום בכוחות, או במקרה גבולי כמו היעדר חיכוך.'),
        ],
        'after': T('Every unit adds its own roadmap for its kind of problem, an “Algebra you need” refresher and a “Try it” example with a hint. If a skill from algebra, trigonometry or calculus feels rusty, open the Physics I Toolkit above.',
                   'Chaque unité ajoute sa propre feuille de route, un rappel « L’algèbre dont vous avez besoin » et un exemple « À vous » avec un indice. Si une notion d’algèbre, de trigonométrie ou de calcul vous semble rouillée, ouvrez la boîte à outils de Physique I plus haut.',
                   'Cada unidad añade su propia hoja de ruta, un repaso «El álgebra que necesitas» y un ejemplo «Tu turno» con una pista. Si una destreza de álgebra, trigonometría o cálculo se te ha olvidado, abre la caja de herramientas de Física I más arriba.',
                   'تضيف كل وحدة خريطة طريق خاصة بنوع مسائلها، ومراجعة «الجبر الذي تحتاجه»، ومثال «جرّب بنفسك» مع تلميح. وإذا شعرت أن مهارة من الجبر أو حساب المثلثات أو التفاضل والتكامل قد نُسيت، فافتح عُدّة الفيزياء 1 أعلاه.',
                   'Ogni unità aggiunge il proprio percorso per il suo tipo di problema, un ripasso «L’algebra che ti serve» e un esempio «Prova tu» con suggerimento. Se una competenza di algebra, trigonometria o calcolo è arrugginita, apri la cassetta degli attrezzi di Fisica I qui sopra.',
                   'כל יחידה מוסיפה מפת דרכים משלה לסוג הבעיות שלה, רענון «האלגברה שתצטרכו» ודוגמת «נסו בעצמכם» עם רמז. אם מיומנות באלגברה, בטריגונומטריה או בחשבון נשכחה, פתחו את ארגז הכלים של פיזיקה 1 למעלה.'),
    },
    'guide': None,  # filled in after the Solving Guide PDFs are on R2 (see guide.py)
}
try:
    from .guide import GUIDE
    CFG['guide'] = GUIDE
except ImportError:
    pass

# the Calculus I master design (scripts/course_ux.py), Dec 14 2026
CFG['ux'] = __import__('ux_courses').UX['phys1']
