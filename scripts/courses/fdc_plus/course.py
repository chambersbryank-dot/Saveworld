"""Flight Dynamics & Controls (AERO 420) Template+ course config (Dec 13 2026). Read by scripts/tplus.py.

There is no OpenStax text for this course, so the course "book" is the set of MIT OpenCourseWare lecture notes the page
already points to (kind 'notes': one URL per section, cited from WEB). The toolkit refreshers cite OpenStax Precalculus 2e,
Algebra and Trigonometry 2e, Calculus Volume 1 and University Physics Volume 1.
"""
import json
import os
from calc2_plus.course import CFG as _C2
from .common import T
from .films import FILMS, film_who

_here = os.path.dirname(os.path.abspath(__file__))
_man = json.load(open(os.path.join(_here, '..', '..', '..', 'assets', 'data', 'media-manifest.json'), encoding='utf8'))

FILM_META = {
    'NPTEL': dict(
        lic='CC BY-NC-SA', lic_url='https://creativecommons.org/licenses/by-nc-sa/4.0/', terms_url='https://nptel.ac.in/aboutus',
        terms=T('About NPTEL', 'À propos de NPTEL', 'Acerca de NPTEL', 'نبذة عن NPTEL', 'Informazioni su NPTEL', 'אודות NPTEL'),
        vidnote=T('Linked for free study only; Saving Planets is not affiliated with or endorsed by NPTEL or IIT Madras.',
                  'Lien proposé pour l’étude gratuite uniquement ; Saving Planets n’est ni affilié à NPTEL ni à l’IIT Madras, ni approuvé par eux.',
                  'Enlazado solo para estudio gratuito; Saving Planets no está afiliado a NPTEL ni al IIT Madras ni cuenta con su respaldo.',
                  'الرابط للدراسة المجانية فقط؛ Saving Planets غير تابعة لـ NPTEL ولا للمعهد الهندي للتكنولوجيا في مدراس ولا تحظى بتزكيتهما.',
                  'Collegato solo per lo studio gratuito; Saving Planets non è affiliata a NPTEL né all’IIT Madras, né approvata da essi.',
                  'מקושר ללימוד חינמי בלבד; Saving Planets אינה קשורה ל־NPTEL או ל־IIT Madras ואינה מאושרת על ידם.')),
}

A333 = 'https://ocw.mit.edu/courses/16-333-aircraft-stability-and-control-fall-2004/'
A30 = 'https://ocw.mit.edu/courses/16-30-feedback-control-systems-fall-2010/'
S003 = 'https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/'
A885 = 'https://ocw.mit.edu/courses/16-885j-aircraft-systems-engineering-fall-2005/'
NPTEL = 'https://archive.nptel.ac.in/courses/101/106/101106042/'
GRC = 'https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/'
CC = 'ccncsa'

# the course "book": MIT OpenCourseWare lecture notes, checked on ocw.mit.edu Dec 13 2026
NOTES = {
    '16.333 L1': ('16.333 Lecture 1: Equilibrium states, aircraft performance, basic terms', A333 + 'resources/lecture_1/'),
    '16.333 L2': ('16.333 Lecture 2: Static stability, wing and tail contributions', A333 + 'resources/lecture_2/'),
    '16.333 L3': ('16.333 Lecture 3: Coordinate systems, Euler angles', A333 + 'resources/lecture_3/'),
    '16.333 L4': ('16.333 Lecture 4: Aircraft dynamics', A333 + 'resources/lecture_4/'),
    '16.333 L6': ('16.333 Lecture 6: Aircraft longitudinal dynamics', A333 + 'resources/lecture_6/'),
    '16.333 L7': ('16.333 Lecture 7: Approximate longitudinal dynamics models', A333 + 'resources/lecture_7/'),
    '16.333 L8': ('16.333 Lecture 8: Lateral dynamics: spiral, roll and Dutch roll modes', A333 + 'resources/lecture_8/'),
    '16.333 L9': ('16.333 Lecture 9: Basic longitudinal control', A333 + 'resources/lecture_9/'),
    '16.30 L2': ('16.30 Lecture 2: Basic root locus', A30 + 'resources/mit16_30f10_lec02/'),
    '16.30 L3': ('16.30 Lecture 3: Frequency response methods', A30 + 'resources/mit16_30f10_lec03/'),
    '16.30 L4': ('16.30 Lecture 4: Control design using Bode plots', A30 + 'resources/mit16_30f10_lec04/'),
}

WEB = {
    A333: ('MIT OpenCourseWare', '2004', '16.333 Aircraft stability and control (Fall 2004)', '[Course materials]', CC),
    A30: ('MIT OpenCourseWare', '2010', '16.30 Feedback control systems (Fall 2010)', '[Course materials]', CC),
    S003: ('MIT OpenCourseWare', '2011', '6.003 Signals and systems (Fall 2011)', '[Course materials]', CC),
    A885 + 'video_galleries/video-lectures/': ('MIT OpenCourseWare', '2005', '16.885J Aircraft systems engineering (Fall 2005): Video lectures', '[Video lectures]', CC),
    GRC + 'aircraft-rotations/': ('NASA Glenn Research Center', 'n.d.', 'Beginner’s guide to aeronautics: Aircraft rotations', '', ''),
    GRC + 'center-of-gravity/': ('NASA Glenn Research Center', 'n.d.', 'Beginner’s guide to aeronautics: Center of gravity', '', ''),
    GRC + 'aircraft-elevator-interactive/': ('NASA Glenn Research Center', 'n.d.', 'Beginner’s guide to aeronautics: Aircraft elevator interactive', '[Interactive]', ''),
    GRC + 'ailerons/': ('NASA Glenn Research Center', 'n.d.', 'Beginner’s guide to aeronautics: Ailerons', '', ''),
    'https://phet.colorado.edu/en/simulations/masses-and-springs': ('PhET Interactive Simulations, University of Colorado Boulder', 'n.d.', 'Masses and springs', '[Interactive simulation]', ''),
    'https://phet.colorado.edu/en/simulations/balancing-act': ('PhET Interactive Simulations, University of Colorado Boulder', 'n.d.', 'Balancing act', '[Interactive simulation]', ''),
    'https://science.nasa.gov/missions/hubble/nasa-to-change-how-it-points-hubble-space-telescope/': ('NASA', '2024, June 4', 'NASA to change how it points Hubble Space Telescope', '', ''),
    'https://science.nasa.gov/blogs/dragonfly/2026/10/23/nasas-dragonfly-completes-first-simulated-flight/': ('NASA', '2026, October 23', 'NASA’s Dragonfly completes first simulated flight', '', ''),
    'https://www.nasa.gov/blogs/quesst/2026/09/04/nasas-x-59-aircraft-builds-momentum-through-25th-flight/': ('NASA', '2026, September 4', 'NASA’s X-59 aircraft builds momentum through 25th flight', '', ''),
    'https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9': ('National Institute of Standards and Technology', 'n.d.', 'NIST guide to the SI, Appendix B.9: Factors for units listed by kind of quantity or field of science', '', ''),
    'https://www.osha.gov/walking-working-surfaces': ('U.S. Department of Labor, Occupational Safety and Health Administration', 'n.d.', 'Walking-working surfaces', '', ''),
    'https://ocw.mit.edu/courses/16-06-principles-of-automatic-control-fall-2012/': ('MIT OpenCourseWare', '2012', '16.06 Principles of automatic control (Fall 2012)', '[Course materials]', CC),
    S003 + 'resources/lecture-6-laplace-transform/': ('MIT OpenCourseWare', '2011', '6.003 Lecture 6: Laplace transform', '[Video lecture page]', CC),
    S003 + 'resources/lecture-10-feedback-and-control/': ('MIT OpenCourseWare', '2011', '6.003 Lecture 10: Feedback and control', '[Video lecture page]', CC),
    S003 + 'resources/lecture-11-continuous-time-ct-frequency-response-and-bode-plot/': ('MIT OpenCourseWare', '2011', '6.003 Lecture 11: Continuous-time (CT) frequency response and Bode plot', '[Video lecture page]', CC),
    NPTEL: ('Sinha, N. K.', '2012', 'Flight dynamics II (stability)', '[Video course]. NPTEL, IIT Madras', ''),
    **{url: ('MIT OpenCourseWare', '2004' if '16-333' in url else '2010', t, '[Lecture notes]', CC) for t, url in NOTES.values()},
}


_ob = _C2['other_books']

CFG = {
    'page': 'Flight_Dynamics_Controls.html',
    'base': os.environ.get('TPLUS_BASE', 'origin/main'),
    'units': 10,
    'book': {'kind': 'notes', 'name': 'MIT OpenCourseWare lecture notes', 'short': 'MIT OpenCourseWare', 'secs': NOTES},
    'other_books': {
        'c1': {**_ob['c1'], 'secs': {'1.5': 'Exponential and Logarithmic Functions', '3.3': 'Differentiation Rules', '3.6': 'The Chain Rule'}, 'slug': {}},
        'p2e': {**_ob['p2e'], 'secs': {'3.1': 'Complex Numbers', '5.4': 'Right Triangle Trigonometry', '9.4': 'Partial Fractions', '9.8': 'Solving Systems with Cramer’s Rule'}, 'slug': {'9.8': '9-8-solving-systems-with-cramers-rule'}},
        'up1': {**_ob['up1'], 'secs': {'2.3': 'Algebra of Vectors'}, 'slug': {}},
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
    'refresh': T('Need a refresher? Review {links} in the Flight Dynamics Toolkit below.',
                 'Besoin d’un rappel ? Révisez {links} dans la boîte à outils de dynamique du vol ci-dessous.',
                 '¿Necesitas un repaso? Revisa {links} en la caja de herramientas de dinámica de vuelo más abajo.',
                 'تحتاج إلى مراجعة؟ راجع {links} في عُدّة ديناميكا الطيران أدناه.',
                 'Ti serve un ripasso? Rivedi {links} nella cassetta degli attrezzi di dinamica del volo qui sotto.',
                 'צריכים רענון? חזרו על {links} בארגז הכלים של דינמיקת טיסה למטה.'),
    'toolkit': {
        'id': 'fdc-toolkit',
        'title': T('Flight Dynamics Toolkit', 'Boîte à outils de dynamique du vol', 'Caja de herramientas de dinámica de vuelo', 'عُدّة ديناميكا الطيران', 'Cassetta degli attrezzi di dinamica del volo', 'ארגז הכלים של דינמיקת טיסה'),
        'intro': T('Short refreshers on the trigonometry, vectors, equations, complex numbers, determinants and partial fractions that flight dynamics and control use every week, with worked examples and practice you can check on this page. They add to the lecture notes and textbooks and do not replace them.',
                   'De courts rappels sur la trigonométrie, les vecteurs, les équations, les nombres complexes, les déterminants et les fractions partielles que la dynamique du vol et l’automatique utilisent chaque semaine, avec des exemples corrigés et des exercices vérifiables sur cette page. Ils complètent les notes de cours et les manuels sans les remplacer.',
                   'Repasos breves de trigonometría, vectores, ecuaciones, números complejos, determinantes y fracciones parciales que la dinámica de vuelo y el control usan cada semana, con ejemplos resueltos y práctica que puedes comprobar en esta página. Complementan los apuntes y los libros, no los sustituyen.',
                   'مراجعات قصيرة لحساب المثلثات والمتجهات والمعادلات والأعداد المركبة والمحدِّدات والكسور الجزئية التي تستخدمها ديناميكا الطيران والتحكم كل أسبوع، مع أمثلة محلولة وتمارين يمكنك التحقق منها في هذه الصفحة. وهي تُكمل ملاحظات المحاضرات والكتب ولا تحلّ محلها.',
                   'Brevi ripassi di trigonometria, vettori, equazioni, numeri complessi, determinanti e fratti semplici che la dinamica del volo e i controlli usano ogni settimana, con esempi svolti ed esercizi verificabili in questa pagina. Integrano gli appunti e i libri senza sostituirli.',
                   'רענונים קצרים בטריגונומטריה, בווקטורים, במשוואות, במספרים מרוכבים, בדטרמיננטות ובשברים חלקיים שדינמיקת טיסה ובקרה משתמשות בהם בכל שבוע, עם דוגמאות פתורות ותרגול שאפשר לבדוק בעמוד הזה. הם מוסיפים על רשימות ההרצאה ועל הספרים ואינם מחליפים אותם.'),
    },
    'how': {
        'lead': T('Every flight dynamics and control problem can be worked with the same six steps. Use them in order, every time.',
                  'Chaque problème de dynamique du vol et d’automatique se traite avec les mêmes six étapes. Suivez-les dans l’ordre, à chaque fois.',
                  'Todo problema de dinámica de vuelo y control se puede resolver con los mismos seis pasos. Úsalos en orden, siempre.',
                  'يمكن حل كل مسألة في ديناميكا الطيران والتحكم بالخطوات الست نفسها. اتبعها بالترتيب في كل مرة.',
                  'Ogni problema di dinamica del volo e di controlli si risolve con gli stessi sei passi. Usali in ordine, ogni volta.',
                  'כל בעיה בדינמיקת טיסה ובבקרה אפשר לפתור באותם שישה שלבים. השתמשו בהם לפי הסדר, בכל פעם.'),
        'steps': [
            T('Read and sketch: say what is asked, draw the aircraft or block diagram, and mark the axes, the positive directions and the signs of angles and moments.',
              'Lire et schématiser : dites ce qui est demandé, dessinez l’avion ou le schéma-bloc, et marquez les axes, les sens positifs et les signes des angles et des moments.',
              'Lee y dibuja: di qué se pide, dibuja el avión o el diagrama de bloques y marca los ejes, los sentidos positivos y los signos de ángulos y momentos.',
              'اقرأ وارسم: حدّد المطلوب، وارسم الطائرة أو المخطط الصندوقي، وعيّن المحاور والاتجاهات الموجبة وإشارات الزوايا والعزوم.',
              'Leggi e disegna: di’ che cosa si chiede, disegna l’aereo o lo schema a blocchi e segna gli assi, i versi positivi e i segni di angoli e momenti.',
              'קראו ושרטטו: אמרו מה נשאל, שרטטו את המטוס או את תרשים הבלוקים, וסמנו את הצירים, הכיוונים החיוביים והסימנים של זוויות ומומנטים.'),
            T('List what you know and what you want, with units. Write angles in radians when they go into a derivative or a small-angle formula.',
              'Listez les données et l’inconnue, avec leurs unités. Écrivez les angles en radians quand ils entrent dans une dérivée ou une formule des petits angles.',
              'Anota lo que sabes y lo que buscas, con unidades. Escribe los ángulos en radianes cuando entren en una derivada o en una fórmula de ángulo pequeño.',
              'اكتب المعطيات والمطلوب مع وحداتها. واكتب الزوايا بالراديان عندما تدخل في مشتقة أو في صيغة الزوايا الصغيرة.',
              'Elenca dati e incognite, con le unità. Scrivi gli angoli in radianti quando entrano in una derivata o in una formula per piccoli angoli.',
              'רשמו מה ידוע ומה מבוקש, עם יחידות. כתבו זוויות ברדיאנים כשהן נכנסות לנגזרת או לנוסחת זווית קטנה.'),
            T('Choose the model: moment balance and static margin, the linearized equations of motion, a transfer function, or a closed-loop characteristic equation. Each unit’s roadmap names the one it uses.',
              'Choisir le modèle : équilibre des moments et marge statique, équations du mouvement linéarisées, fonction de transfert ou équation caractéristique en boucle fermée. La feuille de route de chaque unité indique le sien.',
              'Elige el modelo: equilibrio de momentos y margen estático, ecuaciones de movimiento linealizadas, una función de transferencia o una ecuación característica en lazo cerrado. La hoja de ruta de cada unidad indica cuál usa.',
              'اختر النموذج: توازن العزوم والهامش الاستاتيكي، أو معادلات الحركة الخطية، أو دالة النقل، أو المعادلة المميزة للحلقة المغلقة. وتذكر خريطة طريق كل وحدة النموذج الذي تستخدمه.',
              'Scegli il modello: equilibrio dei momenti e margine statico, equazioni del moto linearizzate, una funzione di trasferimento o un’equazione caratteristica ad anello chiuso. Il percorso di ogni unità indica quale usa.',
              'בחרו מודל: איזון מומנטים ושוליים סטטיים, משוואות תנועה מלוכסנות, פונקציית תמסורת או משוואה אופיינית של חוג סגור. מפת הדרכים של כל יחידה מציינת באיזה מהם היא משתמשת.'),
            T('Set up with symbols before numbers: write the equation, then check that you have as many equations as unknowns.',
              'Poser avec des symboles avant les nombres : écrivez l’équation, puis vérifiez que vous avez autant d’équations que d’inconnues.',
              'Plantea con símbolos antes que con números: escribe la ecuación y comprueba que tienes tantas ecuaciones como incógnitas.',
              'جهّز المسألة بالرموز قبل الأرقام: اكتب المعادلة، ثم تأكد أن عدد المعادلات يساوي عدد المجاهيل.',
              'Imposta con i simboli prima dei numeri: scrivi l’equazione, poi verifica di avere tante equazioni quante incognite.',
              'הכינו בסמלים לפני מספרים: כתבו את המשוואה, ובדקו שיש מספר משוואות כמספר הנעלמים.'),
            T('Compute, keeping three significant figures, and read the result as a physical statement: stable or unstable, how fast, how damped.',
              'Calculer en gardant trois chiffres significatifs, et lire le résultat comme une affirmation physique : stable ou instable, à quelle vitesse, avec quel amortissement.',
              'Calcula con tres cifras significativas y lee el resultado como una afirmación física: estable o inestable, con qué rapidez, con qué amortiguamiento.',
              'احسب مع الاحتفاظ بثلاثة أرقام معنوية، واقرأ النتيجة كعبارة فيزيائية: مستقر أم غير مستقر، وبأي سرعة، وبأي تخميد.',
              'Calcola con tre cifre significative e leggi il risultato come un’affermazione fisica: stabile o instabile, quanto veloce, quanto smorzato.',
              'חשבו עם שלוש ספרות משמעותיות וקראו את התוצאה כטענה פיזיקלית: יציב או לא יציב, באיזו מהירות, באיזה ריסון.'),
            T('Check: units, signs (a stable static margin is positive; stable poles have negative real parts) and a limiting case such as zero gain or a tail of zero size.',
              'Vérifier : les unités, les signes (une marge statique stable est positive ; des pôles stables ont une partie réelle négative) et un cas limite comme un gain nul ou un empennage de taille nulle.',
              'Comprueba: unidades, signos (un margen estático estable es positivo; los polos estables tienen parte real negativa) y un caso límite como ganancia cero o un estabilizador de tamaño cero.',
              'تحقّق: من الوحدات والإشارات (الهامش الاستاتيكي المستقر موجب، والأقطاب المستقرة جزؤها الحقيقي سالب) ومن حالة حدّية مثل كسب صفري أو ذيل حجمه صفر.',
              'Verifica: unità, segni (un margine statico stabile è positivo; i poli stabili hanno parte reale negativa) e un caso limite come guadagno nullo o un impennaggio di dimensione nulla.',
              'בדקו: יחידות, סימנים (שוליים סטטיים יציבים הם חיוביים; לקטבים יציבים חלק ממשי שלילי) ומקרה קיצון כמו הגבר אפס או זנב בגודל אפס.'),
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
