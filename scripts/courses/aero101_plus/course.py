"""AERO 101 course-level settings for scripts/aero101-toolkit.py (Dec 14 2026): toolkit heading and intro, the free
OpenStax sections the panels point to (titles and addresses checked on openstax.org, Dec 14), and the Solving Guide card."""
from .common import T

CFG = {
    'page': 'Intro_to_Aerospace_Engineering.html',
    'book': {'short': 'OpenStax University Physics 1', 'pages': 'https://openstax.org/books/university-physics-volume-1/pages/', 'secs': {}},
    'other_books': {
        'up1': {'short': 'OpenStax University Physics 1', 'pages': 'https://openstax.org/books/university-physics-volume-1/pages/',
                'secs': {'1.3': 'Unit Conversion', '1.4': 'Dimensional Analysis', '1.6': 'Significant Figures',
                         '2.2': 'Coordinate Systems and Components of a Vector'}},
        'a2e': {'short': 'OpenStax Algebra and Trigonometry 2e', 'pages': 'https://openstax.org/books/algebra-and-trigonometry-2e/pages/',
                'secs': {'1.2': 'Exponents and Scientific Notation', '1.3': 'Radicals and Rational Exponents', '4.1': 'Linear Functions',
                         '6.3': 'Logarithmic Functions', '7.1': 'Angles'}},
    },
    'toolkit': {
        'id': 'aero-toolkit',
        'title': T('Aerospace Math Toolkit', 'Boîte à outils mathématique de l’aérospatiale', 'Caja de herramientas matemáticas aeroespaciales',
                   'عُدّة الرياضيات للطيران والفضاء', 'Cassetta degli attrezzi di matematica aerospaziale', 'ארגז הכלים המתמטי לתעופה וחלל'),
        'intro': T('Short refreshers on the math this course uses every week: unit conversion, checking units, scientific notation, rearranging formulas, components, powers, natural logarithms, slopes and radians. Each has worked examples and practice you can check on this page. They add to the units and the free textbooks and do not replace them.',
                   'De courts rappels sur les mathématiques que ce cours utilise chaque semaine : conversion d’unités, vérification des unités, notation scientifique, transformation de formules, composantes, puissances, logarithme népérien, pentes et radians. Chacun comporte des exemples corrigés et des exercices vérifiables sur cette page. Ils complètent les unités et les manuels gratuits sans les remplacer.',
                   'Repasos breves de las matemáticas que este curso usa cada semana: conversión de unidades, comprobación de unidades, notación científica, despeje de fórmulas, componentes, potencias, logaritmo natural, pendientes y radianes. Cada uno tiene ejemplos resueltos y práctica que puedes comprobar en esta página. Complementan las unidades y los libros gratuitos, no los sustituyen.',
                   'مراجعات قصيرة للرياضيات التي يستخدمها هذا المقرر كل أسبوع: تحويل الوحدات، والتحقق من الوحدات، والصيغة العلمية، وإعادة ترتيب الصيغ، والمركبات، والقوى، واللوغاريتم الطبيعي، والميل، والراديان. ولكلٍّ منها أمثلة محلولة وتمارين يمكنك التحقق منها في هذه الصفحة. وهي تُكمل الوحدات والكتب المجانية ولا تحلّ محلها.',
                   'Brevi ripassi della matematica che questo corso usa ogni settimana: conversione di unità, controllo delle unità, notazione scientifica, formule inverse, componenti, potenze, logaritmo naturale, pendenze e radianti. Ognuno ha esempi svolti ed esercizi verificabili in questa pagina. Integrano le unità e i libri gratuiti senza sostituirli.',
                   'רענונים קצרים במתמטיקה שהקורס הזה משתמש בה בכל שבוע: המרת יחידות, בדיקת יחידות, כתיב מדעי, חילוץ משתנה מנוסחה, רכיבים, חזקות, לוגריתם טבעי, שיפועים ורדיאנים. לכל אחד דוגמאות פתורות ותרגול שאפשר לבדוק בעמוד הזה. הם מוסיפים על היחידות ועל ספרי הלימוד החינמיים ואינם מחליפים אותם.'),
    },
    'guide': {
        'title': T('Saving Planets AERO 101 Solving Guide', 'Guide de résolution Saving Planets, AERO 101', 'Guía de resolución Saving Planets de AERO 101',
                   'دليل الحل من Saving Planets لمقرر AERO 101', 'Guida alla risoluzione Saving Planets di AERO 101', 'מדריך הפתרון של Saving Planets ל־AERO 101'),
        'card': T('(PDF, {pages} pages). The six-step method, then every unit’s key equations, worked examples, practice set and common misconceptions in one printable file, each unit with its free NASA or FAA reading, and an answer key at the end. Free original Saving Planets work.',
                  '(PDF, {pages} pages). La méthode en six étapes, puis les équations clés, les exemples résolus, la série d’exercices et les erreurs courantes de chaque unité dans un seul fichier imprimable, chaque unité avec sa lecture gratuite de la NASA ou de la FAA, et un corrigé à la fin. Œuvre originale et gratuite de Saving Planets.',
                  '(PDF, {pages} páginas). El método de seis pasos y, después, las ecuaciones clave, los ejemplos resueltos, la serie de práctica y los errores comunes de cada unidad en un solo archivo imprimible, cada unidad con su lectura gratuita de la NASA o la FAA, y una clave de respuestas al final. Obra original y gratuita de Saving Planets.',
                  '(PDF، {pages} صفحة). طريقة الخطوات الست، ثم المعادلات الأساسية والأمثلة المحلولة ومجموعة التمارين والأخطاء الشائعة لكل وحدة في ملف واحد قابل للطباعة، ولكل وحدة قراءتها المجانية من NASA أو FAA، مع مفتاح للإجابات في النهاية. عمل أصلي مجاني من Saving Planets.',
                  '(PDF, {pages} pagine). Il metodo in sei passi, poi le equazioni chiave, gli esempi svolti, la serie di esercizi e gli errori comuni di ogni unità in un unico file stampabile, ogni unità con la sua lettura gratuita della NASA o della FAA, e le soluzioni alla fine. Opera originale e gratuita di Saving Planets.',
                  '(PDF, {pages} עמודים). שיטת ששת השלבים, ואחריה המשוואות המרכזיות, הדוגמאות הפתורות, סדרת התרגול והטעויות הנפוצות של כל יחידה בקובץ אחד להדפסה, לכל יחידה הקריאה החינמית שלה מ־NASA או מ־FAA, ומפתח תשובות בסוף. יצירה מקורית וחינמית של Saving Planets.'),
    },
}
