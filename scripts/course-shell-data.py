"""Course text for scripts/apply-course-shell.py and scripts/add-formula-help.py.

Everything here is written for the course it sits in. Titles, prerequisites, the For Teachers
paragraph, the textbook line and the formula sticks are not shared between courses.
"""
import html
import re
from urllib.parse import quote

LANGS = ['en', 'fr', 'es', 'ar', 'it', 'he']


def T(en, fr, es, ar, it, he):
    return {'en': en, 'fr': fr, 'es': es, 'ar': ar, 'it': it, 'he': he}


CREDIT_ORGS = {
    'openstax.org': 'OpenStax, Rice University',
    'ocw.mit.edu': 'MIT OpenCourseWare',
    'phet.colorado.edu': 'PhET Interactive Simulations, University of Colorado Boulder',
    'desmos.com': 'Desmos Studio',
    'gml.noaa.gov': 'NOAA Global Monitoring Laboratory',
    'oyc.yale.edu': 'Open Yale Courses',
    'bipm.org': 'Bureau International des Poids et Mesures (BIPM)',
    'nist.gov': 'National Institute of Standards and Technology (NIST)',
    'nssdc.gsfc.nasa.gov': 'NASA Space Science Data Coordinated Archive',
    'khanacademy.org': 'Khan Academy',
    'noaa.gov': 'NOAA',
    'ptable.com': 'Michael Dayah',
    'pubchem.ncbi.nlm.nih.gov': 'U.S. National Library of Medicine',
}


def add_credits(items_html, credit_word):
    def one(m):
        li = m.group(0)
        href = re.search(r'href="https?://(?:www\.)?([^/"]+)', li).group(1)
        org = CREDIT_ORGS.get(href)
        if not org:
            raise SystemExit('no credit line for ' + href)
        if 'bdi dir="ltr">' + org in li:
            return li
        return li[:-5] + f' {credit_word} <bdi dir="ltr">{org}</bdi>.</li>'
    return re.sub(r'<li>.*?</li>', one, items_html, flags=re.S)


# Positions of the formula sticks, taken from the AERO 101 page so every course has the same layout.
STICK_POS = [(4, 36, -16), (12, 34, -16), (82, 22, 18), (8, 58, -24), (62, 86, 16), (88, 68, -14), (76, 48, 12), (18, 72, 22)]


def sticks_html(cid, lang, page):
    forms = COURSES[cid]['formulas']
    out = []
    for i, f in enumerate(forms):
        x, y, a = STICK_POS[i]
        href = f'Formula_Help.html?return={page}%23top#{f["id"]}'
        # the visible equation must be part of the accessible name (axe: label-content-name-mismatch)
        label = f['stick'] + ', ' + f['title'][lang] + ', ' + FH_SUFFIX[lang]
        link = (f'<a class="sp-stick-link" href="{href}" aria-label="{label}" '
                f'style="--x:{x}%;--y:{y}%;--a:{a}deg"><span aria-hidden="true" data-eq="{html.escape(f["stick"])}"></span></a>')
        out.append(link)
    return ('<div class="crs-study-sticks" style="position:absolute;inset:0;height:0;pointer-events:none">' + out[0] + '</div>'
            + ''.join(out[1:]) + '\n')


FH_SUFFIX = T('Formula Help', 'aide aux formules', 'ayuda con fórmulas', 'مساعدة الصيغ', 'aiuto sulle formule', 'עזרה בנוסחאות')

# ---------------------------------------------------------------------------------------------
# Calculus I (MATH 110)
# ---------------------------------------------------------------------------------------------


AND = T('and', 'et', 'y', 'و', 'e', 'ו')


def book_line(lang, lic_w, free_w, url, title, authors, published):
    """One textbook line in the AERO 101 style: linked title, authors, publisher, date, licence, 'free open textbook'."""
    names = [f'<bdi dir="ltr">{a}</bdi>' for a in authors]
    if len(names) == 1:
        who = names[0]
    elif len(names) == 2:
        who = f'{names[0]} {AND[lang]} {names[1]}'
    else:
        who = ', '.join(names[:-1]) + f' {AND[lang]} {names[-1]}'
    return (f'<p><a href="{url}" rel="noopener" lang="en"><bdi dir="ltr">{title}</bdi></a>. '
            f'{who}. <bdi dir="ltr">OpenStax, Rice University</bdi>. '
            f'<bdi dir="ltr">{published}</bdi>. ' + lic_w + ' <a href="https://creativecommons.org/licenses/by-nc-sa/4.0/" rel="noopener license">CC BY-NC-SA 4.0</a>. ' + free_w + '</p>')


def calc1_book(lang, lic_w, free_w):
    return book_line(lang, lic_w, free_w, 'https://openstax.org/details/books/calculus-volume-1', 'Calculus Volume 1',
                     ['Gilbert Strang', 'Edwin “Jed” Herman'], 'Published 2016, revised 2020')


def phys1_book(lang, lic_w, free_w):
    return book_line(lang, lic_w, free_w, 'https://openstax.org/details/books/university-physics-volume-1', 'University Physics Volume 1',
                     ['William Moebs', 'Samuel J. Ling', 'Jeff Sanny'], 'Published 2016')


def chem1_book(lang, lic_w, free_w):
    return book_line(lang, lic_w, free_w, 'https://openstax.org/details/books/chemistry-2e', 'Chemistry 2e',
                     ['Paul Flowers', 'Klaus Theopold', 'Richard Langley', 'William R. Robinson'], 'Published 2019')


COURSES = {}

COURSES['calc1'] = {
    'page': 'Calculus_I.html',
    'title': {
        'en': ('Single-Variable', 'CALCULUS I (MATH 110)'),
        'fr': ('Analyse à une variable', 'ANALYSE I (MATH 110)'),
        'es': ('Cálculo de una variable', 'CÁLCULO I (MATH 110)'),
        'ar': ('المتغير الواحد', 'التفاضل والتكامل 1 (<bdi dir="ltr">MATH 110</bdi>)'),
        'it': ('A una variabile', 'ANALISI I (MATH 110)'),
        'he': ('משתנה אחד', 'חשבון אינפיניטסימלי 1 (<bdi dir="ltr">MATH 110</bdi>)'),
    },
    'prereq': T(
        'Algebra, functions and graphs, trigonometry (radians), exponentials and logarithms.',
        'algèbre, fonctions et graphes, trigonométrie (radians), exponentielles et logarithmes.',
        'álgebra, funciones y gráficas, trigonometría (radianes), exponenciales y logaritmos.',
        'الجبر، والدوال والرسوم البيانية، وحساب المثلثات (بالراديان)، والدوال الأسية واللوغاريتمية.',
        'algebra, funzioni e grafici, trigonometria (radianti), esponenziali e logaritmi.',
        'אלגברה, פונקציות וגרפים, טריגונומטריה (רדיאנים), פונקציות מעריכיות ולוגריתמים.'),
    'teachers': T(
        'This course gives students a clear, structured path through single-variable calculus. Work the 6 units in order: each one states its learning objectives, then offers worked examples, practice problems, a quiz, flashcards, and links to free readings and lectures. That sequence lays a firm foundation and prepares them to go further in the field.',
        'Ce cours offre aux étudiants un chemin clair et structuré en analyse à une variable. Parcourez les 6 unités dans l’ordre : chacune énonce ses objectifs d’apprentissage, puis propose des exemples travaillés, des exercices, un quiz, des cartes mémoire et des liens vers des lectures et des cours gratuits. Cette progression pose des bases solides et les prépare à aller plus loin dans le domaine.',
        'Este curso ofrece al alumnado un camino claro y estructurado por el cálculo de una variable. Recorran las 6 unidades en orden: cada una enuncia sus objetivos de aprendizaje y luego ofrece ejemplos resueltos, problemas de práctica, un cuestionario, tarjetas de memoria y enlaces a lecturas y clases gratuitas. Esa secuencia sienta una base sólida y los prepara para seguir avanzando en el campo.',
        'يمنح هذا المقرر الطلاب مسارًا واضحًا ومنظمًا في حساب التفاضل والتكامل لمتغير واحد. اعملوا الوحدات الست بالترتيب: كل وحدة تبيّن أهداف التعلم ثم تقدّم أمثلة محلولة وتمارين واختبارًا وبطاقات مراجعة وروابط إلى قراءات ومحاضرات مجانية. هذا التسلسل يضع أساسًا متينًا ويهيّئهم للمضي أبعد في هذا المجال.',
        'Questo corso offre agli studenti un percorso chiaro e strutturato nell’analisi a una variabile. Seguite le 6 unità in ordine: ciascuna indica gli obiettivi di apprendimento, poi propone esempi svolti, esercizi, un quiz, flashcard e link a letture e lezioni gratuite. Questa sequenza pone una base solida e li prepara ad approfondire il campo.',
        'הקורס הזה נותן לסטודנטים נתיב ברור ומסודר בחשבון אינפיניטסימלי של משתנה אחד. עברו על שש היחידות לפי הסדר: כל יחידה מציגה את יעדי הלמידה, ואחר כך דוגמאות פתורות, תרגול, בחן, כרטיסיות וקישורים לקריאה והרצאות חינמיות. הרצף הזה מניח יסוד איתן ומכין אותם להעמיק בתחום.'),
    'book': calc1_book,
    'tools': {'desmos.com': 'u1', 'gml.noaa.gov/ccgg/trends/': 'u2'},
    'name': T('Calculus I', 'Analyse I', 'Cálculo I', 'التفاضل والتكامل 1', 'Analisi I', 'חשבון אינפיניטסימלי 1'),
    'from_tpl': T('From Calculus I, Example {n}.', 'Tiré d’Analyse I, exemple {n}.', 'De Cálculo I, ejemplo {n}.', 'من مقرر التفاضل والتكامل 1، المثال {n}.', 'Da Analisi I, esempio {n}.', 'מתוך חשבון אינפיניטסימלי 1, דוגמה {n}.'),
    'formulas': [
        {
            'id': 'calc-derivative', 'stick': 'f′(x) = lim [f(x+h) − f(x)] / h',
            'eq': 'f′(x) = lim (h→0) [f(x + h) − f(x)] / h',
            'title': T('Derivative from the definition', 'Dérivée à partir de la définition', 'Derivada a partir de la definición', 'المشتقة من التعريف', 'Derivata dalla definizione', 'הנגזרת מההגדרה'),
            'meaning': T(
                'The derivative is the slope of the tangent line. It is the limit of the slope of a secant line as the second point slides in toward the first.',
                'La dérivée est la pente de la tangente. C’est la limite de la pente d’une sécante quand le second point se rapproche du premier.',
                'La derivada es la pendiente de la recta tangente. Es el límite de la pendiente de una secante cuando el segundo punto se acerca al primero.',
                'المشتقة هي ميل المماس. وهي نهاية ميل القاطع عندما تقترب النقطة الثانية من الأولى.',
                'La derivata è la pendenza della retta tangente. È il limite della pendenza di una secante quando il secondo punto si avvicina al primo.',
                'הנגזרת היא שיפוע המשיק. היא הגבול של שיפוע הישר החותך כשהנקודה השנייה מתקרבת לראשונה.'),
            'symbols': [
                ('f′(x)', T('the derivative of f at x, the slope of the tangent', 'dérivée de f en x, pente de la tangente', 'derivada de f en x, pendiente de la tangente', 'مشتقة f عند x، أي ميل المماس', 'derivata di f in x, pendenza della tangente', 'הנגזרת של f ב-x, שיפוע המשיק')),
                ('h', T('a small step in x that shrinks toward 0', 'petit pas en x qui tend vers 0', 'paso pequeño en x que tiende a 0', 'خطوة صغيرة في x تتقلص نحو 0', 'piccolo passo in x che tende a 0', 'צעד קטן ב-x שמתכווץ לאפס')),
            ],
            'example': ('2.1', ['[(x + h)² − x²] / h = (2xh + h²) / h = 2x + h.', 'As h → 0, 2x + h → 2x.'], 'f′(x) = 2x'),
            'sources': [('https://openstax.org/books/calculus-volume-1/pages/3-1-defining-the-derivative', 'OpenStax Calculus Volume 1, 3.1 Defining the Derivative')],
        },
        {
            'id': 'calc-chain', 'stick': 'd/dx f(g(x)) = f′(g(x)) · g′(x)',
            'eq': 'd/dx f(g(x)) = f′(g(x)) · g′(x)',
            'title': T('Chain rule', 'Règle de dérivation en chaîne', 'Regla de la cadena', 'قاعدة السلسلة', 'Regola della catena', 'כלל השרשרת'),
            'meaning': T(
                'To differentiate a function inside a function, differentiate the outside function and keep the inside as it is, then multiply by the derivative of the inside.',
                'Pour dériver une fonction composée, dérivez la fonction extérieure en gardant l’intérieur tel quel, puis multipliez par la dérivée de l’intérieur.',
                'Para derivar una función dentro de otra, deriva la función exterior dejando el interior igual y multiplica por la derivada del interior.',
                'لاشتقاق دالة داخل دالة، اشتق الدالة الخارجية مع إبقاء الداخلية كما هي، ثم اضرب في مشتقة الداخلية.',
                'Per derivare una funzione dentro un’altra, derivate la funzione esterna lasciando invariata quella interna, poi moltiplicate per la derivata di quella interna.',
                'כדי לגזור פונקציה בתוך פונקציה, גוזרים את החיצונית ומשאירים את הפנימית כמות שהיא, ואז מכפילים בנגזרת הפנימית.'),
            'symbols': [
                ('f', T('the outside function', 'la fonction extérieure', 'la función exterior', 'الدالة الخارجية', 'la funzione esterna', 'הפונקציה החיצונית')),
                ('g', T('the inside function', 'la fonction intérieure', 'la función interior', 'الدالة الداخلية', 'la funzione interna', 'הפונקציה הפנימית')),
                ('g′(x)', T('the derivative of the inside function', 'dérivée de la fonction intérieure', 'derivada de la función interior', 'مشتقة الدالة الداخلية', 'derivata della funzione interna', 'הנגזרת של הפונקציה הפנימית')),
            ],
            'example': ('3.2', ['y = (3x² + 1)⁵. Let u = 3x² + 1, so y = u⁵.', 'dy/du = 5u⁴ and du/dx = 6x.', 'y′ = 5(3x² + 1)⁴ · 6x.'], 'y′ = 30x(3x² + 1)⁴'),
            'sources': [('https://openstax.org/books/calculus-volume-1/pages/3-6-the-chain-rule', 'OpenStax Calculus Volume 1, 3.6 The Chain Rule')],
        },
        {
            'id': 'calc-newton', 'stick': 'xₙ₊₁ = xₙ − f(xₙ) / f′(xₙ)',
            'eq': 'xₙ₊₁ = xₙ − f(xₙ) / f′(xₙ)',
            'title': T('Newton’s method', 'Méthode de Newton', 'Método de Newton', 'طريقة نيوتن', 'Metodo di Newton', 'שיטת ניוטון'),
            'meaning': T(
                'Newton’s method improves a guess for a root of f(x) = 0. Follow the tangent line at the current guess down to the x-axis; where it crosses is the next guess.',
                'La méthode de Newton améliore une estimation d’une racine de f(x) = 0. On suit la tangente au point courant jusqu’à l’axe des x ; son point d’intersection est la nouvelle estimation.',
                'El método de Newton mejora una estimación de una raíz de f(x) = 0. Se sigue la recta tangente en la estimación actual hasta el eje x; donde cruza está la siguiente estimación.',
                'تحسّن طريقة نيوتن تخمينًا لجذر f(x) = 0. نتبع المماس عند التخمين الحالي حتى محور x، ونقطة تقاطعه معه هي التخمين التالي.',
                'Il metodo di Newton migliora una stima di una radice di f(x) = 0. Si segue la tangente nella stima attuale fino all’asse x; il punto in cui lo incrocia è la stima successiva.',
                'שיטת ניוטון משפרת ניחוש לשורש של f(x) = 0. יורדים לאורך המשיק בניחוש הנוכחי עד ציר x, ונקודת החיתוך היא הניחוש הבא.'),
            'symbols': [
                ('xₙ', T('the current guess', 'l’estimation actuelle', 'la estimación actual', 'التخمين الحالي', 'la stima attuale', 'הניחוש הנוכחי')),
                ('xₙ₊₁', T('the next, better guess', 'l’estimation suivante, meilleure', 'la siguiente estimación, mejor', 'التخمين التالي الأفضل', 'la stima successiva, migliore', 'הניחוש הבא, המשופר')),
                ('f′(xₙ)', T('the slope of the tangent at the current guess', 'pente de la tangente à l’estimation actuelle', 'pendiente de la tangente en la estimación actual', 'ميل المماس عند التخمين الحالي', 'pendenza della tangente nella stima attuale', 'שיפוע המשיק בניחוש הנוכחי')),
            ],
            'example': ('4.3', ['Solve x² = 2: f(x) = x² − 2 and f′(x) = 2x.', 'xₙ₊₁ = xₙ − (xₙ² − 2) / (2xₙ).', 'x₀ = 1, x₁ = 1.5, x₂ = 1.416667, x₃ = 1.414216.'], 'x₃ = 1.414216 (√2 = 1.4142136…)'),
            'sources': [('https://openstax.org/books/calculus-volume-1/pages/4-9-newtons-method', 'OpenStax Calculus Volume 1, 4.9 Newton’s Method')],
        },
        {
            'id': 'calc-ftc', 'stick': '∫ₐᵇ f(x) dx = F(b) − F(a)',
            'eq': '∫ₐᵇ f(x) dx = F(b) − F(a),   where F′ = f',
            'title': T('Fundamental Theorem of Calculus', 'Théorème fondamental de l’analyse', 'Teorema fundamental del cálculo', 'النظرية الأساسية في التفاضل والتكامل', 'Teorema fondamentale del calcolo', 'המשפט היסודי של החשבון האינטגרלי'),
            'meaning': T(
                'To find the exact area under a curve, find an antiderivative F, then subtract its value at the start from its value at the end.',
                'Pour trouver l’aire exacte sous une courbe, trouvez une primitive F, puis soustrayez sa valeur au début de sa valeur à la fin.',
                'Para hallar el área exacta bajo una curva, halla una antiderivada F y resta su valor al inicio de su valor al final.',
                'لإيجاد المساحة الدقيقة تحت منحنى، أوجد دالة أصلية F ثم اطرح قيمتها عند البداية من قيمتها عند النهاية.',
                'Per trovare l’area esatta sotto una curva, trovate una primitiva F e sottraete il suo valore all’inizio dal valore alla fine.',
                'כדי למצוא את השטח המדויק מתחת לעקום, מוצאים פונקציה קדומה F ומחסירים את ערכה בהתחלה מערכה בסוף.'),
            'symbols': [
                ('F', T('an antiderivative of f (F′ = f)', 'une primitive de f (F′ = f)', 'una antiderivada de f (F′ = f)', 'دالة أصلية للدالة f (F′ = f)', 'una primitiva di f (F′ = f)', 'פונקציה קדומה של f (F′ = f)')),
                ('a, b', T('the start and the end of the interval', 'le début et la fin de l’intervalle', 'el inicio y el final del intervalo', 'بداية الفترة ونهايتها', 'l’inizio e la fine dell’intervallo', 'תחילת הקטע וסופו')),
            ],
            'example': ('6.1', ['Find ∫₀² x² dx. An antiderivative is F(x) = x³ / 3.', 'F(2) − F(0) = 8/3 − 0.'], '8/3 ≈ 2.667'),
            'sources': [('https://openstax.org/books/calculus-volume-1/pages/5-3-the-fundamental-theorem-of-calculus', 'OpenStax Calculus Volume 1, 5.3 The Fundamental Theorem of Calculus')],
        },
    ],
}


# ---------------------------------------------------------------------------------------------
# Shared pieces for the later courses
# ---------------------------------------------------------------------------------------------
_CALC_FIELD = T('single-variable calculus', 'en analyse à une variable', 'por el cálculo de una variable',
                'في حساب التفاضل والتكامل لمتغير واحد', 'nell’analisi a una variabile', 'בחשבון אינפיניטסימלי של משתנה אחד')
_CALC_N = T('6', '6', '6', 'الست', '6', 'שש')


def teachers_text(field, n):
    """The For Teachers paragraph, same wording as Calculus I with the field and the unit count swapped."""
    base = COURSES['calc1']['teachers']
    return {l: base[l].replace(_CALC_FIELD[l], field[l]).replace(_CALC_N[l], n[l]) for l in LANGS}


def sym(symbol, en, fr, es, ar, it, he):
    return (symbol, T(en, fr, es, ar, it, he))


# ---------------------------------------------------------------------------------------------
# Physics I + Lab (PHYS 110 + PHYS 110L)
# ---------------------------------------------------------------------------------------------
COURSES['phys110'] = {
    'page': 'Physics_I.html',
    'title': {
        'en': ('Calculus-Based', 'PHYSICS I + LAB (PHYS 110)'),
        'fr': ('Avec calcul différentiel', 'PHYSIQUE I + TP (PHYS 110)'),
        'es': ('Con cálculo', 'FÍSICA I + LAB (PHYS 110)'),
        'ar': ('بالتفاضل والتكامل', 'الفيزياء 1 + المختبر (<bdi dir="ltr">PHYS 110</bdi>)'),
        'it': ('Con l’analisi', 'FISICA I + LAB (PHYS 110)'),
        'he': ('עם חשבון אינפיניטסימלי', 'פיזיקה 1 + מעבדה (<bdi dir="ltr">PHYS 110</bdi>)'),
    },
    'prereq': T(
        'Algebra and trigonometry; Calculus I, at least at the same time (derivatives as rates of change, integrals as areas); vectors in two dimensions; SI units.',
        'algèbre et trigonométrie ; Analyse I, au moins en parallèle (dérivées comme taux de variation, intégrales comme aires) ; vecteurs en deux dimensions ; unités SI.',
        'álgebra y trigonometría; Cálculo I, al menos a la vez (derivadas como tasas de cambio, integrales como áreas); vectores en dos dimensiones; unidades SI.',
        'الجبر وحساب المثلثات؛ التفاضل والتكامل 1، على الأقل بالتوازي (المشتقات كمعدلات تغيّر والتكاملات كمساحات)؛ المتجهات في بُعدين؛ وحدات SI.',
        'algebra e trigonometria; Analisi I, almeno in parallelo (derivate come tassi di variazione, integrali come aree); vettori in due dimensioni; unità SI.',
        'אלגברה וטריגונומטריה; חשבון אינפיניטסימלי 1, לפחות במקביל (נגזרות כקצבי שינוי ואינטגרלים כשטחים); וקטורים בשני ממדים; יחידות SI.'),
    'teachers': teachers_text(
        T('calculus-based mechanics', 'en mécanique avec calcul différentiel', 'por la mecánica con cálculo',
          'في الميكانيكا القائمة على التفاضل والتكامل', 'nella meccanica con l’analisi', 'במכניקה מבוססת חשבון אינפיניטסימלי'),
        T('8', '8', '8', 'الثماني', '8', 'שמונה')),
    'book': phys1_book,
    'tools': {'nssdc.gsfc.nasa.gov': 'u7', 'nist.gov/pml/owm/metric-si': 'u1', 'bipm.org': 'u1'},
    'name': T('Physics I', 'Physique I', 'Física I', 'الفيزياء 1', 'Fisica I', 'פיזיקה 1'),
    'from_tpl': T('From Physics I, Example {n}.', 'Tiré de Physique I, exemple {n}.', 'De Física I, ejemplo {n}.',
                  'من مقرر الفيزياء 1، المثال {n}.', 'Da Fisica I, esempio {n}.', 'מתוך פיזיקה 1, דוגמה {n}.'),
    'formulas': [
        {
            'id': 'phys-newton2', 'stick': 'ΣF = ma', 'eq': 'ΣF = ma',
            'title': T('Newton’s second law', 'Deuxième loi de Newton', 'Segunda ley de Newton', 'قانون نيوتن الثاني', 'Seconda legge di Newton', 'החוק השני של ניוטון'),
            'meaning': T(
                'The net force on an object equals its mass times its acceleration. The acceleration points the same way as the net force.',
                'La force nette sur un objet est égale à sa masse multipliée par son accélération. L’accélération a la même direction que la force nette.',
                'La fuerza neta sobre un objeto es igual a su masa por su aceleración. La aceleración apunta en la misma dirección que la fuerza neta.',
                'القوة المحصلة على جسم تساوي كتلته مضروبة في تسارعه. ويكون التسارع في اتجاه القوة المحصلة نفسه.',
                'La forza netta su un oggetto è uguale alla sua massa per la sua accelerazione. L’accelerazione ha la stessa direzione della forza netta.',
                'הכוח השקול על גוף שווה למסה שלו כפול התאוצה שלו. התאוצה היא בכיוון הכוח השקול.'),
            'symbols': [
                sym('ΣF', 'the net force, in newtons (N)', 'force nette, en newtons (N)', 'fuerza neta, en newtons (N)', 'القوة المحصلة، بالنيوتن (N)', 'forza netta, in newton (N)', 'הכוח השקול, בניוטון (N)'),
                sym('m', 'mass, in kilograms (kg)', 'masse, en kilogrammes (kg)', 'masa, en kilogramos (kg)', 'الكتلة، بالكيلوغرام (kg)', 'massa, in chilogrammi (kg)', 'המסה, בקילוגרם (kg)'),
                sym('a', 'acceleration, in m/s²', 'accélération, en m/s²', 'aceleración, en m/s²', 'التسارع، بوحدة m/s²', 'accelerazione, in m/s²', 'התאוצה, ב־m/s²'),
            ],
            'example': ('3.1', ['A 1,500 kg car goes from 0 to 25 m/s in 10 s.', 'a = Δv / Δt = 25 ÷ 10 = 2.5 m/s².', 'ΣF = ma = 1,500 × 2.5 = 3,750 N.'], 'ΣF = 3,750 N, forward'),
            'sources': [('https://openstax.org/books/university-physics-volume-1/pages/5-3-newtons-second-law', 'OpenStax University Physics Volume 1, 5.3 Newton’s Second Law')],
        },
        {
            'id': 'phys-work-energy', 'stick': 'W_net = ΔK = ½mv² − ½mv₀²', 'eq': 'W_net = ΔK = ½mv² − ½mv₀²',
            'title': T('Work–energy theorem', 'Théorème de l’énergie cinétique', 'Teorema trabajo–energía', 'نظرية الشغل والطاقة', 'Teorema lavoro–energia', 'משפט עבודה–אנרגיה'),
            'meaning': T(
                'The net work done on an object equals the change in its kinetic energy. Net positive work speeds it up, and net negative work, such as friction, slows it down.',
                'Le travail net effectué sur un objet est égal à la variation de son énergie cinétique. Un travail net positif l’accélère ; un travail net négatif, comme celui du frottement, le ralentit.',
                'El trabajo neto realizado sobre un objeto es igual al cambio de su energía cinética. Un trabajo neto positivo lo acelera; un trabajo neto negativo, como el de la fricción, lo frena.',
                'الشغل الصافي المبذول على جسم يساوي التغير في طاقته الحركية. الشغل الصافي الموجب يسرّعه، والشغل الصافي السالب، مثل شغل الاحتكاك، يبطئه.',
                'Il lavoro netto compiuto su un oggetto è uguale alla variazione della sua energia cinetica. Un lavoro netto positivo lo accelera; un lavoro netto negativo, come quello dell’attrito, lo rallenta.',
                'העבודה השקולה שנעשית על גוף שווה לשינוי באנרגיה הקינטית שלו. עבודה שקולה חיובית מאיצה אותו, ועבודה שקולה שלילית, כמו של החיכוך, מאטה אותו.'),
            'symbols': [
                sym('W_net', 'net work, in joules (J)', 'travail net, en joules (J)', 'trabajo neto, en julios (J)', 'الشغل الصافي، بالجول (J)', 'lavoro netto, in joule (J)', 'העבודה השקולה, בג׳ול (J)'),
                sym('ΔK', 'change in kinetic energy, in J', 'variation de l’énergie cinétique, en J', 'cambio de la energía cinética, en J', 'التغير في الطاقة الحركية، بالجول', 'variazione dell’energia cinetica, in J', 'השינוי באנרגיה הקינטית, ב־J'),
                sym('m', 'mass, in kg', 'masse, en kg', 'masa, en kg', 'الكتلة، بالكيلوغرام', 'massa, in kg', 'המסה, בק״ג'),
                sym('v₀, v', 'starting and final speed, in m/s', 'vitesse initiale et finale, en m/s', 'rapidez inicial y final, en m/s', 'السرعة الابتدائية والنهائية، بوحدة m/s', 'velocità iniziale e finale, in m/s', 'המהירות ההתחלתית והסופית, ב־m/s'),
            ],
            'example': ('4.1', ['A 1,200 kg car at 20 m/s brakes with a steady 6,000 N friction force.', 'K = ½ × 1,200 × 20² = 240,000 J. Friction removes all of it, so 6,000 × d = 240,000.'], 'd = 40 m'),
            'sources': [('https://openstax.org/books/university-physics-volume-1/pages/7-3-work-energy-theorem', 'OpenStax University Physics Volume 1, 7.3 Work–Energy Theorem')],
        },
        {
            'id': 'phys-rocket', 'stick': 'Δv = vₑ ln(m₀/m_f)', 'eq': 'Δv = vₑ ln(m₀ / m_f)',
            'title': T('Rocket equation', 'Équation de la fusée', 'Ecuación del cohete', 'معادلة الصاروخ', 'Equazione del razzo', 'משוואת הרקטה'),
            'meaning': T(
                'A rocket’s change in speed depends on the speed of its exhaust and on the ratio of its starting mass to its final mass, through a logarithm. Each doubling of that ratio adds the same extra speed.',
                'La variation de vitesse d’une fusée dépend de la vitesse de ses gaz d’éjection et du rapport entre sa masse initiale et sa masse finale, par un logarithme. Chaque doublement de ce rapport ajoute le même gain de vitesse.',
                'El cambio de rapidez de un cohete depende de la rapidez de sus gases de escape y del cociente entre su masa inicial y su masa final, mediante un logaritmo. Cada duplicación de ese cociente suma la misma rapidez adicional.',
                'يعتمد تغيّر سرعة الصاروخ على سرعة غاز العادم وعلى نسبة كتلته الابتدائية إلى كتلته النهائية عبر لوغاريتم. وكل مضاعفة لهذه النسبة تضيف المقدار نفسه من السرعة.',
                'La variazione di velocità di un razzo dipende dalla velocità dei gas di scarico e dal rapporto tra massa iniziale e massa finale, tramite un logaritmo. Ogni raddoppio di quel rapporto aggiunge la stessa velocità in più.',
                'שינוי המהירות של רקטה תלוי במהירות גזי הפליטה וביחס בין המסה ההתחלתית למסה הסופית, דרך לוגריתם. כל הכפלה של היחס הזה מוסיפה אותה תוספת מהירות.'),
            'symbols': [
                sym('Δv', 'change in speed, in m/s', 'variation de vitesse, en m/s', 'cambio de rapidez, en m/s', 'تغيّر السرعة، بوحدة m/s', 'variazione di velocità, in m/s', 'שינוי המהירות, ב־m/s'),
                sym('vₑ', 'exhaust speed relative to the rocket, in m/s', 'vitesse d’éjection par rapport à la fusée, en m/s', 'rapidez de los gases de escape respecto al cohete, en m/s', 'سرعة العادم بالنسبة إلى الصاروخ، بوحدة m/s', 'velocità dei gas di scarico rispetto al razzo, in m/s', 'מהירות הפליטה ביחס לרקטה, ב־m/s'),
                sym('m₀', 'starting mass, with propellant, in kg', 'masse initiale, avec le propergol, en kg', 'masa inicial, con el propelente, en kg', 'الكتلة الابتدائية مع الوقود الدافع، بالكيلوغرام', 'massa iniziale, con il propellente, in kg', 'המסה ההתחלתית, עם הדלק, בק״ג'),
                sym('m_f', 'final mass, after the burn, in kg', 'masse finale, après la combustion, en kg', 'masa final, tras la combustión, en kg', 'الكتلة النهائية بعد الاحتراق، بالكيلوغرام', 'massa finale, dopo la combustione, in kg', 'המסה הסופית, אחרי הבעירה, בק״ג'),
                sym('ln', 'natural logarithm', 'logarithme népérien', 'logaritmo natural', 'اللوغاريتم الطبيعي', 'logaritmo naturale', 'לוגריתם טבעי'),
            ],
            'example': ('5.3', ['A rocket stage has an exhaust speed of 3,000 m/s and a mass ratio m₀ / m_f = 5.', 'Δv = 3,000 × ln 5, and ln 5 = 1.609.'], 'Δv ≈ 4,830 m/s (about 4.83 km/s)'),
            'sources': [('https://openstax.org/books/university-physics-volume-1/pages/9-7-rocket-propulsion', 'OpenStax University Physics Volume 1, 9.7 Rocket Propulsion')],
        },
        {
            'id': 'phys-kepler3', 'stick': 'T² = 4π² r³ / (GM)', 'eq': 'T² = 4π² r³ / (G M)',
            'title': T('Kepler’s third law (circular orbit)', 'Troisième loi de Kepler (orbite circulaire)', 'Tercera ley de Kepler (órbita circular)', 'قانون كبلر الثالث (مدار دائري)', 'Terza legge di Keplero (orbita circolare)', 'החוק השלישי של קפלר (מסלול מעגלי)'),
            'meaning': T(
                'The square of an orbit’s period grows with the cube of its radius. Larger orbits take much longer to go around, and the central mass sets the scale.',
                'Le carré de la période d’une orbite croît comme le cube de son rayon. Les grandes orbites prennent beaucoup plus de temps, et la masse centrale fixe l’échelle.',
                'El cuadrado del período de una órbita crece con el cubo de su radio. Las órbitas grandes tardan mucho más en completarse, y la masa central fija la escala.',
                'يتناسب مربع زمن الدورة المدارية مع مكعب نصف قطر المدار. تستغرق المدارات الأكبر وقتًا أطول بكثير، وتحدد الكتلة المركزية المقياس.',
                'Il quadrato del periodo di un’orbita cresce con il cubo del suo raggio. Le orbite più grandi richiedono molto più tempo, e la massa centrale fissa la scala.',
                'ריבוע זמן המחזור של מסלול גדל עם הקוביה של רדיוסו. מסלולים גדולים לוקחים הרבה יותר זמן, והמסה המרכזית קובעת את הסקאלה.'),
            'symbols': [
                sym('T', 'orbital period, in s', 'période orbitale, en s', 'período orbital, en s', 'زمن الدورة المدارية، بالثانية', 'periodo orbitale, in s', 'זמן המחזור המסלולי, בשניות'),
                sym('r', 'orbit radius, measured from the center of the planet, in m', 'rayon de l’orbite, mesuré depuis le centre de la planète, en m', 'radio de la órbita, medido desde el centro del planeta, en m', 'نصف قطر المدار، مقيسًا من مركز الكوكب، بالمتر', 'raggio dell’orbita, misurato dal centro del pianeta, in m', 'רדיוס המסלול, נמדד ממרכז כוכב הלכת, במטרים'),
                sym('G', 'gravitational constant, 6.674 × 10⁻¹¹ N·m²/kg²', 'constante gravitationnelle, 6.674 × 10⁻¹¹ N·m²/kg²', 'constante gravitacional, 6.674 × 10⁻¹¹ N·m²/kg²', 'ثابت الجذب الكتلي، 6.674 × 10⁻¹¹ N·m²/kg²', 'costante gravitazionale, 6.674 × 10⁻¹¹ N·m²/kg²', 'קבוע הכבידה, 6.674 × 10⁻¹¹ N·m²/kg²'),
                sym('M', 'mass of the body being orbited, in kg', 'masse du corps autour duquel on orbite, en kg', 'masa del cuerpo que se orbita, en kg', 'كتلة الجرم المدار حوله، بالكيلوغرام', 'massa del corpo attorno a cui si orbita, in kg', 'מסת הגוף שסביבו מקיפים, בק״ג'),
            ],
            'example': ('7.3', ['Find the radius of an orbit with a period of one sidereal day, T = 86,164 s. For Earth, GM = 3.986 × 10¹⁴ m³/s².', 'r³ = GM T² / 4π² = 3.986 × 10¹⁴ × 86,164² ÷ 39.48 = 7.496 × 10²².'], 'r ≈ 4.216 × 10⁷ m, about 42,160 km from Earth’s center'),
            'sources': [('https://openstax.org/books/university-physics-volume-1/pages/13-5-keplers-laws-of-planetary-motion', 'OpenStax University Physics Volume 1, 13.5 Kepler’s Laws of Planetary Motion')],
        },
    ],
}

# ---------------------------------------------------------------------------------------------
# General Chemistry I + Lab (CHEM 110 + CHEM 110L)
# ---------------------------------------------------------------------------------------------
COURSES['chem110'] = {
    'page': 'General_Chemistry_I.html',
    'title': {
        'en': ('General', 'CHEMISTRY I + LAB (CHEM 110)'),
        'fr': ('Chimie', 'GÉNÉRALE I + TP (CHEM 110)'),
        'es': ('Química', 'GENERAL I + LAB (CHEM 110)'),
        'ar': ('الكيمياء', 'العامة 1 + المختبر (<bdi dir="ltr">CHEM 110</bdi>)'),
        'it': ('Chimica', 'GENERALE I + LAB (CHEM 110)'),
        'he': ('כימיה', 'כללית 1 + מעבדה (<bdi dir="ltr">CHEM 110</bdi>)'),
    },
    'prereq': T(
        'Algebra (solving for one unknown, ratios and percentages), scientific notation and base-10 logarithms, unit conversions, and a scientific calculator.',
        'algèbre (résoudre pour une inconnue, rapports et pourcentages), notation scientifique et logarithmes décimaux, conversions d’unités et calculatrice scientifique.',
        'álgebra (despejar una incógnita, proporciones y porcentajes), notación científica y logaritmos en base 10, conversión de unidades y una calculadora científica.',
        'الجبر (حل معادلة بمجهول واحد، والنسب والنسب المئوية)، والصيغة العلمية واللوغاريتمات للأساس 10، وتحويل الوحدات، وآلة حاسبة علمية.',
        'algebra (risolvere per un’incognita, rapporti e percentuali), notazione scientifica e logaritmi in base 10, conversioni di unità e una calcolatrice scientifica.',
        'אלגברה (פתרון עבור נעלם אחד, יחסים ואחוזים), כתיב מדעי ולוגריתמים בבסיס 10, המרת יחידות ומחשבון מדעי.'),
    'teachers': teachers_text(
        T('general chemistry', 'en chimie générale', 'por la química general', 'في الكيمياء العامة', 'nella chimica generale', 'בכימיה כללית'),
        T('5', '5', '5', 'الخمس', '5', 'חמש')),
    'book': chem1_book,
    'tools': {'pubchem.ncbi.nlm.nih.gov': 'u1', 'ptable.com': 'u1', 'nist.gov/pml/periodic-table': 'u1'},
    'name': T('General Chemistry I', 'Chimie générale I', 'Química General I', 'الكيمياء العامة 1', 'Chimica generale I', 'כימיה כללית 1'),
    'from_tpl': T('From General Chemistry I, Example {n}.', 'Tiré de Chimie générale I, exemple {n}.', 'De Química General I, ejemplo {n}.',
                  'من مقرر الكيمياء العامة 1، المثال {n}.', 'Da Chimica generale I, esempio {n}.', 'מתוך כימיה כללית 1, דוגמה {n}.'),
    'formulas': [
        {
            'id': 'chem-ideal-gas', 'stick': 'PV = nRT', 'eq': 'PV = nRT',
            'title': T('Ideal gas law', 'Loi des gaz parfaits', 'Ley de los gases ideales', 'قانون الغاز المثالي', 'Legge dei gas ideali', 'חוק הגז האידיאלי'),
            'meaning': T(
                'For an ideal gas, pressure times volume equals the amount of gas times a constant times the absolute temperature. It links all four properties of a gas.',
                'Pour un gaz parfait, la pression multipliée par le volume est égale à la quantité de gaz multipliée par une constante et par la température absolue. Elle relie les quatre propriétés d’un gaz.',
                'Para un gas ideal, la presión por el volumen es igual a la cantidad de gas por una constante por la temperatura absoluta. Relaciona las cuatro propiedades de un gas.',
                'في الغاز المثالي، حاصل ضرب الضغط في الحجم يساوي كمية الغاز مضروبة في ثابت ثم في درجة الحرارة المطلقة. وهي تربط خصائص الغاز الأربع.',
                'Per un gas ideale, pressione per volume è uguale alla quantità di gas per una costante per la temperatura assoluta. Collega le quattro proprietà di un gas.',
                'בגז אידיאלי, לחץ כפול נפח שווה לכמות הגז כפול קבוע כפול הטמפרטורה המוחלטת. החוק מקשר בין ארבע התכונות של גז.'),
            'symbols': [
                sym('P', 'pressure, in atm', 'pression, en atm', 'presión, en atm', 'الضغط، بوحدة atm', 'pressione, in atm', 'לחץ, ב־atm'),
                sym('V', 'volume, in L', 'volume, en L', 'volumen, en L', 'الحجم، باللتر', 'volume, in L', 'נפח, בליטרים'),
                sym('n', 'amount of gas, in mol', 'quantité de gaz, en mol', 'cantidad de gas, en mol', 'كمية الغاز، بالمول', 'quantità di gas, in mol', 'כמות הגז, במול'),
                sym('R', 'gas constant, 0.08206 L·atm/(mol·K)', 'constante des gaz, 0.08206 L·atm/(mol·K)', 'constante de los gases, 0.08206 L·atm/(mol·K)', 'ثابت الغاز، 0.08206 L·atm/(mol·K)', 'costante dei gas, 0.08206 L·atm/(mol·K)', 'קבוע הגזים, 0.08206 L·atm/(mol·K)'),
                sym('T', 'absolute temperature, in K (°C + 273.15)', 'température absolue, en K (°C + 273.15)', 'temperatura absoluta, en K (°C + 273.15)', 'درجة الحرارة المطلقة، بالكلفن (°C + 273.15)', 'temperatura assoluta, in K (°C + 273.15)', 'טמפרטורה מוחלטת, בקלווין (°C + 273.15)'),
            ],
            'example': ('4.1', ['Find the volume of 1.00 mol of an ideal gas at 25.0 °C and 1.00 atm. T = 25.0 + 273.15 = 298.2 K.', 'V = nRT / P = 1.00 × 0.08206 × 298.2 ÷ 1.00.'], 'V ≈ 24.5 L'),
            'sources': [('https://openstax.org/books/chemistry-2e/pages/9-2-relating-pressure-volume-amount-and-temperature-the-ideal-gas-law', 'OpenStax Chemistry 2e, 9.2 Relating Pressure, Volume, Amount, and Temperature: The Ideal Gas Law')],
        },
        {
            'id': 'chem-dilution', 'stick': 'M₁V₁ = M₂V₂', 'eq': 'M₁V₁ = M₂V₂',
            'title': T('Dilution equation', 'Équation de dilution', 'Ecuación de dilución', 'معادلة التخفيف', 'Equazione di diluizione', 'משוואת הדילול'),
            'meaning': T(
                'Adding solvent does not change the amount of dissolved substance. So molarity times volume is the same before and after diluting.',
                'Ajouter du solvant ne change pas la quantité de substance dissoute. La molarité multipliée par le volume reste donc la même avant et après la dilution.',
                'Añadir disolvente no cambia la cantidad de sustancia disuelta. Por eso la molaridad por el volumen es la misma antes y después de diluir.',
                'إضافة المذيب لا تغيّر كمية المادة المذابة. لذلك يبقى حاصل ضرب المولارية في الحجم نفسه قبل التخفيف وبعده.',
                'Aggiungere solvente non cambia la quantità di sostanza disciolta. Perciò molarità per volume resta uguale prima e dopo la diluizione.',
                'הוספת ממס לא משנה את כמות החומר המומס. לכן מולריות כפול נפח זהה לפני הדילול ואחריו.'),
            'symbols': [
                sym('M₁, V₁', 'molarity and volume of the stock (concentrated) solution', 'molarité et volume de la solution mère (concentrée)', 'molaridad y volumen de la solución madre (concentrada)', 'مولارية وحجم المحلول المركّز (الأصلي)', 'molarità e volume della soluzione madre (concentrata)', 'המולריות והנפח של התמיסה המרוכזת (המקורית)'),
                sym('M₂, V₂', 'molarity and volume of the diluted solution', 'molarité et volume de la solution diluée', 'molaridad y volumen de la solución diluida', 'مولارية وحجم المحلول المخفَّف', 'molarità e volume della soluzione diluita', 'המולריות והנפח של התמיסה המדוללת'),
            ],
            'example': ('2.3', ['Make 250.0 mL of 0.100 M NaOH from a 1.00 M stock solution.', 'V₁ = M₂V₂ / M₁ = (0.100 × 250.0) ÷ 1.00.'], 'V₁ = 25.0 mL of stock, diluted to 250.0 mL'),
            'sources': [('https://openstax.org/books/chemistry-2e/pages/3-3-molarity', 'OpenStax Chemistry 2e, 3.3 Molarity')],
        },
        {
            'id': 'chem-heat', 'stick': 'q = m c ΔT', 'eq': 'q = m c ΔT',
            'title': T('Heat and temperature change', 'Chaleur et variation de température', 'Calor y cambio de temperatura', 'الحرارة وتغيّر درجة الحرارة', 'Calore e variazione di temperatura', 'חום ושינוי טמפרטורה'),
            'meaning': T(
                'The heat needed to warm or cool a sample is its mass times its specific heat times its temperature change.',
                'La chaleur nécessaire pour réchauffer ou refroidir un échantillon est égale à sa masse multipliée par sa chaleur massique et par sa variation de température.',
                'El calor necesario para calentar o enfriar una muestra es su masa por su calor específico por su cambio de temperatura.',
                'الحرارة اللازمة لتسخين عينة أو تبريدها تساوي كتلتها مضروبة في حرارتها النوعية ثم في تغيّر درجة حرارتها.',
                'Il calore necessario per scaldare o raffreddare un campione è uguale alla sua massa per il suo calore specifico per la variazione di temperatura.',
                'החום הדרוש לחימום או לקירור דגימה שווה למסה שלה כפול החום הסגולי שלה כפול שינוי הטמפרטורה.'),
            'symbols': [
                sym('q', 'heat, in J (positive when absorbed)', 'chaleur, en J (positive si elle est absorbée)', 'calor, en J (positivo si se absorbe)', 'الحرارة، بالجول (موجبة عند الامتصاص)', 'calore, in J (positivo se assorbito)', 'חום, בג׳ול (חיובי כשהוא נקלט)'),
                sym('m', 'mass, in g', 'masse, en g', 'masa, en g', 'الكتلة، بالغرام', 'massa, in g', 'מסה, בגרמים'),
                sym('c', 'specific heat, in J/(g·°C); 4.184 for water', 'chaleur massique, en J/(g·°C) ; 4.184 pour l’eau', 'calor específico, en J/(g·°C); 4.184 para el agua', 'الحرارة النوعية، بوحدة J/(g·°C)؛ وللماء 4.184', 'calore specifico, in J/(g·°C); 4.184 per l’acqua', 'חום סגולי, ב־J/(g·°C); למים 4.184'),
                sym('ΔT', 'temperature change, in °C (final − initial)', 'variation de température, en °C (finale − initiale)', 'cambio de temperatura, en °C (final − inicial)', 'تغيّر درجة الحرارة، بالدرجة المئوية (النهائية − الابتدائية)', 'variazione di temperatura, in °C (finale − iniziale)', 'שינוי הטמפרטורה, ב־°C (סופית − התחלתית)'),
            ],
            'example': ('5.1', ['Warm 250.0 g of water from 20.0 °C to 100.0 °C. ΔT = 100.0 − 20.0 = 80.0 °C.', 'q = 250.0 × 4.184 × 80.0 = 83,680 J.'], 'q ≈ 83.7 kJ'),
            'sources': [('https://openstax.org/books/chemistry-2e/pages/5-2-calorimetry', 'OpenStax Chemistry 2e, 5.2 Calorimetry')],
        },
        {
            'id': 'chem-gibbs', 'stick': 'ΔG = ΔH − TΔS', 'eq': 'ΔG = ΔH − TΔS',
            'title': T('Gibbs free energy', 'Énergie libre de Gibbs', 'Energía libre de Gibbs', 'طاقة غيبس الحرة', 'Energia libera di Gibbs', 'אנרגיית גיבס החופשית'),
            'meaning': T(
                'A reaction is spontaneous when ΔG is negative. The equation balances the heat change ΔH against the entropy change, scaled by temperature.',
                'Une réaction est spontanée quand ΔG est négatif. L’équation oppose la variation de chaleur ΔH à la variation d’entropie, pondérée par la température.',
                'Una reacción es espontánea cuando ΔG es negativo. La ecuación equilibra el cambio de calor ΔH con el cambio de entropía, ponderado por la temperatura.',
                'يكون التفاعل تلقائيًا عندما تكون ΔG سالبة. وتوازن المعادلة بين تغيّر الحرارة ΔH وتغيّر الإنتروبيا مضروبًا في درجة الحرارة.',
                'Una reazione è spontanea quando ΔG è negativa. L’equazione bilancia la variazione di calore ΔH con la variazione di entropia, pesata dalla temperatura.',
                'תגובה ספונטנית כש־ΔG שלילי. המשוואה מאזנת בין שינוי החום ΔH לשינוי באנטרופיה, מוכפל בטמפרטורה.'),
            'symbols': [
                sym('ΔG', 'change in free energy, in kJ', 'variation d’énergie libre, en kJ', 'cambio de energía libre, en kJ', 'التغيّر في الطاقة الحرة، بالكيلوجول', 'variazione di energia libera, in kJ', 'שינוי באנרגיה החופשית, בקילוג׳ול'),
                sym('ΔH', 'change in enthalpy (heat at constant pressure), in kJ', 'variation d’enthalpie (chaleur à pression constante), en kJ', 'cambio de entalpía (calor a presión constante), en kJ', 'التغيّر في الإنثالبي (الحرارة عند ضغط ثابت)، بالكيلوجول', 'variazione di entalpia (calore a pressione costante), in kJ', 'שינוי באנתלפיה (חום בלחץ קבוע), בקילוג׳ול'),
                sym('T', 'absolute temperature, in K', 'température absolue, en K', 'temperatura absoluta, en K', 'درجة الحرارة المطلقة، بالكلفن', 'temperatura assoluta, in K', 'טמפרטורה מוחלטת, בקלווין'),
                sym('ΔS', 'change in entropy, in kJ/K (convert J/K to kJ/K)', 'variation d’entropie, en kJ/K (convertir J/K en kJ/K)', 'cambio de entropía, en kJ/K (convierte J/K a kJ/K)', 'التغيّر في الإنتروبيا، بوحدة kJ/K (حوّل J/K إلى kJ/K)', 'variazione di entropia, in kJ/K (converti J/K in kJ/K)', 'שינוי באנטרופיה, ב־kJ/K (המירו J/K ל־kJ/K)'),
            ],
            'example': ('5.4', ['A reaction has ΔH = +40.0 kJ and ΔS = +120 J/K = 0.120 kJ/K. At 298 K:', 'ΔG = 40.0 − 298 × 0.120 = 40.0 − 35.8 = +4.2 kJ.', 'Set ΔG = 0: T = ΔH / ΔS = 40.0 ÷ 0.120 = 333 K.'], 'ΔG = +4.2 kJ at 298 K (not spontaneous); spontaneous above about 333 K'),
            'sources': [('https://openstax.org/books/chemistry-2e/pages/16-4-free-energy', 'OpenStax Chemistry 2e, 16.4 Free Energy')],
        },
    ],
}
