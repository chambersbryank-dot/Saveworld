"""Calculus III Template+ course config (Dec 13 2026). Read by scripts/tplus.py."""
import json
import os
from calc2_plus.course import CFG as _C2
from .common import T

_here = os.path.dirname(os.path.abspath(__file__))
_man = json.load(open(os.path.join(_here, '..', '..', '..', 'assets', 'data', 'media-manifest.json'), encoding='utf8'))

F07 = 'MIT 18.02 Multivariable Calculus (Fall 2007), MIT OpenCourseWare'
# every film: MIT OCW YouTube playlist PL4C4C8A7D06566F38 (Prof. Denis Auroux); titles, lengths and upload dates read from YouTube Dec 13 2026
FILMS = {
    'PxCxlsl_YwY': ('Lec 1: Dot product', F07, 2320, '2009-01-16'),
    '9FLItlbBUPY': ('Lec 2: Determinants; cross product', F07, 3171, '2009-01-16'),
    'YBajUR3EFSM': ('Lec 4: Square systems; equations of planes', F07, 2942, '2009-01-16'),
    '57jzPlxf4fk': ('Lec 5: Parametric equations for lines and curves', F07, 3050, '2009-01-16'),
    '0D4BbCa4gHo': ("Lec 6: Velocity, acceleration; Kepler's second law", F07, 2884, '2009-01-16'),
    'dK3NEf13nPc': ('Lec 8: Level curves; partial derivatives; tangent plane approximation', F07, 2773, '2009-01-16'),
    '7eZVshlT33Q': ('Lec 11: Differentials; chain rule', F07, 3009, '2009-01-16'),
    '2XraaWefBd8': ('Lec 12: Gradient; directional derivative; tangent plane', F07, 3010, '2009-01-16'),
    '15HVevXRsBA': ('Lec 13: Lagrange multipliers', F07, 3010, '2009-01-16'),
    '3_goGnJm5sA': ('Lec 10: Second derivative test; boundaries & infinity', F07, 3138, '2009-01-16'),
    'YP_B0AapU0c': ('Lec 16: Double integrals', F07, 2880, '2009-01-20'),
    '60e4hdCi1D4': ('Lec 17: Double integrals in polar coordinates; applications', F07, 3090, '2009-01-16'),
    '44R5HgbrUmc': ('Lec 25: Triple integrals in rectangular and cylindrical coordinates', F07, 2922, '2009-01-27'),
    'RMBGQtwkoyU': ('Lec 26: Spherical coordinates; surface area', F07, 3065, '2009-01-27'),
    'UZb9hZIAvL4': ('Lec 18: Change of variables', F07, 2995, '2009-01-16'),
    'xrypSZU8cBE': ('Lec 19: Vector fields and line integrals in the plane', F07, 3069, '2009-01-27'),
    'o7UCBjGsRTE': ('Lec 20: Path independence and conservative fields', F07, 3022, '2009-01-27'),
    'tYdoS0tkAHA': ("Lec 22: Green's theorem", F07, 2804, '2009-01-27'),
    'WfEQabCGAqI': ('Lec 28: Divergence theorem', F07, 2955, '2009-01-27'),
    'tzoYhe3H5dM': ("Lec 31: Stokes' theorem", F07, 2900, '2009-01-27'),
    'phk05iSMezA': ('Lec 27: Vector fields in 3D; surface integrals and flux', F07, 3034, '2009-01-27'),
}


def film_who(source):
    if '18.02' in source:
        return 'Auroux, D.', 'MIT OpenCourseWare'
    return 'MIT OpenCourseWare', 'YouTube'


OCW = 'https://ocw.mit.edu/courses/18-02sc-multivariable-calculus-fall-2010/'
P = OCW + 'pages/'
CC = 'ccncsa'
PARTS = {
    '1.-vectors-and-matrices/part-a-vectors-determinants-and-planes/': 'Unit 1, Part A: Vectors, determinants and planes',
    '1.-vectors-and-matrices/part-c-parametric-equations-for-curves/': 'Unit 1, Part C: Parametric equations for curves',
    '2.-partial-derivatives/part-a-functions-of-two-variables-tangent-approximation-and-optimization/': 'Unit 2, Part A: Functions of two variables, tangent approximation and optimization',
    '2.-partial-derivatives/part-b-chain-rule-gradient-and-directional-derivatives/': 'Unit 2, Part B: Chain rule, gradient and directional derivatives',
    '2.-partial-derivatives/part-c-lagrange-multipliers-and-constrained-differentials/': 'Unit 2, Part C: Lagrange multipliers and constrained differentials',
    '3.-double-integrals-and-line-integrals-in-the-plane/part-a-double-integrals/': 'Unit 3, Part A: Double integrals',
    '3.-double-integrals-and-line-integrals-in-the-plane/part-b-vector-fields-and-line-integrals/': 'Unit 3, Part B: Vector fields and line integrals',
    '3.-double-integrals-and-line-integrals-in-the-plane/part-c-greens-theorem/': "Unit 3, Part C: Green's theorem",
    '4.-triple-integrals-and-surface-integrals-in-3-space/part-a-triple-integrals/': 'Unit 4, Part A: Triple integrals',
    '4.-triple-integrals-and-surface-integrals-in-3-space/part-b-flux-and-the-divergence-theorem/': 'Unit 4, Part B: Flux and the divergence theorem',
    '4.-triple-integrals-and-surface-integrals-in-3-space/part-c-line-integrals-and-stokes-theorem/': "Unit 4, Part C: Line integrals and Stokes' theorem",
}
WEB = {
    OCW: ('MIT OpenCourseWare', '2010', '18.02SC Multivariable calculus (Fall 2010)', '[Course materials]', CC),
    **{P + k: ('MIT OpenCourseWare', '2010', '18.02SC ' + v, '[Course materials]', CC) for k, v in PARTS.items()},
    'https://www.desmos.com/3d': ('Desmos Studio', 'n.d.', 'Desmos 3D calculator', '[Web application]', ''),
    'https://www.geogebra.org/3d': ('GeoGebra', 'n.d.', 'GeoGebra 3D calculator', '[Web application]', ''),
    'https://colab.research.google.com/': ('Google', 'n.d.', 'Google Colaboratory', '[Web application]', ''),
    'https://earth.nullschool.net/': ('Beccario, C.', 'n.d.', 'earth: A global map of wind, weather, and ocean conditions', '[Interactive visualization]', ''),
    'https://earthobservatory.nasa.gov/features/EnergyBalance': ('NASA Earth Observatory', '2009', 'Climate and Earth’s energy budget', '', ''),
    'https://landsat.gsfc.nasa.gov/satellites/landsat-9/': ('NASA Goddard Space Flight Center', 'n.d.', 'Landsat 9', '', ''),
    'https://marinedebris.noaa.gov/discover-marine-debris/garbage-patches': ('NOAA Marine Debris Program', 'n.d.', 'Garbage patches', '', ''),
    'https://nssdc.gsfc.nasa.gov/planetary/factsheet/earthfact.html': ('NASA Space Science Data Coordinated Archive', 'n.d.', 'Earth fact sheet', '', ''),
    'https://oceanservice.noaa.gov/facts/gyre.html': ('NOAA National Ocean Service', 'n.d.', 'What is a gyre?', '', ''),
    'https://phet.colorado.edu/en/simulations/vector-addition': ('PhET Interactive Simulations, University of Colorado Boulder', 'n.d.', 'Vector addition', '[Interactive simulation]', ''),
    'https://swot.jpl.nasa.gov/': ('NASA Jet Propulsion Laboratory', 'n.d.', 'SWOT: Surface Water and Ocean Topography', '', ''),
    'https://www.energy.gov/eere/wind/how-do-wind-turbines-work': ('U.S. Department of Energy', 'n.d.', 'How do wind turbines work?', '', ''),
    'https://www.ncei.noaa.gov/access/global-ocean-heat-content/': ('NOAA National Centers for Environmental Information', 'n.d.', 'Global ocean heat and salt content', '', ''),
    'https://www.ncei.noaa.gov/products/weather-climate-models/global-forecast': ('NOAA National Centers for Environmental Information', 'n.d.', 'Global Forecast System (GFS)', '', ''),
    'https://www.usgs.gov/3d-elevation-program': ('U.S. Geological Survey', 'n.d.', '3D Elevation Program', '', ''),
    'https://www.usgs.gov/special-topics/water-science-school/science/precipitation-and-water-cycle': ('U.S. Geological Survey', 'n.d.', 'Precipitation and the water cycle', '', ''),
    'https://www.weather.gov/jetstream/wind': ('NOAA National Weather Service', 'n.d.', 'JetStream: Wind', '', ''),
}

V3 = {'2.1': 'Vectors in the Plane', '2.2': 'Vectors in Three Dimensions', '2.3': 'The Dot Product', '2.4': 'The Cross Product',
      '2.5': 'Equations of Lines and Planes in Space', '2.6': 'Quadric Surfaces', '2.7': 'Cylindrical and Spherical Coordinates',
      '3.1': 'Vector-Valued Functions and Space Curves', '3.2': 'Calculus of Vector-Valued Functions', '3.3': 'Arc Length and Curvature', '3.4': 'Motion in Space',
      '4.1': 'Functions of Several Variables', '4.2': 'Limits and Continuity', '4.3': 'Partial Derivatives', '4.4': 'Tangent Planes and Linear Approximations',
      '4.5': 'The Chain Rule', '4.6': 'Directional Derivatives and the Gradient', '4.7': 'Maxima/Minima Problems', '4.8': 'Lagrange Multipliers',
      '5.1': 'Double Integrals over Rectangular Regions', '5.2': 'Double Integrals over General Regions', '5.3': 'Double Integrals in Polar Coordinates',
      '5.4': 'Triple Integrals', '5.5': 'Triple Integrals in Cylindrical and Spherical Coordinates', '5.6': 'Calculating Centers of Mass and Moments of Inertia',
      '5.7': 'Change of Variables in Multiple Integrals',
      '6.1': 'Vector Fields', '6.2': 'Line Integrals', '6.3': 'Conservative Vector Fields', '6.4': 'Green’s Theorem', '6.5': 'Divergence and Curl',
      '6.6': 'Surface Integrals', '6.7': 'Stokes’ Theorem', '6.8': 'The Divergence Theorem'}

_ob = _C2['other_books']
_HOW2 = _C2['how']['steps']

CFG = {
    'page': 'Calculus_III.html',
    'base': os.environ.get('TPLUS_BASE', 'origin/main'),
    'units': 8,
    'book': {'name': 'OpenStax Calculus Volume 3', 'short': 'OpenStax Calculus 3',
             'pages': 'https://openstax.org/books/calculus-volume-3/pages/', 'details': 'https://openstax.org/details/books/calculus-volume-3',
             'title': 'Calculus volume 3', 'authors': 'Strang, G., Herman, E., et al.', 'yr': '2016', 'secs': V3,
             'slug': {'6.4': '6-4-greens-theorem', '6.7': '6-7-stokes-theorem'}},
    'other_books': {
        'c1': {**_ob['c1'], 'secs': {'3.6': 'The Chain Rule', '4.10': 'Antiderivatives'}, 'slug': {}},
        'v2': {'short': 'OpenStax Calculus 2', 'pages': 'https://openstax.org/books/calculus-volume-2/pages/',
               'details': 'https://openstax.org/details/books/calculus-volume-2', 'title': 'Calculus volume 2',
               'authors': 'Strang, G., Herman, E., et al.', 'yr': '2016',
               'secs': {'1.3': 'The Fundamental Theorem of Calculus', '1.5': 'Substitution', '3.1': 'Integration by Parts',
                        '7.2': 'Calculus of Parametric Curves', '7.3': 'Polar Coordinates'}},
        'p2e': {**_ob['p2e'], 'secs': {'7.3': 'Double-Angle, Half-Angle, and Reduction Formulas', '8.8': 'Vectors', '9.8': 'Solving Systems with Cramer’s Rule'},
                'slug': {'9.8': '9-8-solving-systems-with-cramers-rule'}},
    },
    'films': FILMS,
    'film_who': film_who,
    'posters': {fid: _man[f'courses/posters/{fid}.webp']['url'] for fid in FILMS if f'courses/posters/{fid}.webp' in _man},
    'web': WEB,
    'and': _C2['and'],
    'refresh': T('Need a refresher? Review {links} in the Calculus I–II Toolkit.',
                 'Besoin d’un rappel ? Révisez {links} dans la boîte à outils d’Analyse I–II.',
                 '¿Necesitas un repaso? Revisa {links} en la caja de herramientas de Cálculo I–II.',
                 'تحتاج إلى مراجعة؟ راجع {links} في عُدّة التفاضل والتكامل 1–2.',
                 'Ti serve un ripasso? Rivedi {links} nella cassetta degli attrezzi di Analisi I–II.',
                 'צריכים רענון? חזרו על {links} בארגז הכלים של חשבון אינפיניטסימלי 1–2.'),
    'toolkit': {
        'id': 'calc12-toolkit',
        'title': T('Calculus I–II Toolkit', 'Boîte à outils d’Analyse I–II', 'Caja de herramientas de Cálculo I–II', 'عُدّة التفاضل والتكامل 1–2', 'Cassetta degli attrezzi di Analisi I–II', 'ארגז הכלים של חשבון אינפיניטסימלי 1–2'),
        'intro': T('Short refreshers on the Calculus I–II and algebra skills that Calculus III uses every week, with worked examples and practice you can check on this page. They add to the textbooks and do not replace them: each panel ends with the matching OpenStax section.',
                   'De courts rappels sur les savoir-faire d’Analyse I–II et d’algèbre que l’Analyse III utilise chaque semaine, avec des exemples corrigés et des exercices vérifiables sur cette page. Ils complètent les manuels sans les remplacer : chaque panneau se termine par la section OpenStax correspondante.',
                   'Repasos breves de las destrezas de Cálculo I–II y de álgebra que Cálculo III usa cada semana, con ejemplos resueltos y práctica que puedes comprobar en esta página. Complementan los libros de texto, no los sustituyen: cada panel termina con la sección de OpenStax correspondiente.',
                   'مراجعات قصيرة لمهارات التفاضل والتكامل 1–2 والجبر التي يستخدمها التفاضل والتكامل 3 كل أسبوع، مع أمثلة محلولة وتمارين يمكنك التحقق منها في هذه الصفحة. وهي تكمّل الكتب المقررة ولا تحلّ محلها: تنتهي كل لوحة بالقسم المقابل من OpenStax.',
                   'Brevi ripassi delle abilità di Analisi I–II e di algebra che Analisi III usa ogni settimana, con esempi svolti ed esercizi che puoi verificare in questa pagina. Integrano i libri di testo senza sostituirli: ogni pannello termina con la sezione OpenStax corrispondente.',
                   'רענונים קצרים של המיומנויות מחשבון אינפיניטסימלי 1–2 ומאלגברה שחשבון אינפיניטסימלי 3 משתמש בהן בכל שבוע, עם דוגמאות פתורות ותרגול שאפשר לבדוק בעמוד הזה. הם משלימים את ספרי הלימוד ואינם מחליפים אותם: כל לוח מסתיים בסעיף המתאים ב־OpenStax.'),
    },
    'gloss_add': [
        (T('Cylindrical coordinates', 'Coordonnées cylindriques', 'Coordenadas cilíndricas', 'الإحداثيات الأسطوانية', 'Coordinate cilindriche', 'קואורדינטות גליליות'),
         T('(r, θ, z): polar coordinates in the xy-plane plus the height z, with dV = r dz dr dθ.', '(r, θ, z) : coordonnées polaires dans le plan xy plus la hauteur z, avec dV = r dz dr dθ.', '(r, θ, z): coordenadas polares en el plano xy más la altura z, con dV = r dz dr dθ.', '(r, θ, z): إحداثيات قطبية في المستوى xy مع الارتفاع z، حيث dV = r dz dr dθ.', '(r, θ, z): coordinate polari nel piano xy più l’altezza z, con dV = r dz dr dθ.', '(r, θ, z): קואורדינטות קוטביות במישור xy ועוד הגובה z, עם dV = r dz dr dθ.')),
        (T('Spherical coordinates', 'Coordonnées sphériques', 'Coordenadas esféricas', 'الإحداثيات الكروية', 'Coordinate sferiche', 'קואורדינטות כדוריות'),
         T('(ρ, θ, φ): distance ρ from the origin, angle θ around the z-axis, and angle φ down from the positive z-axis, with dV = ρ² sin φ dρ dφ dθ.', '(ρ, θ, φ) : distance ρ à l’origine, angle θ autour de l’axe des z, et angle φ mesuré depuis l’axe des z positifs, avec dV = ρ² sin φ dρ dφ dθ.', '(ρ, θ, φ): distancia ρ al origen, ángulo θ alrededor del eje z y ángulo φ medido desde el eje z positivo, con dV = ρ² sin φ dρ dφ dθ.', '(ρ, θ, φ): البعد ρ عن نقطة الأصل، والزاوية θ حول محور z، والزاوية φ المقيسة من محور z الموجب، حيث dV = ρ² sin φ dρ dφ dθ.', '(ρ, θ, φ): distanza ρ dall’origine, angolo θ attorno all’asse z e angolo φ misurato dal semiasse z positivo, con dV = ρ² sin φ dρ dφ dθ.', '(ρ, θ, φ): המרחק ρ מהראשית, הזווית θ סביב ציר z והזווית φ שנמדדת מציר z החיובי, עם dV = ρ² sin φ dρ dφ dθ.')),
        (T('Double integral', 'Intégrale double', 'Integral doble', 'التكامل الثنائي', 'Integrale doppio', 'אינטגרל כפול'),
         T('∬_R f dA adds f over a region R of the plane; it is computed as two single integrals, one inside the other.', '∬_R f dA additionne f sur une région R du plan ; on la calcule comme deux intégrales simples emboîtées.', '∬_R f dA suma f sobre una región R del plano; se calcula como dos integrales simples, una dentro de la otra.', '∬_R f dA يجمع f على منطقة R من المستوى، ويُحسب كتكاملين بسيطين أحدهما داخل الآخر.', '∬_R f dA somma f su una regione R del piano; si calcola come due integrali semplici, uno dentro l’altro.', '∬_R f dA מסכם את f על תחום R במישור; מחשבים אותו כשני אינטגרלים פשוטים, אחד בתוך השני.')),
        (T('Potential function', 'Fonction potentiel', 'Función potencial', 'دالة الجهد', 'Funzione potenziale', 'פונקציית פוטנציאל'),
         T('A function f with ∇f = F. When it exists, F is conservative and ∫_C F · dr = f(end) − f(start).', 'Une fonction f telle que ∇f = F. Si elle existe, F est conservatif et ∫_C F · dr = f(fin) − f(début).', 'Una función f con ∇f = F. Si existe, F es conservativo y ∫_C F · dr = f(final) − f(inicio).', 'دالة f تحقق ∇f = F. إذا وُجدت كان F حقلًا محافظًا و∫_C F · dr = f(النهاية) − f(البداية).', 'Una funzione f con ∇f = F. Se esiste, F è conservativo e ∫_C F · dr = f(fine) − f(inizio).', 'פונקציה f שמקיימת ∇f = F. אם היא קיימת, F משמר ו־∫_C F · dr = f(סוף) − f(התחלה).')),
    ],
    'how': {
        'lead': T('Every Calculus III problem can be worked with the same six steps. Use them in order, every time: they keep the algebra honest and catch most mistakes before they reach your answer.',
                  'Chaque problème d’Analyse III se traite avec les mêmes six étapes. Suivez-les dans l’ordre, à chaque fois : elles gardent l’algèbre rigoureuse et attrapent la plupart des erreurs avant qu’elles n’atteignent votre réponse.',
                  'Todo problema de Cálculo III se puede resolver con los mismos seis pasos. Úsalos en orden, siempre: mantienen el álgebra en orden y atrapan la mayoría de los errores antes de que lleguen a tu respuesta.',
                  'يمكن حل كل مسألة في التفاضل والتكامل 3 بالخطوات الست نفسها. اتبعها بالترتيب في كل مرة: فهي تحفظ دقة الجبر وتكشف معظم الأخطاء قبل أن تصل إلى إجابتك.',
                  'Ogni problema di Analisi III si risolve con gli stessi sei passi. Usali in ordine, ogni volta: mantengono l’algebra corretta e intercettano la maggior parte degli errori prima che arrivino alla risposta.',
                  'כל בעיה בחשבון אינפיניטסימלי 3 אפשר לפתור באותם שישה שלבים. השתמשו בהם לפי הסדר, בכל פעם: הם שומרים על אלגברה נקייה ותופסים את רוב הטעויות לפני שהן מגיעות לתשובה.'),
        'steps': [
            T('Read and sketch: say what the problem asks in your own words, then draw the vectors, the curve, the surface or the region, with the axes labeled.',
              'Lire et schématiser : reformulez la question avec vos mots, puis dessinez les vecteurs, la courbe, la surface ou la région, avec les axes nommés.',
              'Lee y dibuja: di con tus palabras qué pide el problema y dibuja los vectores, la curva, la superficie o la región, con los ejes rotulados.',
              'اقرأ وارسم: صُغ المطلوب بكلماتك، ثم ارسم المتجهات أو المنحنى أو السطح أو المنطقة مع تسمية المحاور.',
              'Leggi e disegna: riformula la domanda con parole tue, poi disegna i vettori, la curva, la superficie o la regione, con gli assi indicati.',
              'קראו ושרטטו: נסחו במילים שלכם מה נשאל, ואז שרטטו את הווקטורים, העקומה, המשטח או התחום, עם צירים מסומנים.'),
            _HOW2[1],
            T('Choose the tool: a dot or cross product, a parametrization, partial derivatives and the gradient, an iterated integral in the right coordinates, or one of the big theorems (Green, Stokes, divergence). Each unit’s roadmap lists the steps that come next.',
              'Choisir l’outil : un produit scalaire ou vectoriel, une paramétrisation, des dérivées partielles et le gradient, une intégrale itérée dans les bonnes coordonnées, ou l’un des grands théorèmes (Green, Stokes, divergence). La feuille de route de chaque unité donne la suite.',
              'Elige la herramienta: un producto escalar o vectorial, una parametrización, derivadas parciales y el gradiente, una integral iterada en las coordenadas adecuadas o uno de los grandes teoremas (Green, Stokes, divergencia). La hoja de ruta de cada unidad da los pasos siguientes.',
              'اختر الأداة: ضرب قياسي أو اتجاهي، أو تمثيل وسيطي، أو مشتقات جزئية وتدرّج، أو تكامل متكرر في الإحداثيات المناسبة، أو إحدى المبرهنات الكبرى (غرين، ستوكس، التباعد). تذكر خريطة الطريق في كل وحدة الخطوات التالية.',
              'Scegli lo strumento: un prodotto scalare o vettoriale, una parametrizzazione, derivate parziali e gradiente, un integrale iterato nelle coordinate giuste, o uno dei grandi teoremi (Green, Stokes, divergenza). Il percorso di ogni unità indica i passi successivi.',
              'בחרו כלי: מכפלה סקלרית או וקטורית, פרמטריזציה, נגזרות חלקיות וגרדיאנט, אינטגרל נשנה בקואורדינטות המתאימות, או אחד המשפטים הגדולים (גרין, סטוקס, הדיברגנץ). מפת הדרכים של כל יחידה מפרטת את השלבים הבאים.'),
            T('Set up before you compute: write the limits of every integral from your sketch, the parametrization with its range, and the extra factor (r, ρ² sin φ, |r′(t)| or the Jacobian).',
              'Poser avant de calculer : écrivez les bornes de chaque intégrale d’après votre schéma, la paramétrisation avec son intervalle, et le facteur supplémentaire (r, ρ² sin φ, |r′(t)| ou le jacobien).',
              'Plantea antes de calcular: escribe los límites de cada integral a partir del dibujo, la parametrización con su intervalo y el factor adicional (r, ρ² sin φ, |r′(t)| o el jacobiano).',
              'جهّز المسألة قبل الحساب: اكتب حدود كل تكامل من رسمك، والتمثيل الوسيطي مع مداه، والعامل الإضافي (r أو ρ² sin φ أو |r′(t)| أو اليعقوبي).',
              'Imposta prima di calcolare: scrivi gli estremi di ogni integrale dal disegno, la parametrizzazione con il suo intervallo e il fattore aggiuntivo (r, ρ² sin φ, |r′(t)| o lo jacobiano).',
              'הכינו לפני שמחשבים: כתבו את הגבולות של כל אינטגרל לפי השרטוט, את הפרמטריזציה עם התחום שלה ואת הגורם הנוסף (r,‏ ρ² sin φ,‏ |r′(t)| או היעקוביאן).'),
            _HOW2[4],
            T('Check: does the answer have the right units, size and sign? Test it a second way: a vector you built to be perpendicular must have dot product 0, a volume must be positive, and Green’s, Stokes’ or the divergence theorem can compute the same number by another route.',
              'Vérifier : la réponse a-t-elle les bonnes unités, le bon ordre de grandeur et le bon signe ? Testez-la autrement : un vecteur construit pour être orthogonal doit avoir un produit scalaire nul, un volume doit être positif, et les théorèmes de Green, de Stokes ou de la divergence peuvent calculer le même nombre par un autre chemin.',
              'Comprueba: ¿la respuesta tiene las unidades, el tamaño y el signo correctos? Pruébala de otra forma: un vector construido para ser perpendicular debe dar producto escalar 0, un volumen debe ser positivo, y los teoremas de Green, de Stokes o de la divergencia pueden calcular el mismo número por otro camino.',
              'تحقّق: هل للإجابة الوحدات والمقدار والإشارة الصحيحة؟ اختبرها بطريقة ثانية: المتجه الذي بنيته ليكون عموديًا يجب أن يكون ضربه القياسي صفرًا، والحجم يجب أن يكون موجبًا، ويمكن لمبرهنة غرين أو ستوكس أو التباعد أن تحسب العدد نفسه بطريق آخر.',
              'Verifica: la risposta ha unità, ordine di grandezza e segno giusti? Controllala in un secondo modo: un vettore costruito per essere perpendicolare deve avere prodotto scalare 0, un volume deve essere positivo, e i teoremi di Green, di Stokes o della divergenza possono calcolare lo stesso numero per un’altra strada.',
              'בדקו: האם לתשובה יש היחידות, הגודל והסימן הנכונים? בדקו אותה בדרך נוספת: וקטור שבניתם כך שיהיה מאונך חייב לתת מכפלה סקלרית 0, נפח חייב להיות חיובי, ומשפטי גרין, סטוקס או הדיברגנץ יכולים לחשב את אותו מספר בדרך אחרת.'),
        ],
        'after': T('Every unit adds its own roadmap for its kind of problem, an “Algebra you need” refresher and a “Try it” example with a hint. If a step from Calculus I or II feels rusty, open the Calculus I–II Toolkit above.',
                   'Chaque unité ajoute sa propre feuille de route, un rappel « L’algèbre dont vous avez besoin » et un exemple « À vous » avec un indice. Si une étape d’Analyse I ou II vous semble rouillée, ouvrez la boîte à outils d’Analyse I–II plus haut.',
                   'Cada unidad añade su propia hoja de ruta, un repaso «El álgebra que necesitas» y un ejemplo «Tu turno» con una pista. Si un paso de Cálculo I o II se te ha olvidado, abre la caja de herramientas de Cálculo I–II más arriba.',
                   'تضيف كل وحدة خريطة طريق خاصة بنوع مسائلها، ومراجعة «الجبر الذي تحتاجه»، ومثال «جرّب بنفسك» مع تلميح. وإذا شعرت أن خطوة من التفاضل والتكامل 1 أو 2 قد نُسيت، فافتح عُدّة التفاضل والتكامل 1–2 أعلاه.',
                   'Ogni unità aggiunge il proprio percorso per il suo tipo di problema, un ripasso «L’algebra che ti serve» e un esempio «Prova tu» con suggerimento. Se un passo di Analisi I o II è arrugginito, apri la cassetta degli attrezzi di Analisi I–II qui sopra.',
                   'כל יחידה מוסיפה מפת דרכים משלה לסוג הבעיות שלה, רענון «האלגברה שתצטרכו» ודוגמת «נסו בעצמכם» עם רמז. אם שלב מחשבון אינפיניטסימלי 1 או 2 נשכח, פתחו את ארגז הכלים של חשבון אינפיניטסימלי 1–2 למעלה.'),
    },
    'base_fix': [('https://oceanservice.noaa.gov/education/tutorial_currents/04currents4.html" rel="noopener">NOAA Ocean Service: Ocean currents tutorial (gyres)',
                  'https://oceanservice.noaa.gov/facts/gyre.html" rel="noopener">NOAA Ocean Service: What is a gyre?')],
    'guide': None,  # filled in after the Solving Guide PDFs are on R2 (see guide.py)
}
try:
    from .guide import GUIDE
    CFG['guide'] = GUIDE
except ImportError:
    pass

# the Calculus I master design (scripts/course_ux.py), Dec 14 2026
CFG['ux'] = __import__('ux_courses').UX['calc3']
