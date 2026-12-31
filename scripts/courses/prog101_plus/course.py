"""Intro to Programming for Engineers (ENGR 130) Template+ course config (Dec 15 2026). Read by scripts/tplus.py.

There is no OpenStax text for Python, so the course "book" is the official Python tutorial (kind 'notes': one URL per
section, cited from WEB). Films: MIT OpenCourseWare 6.0001 (Fall 2016, Dr. Ana Bell), CC BY-NC-SA 4.0. Built in three
batches (owner plan, Dec 14 2026): units 1-3 first; units 4-9 keep their current content until their files exist
(run `python3 scripts/tplus.py prog101 --draft` until all nine are written).

Build chain: page at `base` (Stage A, #715) -> prog101_ux.pre (title, equation text, lecture credit) -> Template+ units,
toolkit, How to solve it, Sources -> course_ux.apply (the Calculus I design) -> prog101_ux.post (title style, glossary,
shared critical CSS). Every code listing with an 'out' is run by check.py and must print exactly that output.
"""
import json
import os
from calc2_plus.course import CFG as _C2
from courses.prog101_ux import EXTRA
from .common import L

_here = os.path.dirname(os.path.abspath(__file__))
_man = json.load(open(os.path.join(_here, '..', '..', '..', 'assets', 'data', 'media-manifest.json'), encoding='utf8'))

F16 = 'MIT 6.0001 Introduction to Computer Science and Programming in Python (Fall 2016), MIT OpenCourseWare'
# MIT OpenCourseWare YouTube playlist PLUl4u3cNGP63WbdFxL8giv4yhgdMGaZNA (Dr. Ana Bell). IDs from the OCW lecture pages;
# titles, lengths and upload dates as YouTube shows them, read by Chief of Staff Dec 15 2026 (Lecture 1 was re-uploaded in 2019).
FILMS = {
    'nykOeWgQcHM': ('1. What is Computation?', F16, 43 * 60 + 6, '2019-07-31'),
    '0jljZRnHwOI': ('2. Branching and Iteration', F16, 43 * 60 + 30, '2017-02-15'),
    'MjbuarJ7SE0': ('4. Decomposition, Abstraction, and Functions', F16, 41 * 60 + 8, '2017-02-15'),
}
F22 = 'MIT 6.100L Introduction to CS and Programming Using Python (Fall 2022), MIT OpenCourseWare'
M06 = 'MIT 18.03 Differential Equations (Spring 2006), MIT OpenCourseWare'
# Batches 2-3 (Dec 15 2026): titles, lengths and upload dates as YouTube shows them, read by .github/workflows/film-posters.yml
# into scripts/courses/film_meta.json (posters on R2 from the same run). A film whose length or date is still empty is left
# out here, and scripts/tplus.py stops and names it rather than guess.
SERIES = {'RvRKT-jXvko': F16, 'lTgLOuaQsvk': F22, 'qT3_7FMuv-U': F22, 'Jov7G7IpuLo': F22,
          '9H6muyZjms0': F16, '6LOwPhPDwVc': F16, 'o9nW0uBqvEo': F16, 'LbKKzMag5Rc': M06}
# Display titles where the raw YouTube title is not useful on the page (Chief of Staff review, Dec 15 2026)
DISPLAY = {'LbKKzMag5Rc': 'MIT 18.03 Lec 2: Euler’s Numerical Method'}
_meta = json.load(open(os.path.join(_here, '..', 'film_meta.json'), encoding='utf8'))
for _fid, _series in SERIES.items():
    _m = _meta.get(_fid, {})
    if _m.get('seconds') and _m.get('upload_date'):
        FILMS[_fid] = (DISPLAY.get(_fid, _m['title']), _series, _m['seconds'], _m['upload_date'])

OCW = 'https://ocw.mit.edu/courses/6-0001-introduction-to-computer-science-and-programming-in-python-fall-2016/'
TUT = 'https://docs.python.org/3/tutorial/'
OCW100 = 'https://ocw.mit.edu/courses/6-100l-introduction-to-cs-and-programming-using-python-fall-2022/'
PY = 'Python Software Foundation'
CC = 'ccncsa'

# the course "book": sections of the official Python tutorial (quiz sources and section references)
NOTES = {
    'Python tutorial §3': ('An informal introduction to Python', TUT + 'introduction.html'),
    'Python tutorial §4': ('More control flow tools', TUT + 'controlflow.html'),
    'Python tutorial §4.8': ('Defining functions', TUT + 'controlflow.html#defining-functions'),
    'Python tutorial §5': ('Data structures', TUT + 'datastructures.html'),
    'Python tutorial §7.2': ('Reading and writing files', TUT + 'inputoutput.html#reading-and-writing-files'),
    'Python tutorial §8': ('Errors and exceptions', TUT + 'errors.html'),
    'NumPy basics': ('NumPy: the absolute basics for beginners', 'https://numpy.org/doc/stable/user/absolute_beginners.html'),
}

WEB = {url: (v[0], v[1], v[2], v[3], CC if len(v) > 4 and v[4] == 'ocw' else '') for url, v in EXTRA.items()}
WEB.update({
    TUT + 'introduction.html': (PY, 'n.d.', 'An informal introduction to Python', '[Tutorial]', ''),
    TUT + 'controlflow.html': (PY, 'n.d.', 'More control flow tools', '[Tutorial]', ''),
    TUT + 'controlflow.html#defining-functions': (PY, 'n.d.', 'More control flow tools: Defining functions', '[Tutorial]', ''),
    'https://docs.python.org/3/library/stdtypes.html#numeric-types-int-float-complex':
        (PY, 'n.d.', 'Built-in types: Numeric types (int, float, complex)', '[Reference]', ''),
    'https://docs.python.org/3/tutorial/floatingpoint.html': (PY, 'n.d.', 'Floating-point arithmetic: Issues and limitations', '[Tutorial]', ''),
    'https://docs.python.org/3/reference/lexical_analysis.html#f-strings': (PY, 'n.d.', 'Lexical analysis: f-strings', '[Reference]', ''),
    'https://docs.python.org/3/tutorial/errors.html': (PY, 'n.d.', 'Errors and exceptions', '[Tutorial]', ''),
    'https://pythontutor.com/': ('Guo, P.', 'n.d.', 'Python Tutor: Visualize code execution', '[Online tool]', ''),
    TUT + 'datastructures.html': (PY, 'n.d.', 'Data structures', '[Tutorial]', ''),
    TUT + 'inputoutput.html#reading-and-writing-files': (PY, 'n.d.', 'Input and output: Reading and writing files', '[Tutorial]', ''),
    OCW + 'resources/lecture-10-understanding-program-efficiency-part-1/':
        ('MIT OpenCourseWare', '2016', '6.0001 Lecture 10: Understanding program efficiency, part 1', '[Lecture video and notes]', CC),
    OCW + 'resources/lecture-12-searching-and-sorting/': ('MIT OpenCourseWare', '2016', '6.0001 Lecture 12: Searching and sorting', '[Lecture video and notes]', CC),
    'https://ocw.mit.edu/courses/18-03-differential-equations-spring-2010/resources/lecture-2-eulers-numerical-method-for-y-f-x-y/':
        ('MIT OpenCourseWare', '2010', '18.03 Differential equations, Lecture 2: Euler’s numerical method for y′ = f(x, y)', '[Lecture video and notes]', CC),
    OCW + 'resources/lecture-5-tuples-lists-aliasing-mutability-and-cloning/':
        ('MIT OpenCourseWare', '2016', '6.0001 Lecture 5: Tuples, lists, aliasing, mutability, and cloning', '[Lecture video and notes]', CC),
    OCW100 + 'resources/6100l-lecture-13-version-2_mp4/': ('MIT OpenCourseWare', '2022', '6.100L Lecture 13: Exceptions and assertions', '[Lecture video]', CC),
    OCW100 + 'resources/6100l-lecture-14-multi_mp4/': ('MIT OpenCourseWare', '2022', '6.100L Lecture 14: Dictionaries', '[Lecture video]', CC),
    OCW100 + 'resources/6100l-lecture-25-multi_mp4/': ('MIT OpenCourseWare', '2022', '6.100L Lecture 25: Plotting', '[Lecture video]', CC),
    OCW: ('MIT OpenCourseWare', '2016', '6.0001 Introduction to computer science and programming in Python (Fall 2016)', '[Course materials]', CC),
    OCW + 'resources/lecture-1-what-is-computation/': ('MIT OpenCourseWare', '2016', '6.0001 Lecture 1: What is computation?', '[Lecture video and notes]', CC),
    OCW + 'resources/lecture-2-branching-and-iteration/': ('MIT OpenCourseWare', '2016', '6.0001 Lecture 2: Branching and iteration', '[Lecture video and notes]', CC),
    OCW + 'resources/lecture-3-string-manipulation-guess-and-check-approximations-bisection/':
        ('MIT OpenCourseWare', '2016', '6.0001 Lecture 3: String manipulation, guess and check, approximations, bisection', '[Lecture video and notes]', CC),
    OCW + 'resources/lecture-4-decomposition-abstraction-and-functions/':
        ('MIT OpenCourseWare', '2016', '6.0001 Lecture 4: Decomposition, abstraction, and functions', '[Lecture video and notes]', CC),
})

CFG = {
    'page': 'Intro_to_Programming.html',
    'base': os.environ.get('TPLUS_BASE', 'ca5885ce84830369b333672195777242db4e48d2'),  # Stage A (#715), on main after #717
    'units': 9,
    'book': {'kind': 'notes', 'name': 'Free references', 'short': 'The Python tutorial', 'secs': NOTES},  # quiz source: "Free references, Python tutorial §3"
    'films': FILMS,
    'film_who': _C2['film_who'],
    'posters': {fid: _man[f'courses/posters/{fid}.webp']['url'] for fid in FILMS if f'courses/posters/{fid}.webp' in _man},
    'web': WEB,
    'and': _C2['and'],
    'hook': 'prog101_ux',
    'partial': True,  # units 4-9 keep their current content until their batch is written
    'refresh': L('Need a refresher? Review {links} in the Python Toolkit below. ¦ Besoin d’un rappel ? Révisez {links} dans la boîte à outils Python ci-dessous. ¦ ¿Necesitas un repaso? Revisa {links} en la caja de herramientas de Python más abajo. ¦ هل تحتاج إلى مراجعة؟ راجع {links} في عُدّة بايثون أدناه. ¦ Ti serve un ripasso? Rivedi {links} nella cassetta degli attrezzi Python qui sotto. ¦ צריכים רענון? חזרו על {links} בארגז הכלים של Python למטה.'),
    'toolkit': {
        'id': 'prog101-toolkit',
        'title': L('Python Toolkit ¦ Boîte à outils Python ¦ Caja de herramientas de Python ¦ عُدّة بايثون ¦ Cassetta degli attrezzi Python ¦ ארגז הכלים של Python'),
        'intro': L('Short refreshers on the skills every unit of this course uses: how Python works out an expression, how comparisons and true/false logic work, and how to trace a program by hand. Each has worked examples and practice you can check on this page. ¦ De courts rappels sur les compétences dont chaque unité de ce cours a besoin : comment Python évalue une expression, comment fonctionnent les comparaisons et la logique vrai/faux, et comment suivre un programme à la main. Chacun propose des exemples résolus et des exercices que vous pouvez vérifier sur cette page. ¦ Repasos breves de las habilidades que usa cada unidad de este curso: cómo calcula Python una expresión, cómo funcionan las comparaciones y la lógica verdadero/falso, y cómo seguir un programa a mano. Cada uno trae ejemplos resueltos y práctica que puedes comprobar en esta página. ¦ مراجعات قصيرة للمهارات التي تستخدمها كل وحدة في هذا المقرر: كيف تحسب بايثون التعبير، وكيف تعمل المقارنات ومنطق الصواب والخطأ، وكيف تتتبّع برنامجًا بيدك. يتضمن كل منها أمثلة محلولة وتمارين يمكنك التحقق منها في هذه الصفحة. ¦ Brevi ripassi delle abilità che ogni unità di questo corso usa: come Python calcola un’espressione, come funzionano i confronti e la logica vero/falso, e come seguire un programma a mano. Ognuno ha esempi svolti ed esercizi che puoi verificare in questa pagina. ¦ רענונים קצרים של המיומנויות שכל יחידה בקורס משתמשת בהן: איך Python מחשבת ביטוי, איך פועלות השוואות ולוגיקת אמת/שקר, ואיך עוקבים אחרי תוכנית ביד. בכל אחד יש דוגמאות פתורות ותרגול שאפשר לבדוק בעמוד הזה.'),
    },
    'how': {
        'lead': L('Every programming exercise in this course can be worked with the same six steps. Use them in order: they turn a word problem into a program you can trust. ¦ Chaque exercice de programmation de ce cours se traite avec les mêmes six étapes. Suivez-les dans l’ordre : elles transforment un énoncé en un programme fiable. ¦ Cada ejercicio de programación de este curso se resuelve con los mismos seis pasos. Úsalos en orden: convierten un enunciado en un programa en el que puedes confiar. ¦ يمكن حل كل تمرين برمجي في هذا المقرر بالخطوات الست نفسها. اتبعها بالترتيب: فهي تحوّل المسألة المكتوبة إلى برنامج يمكنك الوثوق به. ¦ Ogni esercizio di programmazione di questo corso si risolve con gli stessi sei passi. Usali in ordine: trasformano un problema a parole in un programma affidabile. ¦ כל תרגיל תכנות בקורס הזה נפתר באותם שישה שלבים. השתמשו בהם לפי הסדר: הם הופכים בעיה מילולית לתוכנית שאפשר לסמוך עליה.'),
        'steps': [
            L('Read and restate: say in your own words what goes in (the inputs), what must come out (the output) and its units. ¦ Lire et reformuler : dites avec vos mots ce qui entre (les données), ce qui doit sortir (le résultat) et ses unités. ¦ Leer y reformular: di con tus palabras qué entra (los datos), qué debe salir (el resultado) y sus unidades. ¦ اقرأ وأعد الصياغة: قل بكلماتك ما المدخلات، وما المخرجات المطلوبة ووحداتها. ¦ Leggere e riformulare: di’ con parole tue che cosa entra (i dati), che cosa deve uscire (il risultato) e le sue unità. ¦ לקרוא ולנסח מחדש: אמרו במילים שלכם מה נכנס (הקלט), מה צריך לצאת (הפלט) ובאילו יחידות.'),
            L('Work one case by hand: pick small, easy numbers and get the answer on paper first. That answer is your first test. ¦ Traiter un cas à la main : choisissez de petits nombres simples et trouvez d’abord la réponse sur papier. Cette réponse est votre premier test. ¦ Resolver un caso a mano: elige números pequeños y sencillos y obtén primero la respuesta en papel. Esa respuesta es tu primera prueba. ¦ حلّ حالة واحدة بيدك: اختر أعدادًا صغيرة وسهلة واحصل على الجواب على الورق أولًا. هذا الجواب هو اختبارك الأول. ¦ Risolvere un caso a mano: scegli numeri piccoli e semplici e trova prima la risposta su carta. Quella risposta è il tuo primo test. ¦ לפתור מקרה אחד ביד: בחרו מספרים קטנים ופשוטים ומצאו קודם את התשובה על הנייר. התשובה הזאת היא הבדיקה הראשונה שלכם.'),
            L('Plan the steps: list them in plain words (read, decide, repeat, compute, print) and name the variables you will need. ¦ Planifier les étapes : listez-les en mots simples (lire, décider, répéter, calculer, afficher) et nommez les variables nécessaires. ¦ Planificar los pasos: enuméralos con palabras sencillas (leer, decidir, repetir, calcular, imprimir) y nombra las variables que necesitarás. ¦ خطّط للخطوات: اكتبها بكلمات بسيطة (اقرأ، قرّر، كرّر، احسب، اطبع) وسمِّ المتغيرات التي ستحتاجها. ¦ Pianificare i passi: elencali con parole semplici (leggi, decidi, ripeti, calcola, stampa) e dai un nome alle variabili che ti serviranno. ¦ לתכנן את השלבים: רשמו אותם במילים פשוטות (לקרוא, להחליט, לחזור, לחשב, להדפיס) ותנו שמות למשתנים שתצטרכו.'),
            L('Write a little, run a little: write a few lines, run them and print what you have before adding more. ¦ Écrire un peu, exécuter un peu : écrivez quelques lignes, exécutez-les et affichez ce que vous avez avant d’ajouter la suite. ¦ Escribir un poco, ejecutar un poco: escribe unas pocas líneas, ejecútalas e imprime lo que tienes antes de añadir más. ¦ اكتب قليلًا وشغّل قليلًا: اكتب بضعة أسطر، وشغّلها، واطبع ما لديك قبل أن تضيف المزيد. ¦ Scrivere poco, eseguire poco: scrivi poche righe, eseguile e stampa ciò che hai prima di aggiungere altro. ¦ לכתוב קצת, להריץ קצת: כתבו כמה שורות, הריצו אותן והדפיסו מה שיש לפני שמוסיפים עוד.'),
            L('Test with the hand case, then with an edge case: zero, a negative number, an empty list or the exact boundary of an if. ¦ Tester avec le cas fait à la main, puis avec un cas limite : zéro, un nombre négatif, une liste vide ou la valeur exacte d’une condition if. ¦ Probar con el caso hecho a mano y luego con un caso límite: cero, un número negativo, una lista vacía o el valor exacto del límite de un if. ¦ اختبر بالحالة التي حللتها بيدك، ثم بحالة حدّية: الصفر، أو عدد سالب، أو قائمة فارغة، أو القيمة الحدّية بالضبط لشرط if. ¦ Testare con il caso fatto a mano, poi con un caso limite: zero, un numero negativo, una lista vuota o il valore esatto di confine di un if. ¦ לבדוק עם המקרה שנפתר ביד, ואז עם מקרה קצה: אפס, מספר שלילי, רשימה ריקה או ערך הגבול המדויק של if.'),
            L('Check the result like an engineer: are the units right, is the size believable, and would a second method give the same answer? ¦ Vérifier le résultat en ingénieur : les unités sont-elles bonnes, l’ordre de grandeur vraisemblable, et une seconde méthode donnerait-elle la même réponse ? ¦ Comprobar el resultado como un ingeniero: ¿son correctas las unidades, es creíble el tamaño y daría otro método la misma respuesta? ¦ تحقّق من النتيجة كما يفعل المهندس: هل الوحدات صحيحة، وهل المقدار معقول، وهل تعطي طريقة ثانية الجواب نفسه؟ ¦ Controllare il risultato da ingegnere: le unità sono giuste, l’ordine di grandezza è credibile, e un secondo metodo darebbe la stessa risposta? ¦ לבדוק את התוצאה כמו מהנדסים: האם היחידות נכונות, האם הגודל סביר, והאם שיטה שנייה תיתן אותה תשובה?'),
        ],
        'after': L('Every unit adds its own roadmap for its kind of problem, a “Python you need” list and a “Try it” example with a hint. If a skill is rusty, open the Python Toolkit above. ¦ Chaque unité ajoute sa propre feuille de route, une liste « Le Python qu’il vous faut » et un exemple « À vous » avec un indice. Si une compétence est rouillée, ouvrez la boîte à outils Python ci-dessus. ¦ Cada unidad añade su propia hoja de ruta, una lista «El Python que necesitas» y un ejemplo «Inténtalo» con una pista. Si una habilidad está oxidada, abre la caja de herramientas de Python más arriba. ¦ تضيف كل وحدة خارطة طريق خاصة بنوع مسائلها، وقائمة «بايثون الذي تحتاجه»، ومثال «جرّب بنفسك» مع تلميح. وإذا ضعفت لديك مهارة، فافتح عُدّة بايثون أعلاه. ¦ Ogni unità aggiunge la propria tabella di marcia, un elenco «Il Python che ti serve» e un esempio «Prova tu» con un suggerimento. Se un’abilità è arrugginita, apri la cassetta degli attrezzi Python qui sopra. ¦ כל יחידה מוסיפה מפת דרכים משלה, רשימת „ה-Python שצריך” ודוגמת „נסו בעצמכם” עם רמז. אם מיומנות כלשהי חלודה, פתחו את ארגז הכלים של Python למעלה.'),
    },
    'lab': {
        'algebra': L('Python you need ¦ Le Python qu’il vous faut ¦ El Python que necesitas ¦ بايثون الذي تحتاجه ¦ Il Python che ti serve ¦ ה-Python שצריך'),
        'deeper_tb': L('Go deeper in the Python tutorial ¦ Pour approfondir dans le tutoriel Python ¦ Profundiza en el tutorial de Python ¦ للتعمق في دليل بايثون التعليمي ¦ Approfondisci nel tutorial di Python ¦ להעמקה במדריך של Python'),
    },
    'guide': None,  # filled in after the Solving Guide PDFs are on R2 (batch 3)
}
try:
    from .guide import GUIDE
    CFG['guide'] = GUIDE
except ImportError:
    pass

# the Calculus I master design (scripts/course_ux.py), Dec 14 2026
CFG['ux'] = __import__('ux_courses').UX['prog101']
