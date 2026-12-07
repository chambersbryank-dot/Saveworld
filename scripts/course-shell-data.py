"""Course text for scripts/apply-course-shell.py and scripts/add-formula-help.py.

Everything here is written for the course it sits in. Titles, prerequisites, the For Teachers
paragraph, the textbook line and the formula sticks are not shared between courses.
"""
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
        label = f['title'][lang] + ', ' + FH_SUFFIX[lang]
        link = (f'<a class="sp-stick-link" href="{href}" aria-label="{label}" '
                f'style="--x:{x}%;--y:{y}%;--a:{a}deg"><span aria-hidden="true">{f["stick"]}</span></a>')
        out.append(link)
    return ('<div class="crs-study-sticks" style="position:absolute;inset:0;height:0;pointer-events:none">' + out[0] + '</div>'
            + ''.join(out[1:]) + '\n')


FH_SUFFIX = T('Formula Help', 'aide aux formules', 'ayuda con fórmulas', 'مساعدة الصيغ', 'aiuto sulle formule', 'עזרה בנוסחאות')

# ---------------------------------------------------------------------------------------------
# Calculus I (MATH 110)
# ---------------------------------------------------------------------------------------------


def calc1_book(lang, lic_w, free_w):
    return ('<p><a href="https://openstax.org/details/books/calculus-volume-1" rel="noopener" lang="en"><bdi dir="ltr">Calculus Volume 1</bdi></a>. '
            '<bdi dir="ltr">Gilbert Strang</bdi> and <bdi dir="ltr">Edwin “Jed” Herman</bdi>. <bdi dir="ltr">OpenStax, Rice University</bdi>. '
            '<bdi dir="ltr">Published 2016, revised 2020</bdi>. ' + lic_w + ' <a href="https://creativecommons.org/licenses/by-nc-sa/4.0/" rel="noopener license">CC BY-NC-SA 4.0</a>. ' + free_w + '</p>')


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
