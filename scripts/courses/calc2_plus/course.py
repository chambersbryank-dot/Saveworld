"""Calculus II Template+ course config (Dec 13 2026). Read by scripts/tplus.py."""
import json
import os
from .common import T

_here = os.path.dirname(os.path.abspath(__file__))
_man = json.load(open(os.path.join(_here, '..', '..', '..', 'assets', 'data', 'media-manifest.json'), encoding='utf8'))

F06 = 'MIT 18.01 Single Variable Calculus (Fall 2006), MIT OpenCourseWare'
STRANG = 'MIT RES.18-005 Highlights of Calculus (Spring 2010), MIT OpenCourseWare'
SC = 'MIT 18.01SC Single Variable Calculus (Fall 2010), MIT OpenCourseWare'

FILMS = {
    'aeXp1zC6Hls': ('Lecture 30: Integration by Parts', F06, 3084, '2009-09-09'),
    'HgEqXhsIq_g': ('Lecture 29: Partial Fractions', F06, 2917, '2009-09-09'),
    'jBkXbAgMj6s': ('Lecture 24: Numerical Integration', F06, 3030, '2009-08-18'),
    'ShGBRUx2ub8': ('Lecture 22: Volumes', F06, 2997, '2009-08-18'),
    'R9a_NHXrBcg': ('Lecture 23: Work, Probability', F06, 2916, '2009-08-18'),
    'KhwQKE_tld0': ('Lecture 36: Improper Integrals', F06, 2966, '2009-09-09'),
    'PNTnmH6jsRI': ('Lecture 35: Indeterminate Forms', F06, 2923, '2009-09-09'),
    'IDo4uPyqQbQ': ('Differential Equations of Growth', STRANG, 2060, '2010-09-15'),
    '60VGKnYBpbg': ('Lecture 16: Differential Equations', F06, 2724, '2009-08-18'),
    'MK_0QHbUnIA': ('Lecture 37: Infinite Series', F06, 3012, '2009-09-09'),
    'rUis1mSzwyA': ('Ratio Test for Convergence', SC, 815, '2011-01-07'),
    'e4cURLXGjrM': ('Integral Test for Convergence', SC, 467, '2011-01-07'),
    'N4ceWhmXxcs': ("Power Series/Euler's Great Formula", STRANG, 1849, '2010-09-15'),
    'wOHrNt9ScYs': ("Lecture 38: Taylor's Series", F06, 2851, '2009-09-09'),
    'oTTo3qP0Z-I': ('Radius of Convergence', SC, 1081, '2011-01-07'),
    'TpWQlKHPyJ4': ('Lecture 31: Parametric Equations', F06, 2724, '2009-09-09'),
    'XRkgBWbWvg4': ('Lecture 32: Polar Coordinates', F06, 2962, '2009-09-09'),
}


def film_who(source):
    if 'RES.18-005' in source:
        return 'Strang, G.', 'MIT OpenCourseWare'
    if 'Fall 2006' in source:
        return 'Jerison, D.', 'MIT OpenCourseWare'
    return 'MIT OpenCourseWare', 'YouTube'


OCW_SC = 'https://ocw.mit.edu/courses/18-01sc-single-variable-calculus-fall-2010/'
P = OCW_SC + 'pages/'
CC = 'ccncsa'
WEB = {
    'https://www.desmos.com/calculator': ('Desmos Studio', 'n.d.', 'Desmos graphing calculator', '[Web application]', ''),
    'https://www.geogebra.org/calculator': ('GeoGebra', 'n.d.', 'GeoGebra calculator suite', '[Web application]', ''),
    OCW_SC: ('MIT OpenCourseWare', '2010', '18.01SC Single variable calculus (Fall 2010)', '[Course materials]', CC),
    'https://ocw.mit.edu/courses/18-02sc-multivariable-calculus-fall-2010/': ('MIT OpenCourseWare', '2010', '18.02SC Multivariable calculus (Fall 2010)', '[Course materials]', CC),
    'https://ocw.mit.edu/courses/res-18-005-highlights-of-calculus-spring-2010/': ('Strang, G.', '2010', 'RES.18-005 Highlights of calculus (Spring 2010)', '[Course materials]. MIT OpenCourseWare', CC),
    P + 'unit-4-techniques-of-integration/part-a-trigonometric-powers-trigonometric-substitution-and-completing-the-square/': ('MIT OpenCourseWare', '2010', '18.01SC Unit 4, Part A: Trigonometric powers, trigonometric substitution and completing the square', '[Course materials]', CC),
    P + 'unit-4-techniques-of-integration/part-b-partial-fractions-integration-by-parts-arc-length-and-surface-area/': ('MIT OpenCourseWare', '2010', '18.01SC Unit 4, Part B: Partial fractions, integration by parts, arc length, and surface area', '[Course materials]', CC),
    P + 'unit-3-the-definite-integral-and-its-applications/part-b-second-fundamental-theorem-areas-volumes/': ('MIT OpenCourseWare', '2010', '18.01SC Unit 3, Part B: Second fundamental theorem, areas, volumes', '[Course materials]', CC),
    P + 'unit-5-exploring-the-infinite/part-a-lhospitals-rule-and-improper-integrals/': ('MIT OpenCourseWare', '2010', "18.01SC Unit 5, Part A: L'Hospital's rule and improper integrals", '[Course materials]', CC),
    P + 'unit-2-applications-of-differentiation/part-c-mean-value-theorem-antiderivatives-and-differential-equations/': ('MIT OpenCourseWare', '2010', '18.01SC Unit 2, Part C: Mean value theorem, antiderivatives and differential equations', '[Course materials]', CC),
    P + 'unit-5-exploring-the-infinite/': ('MIT OpenCourseWare', '2010', '18.01SC Unit 5: Exploring the infinite', '[Course materials]', CC),
    P + 'unit-5-exploring-the-infinite/part-b-taylor-series/': ('MIT OpenCourseWare', '2010', '18.01SC Unit 5, Part B: Taylor series', '[Course materials]', CC),
    P + 'unit-4-techniques-of-integration/part-c-parametric-equations-and-polar-coordinates/': ('MIT OpenCourseWare', '2010', '18.01SC Unit 4, Part C: Parametric equations and polar coordinates', '[Course materials]', CC),
    'https://gml.noaa.gov/ccgg/trends/': ('NOAA Global Monitoring Laboratory', 'n.d.', 'Trends in atmospheric carbon dioxide', '', ''),
    'https://nssdc.gsfc.nasa.gov/planetary/factsheet/earthfact.html': ('NASA Space Science Data Coordinated Archive', 'n.d.', 'Earth fact sheet', '', ''),
    'https://www.fisheries.noaa.gov/topic/population-assessments': ('NOAA Fisheries', 'n.d.', 'Population assessments', '', ''),
    'https://swot.jpl.nasa.gov/': ('NASA Jet Propulsion Laboratory', 'n.d.', 'SWOT: Surface Water and Ocean Topography', '', ''),
    'https://phet.colorado.edu/en/simulations/keplers-laws': ('PhET Interactive Simulations, University of Colorado Boulder', 'n.d.', "Kepler's laws", '[Interactive simulation]', ''),
    'https://phet.colorado.edu/en/simulations/pendulum-lab': ('PhET Interactive Simulations, University of Colorado Boulder', 'n.d.', 'Pendulum lab', '[Interactive simulation]', ''),
}

V2 = {'1.3': 'The Fundamental Theorem of Calculus', '1.5': 'Substitution', '1.6': 'Integrals Involving Exponential and Logarithmic Functions',
      '2.1': 'Areas between Curves', '2.2': 'Determining Volumes by Slicing', '2.3': 'Volumes of Revolution: Cylindrical Shells',
      '2.4': 'Arc Length of a Curve and Surface Area', '2.5': 'Physical Applications', '2.6': 'Moments and Centers of Mass',
      '3.1': 'Integration by Parts', '3.2': 'Trigonometric Integrals', '3.3': 'Trigonometric Substitution', '3.4': 'Partial Fractions',
      '3.5': 'Other Strategies for Integration', '3.6': 'Numerical Integration', '3.7': 'Improper Integrals',
      '4.1': 'Basics of Differential Equations', '4.2': 'Direction Fields and Numerical Methods', '4.3': 'Separable Equations',
      '4.4': 'The Logistic Equation', '4.5': 'First-Order Linear Equations',
      '5.1': 'Sequences', '5.2': 'Infinite Series', '5.3': 'The Divergence and Integral Tests', '5.4': 'Comparison Tests',
      '5.5': 'Alternating Series', '5.6': 'Ratio and Root Tests',
      '6.1': 'Power Series and Functions', '6.2': 'Properties of Power Series', '6.3': 'Taylor and Maclaurin Series', '6.4': 'Working with Taylor Series',
      '7.1': 'Parametric Equations', '7.2': 'Calculus of Parametric Curves', '7.3': 'Polar Coordinates',
      '7.4': 'Area and Arc Length in Polar Coordinates', '7.5': 'Conic Sections'}

CFG = {
    'page': 'Calculus_II.html',
    'base': os.environ.get('TPLUS_BASE', 'origin/main'),
    'units': 7,
    'book': {'name': 'OpenStax Calculus Volume 2', 'short': 'OpenStax Calculus 2',
             'pages': 'https://openstax.org/books/calculus-volume-2/pages/', 'details': 'https://openstax.org/details/books/calculus-volume-2',
             'title': 'Calculus volume 2', 'authors': 'Strang, G., Herman, E., et al.', 'yr': '2016', 'secs': V2,
             'slug': {'4.5': '4-5-first-order-linear-equations'}},
    'other_books': {
        'c1': {'short': 'OpenStax Calculus 1', 'pages': 'https://openstax.org/books/calculus-volume-1/pages/',
               'details': 'https://openstax.org/details/books/calculus-volume-1', 'title': 'Calculus volume 1',
               'authors': 'Strang, G., Herman, E., et al.', 'yr': '2016',
               'secs': {'1.5': 'Exponential and Logarithmic Functions', '3.3': 'Differentiation Rules', '3.6': 'The Chain Rule',
                        '4.6': 'Limits at Infinity and Asymptotes', '4.8': 'L’Hôpital’s Rule', '4.10': 'Antiderivatives'},
               'slug': {'4.8': '4-8-lhopitals-rule'}},
        'p2e': {'short': 'OpenStax Precalculus 2e', 'pages': 'https://openstax.org/books/precalculus-2e/pages/',
                'details': 'https://openstax.org/details/books/precalculus-2e', 'title': 'Precalculus 2e',
                'authors': 'Abramson, J., et al.', 'yr': '2021',
                'secs': {'3.5': 'Dividing Polynomials', '7.3': 'Double-Angle, Half-Angle, and Reduction Formulas'}},
        'up1': {'short': 'OpenStax University Physics 1', 'pages': 'https://openstax.org/books/university-physics-volume-1/pages/',
                'details': 'https://openstax.org/details/books/university-physics-volume-1', 'title': 'University physics volume 1',
                'authors': 'Ling, S. J., Sanny, J., Moebs, W., et al.', 'yr': '2016', 'secs': {'15.4': 'Pendulums', '13.5': 'Kepler’s Laws of Planetary Motion'},
                'slug': {'13.5': '13-5-keplers-laws-of-planetary-motion'}},
    },
    'films': FILMS,
    'film_who': film_who,
    'posters': {fid: _man[f'courses/posters/{fid}.webp']['url'] for fid in FILMS if f'courses/posters/{fid}.webp' in _man},
    'web': WEB,
    'and': T(' and ', ' et ', ' y ', ' و', ' e ', ' ו'),
    'refresh': T('Need a refresher? Review {links} in the Calculus I Toolkit below.',
                 'Besoin d’un rappel ? Révisez {links} dans la boîte à outils d’Analyse I ci-dessous.',
                 '¿Necesitas un repaso? Revisa {links} en la caja de herramientas de Cálculo I más abajo.',
                 'تحتاج إلى مراجعة؟ راجع {links} في عُدّة التفاضل والتكامل 1 أدناه.',
                 'Ti serve un ripasso? Rivedi {links} nella cassetta degli attrezzi di Analisi I qui sotto.',
                 'צריכים רענון? חזרו על {links} בארגז הכלים של חשבון אינפיניטסימלי 1 למטה.'),
    'toolkit': {
        'id': 'calc1-toolkit',
        'title': T('Calculus I Toolkit', 'Boîte à outils d’Analyse I', 'Caja de herramientas de Cálculo I', 'عُدّة التفاضل والتكامل 1', 'Cassetta degli attrezzi di Analisi I', 'ארגז הכלים של חשבון אינפיניטסימלי 1'),
        'intro': T('Short refreshers on the Calculus I and algebra skills that Calculus II uses every week, with worked examples and practice you can check on this page. They add to the textbooks and do not replace them: each panel ends with the matching OpenStax section.',
                   'De courts rappels sur les savoir-faire d’Analyse I et d’algèbre que l’Analyse II utilise chaque semaine, avec des exemples corrigés et des exercices vérifiables sur cette page. Ils complètent les manuels sans les remplacer : chaque panneau se termine par la section OpenStax correspondante.',
                   'Repasos breves de las destrezas de Cálculo I y de álgebra que Cálculo II usa cada semana, con ejemplos resueltos y práctica que puedes comprobar en esta página. Complementan los libros de texto, no los sustituyen: cada panel termina con la sección de OpenStax correspondiente.',
                   'مراجعات قصيرة لمهارات التفاضل والتكامل 1 والجبر التي يستخدمها التفاضل والتكامل 2 كل أسبوع، مع أمثلة محلولة وتمارين يمكنك التحقق منها في هذه الصفحة. وهي تكمّل الكتب المقررة ولا تحلّ محلها: تنتهي كل لوحة بالقسم المقابل من OpenStax.',
                   'Brevi ripassi delle abilità di Analisi I e di algebra che Analisi II usa ogni settimana, con esempi svolti ed esercizi che puoi verificare in questa pagina. Integrano i libri di testo senza sostituirli: ogni pannello termina con la sezione OpenStax corrispondente.',
                   'רענונים קצרים של המיומנויות מחשבון אינפיניטסימלי 1 ומאלגברה שחשבון אינפיניטסימלי 2 משתמש בהן בכל שבוע, עם דוגמאות פתורות ותרגול שאפשר לבדוק בעמוד הזה. הם משלימים את ספרי הלימוד ואינם מחליפים אותם: כל לוח מסתיים בסעיף המתאים ב־OpenStax.'),
    },
    'gloss_add': [
        (T('Integral test', 'Critère de l’intégrale', 'Criterio de la integral', 'اختبار التكامل', 'Criterio dell’integrale', 'מבחן האינטגרל'),
         T('If f is positive, continuous and decreasing, Σ f(n) and ∫₁^∞ f(x) dx converge or diverge together.', 'Si f est positive, continue et décroissante, Σ f(n) et ∫₁^∞ f(x) dx convergent ou divergent ensemble.', 'Si f es positiva, continua y decreciente, Σ f(n) y ∫₁^∞ f(x) dx convergen o divergen juntas.', 'إذا كانت f موجبة ومتصلة ومتناقصة، فإن Σ f(n) و∫₁^∞ f(x) dx تتقاربان معًا أو تتباعدان معًا.', 'Se f è positiva, continua e decrescente, Σ f(n) e ∫₁^∞ f(x) dx convergono o divergono insieme.', 'אם f חיובית, רציפה ויורדת, Σ f(n) ו־∫₁^∞ f(x) dx מתכנסים או מתבדרים יחד.')),
        (T('Ratio test', 'Critère de d’Alembert', 'Criterio del cociente', 'اختبار النسبة', 'Criterio del rapporto', 'מבחן המנה'),
         T('If lim |aₙ₊₁/aₙ| = L, the series converges absolutely when L < 1 and diverges when L > 1; L = 1 decides nothing.', 'Si lim |aₙ₊₁/aₙ| = L, la série converge absolument si L < 1 et diverge si L > 1 ; L = 1 ne permet pas de conclure.', 'Si lim |aₙ₊₁/aₙ| = L, la serie converge absolutamente si L < 1 y diverge si L > 1; L = 1 no decide nada.', 'إذا كانت lim |aₙ₊₁/aₙ| = L، فالمتسلسلة تتقارب تقاربًا مطلقًا عندما L < 1 وتتباعد عندما L > 1، أما L = 1 فلا يحسم شيئًا.', 'Se lim |aₙ₊₁/aₙ| = L, la serie converge assolutamente se L < 1 e diverge se L > 1; L = 1 non decide nulla.', 'אם lim |aₙ₊₁/aₙ| = L, הטור מתכנס בהחלט כש־L < 1 ומתבדר כש־L > 1; L = 1 אינו מכריע.')),
        (T('Trigonometric substitution', 'Substitution trigonométrique', 'Sustitución trigonométrica', 'التعويض المثلثي', 'Sostituzione trigonometrica', 'הצבה טריגונומטרית'),
         T('Set x = a sin θ, a tan θ or a sec θ to remove √(a² − x²), √(a² + x²) or √(x² − a²).', 'Posez x = a sin θ, a tan θ ou a sec θ pour éliminer √(a² − x²), √(a² + x²) ou √(x² − a²).', 'Toma x = a sin θ, a tan θ o a sec θ para eliminar √(a² − x²), √(a² + x²) o √(x² − a²).', 'ضع x = a sin θ أو a tan θ أو a sec θ للتخلص من √(a² − x²) أو √(a² + x²) أو √(x² − a²).', 'Poni x = a sin θ, a tan θ o a sec θ per eliminare √(a² − x²), √(a² + x²) o √(x² − a²).', 'הציבו x = a sin θ,‏ a tan θ או a sec θ כדי לסלק את √(a² − x²),‏ √(a² + x²) או √(x² − a²).')),
        (T('Direction field', 'Champ de directions', 'Campo de direcciones', 'حقل الاتجاهات', 'Campo di direzioni', 'שדה כיוונים'),
         T('Short slope marks drawn from y′ = f(x, y) that show the shape of the solutions.', 'Petits traits de pente tracés à partir de y′ = f(x, y) qui montrent l’allure des solutions.', 'Pequeños trazos de pendiente dibujados a partir de y′ = f(x, y) que muestran la forma de las soluciones.', 'مقاطع ميل قصيرة مرسومة من y′ = f(x, y) تُظهر شكل الحلول.', 'Brevi tratti di pendenza disegnati da y′ = f(x, y) che mostrano l’andamento delle soluzioni.', 'סימוני שיפוע קצרים שמשורטטים מתוך y′ = f(x, y) ומראים את צורת הפתרונות.')),
    ],
    'how': {
        'lead': T('Every Calculus II problem can be worked with the same six steps. Use them in order, every time: they keep the algebra honest and catch most mistakes before they reach your answer.',
                  'Chaque problème d’Analyse II se traite avec les mêmes six étapes. Suivez-les dans l’ordre, à chaque fois : elles gardent l’algèbre rigoureuse et attrapent la plupart des erreurs avant qu’elles n’atteignent votre réponse.',
                  'Todo problema de Cálculo II se puede resolver con los mismos seis pasos. Úsalos en orden, siempre: mantienen el álgebra en orden y atrapan la mayoría de los errores antes de que lleguen a tu respuesta.',
                  'يمكن حل كل مسألة في التفاضل والتكامل 2 بالخطوات الست نفسها. اتبعها بالترتيب في كل مرة: فهي تحفظ دقة الجبر وتكشف معظم الأخطاء قبل أن تصل إلى إجابتك.',
                  'Ogni problema di Analisi II si risolve con gli stessi sei passi. Usali in ordine, ogni volta: mantengono l’algebra corretta e intercettano la maggior parte degli errori prima che arrivino alla risposta.',
                  'כל בעיה בחשבון אינפיניטסימלי 2 אפשר לפתור באותם שישה שלבים. השתמשו בהם לפי הסדר, בכל פעם: הם שומרים על אלגברה נקייה ותופסים את רוב הטעויות לפני שהן מגיעות לתשובה.'),
        'steps': [
            T('Read and sketch: say what the problem asks in your own words, then draw the region, solid, curve or first few terms.',
              'Lire et schématiser : reformulez la question avec vos mots, puis dessinez la région, le solide, la courbe ou les premiers termes.',
              'Lee y dibuja: di con tus palabras qué pide el problema y dibuja la región, el sólido, la curva o los primeros términos.',
              'اقرأ وارسم: صُغ المطلوب بكلماتك، ثم ارسم المنطقة أو المجسم أو المنحنى أو الحدود الأولى.',
              'Leggi e disegna: riformula la domanda con parole tue, poi disegna la regione, il solido, la curva o i primi termini.',
              'קראו ושרטטו: נסחו במילים שלכם מה נשאל, ואז שרטטו את התחום, הגוף, העקומה או האיברים הראשונים.'),
            T('Name: list what you know and what you want, with units where there are any (for example, W = ? J).',
              'Nommer : listez ce que vous savez et ce que vous cherchez, avec les unités s’il y en a (par exemple W = ? J).',
              'Nombra: anota lo que sabes y lo que buscas, con unidades si las hay (por ejemplo, W = ? J).',
              'سمِّ: اكتب ما تعرفه وما تريده، مع الوحدات إن وُجدت (مثلًا W = ? J).',
              'Nomina: elenca ciò che sai e ciò che cerchi, con le unità se ci sono (per esempio W = ? J).',
              'שיום: רשמו מה ידוע ומה מבוקש, עם יחידות אם יש (למשל W = ? J).'),
            T('Choose the tool: an integration technique, a volume or work integral, a convergence test, a differential-equation method, a series or a polar formula. Each unit’s roadmap lists the steps that come next.',
              'Choisir l’outil : une technique d’intégration, une intégrale de volume ou de travail, un critère de convergence, une méthode pour les équations différentielles, une série ou une formule polaire. La feuille de route de chaque unité donne la suite.',
              'Elige la herramienta: una técnica de integración, una integral de volumen o de trabajo, un criterio de convergencia, un método para ecuaciones diferenciales, una serie o una fórmula polar. La hoja de ruta de cada unidad da los pasos siguientes.',
              'اختر الأداة: تقنية تكامل، أو تكامل حجم أو شغل، أو اختبار تقارب، أو طريقة لحل معادلة تفاضلية، أو متسلسلة، أو صيغة قطبية. تذكر خريطة الطريق في كل وحدة الخطوات التالية.',
              'Scegli lo strumento: una tecnica di integrazione, un integrale di volume o di lavoro, un criterio di convergenza, un metodo per le equazioni differenziali, una serie o una formula polare. Il percorso di ogni unità indica i passi successivi.',
              'בחרו כלי: שיטת אינטגרציה, אינטגרל של נפח או עבודה, מבחן התכנסות, שיטה למשוואה דיפרנציאלית, טור או נוסחה קוטבית. מפת הדרכים של כל יחידה מפרטת את השלבים הבאים.'),
            T('Do the algebra first: simplify, factor, split into partial fractions or use an identity before you integrate or put in numbers.',
              'Faire l’algèbre d’abord : simplifiez, factorisez, décomposez en éléments simples ou utilisez une identité avant d’intégrer ou de remplacer par des nombres.',
              'Haz primero el álgebra: simplifica, factoriza, descompón en fracciones parciales o usa una identidad antes de integrar o de poner números.',
              'أنجز الجبر أولًا: بسّط أو حلّل أو جزّئ إلى كسور جزئية أو استخدم متطابقة قبل أن تُكامل أو تعوّض بالأرقام.',
              'Fai prima l’algebra: semplifica, fattorizza, scomponi in fratti semplici o usa un’identità prima di integrare o di inserire i numeri.',
              'עשו קודם את האלגברה: פשטו, פרקו לגורמים, פרקו לשברים חלקיים או השתמשו בזהות לפני שמבצעים אינטגרציה או מציבים מספרים.'),
            T('Compute carefully, one line at a time, and keep exact values such as π, e or ln 2 until the last line.',
              'Calculez soigneusement, une ligne à la fois, et gardez les valeurs exactes comme π, e ou ln 2 jusqu’à la dernière ligne.',
              'Calcula con cuidado, una línea a la vez, y conserva valores exactos como π, e o ln 2 hasta la última línea.',
              'احسب بعناية سطرًا بعد سطر، واحتفظ بالقيم الدقيقة مثل π وe وln 2 حتى السطر الأخير.',
              'Calcola con cura, una riga alla volta, e tieni i valori esatti come π, e o ln 2 fino all’ultima riga.',
              'חשבו בזהירות, שורה אחר שורה, ושמרו ערכים מדויקים כמו π, e או ln 2 עד השורה האחרונה.'),
            T('Check: does the answer have the right units, size and sign? Test it a second way: differentiate your antiderivative, compare with a numerical estimate, or add a few terms of the series.',
              'Vérifier : la réponse a-t-elle les bonnes unités, le bon ordre de grandeur et le bon signe ? Testez-la autrement : dérivez votre primitive, comparez avec une estimation numérique ou additionnez quelques termes de la série.',
              'Comprueba: ¿la respuesta tiene las unidades, el tamaño y el signo correctos? Pruébala de otra forma: deriva tu antiderivada, compárala con una estimación numérica o suma algunos términos de la serie.',
              'تحقّق: هل للإجابة الوحدات والمقدار والإشارة الصحيحة؟ اختبرها بطريقة ثانية: اشتق الدالة الأصلية التي وجدتها، أو قارن بتقدير عددي، أو اجمع بضعة حدود من المتسلسلة.',
              'Verifica: la risposta ha unità, ordine di grandezza e segno giusti? Controllala in un secondo modo: deriva la primitiva, confrontala con una stima numerica o somma qualche termine della serie.',
              'בדקו: האם לתשובה יש היחידות, הגודל והסימן הנכונים? בדקו אותה בדרך נוספת: גזרו את הפונקציה הקדומה, השוו להערכה מספרית או חברו כמה איברים של הטור.'),
        ],
        'after': T('Every unit adds its own roadmap for its kind of problem, an “Algebra you need” refresher and a “Try it” example with a hint. If a step from Calculus I feels rusty, open the Calculus I Toolkit above.',
                   'Chaque unité ajoute sa propre feuille de route, un rappel « L’algèbre dont vous avez besoin » et un exemple « À vous » avec un indice. Si une étape d’Analyse I vous semble rouillée, ouvrez la boîte à outils d’Analyse I plus haut.',
                   'Cada unidad añade su propia hoja de ruta, un repaso «El álgebra que necesitas» y un ejemplo «Tu turno» con una pista. Si un paso de Cálculo I se te ha olvidado, abre la caja de herramientas de Cálculo I más arriba.',
                   'تضيف كل وحدة خريطة طريق خاصة بنوع مسائلها، ومراجعة «الجبر الذي تحتاجه»، ومثال «جرّب بنفسك» مع تلميح. وإذا شعرت أن خطوة من التفاضل والتكامل 1 قد نُسيت، فافتح عُدّة التفاضل والتكامل 1 أعلاه.',
                   'Ogni unità aggiunge il proprio percorso per il suo tipo di problema, un ripasso «L’algebra che ti serve» e un esempio «Prova tu» con suggerimento. Se un passo di Analisi I è arrugginito, apri la cassetta degli attrezzi di Analisi I qui sopra.',
                   'כל יחידה מוסיפה מפת דרכים משלה לסוג הבעיות שלה, רענון «האלגברה שתצטרכו» ודוגמת «נסו בעצמכם» עם רמז. אם שלב מחשבון אינפיניטסימלי 1 נשכח, פתחו את ארגז הכלים של חשבון אינפיניטסימלי 1 למעלה.'),
    },
    'guide': None,  # filled in after the Solving Guide PDFs are on R2 (see guide.py)
}
try:
    from .guide import GUIDE
    CFG['guide'] = GUIDE
except ImportError:
    pass

# the Calculus I master design (scripts/course_ux.py), Dec 14 2026
CFG['ux'] = __import__('ux_courses').UX['calc2']
