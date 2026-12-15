"""Engineering Graphics & CAD Template+ course config (Dec 13 2026). Read by scripts/tplus.py.

There is no OpenStax text for this course, so the course "book" is the set of free sources the page already points to
(kind 'notes': one URL per section, cited from WEB): the NPTEL IIT Delhi course Engineering Graphics and Design, the
Onshape and FreeCAD learning pages, the ISO 286-1 page, the NIST additive manufacturing page and the EPA materials page.
The toolkit refreshers cite OpenStax University Physics Volume 1, Precalculus 2e, Algebra and Trigonometry 2e and Prealgebra 2e.
"""
import json
import os
from calc2_plus.course import CFG as _C2
from .common import T
from .films import FILMS, film_who

_here = os.path.dirname(os.path.abspath(__file__))
_man = json.load(open(os.path.join(_here, '..', '..', '..', 'assets', 'data', 'media-manifest.json'), encoding='utf8'))


def _meta(iit, short):
    return dict(
        lic='CC BY-NC-SA', lic_url='https://creativecommons.org/licenses/by-nc-sa/4.0/', terms_url='https://nptel.ac.in/aboutus',
        terms=T('About NPTEL', 'À propos de NPTEL', 'Acerca de NPTEL', 'نبذة عن NPTEL', 'Informazioni su NPTEL', 'אודות NPTEL'),
        vidnote=T(f'Linked for free study only; Saving Planets is not affiliated with or endorsed by NPTEL or {short}.',
                  f'Lien proposé pour l’étude gratuite uniquement ; Saving Planets n’est ni affilié à NPTEL ni à {short}, ni approuvé par eux.',
                  f'Enlazado solo para estudio gratuito; Saving Planets no está afiliado a NPTEL ni a {short} ni cuenta con su respaldo.',
                  f'الرابط للدراسة المجانية فقط؛ Saving Planets غير تابعة لـ NPTEL ولا لـ {short} ولا تحظى بتزكيتهما.',
                  f'Collegato solo per lo studio gratuito; Saving Planets non è affiliata a NPTEL né a {short}, né approvata da essi.',
                  f'מקושר ללימוד חינמי בלבד; Saving Planets אינה קשורה ל־NPTEL או ל־{short} ואינה מאושרת על ידם.'))


FILM_META = {'IIT Delhi': _meta('Delhi', 'IIT Delhi'), 'IIT Guwahati': _meta('Guwahati', 'IIT Guwahati')}

CC = 'ccncsa'
EGD = 'https://nptel.ac.in/courses/112102304'
AMT = 'https://nptel.ac.in/courses/112103306'
SDS = 'https://nptel.ac.in/courses/107103081'
M007 = 'https://ocw.mit.edu/courses/2-007-design-and-manufacturing-i-spring-2009/'
M00B = 'https://ocw.mit.edu/courses/2-00b-toy-product-design-spring-2008/'
ONS = 'https://learn.onshape.com/'
FCW = 'https://wiki.freecad.org/Getting_started'
ASME = 'https://www.asme.org/codes-standards/find-codes-standards/y14-5-dimensioning-tolerancing'
ISO = 'https://www.iso.org/standard/45975.html'
NIST_AM = 'https://www.nist.gov/additive-manufacturing'
NIST_MBE = 'https://www.nist.gov/el/systems-integration-division-73400/mbe-pmi-validation-and-conformance-testing'
EPA_SMM = 'https://www.epa.gov/smm/sustainable-materials-management-basics'
EPA_PL = 'https://www.epa.gov/facts-and-figures-about-materials-waste-and-recycling/plastics-material-specific-data'
EPA_GHG = 'https://www.epa.gov/greenvehicles/greenhouse-gas-emissions-typical-passenger-vehicle'
DOE = 'https://www.energy.gov/cmei/vehicles/materials-technologies'

# the course "book": the free course pages each unit builds on, every page opened and checked Dec 13 2026
NOTES = {
    'NPTEL EGD': ('NPTEL Engineering Graphics and Design (IIT Delhi): course page', EGD),
    'ISO 286-1': ('ISO 286-1:2010, ISO code system for tolerances on linear sizes', ISO),
    'Onshape': ('Onshape Learning Center', ONS),
    'FreeCAD': ('FreeCAD wiki: Getting started', FCW),
    'NIST AM': ('NIST: Additive manufacturing', NIST_AM),
    'EPA SMM': ('EPA: Sustainable materials management basics', EPA_SMM),
}

WEB = {
    EGD: ('NPTEL, IIT Delhi', 'n.d.', 'Engineering graphics and design', '[Video course]', ''),
    AMT: ('NPTEL, IIT Guwahati', 'n.d.', 'Fundamentals of additive manufacturing technologies', '[Video course]', ''),
    SDS: ('NPTEL, IIT Guwahati', 'n.d.', 'System design for sustainability', '[Video course]', ''),
    M007: ('MIT OpenCourseWare', '2009', '2.007 Design and manufacturing I (Spring 2009)', '[Course materials]', CC),
    M00B: ('MIT OpenCourseWare', '2008', '2.00B Toy product design (Spring 2008)', '[Course materials]', CC),
    ONS: ('Onshape', 'n.d.', 'Onshape learning center', '', ''),
    'https://www.onshape.com/en/products/free': ('Onshape', 'n.d.', 'Onshape free plan', '', ''),
    FCW: ('FreeCAD', 'n.d.', 'Getting started', '[Documentation wiki]', ''),
    'https://www.freecad.org/': ('FreeCAD', 'n.d.', 'FreeCAD', '[Software]', ''),
    ASME: ('American Society of Mechanical Engineers', 'n.d.', 'Dimensioning and tolerancing', '[Standards information page]', ''),
    ISO: ('International Organization for Standardization', '2010', 'ISO 286-1:2010 Geometrical product specifications (GPS): ISO code system for tolerances on linear sizes: Part 1: Basis of tolerances, deviations and fits', '[Standards information page]', ''),
    NIST_MBE: ('National Institute of Standards and Technology', 'n.d.', 'MBE PMI validation and conformance testing project', '', ''),
    NIST_AM: ('National Institute of Standards and Technology', 'n.d.', 'Additive manufacturing', '', ''),
    EPA_SMM: ('U.S. Environmental Protection Agency', 'n.d.', 'Sustainable materials management basics', '', ''),
    EPA_PL: ('U.S. Environmental Protection Agency', 'n.d.', 'Plastics: Material-specific data', '', ''),
    EPA_GHG: ('U.S. Environmental Protection Agency', 'n.d.', 'Greenhouse gas emissions from a typical passenger vehicle', '', ''),
    DOE: ('U.S. Department of Energy', 'n.d.', 'Materials technologies', '', ''),
}

_ob = _C2['other_books']

CFG = {
    'page': 'Engineering_Graphics_CAD.html',
    'base': os.environ.get('TPLUS_BASE', 'origin/main'),
    'units': 9,
    'book': {'kind': 'notes', 'name': 'free course pages', 'short': 'Free course pages', 'secs': NOTES},
    'other_books': {
        'up1': {**_ob['up1'], 'secs': {'1.3': 'Unit Conversion', '1.4': 'Dimensional Analysis'}, 'slug': {}},
        'p2e': {**_ob['p2e'], 'secs': {'5.1': 'Angles', '5.4': 'Right Triangle Trigonometry'}, 'slug': {}},
        'a2e': {'short': 'OpenStax Algebra and Trigonometry 2e', 'pages': 'https://openstax.org/books/algebra-and-trigonometry-2e/pages/',
                'details': 'https://openstax.org/details/books/algebra-and-trigonometry-2e', 'title': 'Algebra and trigonometry 2e',
                'authors': 'Abramson, J., et al.', 'yr': '2021',
                'secs': {'2.1': 'The Rectangular Coordinate Systems and Graphs', '2.2': 'Linear Equations in One Variable', '2.7': 'Linear Inequalities and Absolute Value Inequalities'}},
        'pre': {'short': 'OpenStax Prealgebra 2e', 'pages': 'https://openstax.org/books/prealgebra-2e/pages/',
                'details': 'https://openstax.org/details/books/prealgebra-2e', 'title': 'Prealgebra 2e',
                'authors': 'Marecek, L., Anthony-Smith, M., & Mathis, A. H.', 'yr': '2020',
                'secs': {'6.2': 'Solve General Applications of Percent', '6.5': 'Solve Proportions and their Applications', '9.6': 'Solve Geometry Applications: Volume and Surface Area'}},
    },
    'films': FILMS,
    'film_who': film_who,
    'film_meta': FILM_META,
    'posters': {fid: _man[f'courses/posters/{fid}.webp']['url'] for fid in FILMS if f'courses/posters/{fid}.webp' in _man},
    'web': WEB,
    'and': _C2['and'],
    'refresh': T('Need a refresher? Review {links} in the Drawing and CAD Toolkit below.',
                 'Besoin d’un rappel ? Révisez {links} dans la boîte à outils de dessin et de CAO ci-dessous.',
                 '¿Necesitas un repaso? Revisa {links} en la caja de herramientas de dibujo y CAD más abajo.',
                 'تحتاج إلى مراجعة؟ راجع {links} في عُدّة الرسم والتصميم بمساعدة الحاسوب أدناه.',
                 'Ti serve un ripasso? Rivedi {links} nella cassetta degli attrezzi di disegno e CAD qui sotto.',
                 'צריכים רענון? חזרו על {links} בארגז הכלים של שרטוט ו־CAD למטה.'),
    'toolkit': {
        'id': 'cad-toolkit',
        'title': T('Drawing and CAD Toolkit', 'Boîte à outils de dessin et de CAO', 'Caja de herramientas de dibujo y CAD', 'عُدّة الرسم والتصميم بمساعدة الحاسوب', 'Cassetta degli attrezzi di disegno e CAD', 'ארגז הכלים של שרטוט ו־CAD'),
        'intro': T('Short refreshers on the units, ratios, angles, areas, volumes, percentages and tolerance arithmetic that drawings and CAD models use every week, with worked examples and practice you can check on this page. They add to the free course pages and textbooks and do not replace them.',
                   'De courts rappels sur les unités, les rapports, les angles, les aires, les volumes, les pourcentages et le calcul des tolérances que les dessins et les modèles CAO utilisent chaque semaine, avec des exemples corrigés et des exercices vérifiables sur cette page. Ils complètent les pages de cours gratuites et les manuels sans les remplacer.',
                   'Repasos breves de unidades, razones, ángulos, áreas, volúmenes, porcentajes y aritmética de tolerancias que los dibujos y los modelos CAD usan cada semana, con ejemplos resueltos y práctica que puedes comprobar en esta página. Complementan las páginas de curso gratuitas y los libros, no los sustituyen.',
                   'مراجعات قصيرة للوحدات والنِّسَب والزوايا والمساحات والحجوم والنسب المئوية وحساب السماحيات التي تستخدمها الرسومات ونماذج CAD كل أسبوع، مع أمثلة محلولة وتمارين يمكنك التحقق منها في هذه الصفحة. وهي تُكمل صفحات المقرر المجانية والكتب ولا تحلّ محلها.',
                   'Brevi ripassi di unità, rapporti, angoli, aree, volumi, percentuali e aritmetica delle tolleranze che disegni e modelli CAD usano ogni settimana, con esempi svolti ed esercizi verificabili in questa pagina. Integrano le pagine di corso gratuite e i libri senza sostituirli.',
                   'רענונים קצרים ביחידות, ביחסים, בזוויות, בשטחים, בנפחים, באחוזים ובחשבון סבולות שתרשימים ומודלי CAD משתמשים בהם בכל שבוע, עם דוגמאות פתורות ותרגול שאפשר לבדוק בעמוד הזה. הם מוסיפים על דפי הקורס החינמיים ועל הספרים ואינם מחליפים אותם.'),
    },
    'how': {
        'lead': T('Every drawing and CAD calculation can be worked with the same six steps. Use them in order, every time.',
                  'Chaque calcul de dessin ou de CAO se traite avec les mêmes six étapes. Suivez-les dans l’ordre, à chaque fois.',
                  'Todo cálculo de dibujo y de CAD se puede resolver con los mismos seis pasos. Úsalos en orden, siempre.',
                  'يمكن إجراء كل حساب في الرسم والتصميم بمساعدة الحاسوب بالخطوات الست نفسها. اتبعها بالترتيب في كل مرة.',
                  'Ogni calcolo di disegno e di CAD si risolve con gli stessi sei passi. Usali in ordine, ogni volta.',
                  'כל חישוב בשרטוט וב־CAD אפשר לבצע באותם שישה שלבים. השתמשו בהם לפי הסדר, בכל פעם.'),
        'steps': [
            T('Read and sketch: say what is asked, sketch the part or the views, and mark the dimensions you are given.',
              'Lire et schématiser : dites ce qui est demandé, esquissez la pièce ou les vues, et marquez les cotes données.',
              'Lee y dibuja: di qué se pide, haz un croquis de la pieza o de las vistas y marca las cotas dadas.',
              'اقرأ وارسم: حدّد المطلوب، وارسم مخططًا للقطعة أو للمساقط، وعيّن الأبعاد المعطاة.',
              'Leggi e disegna: di’ che cosa si chiede, fai uno schizzo del pezzo o delle viste e segna le quote date.',
              'קראו ושרטטו: אמרו מה נשאל, שרטטו סקיצה של החלק או של ההטלות, וסמנו את המידות הנתונות.'),
            T('List what you know and what you want, with units. Convert everything to one unit (millimetres) before you calculate.',
              'Listez les données et l’inconnue, avec leurs unités. Convertissez tout dans une seule unité (millimètres) avant de calculer.',
              'Anota lo que sabes y lo que buscas, con unidades. Convierte todo a una sola unidad (milímetros) antes de calcular.',
              'اكتب المعطيات والمطلوب مع وحداتها. وحوّل كل شيء إلى وحدة واحدة (الميلّيمتر) قبل الحساب.',
              'Elenca dati e incognite, con le unità. Converti tutto in una sola unità (millimetri) prima di calcolare.',
              'רשמו מה ידוע ומה מבוקש, עם יחידות. המירו הכול ליחידה אחת (מילימטרים) לפני החישוב.'),
            T('Choose the rule: a scale ratio, a projection rule, a tolerance limit, a volume or mass formula, or a percentage. Each unit’s roadmap names the one it uses.',
              'Choisir la règle : un rapport d’échelle, une règle de projection, une limite de tolérance, une formule de volume ou de masse, ou un pourcentage. La feuille de route de chaque unité indique la sienne.',
              'Elige la regla: una razón de escala, una regla de proyección, un límite de tolerancia, una fórmula de volumen o masa, o un porcentaje. La hoja de ruta de cada unidad indica cuál usa.',
              'اختر القاعدة: نسبة تكبير أو تصغير، أو قاعدة إسقاط، أو حدّ سماحية، أو صيغة حجم أو كتلة، أو نسبة مئوية. وتذكر خريطة طريق كل وحدة القاعدة التي تستخدمها.',
              'Scegli la regola: un rapporto di scala, una regola di proiezione, un limite di tolleranza, una formula di volume o massa, o una percentuale. Il percorso di ogni unità indica quale usa.',
              'בחרו את הכלל: יחס קנה מידה, כלל הטלה, גבול סבולת, נוסחת נפח או מסה, או אחוז. מפת הדרכים של כל יחידה מציינת באיזה מהם היא משתמשת.'),
            T('Set up with symbols before numbers: write the formula, solve it for the unknown, then put the numbers in.',
              'Poser avec des symboles avant les nombres : écrivez la formule, isolez l’inconnue, puis remplacez par les nombres.',
              'Plantea con símbolos antes que con números: escribe la fórmula, despeja la incógnita y después sustituye los números.',
              'جهّز المسألة بالرموز قبل الأرقام: اكتب الصيغة، وأوجد منها المجهول، ثم عوّض الأرقام.',
              'Imposta con i simboli prima dei numeri: scrivi la formula, ricava l’incognita, poi inserisci i numeri.',
              'הכינו בסמלים לפני מספרים: כתבו את הנוסחה, בודדו את הנעלם, ואז הציבו מספרים.'),
            T('Compute and round to the precision of the drawing (for example 0.01 mm), then read the result as a statement about the part: fits, interferes, lighter, heavier.',
              'Calculer et arrondir à la précision du dessin (par exemple 0,01 mm), puis lire le résultat comme une affirmation sur la pièce : s’ajuste, interfère, plus légère, plus lourde.',
              'Calcula y redondea a la precisión del dibujo (por ejemplo 0,01 mm) y lee el resultado como una afirmación sobre la pieza: encaja, interfiere, más ligera, más pesada.',
              'احسب وقرّب إلى دقة الرسم (مثلًا 0.01 mm)، ثم اقرأ النتيجة كعبارة عن القطعة: تركّب، تتداخل، أخفّ، أثقل.',
              'Calcola e arrotonda alla precisione del disegno (per esempio 0,01 mm), poi leggi il risultato come un’affermazione sul pezzo: si accoppia, interferisce, più leggero, più pesante.',
              'חשבו ועגלו לדיוק השרטוט (למשל 0.01 mm), וקראו את התוצאה כטענה על החלק: מתאים, מפריע, קל יותר, כבד יותר.'),
            T('Check: units, a sensible size, the largest size not below the smallest, and a limiting case such as a scale of 1:1 or a clearance of zero.',
              'Vérifier : les unités, une taille plausible, la plus grande dimension jamais inférieure à la plus petite, et un cas limite comme l’échelle 1:1 ou un jeu nul.',
              'Comprueba: unidades, un tamaño razonable, que la medida máxima no sea menor que la mínima y un caso límite como la escala 1:1 o una holgura cero.',
              'تحقّق: من الوحدات ومن معقولية الحجم، ومن أن المقاس الأكبر ليس أقل من الأصغر، ومن حالة حدّية مثل مقياس 1:1 أو خلوص صفري.',
              'Verifica: unità, una dimensione sensata, che la misura massima non sia sotto la minima e un caso limite come la scala 1:1 o un gioco nullo.',
              'בדקו: יחידות, גודל סביר, שהמידה הגדולה אינה קטנה מהקטנה, ומקרה קיצון כמו קנה מידה 1:1 או מרווח אפס.'),
        ],
        'after': T('Every unit adds its own roadmap for its kind of problem, an “Algebra you need” list and a “Try it” example with a hint. If a skill feels rusty, open the toolkit panel linked at the top of the unit.',
                   'Chaque unité ajoute sa propre feuille de route, une liste « L’algèbre dont vous avez besoin » et un exemple « À vous » avec un indice. Si une notion vous semble rouillée, ouvrez le panneau de la boîte à outils indiqué en haut de l’unité.',
                   'Cada unidad añade su propia hoja de ruta, una lista «El álgebra que necesitas» y un ejemplo «Tu turno» con una pista. Si una destreza se te ha olvidado, abre el panel de la caja de herramientas enlazado al inicio de la unidad.',
                   'تضيف كل وحدة خريطة طريق خاصة بنوع مسائلها، وقائمة «الجبر الذي تحتاجه»، ومثال «جرّب بنفسك» مع تلميح. وإذا شعرت أن مهارة ما قد ضعفت، فافتح لوحة العُدّة المرتبطة في أعلى الوحدة.',
                   'Ogni unità aggiunge il proprio percorso, un elenco «L’algebra che ti serve» e un esempio «Prova tu» con suggerimento. Se una competenza è arrugginita, apri il pannello della cassetta degli attrezzi collegato all’inizio dell’unità.',
                   'כל יחידה מוסיפה מפת דרכים משלה, רשימת «האלגברה שתצטרכו» ודוגמת «נסו בעצמכם» עם רמז. אם מיומנות מרגישה חלודה, פתחו את לוח ארגז הכלים המקושר בראש היחידה.'),
    },
    'guide': None,  # filled in after the Solving Guide PDFs are on R2 (see guide.py)
}
try:
    from .guide import GUIDE
    CFG['guide'] = GUIDE
except ImportError:
    pass

# the Calculus I master design (scripts/course_ux.py), Dec 14 2026
CFG['ux'] = __import__('ux_courses').UX['cad']
