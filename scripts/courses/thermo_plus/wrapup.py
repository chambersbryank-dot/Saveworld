#!/usr/bin/env python3
"""Thermodynamics (ENGR 320) wrap-up, Dec 24 2026: lecture films, numbered captions and "Need a refresher?" in six languages.

    python3 scripts/courses/thermo_plus/wrapup.py          write the six pages, the formula file and the film metadata

Input = the approved six pages at BASE (after #846), read from git, so a rerun gives the same result. Run it after any
rebuild with review/build.py or review/build_i18n.py (set BASE to that commit), then scripts/build-critical.py.

1. Films: 11 lectures, one "Start here" film per unit (two in Unit 10). They replace the four "Watch the lecture" boxes.
   Same player, caption and citation markup as Dynamics (scripts/tplus.py). Nothing loads from YouTube until Play is pressed.
2. Companion lectures stay as text with a source number. A lecture that is now the unit's film leaves the list, and the
   rest are numbered after the films (Video 1.2, 1.3), so no number is used twice.
3. Refresher: a Thermodynamics Toolkit made of six panels already approved on Physics I, Calculus II and Chemistry I, and one
   "Need a refresher?" line per unit. Changes to the panels are listed in panels().
   Formulas need KaTeX for Node: NODE_PATH=<folder with katex> python3 …
4. Sources are renumbered in order of first appearance, with back-links; sources that are no longer cited leave the list.

Where the film facts come from (read Dec 24 2026):
  video IDs and licenses: each lecture's page on ocw.mit.edu (CC BY-NC-SA 4.0), oyc.yale.edu (CC BY-NC-SA 3.0 US) and
    nptel.ac.in/courses/101104067 (the course page says "Creative Commons Attribution-NonCommercial-ShareAlike", no version)
  titles on YouTube and embedding: oEmbed, film-posters workflow run 51627390758
  lengths: NPTEL lesson pages; MIT 5.60 course listings; Yale from Propulsion.html (#521)
  dates: the exact day where a published record gives it (MIT lectures 1 and 9, Yale); otherwise only the year
    (MIT 5.60: 2008; NPTEL course 101104067: 2017). An exact day is never guessed.
"""
import copy
import html
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path[:0] = [str(ROOT / 'scripts'), str(ROOT / 'scripts' / 'courses')]
import tplus  # noqa: E402
from tplus import AW, FN, E, LAB, L, T  # noqa: E402
from calc2_plus.course import CFG as CALC2  # noqa: E402
from calc2_plus.toolkit import PANELS as C2  # noqa: E402
from chem1_plus.course import CFG as CHEM  # noqa: E402
from chem1_plus.toolkit import PANELS as CH1  # noqa: E402
from dynamics_plus.review.build_i18n import UI  # noqa: E402
from glossary_dl import regroup  # noqa: E402
from kx_external import externalize  # noqa: E402
from phys1_plus.course import CFG as PHYS, FILM_META  # noqa: E402
from phys1_plus.toolkit import PANELS as P1  # noqa: E402

PAGE = 'Thermodynamics.html'
BASE = '9a98e55dade0339baaf943cf07369047dfbb869a'   # origin/main, Dec 24 2026 06:15 HST (#851)
LANGS = ['en', 'fr', 'es', 'ar', 'it', 'he']
RTL = ('ar', 'he')
CC = 'https://creativecommons.org/licenses/by-nc-sa/4.0/'
NPTEL = 'https://nptel.ac.in/courses/101104067'

# ---------------------------------------------------------------- films
MIT = 'MIT 5.60 Thermodynamics & Kinetics (Spring 2008), MIT OpenCourseWare'
YALE = 'PHYS 200 Fundamentals of Physics I (Fall 2006), Open Yale Courses'
IITK = 'Engineering Thermodynamics (2017), IIT Kanpur / NPTEL'
# id: (title on the publisher's own lecture page, series, date: YYYY-MM-DD or YYYY)
FILMS = {
    'kLqduWF6GXE': ('Lecture 1: State of a system, 0th law, equation of state', MIT, '2008-12-12'),
    '6kBqi9vVC6s': ('Lecture 18: Phase equilibria — one component', MIT, '2008'),
    'TDqx8Zv1rRo': ('Lecture 2: Work, heat, first law', MIT, '2008'),
    'RrVq7Yduz2g': ('Lecture 3: Internal energy, expansion work', MIT, '2008'),
    'l2Nlx38SWaI': ('Energy balance for steady flow devices', IITK, '2017'),
    'DeNBWsZHXTE': ("Lecture 23: The Second Law of Thermodynamics and Carnot's Engine", YALE, '2008-09-22'),
    'DqEmrt_xQTg': ('Lecture 9: Entropy and the Clausius inequality', MIT, '2008-12-12'),
    'lk6fkaFzB0U': ('Exergy and second law efficiency', IITK, '2017'),
    'cyWkkqpEhsw': ('Analysis of Brayton cycle', IITK, '2017'),
    'hadWoBmYJV4': ('Rankine and Carnot vapor power cycles', IITK, '2017'),
    'ZmgsxqKp0wQ': ('Refrigeration cycles', IITK, '2017'),
}
WHO = {MIT: 'MIT OpenCourseWare', YALE: 'Shankar, R.', IITK: 'Singh, J. K.'}
PLAT = {MIT: 'YouTube', YALE: 'YaleCourses', IITK: 'NPTEL, IIT Kanpur'}
# companion lectures (lectures.json) that are now a film: NPTEL lesson number
NOW_FILM = {'967', '982', '990', '992', '994'}

UNIT_FILMS = {
 1: [('kLqduWF6GXE', T(
    'What a system and its surroundings are, which properties fix a state, and how the zeroth law makes thermometers work.',
    'Ce que sont un système et le milieu extérieur, quelles propriétés fixent un état, et comment le principe zéro permet aux thermomètres de fonctionner.',
    'Qué son un sistema y su entorno, qué propiedades fijan un estado y cómo la ley cero hace que funcionen los termómetros.',
    'ما النظام وما محيطه، وأي الخواص تحدد الحالة، وكيف يجعل القانون الصفري موازين الحرارة تعمل.',
    'Che cosa sono un sistema e l’ambiente, quali proprietà fissano uno stato e come il principio zero fa funzionare i termometri.',
    'מהן מערכת וסביבתה, אילו תכונות קובעות מצב, ואיך חוק האפס מאפשר למדחומים לעבוד.'))],
 2: [('6kBqi9vVC6s', T(
    'When a pure substance is solid, liquid or vapor, and what holds when two phases exist together.',
    'Quand un corps pur est solide, liquide ou vapeur, et ce qui est vrai lorsque deux phases coexistent.',
    'Cuándo una sustancia pura es sólida, líquida o vapor, y qué se cumple cuando coexisten dos fases.',
    'متى تكون المادة النقية صلبة أو سائلة أو بخارًا، وما الذي يتحقق عندما يوجد طوران معًا.',
    'Quando una sostanza pura è solida, liquida o vapore, e che cosa vale quando due fasi coesistono.',
    'מתי חומר טהור הוא מוצק, נוזל או קיטור, ומה מתקיים כששתי פאזות נמצאות יחד.'))],
 3: [('TDqx8Zv1rRo', T(
    'Work and heat as path functions, and the first law. Watch the sign: this lecture counts work done on the system as positive, while this course counts work done by the system as positive.',
    'Le travail et la chaleur comme grandeurs de chemin, et le premier principe. Attention au signe : ce cours vidéo compte positivement le travail reçu par le système, alors que le présent cours compte positivement le travail fourni par le système.',
    'El trabajo y el calor como funciones de trayectoria, y la primera ley. Cuidado con el signo: esta clase toma como positivo el trabajo hecho sobre el sistema, mientras que este curso toma como positivo el trabajo hecho por el sistema.',
    'الشغل والحرارة بوصفهما دالتين للمسار، والقانون الأول. انتبه إلى الإشارة: تعدّ هذه المحاضرة الشغل المبذول على النظام موجبًا، بينما يعدّ هذا المقرر الشغل الذي يبذله النظام موجبًا.',
    'Lavoro e calore come funzioni di percorso, e il primo principio. Attenzione al segno: questa lezione considera positivo il lavoro compiuto sul sistema, mentre questo corso considera positivo il lavoro compiuto dal sistema.',
    'עבודה וחום כפונקציות מסלול, והחוק הראשון. שימו לב לסימן: בהרצאה הזאת עבודה שנעשית על המערכת היא חיובית, ואילו בקורס הזה עבודה שהמערכת עושה היא חיובית.'))],
 4: [('RrVq7Yduz2g', T(
    'Internal energy and the work of an expanding gas. The lecture writes ΔU = q + w, with w the work done on the system; it is the same law as Q − W = ΔU in this course.',
    'L’énergie interne et le travail d’un gaz qui se détend. Le cours vidéo écrit ΔU = q + w, où w est le travail reçu par le système ; c’est la même loi que Q − W = ΔU dans le présent cours.',
    'La energía interna y el trabajo de un gas que se expande. La clase escribe ΔU = q + w, donde w es el trabajo hecho sobre el sistema; es la misma ley que Q − W = ΔU en este curso.',
    'الطاقة الداخلية وشغل غاز يتمدد. تكتب المحاضرة ΔU = q + w حيث w هو الشغل المبذول على النظام؛ وهو القانون نفسه Q − W = ΔU في هذا المقرر.',
    'L’energia interna e il lavoro di un gas che si espande. La lezione scrive ΔU = q + w, dove w è il lavoro compiuto sul sistema; è la stessa legge di Q − W = ΔU in questo corso.',
    'אנרגיה פנימית והעבודה של גז מתפשט. ההרצאה כותבת ΔU = q + w, כאשר w היא העבודה שנעשית על המערכת; זה אותו חוק כמו Q − W = ΔU בקורס הזה.'))],
 5: [('l2Nlx38SWaI', T(
    'Mass and energy balances for the steady-flow devices of a power plant, such as turbines and compressors.',
    'Les bilans de masse et d’énergie des dispositifs en écoulement permanent d’une centrale, comme les turbines et les compresseurs.',
    'Balances de masa y energía para los dispositivos de flujo estacionario de una central, como turbinas y compresores.',
    'موازنات الكتلة والطاقة لأجهزة التدفق المستقر في محطة القدرة، مثل التوربينات والضواغط.',
    'Bilanci di massa e di energia per i dispositivi in regime stazionario di una centrale, come turbine e compressori.',
    'מאזני מסה ואנרגיה להתקני זרימה יציבה בתחנת כוח, כמו טורבינות ומדחסים.'))],
 6: [('DeNBWsZHXTE', T(
    'Why some processes never run backward, how the Carnot engine works, and why it sets the upper limit on efficiency.',
    'Pourquoi certaines transformations ne se produisent jamais à l’envers, comment fonctionne le moteur de Carnot et pourquoi il fixe la limite supérieure du rendement.',
    'Por qué algunos procesos nunca ocurren al revés, cómo funciona la máquina de Carnot y por qué fija el límite superior de la eficiencia.',
    'لماذا لا تحدث بعض العمليات في الاتجاه المعاكس أبدًا، وكيف يعمل محرك كارنو، ولماذا يضع الحد الأعلى للكفاءة.',
    'Perché alcune trasformazioni non avvengono mai al contrario, come funziona la macchina di Carnot e perché fissa il limite superiore del rendimento.',
    'מדוע יש תהליכים שלעולם אינם מתרחשים לאחור, איך פועל מנוע קרנו, ומדוע הוא קובע את הגבול העליון של הנצילות.'))],
 7: [('DqEmrt_xQTg', T(
    'Where entropy comes from, and how the Clausius inequality separates reversible processes from irreversible ones.',
    'D’où vient l’entropie, et comment l’inégalité de Clausius distingue les transformations réversibles des transformations irréversibles.',
    'De dónde sale la entropía y cómo la desigualdad de Clausius separa los procesos reversibles de los irreversibles.',
    'من أين تأتي الإنتروبيا، وكيف تميّز متباينة كلاوزيوس العمليات العكوسة من غير العكوسة.',
    'Da dove viene l’entropia e come la disuguaglianza di Clausius distingue le trasformazioni reversibili da quelle irreversibili.',
    'מהיכן מגיעה האנטרופיה, ואיך אי־שוויון קלאוזיוס מבדיל בין תהליכים הפיכים לבלתי הפיכים.'))],
 8: [('lk6fkaFzB0U', T(
    'The exergy of heat from a hot source, and why second-law efficiency tells you more than first-law efficiency.',
    'L’exergie de la chaleur d’une source chaude, et pourquoi le rendement du second principe en dit plus que celui du premier.',
    'La exergía del calor de una fuente caliente, y por qué la eficiencia de segunda ley dice más que la de primera ley.',
    'إكسيرجي الحرارة القادمة من مصدر ساخن، ولماذا تخبرك كفاءة القانون الثاني بأكثر مما تخبرك به كفاءة القانون الأول.',
    'L’exergia del calore di una sorgente calda, e perché il rendimento di secondo principio dice di più di quello di primo principio.',
    'האקסרגיה של חום ממקור חם, ומדוע נצילות לפי החוק השני אומרת יותר מנצילות לפי החוק הראשון.'))],
 9: [('cyWkkqpEhsw', T(
    'The four processes of the ideal Brayton cycle, its thermal efficiency, and a worked example with a pressure ratio of 12.',
    'Les quatre transformations du cycle de Brayton idéal, son rendement thermique et un exemple résolu avec un rapport de pression de 12.',
    'Los cuatro procesos del ciclo Brayton ideal, su eficiencia térmica y un ejemplo resuelto con una relación de presiones de 12.',
    'العمليات الأربع في دورة برايتون المثالية وكفاءتها الحرارية، ومثال محلول بنسبة ضغط تساوي 12.',
    'Le quattro trasformazioni del ciclo Brayton ideale, il suo rendimento termico e un esempio svolto con rapporto di pressione 12.',
    'ארבעת התהליכים של מחזור בריטון האידאלי, הנצילות התרמית שלו ודוגמה פתורה עם יחס לחצים של 12.'))],
 10: [('hadWoBmYJV4', T(
    'Why the Carnot vapor cycle is not practical, how the Rankine cycle replaces it, and how reheating raises its efficiency.',
    'Pourquoi le cycle à vapeur de Carnot n’est pas réalisable en pratique, comment le cycle de Rankine le remplace et comment la resurchauffe augmente son rendement.',
    'Por qué el ciclo de vapor de Carnot no es práctico, cómo lo sustituye el ciclo Rankine y cómo el recalentamiento eleva su eficiencia.',
    'لماذا لا تكون دورة كارنو البخارية عملية، وكيف تحل دورة رانكن محلها، وكيف ترفع إعادة التسخين كفاءتها.',
    'Perché il ciclo di Carnot a vapore non è praticabile, come lo sostituisce il ciclo Rankine e come il risurriscaldamento ne aumenta il rendimento.',
    'מדוע מחזור קרנו בקיטור אינו מעשי, איך מחזור רנקין מחליף אותו, ואיך חימום חוזר מעלה את נצילותו.')),
      ('ZmgsxqKp0wQ', T(
    'The refrigeration cycle as a power cycle in reverse: evaporator, compressor, condenser and expansion, with a look at refrigerants.',
    'Le cycle frigorifique comme cycle moteur inversé : évaporateur, compresseur, condenseur et détente, avec un aperçu des fluides frigorigènes.',
    'El ciclo de refrigeración como un ciclo de potencia al revés: evaporador, compresor, condensador y expansión, con un repaso a los refrigerantes.',
    'دورة التبريد بوصفها دورة قدرة معكوسة: المبخر والضاغط والمكثف والتمدد، مع نظرة إلى مواد التبريد.',
    'Il ciclo frigorifero come ciclo di potenza invertito: evaporatore, compressore, condensatore ed espansione, con uno sguardo ai refrigeranti.',
    'מחזור הקירור כמחזור כוח הפוך: מאייד, מדחס, מעבה והתפשטות, עם מבט על חומרי הקירור.'))],
}
NPTEL_NOTE = T(
    'Linked for free study only; Saving Planets is not affiliated with or endorsed by NPTEL or IIT Kanpur.',
    'Lien proposé pour l’étude gratuite uniquement ; Saving Planets n’est ni affilié à NPTEL ou à l’IIT Kanpur ni approuvé par eux.',
    'Enlazado solo para estudio gratuito; Saving Planets no está afiliado a NPTEL ni al IIT Kanpur ni cuenta con su respaldo.',
    'الرابط للدراسة المجانية فقط؛ Saving Planets غير تابع لـ NPTEL أو IIT Kanpur ولا يحظى بتأييدهما.',
    'Collegato solo per lo studio gratuito; Saving Planets non è affiliato a NPTEL o all’IIT Kanpur né approvato da loro.',
    'מקושר ללימוד חינמי בלבד; Saving Planets אינו קשור ל־NPTEL או ל־IIT Kanpur ואינו מאושר על ידם.')

# ---------------------------------------------------------------- refresher
REFRESH = {1: ['tk-units', 'tk-prop'], 2: ['tk-prop', 'tk-units'], 3: ['tk-antideriv', 'tk-explog'], 4: ['tk-heat', 'tk-units'],
           5: ['tk-quad', 'tk-units'], 6: ['tk-units', 'tk-prop'], 7: ['tk-explog', 'tk-antideriv'], 8: ['tk-heat', 'tk-explog'],
           9: ['tk-explog', 'tk-prop'], 10: ['tk-units', 'tk-prop']}
REFRESH_LINE = T('Need a refresher? Review {links} in the Thermodynamics Toolkit.',
                 'Besoin d’un rappel ? Revoyez {links} dans la boîte à outils de Thermodynamique.',
                 '¿Necesitas un repaso? Revisa {links} en la caja de herramientas de Termodinámica.',
                 'تحتاج إلى مراجعة؟ راجع {links} في عُدّة الديناميكا الحرارية.',
                 'Ti serve un ripasso? Rivedi {links} nella cassetta degli attrezzi di Termodinamica.',
                 'צריכים רענון? חזרו על {links} בארגז הכלים של תרמודינמיקה.')
TOOLKIT = {
    'id': 'thermo-toolkit',
    'title': T('Thermodynamics Toolkit', 'Boîte à outils de Thermodynamique', 'Caja de herramientas de Termodinámica', 'عُدّة الديناميكا الحرارية',
               'Cassetta degli attrezzi di Termodinamica', 'ארגז הכלים של תרמודינמיקה'),
    'intro': T('Short refreshers on the units, algebra, calculus and heat calculations from Physics I, Calculus and Chemistry that Thermodynamics uses every week, with worked examples and practice you can check on this page. They add to the textbooks and do not replace them: each one names the section to read.',
               'De courts rappels sur les unités, l’algèbre, le calcul intégral et les calculs de chaleur de Physique I, d’Analyse et de Chimie dont Thermodynamique se sert chaque semaine, avec des exemples résolus et des exercices que vous pouvez vérifier sur cette page. Ils complètent les manuels sans les remplacer : chacun indique la section à lire.',
               'Repasos breves de las unidades, el álgebra, el cálculo y los cálculos de calor de Física I, Cálculo y Química que Termodinámica usa cada semana, con ejemplos resueltos y práctica que puedes comprobar en esta página. Complementan los libros de texto y no los sustituyen: cada uno indica la sección que hay que leer.',
               'مراجعات قصيرة للوحدات والجبر والتفاضل والتكامل وحسابات الحرارة من مقررات الفيزياء 1 والتفاضل والتكامل والكيمياء، التي يستخدمها مقرر الديناميكا الحرارية كل أسبوع، مع أمثلة محلولة وتمارين يمكنك التحقق منها في هذه الصفحة. إنها تكمّل الكتب المقررة ولا تحل محلها: كل واحدة تذكر القسم الذي يجب قراءته.',
               'Brevi ripassi su unità, algebra, analisi e calcoli del calore di Fisica I, Analisi e Chimica che Termodinamica usa ogni settimana, con esempi svolti ed esercizi che puoi verificare in questa pagina. Integrano i libri di testo senza sostituirli: ognuno indica la sezione da leggere.',
               'רענונים קצרים על יחידות, אלגברה, חשבון אינפיניטסימלי וחישובי חום מפיזיקה 1, מחדו״א ומכימיה, שהקורס תרמודינמיקה משתמש בהם בכל שבוע, עם דוגמאות פתורות ותרגול שאפשר לבדוק בעמוד הזה. הם משלימים את ספרי הלימוד ואינם מחליפים אותם: כל אחד מציין את הסעיף שצריך לקרוא.'),
}
# plain strings of the panels that hold English words: the words in the five other languages (en = as it was)
WORDS = {
    't = 3.04 s  or  t = −1.00 s': T('t = 3.04 s or t = −1.00 s', 't = 3.04 s ou t = −1.00 s', 't = 3.04 s o t = −1.00 s', 't = 3.04 s أو t = −1.00 s', 't = 3.04 s oppure t = −1.00 s', 't = 3.04 s או t = −1.00 s'),
    'T − 2a = 8 and T + 3a = 12': T('T − 2a = 8 and T + 3a = 12', 'T − 2a = 8 et T + 3a = 12', 'T − 2a = 8 y T + 3a = 12', 'T − 2a = 8 و T + 3a = 12', 'T − 2a = 8 e T + 3a = 12', 'T − 2a = 8 וגם T + 3a = 12'),
    '(T + 3a) − (T − 2a) = 12 − 8, so 5a = 4': T('(T + 3a) − (T − 2a) = 12 − 8, so 5a = 4', '(T + 3a) − (T − 2a) = 12 − 8, donc 5a = 4', '(T + 3a) − (T − 2a) = 12 − 8, así que 5a = 4', '(T + 3a) − (T − 2a) = 12 − 8، إذن 5a = 4', '(T + 3a) − (T − 2a) = 12 − 8, quindi 5a = 4', '(T + 3a) − (T − 2a) = 12 − 8, ולכן 5a = 4'),
    'a = 0.8, then T = 8 + 2 × 0.8 = 9.6': T('a = 0.8, then T = 8 + 2 × 0.8 = 9.6', 'a = 0.8, puis T = 8 + 2 × 0.8 = 9.6', 'a = 0.8, luego T = 8 + 2 × 0.8 = 9.6', 'a = 0.8، ثم T = 8 + 2 × 0.8 = 9.6', 'a = 0.8, poi T = 8 + 2 × 0.8 = 9.6', 'a = 0.8, ואז T = 8 + 2 × 0.8 = 9.6'),
    '(x − 2)(x − 3) = 0, so x = 2 or x = 3': T('(x − 2)(x − 3) = 0, so x = 2 or x = 3', '(x − 2)(x − 3) = 0, donc x = 2 ou x = 3', '(x − 2)(x − 3) = 0, así que x = 2 o x = 3', '(x − 2)(x − 3) = 0، إذن x = 2 أو x = 3', '(x − 2)(x − 3) = 0, quindi x = 2 oppure x = 3', '(x − 2)(x − 3) = 0, ולכן x = 2 או x = 3'),
    '3x = 9, so x = 3 and y = 1': T('3x = 9, so x = 3 and y = 1', '3x = 9, donc x = 3 et y = 1', '3x = 9, así que x = 3 e y = 1', '3x = 9، إذن x = 3 و y = 1', '3x = 9, quindi x = 3 e y = 1', '3x = 9, ולכן x = 3 וגם y = 1'),
    'v(0) = 2 gives C = 2': T('v(0) = 2 gives C = 2', 'v(0) = 2 donne C = 2', 'v(0) = 2 da C = 2', 'v(0) = 2 يعطي C = 2', 'v(0) = 2 dà C = 2', 'v(0) = 2 נותן C = 2'),
    '1/4 = (R/r)², so r/R = 2': T('1/4 = (R/r)², so r/R = 2', '1/4 = (R/r)², donc r/R = 2', '1/4 = (R/r)², así que r/R = 2', '1/4 = (R/r)²، إذن r/R = 2', '1/4 = (R/r)², quindi r/R = 2', '1/4 = (R/r)², ולכן r/R = 2'),
    'P ∝ area ∝ r²': T('P ∝ A ∝ r²', 'P ∝ A ∝ r²', 'P ∝ A ∝ r²', 'P ∝ A ∝ r²', 'P ∝ A ∝ r²', 'P ∝ A ∝ r²'),
    # q_water, q_metal: language-free indices, w for the water and m for the metal
    'q_water = 100.0 × 4.184 × 2.0 = 836.8 J': 'q_w = 100.0 × 4.184 × 2.0 = 836.8 J',
    'q_metal = −836.8 J = 25.0 × c × (24.0 − 100.0)': 'q_m = −q_w = −836.8 J = 25.0 × c × (24.0 − 100.0)',
}


def panels():
    """the six approved panels, with these changes for this course (everything else is word for word):
      explog: the two lines about growth and decay in Calculus II now say what Thermodynamics uses logarithms for
      heat: ΔT is written T₂ − T₁ in the formula and the text (worded subscripts broke in French, Arabic and Hebrew), same meaning
      all: numbers written as on this course's pages (decimal point), and the few English words left in worked steps translated"""
    pick = {p['id']: copy.deepcopy(p) for src, ids in ((P1, ('tk-units', 'tk-prop', 'tk-quad', 'tk-antideriv')), (C2, ('tk-explog',)), (CH1, ('tk-heat',)))
            for p in src if p['id'] in ids}
    x = pick['tk-explog']
    x['explain'] = [
        T('eˣ and ln x undo each other. Logarithms turn products into sums and powers into multiples, and ln(a/b) = ln a − ln b. That is how you handle terms such as ln(V₂/V₁) and ln(T₂/T₁) in this course.',
          'eˣ et ln x se défont mutuellement. Les logarithmes changent les produits en sommes et les puissances en multiples, et ln(a/b) = ln a − ln b. C’est ainsi que l’on traite les termes comme ln(V₂/V₁) et ln(T₂/T₁) dans ce cours.',
          'eˣ y ln x se deshacen mutuamente. Los logaritmos convierten productos en sumas y potencias en múltiplos, y ln(a/b) = ln a − ln b. Así se trabajan términos como ln(V₂/V₁) y ln(T₂/T₁) en este curso.',
          'eˣ وln x دالتان عكسيتان. تحوّل اللوغاريتمات الضرب إلى جمع والقوى إلى مضاعفات، وتكون ln(a/b) = ln a − ln b. وبهذا تتعامل مع حدود مثل ln(V₂/V₁) وln(T₂/T₁) في هذا المقرر.',
          'eˣ e ln x si annullano a vicenda. I logaritmi trasformano prodotti in somme e potenze in multipli, e ln(a/b) = ln a − ln b. Così si trattano termini come ln(V₂/V₁) e ln(T₂/T₁) in questo corso.',
          'eˣ ו־ln x מבטלות זו את זו. לוגריתמים הופכים מכפלות לסכומים וחזקות לכפולות, ומתקיים ln(a/b) = ln a − ln b. כך מטפלים בקורס הזה באיברים כמו ln(V₂/V₁) ו־ln(T₂/T₁).'),
        T('To solve for a quantity inside a logarithm, exponentiate both sides: ln y = c gives y = eᶜ. To solve for a quantity raised to a power, take the logarithm or the matching root of both sides.',
          'Pour isoler une grandeur placée dans un logarithme, passez à l’exponentielle des deux côtés : ln y = c donne y = eᶜ. Pour isoler une grandeur élevée à une puissance, prenez le logarithme ou la racine correspondante des deux côtés.',
          'Para despejar una cantidad dentro de un logaritmo, aplica la exponencial a ambos lados: ln y = c da y = eᶜ. Para despejar una cantidad elevada a una potencia, toma el logaritmo o la raíz correspondiente en ambos lados.',
          'لإيجاد كمية داخل لوغاريتم، خذ الأسية للطرفين: ln y = c يعطي y = eᶜ. ولإيجاد كمية مرفوعة إلى قوة، خذ لوغاريتم الطرفين أو الجذر المناسب لهما.',
          'Per ricavare una grandezza dentro un logaritmo, prendi l’esponenziale di entrambi i membri: ln y = c dà y = eᶜ. Per ricavare una grandezza elevata a una potenza, prendi il logaritmo o la radice corrispondente di entrambi i membri.',
          'כדי לבודד גודל שנמצא בתוך לוגריתם, העלו את שני האגפים כחזקה של e: ‏ln y = c נותן y = eᶜ. כדי לבודד גודל שמועלה בחזקה, הפעילו על שני האגפים לוגריתם או את השורש המתאים.')]
    h = pick['tk-heat']
    h['tex'], h['textx'] = r'q=mc\,\Delta T,\qquad \Delta T=T_2-T_1', 'q = mcΔT, ΔT = T₂ − T₁'
    h['read'] = ('ch2e', h['read'])
    h['explain'] = [
        T('The heat needed to change a temperature is q = mcΔT, with ΔT = T₂ − T₁ (final minus initial). The specific heat c of liquid water is 4.184 J/(g·°C). A positive q means the sample absorbed heat; a negative q means it released heat.',
          'La chaleur nécessaire pour changer une température est q = mcΔT, avec ΔT = T₂ − T₁ (finale moins initiale). La chaleur massique c de l’eau liquide est 4.184 J/(g·°C). Un q positif signifie que l’échantillon a absorbé de la chaleur ; un q négatif, qu’il en a cédé.',
          'El calor necesario para cambiar una temperatura es q = mcΔT, con ΔT = T₂ − T₁ (final menos inicial). El calor específico c del agua líquida es 4.184 J/(g·°C). Un q positivo significa que la muestra absorbió calor; uno negativo, que lo cedió.',
          'الحرارة اللازمة لتغيير درجة الحرارة هي q = mcΔT حيث ΔT = T₂ − T₁ (النهائية ناقص الابتدائية). والحرارة النوعية c للماء السائل هي 4.184 J/(g·°C). تعني q الموجبة أن العيّنة امتصت حرارة، وتعني السالبة أنها فقدت حرارة.',
          'Il calore necessario per cambiare una temperatura è q = mcΔT, con ΔT = T₂ − T₁ (finale meno iniziale). Il calore specifico c dell’acqua liquida è 4.184 J/(g·°C). Un q positivo significa che il campione ha assorbito calore; uno negativo, che ne ha ceduto.',
          'החום הדרוש לשינוי טמפרטורה הוא q = mcΔT, כאשר ΔT = T₂ − T₁ (סופית פחות התחלתית). החום הסגולי c של מים נוזליים הוא 4.184 J/(g·°C). ערך q חיובי פירושו שהדגימה קלטה חום; ערך שלילי פירושו שהיא פלטה חום.'),
        T('In an insulated cup, the heat lost by the hot object equals the heat gained by the water, so the two values of q add up to zero. Keep every ΔT as final minus initial, and solve for the unknown.',
          'Dans un gobelet isolé, la chaleur cédée par l’objet chaud est égale à la chaleur reçue par l’eau : la somme des deux valeurs de q est donc nulle. Gardez chaque ΔT comme final moins initial, puis isolez l’inconnue.',
          'En un vaso aislado, el calor cedido por el objeto caliente es igual al calor ganado por el agua, así que los dos valores de q suman cero. Mantén cada ΔT como final menos inicial y despeja la incógnita.',
          'في كأس معزول، الحرارة التي يفقدها الجسم الساخن تساوي الحرارة التي يكسبها الماء، ولذلك يكون مجموع قيمتي q صفرًا. أبقِ كل ΔT على صورة النهائية ناقص الابتدائية، ثم اعزل المجهول.',
          'In un bicchiere isolato, il calore ceduto dall’oggetto caldo è uguale al calore ricevuto dall’acqua, quindi la somma dei due valori di q è zero. Tieni ogni ΔT come finale meno iniziale e ricava l’incognita.',
          'בכוס מבודדת, החום שהגוף החם מאבד שווה לחום שהמים קולטים, ולכן סכום שני ערכי q הוא אפס. שמרו כל ΔT כסופי פחות התחלתי, ובודדו את הנעלם.')]
    h['mistake'] = (
        T('Computing ΔT as T₁ − T₂, so a warming sample gets a negative q.', 'Calculer ΔT comme T₁ − T₂, si bien qu’un échantillon qui chauffe reçoit un q négatif.',
          'Calcular ΔT como T₁ − T₂, de modo que una muestra que se calienta recibe un q negativo.', 'حساب ΔT على صورة T₁ − T₂، فتصبح q سالبة لعيّنة تسخن.',
          'Calcolare ΔT come T₁ − T₂, così un campione che si scalda riceve un q negativo.', 'לחשב את ΔT כ־T₁ − T₂, כך שדגימה שמתחממת מקבלת q שלילי.'), h['mistake'][1])
    seen = set()

    def fix(v):
        if isinstance(v, dict):
            if set(v) == set(LANGS):
                return {k: num(s, k) for k, s in v.items()}
            return {k: (s if k in ('id', 'read', 'tex', 'textx') else fix(s)) for k, s in v.items()}
        if isinstance(v, list):
            return [fix(s) for s in v]
        if isinstance(v, tuple):
            return tuple(fix(s) for s in v)
        if v in WORDS:
            seen.add(v)
            v = WORDS[v]
            if isinstance(v, dict):
                return {k: num(s, k) for k, s in v.items()}
        if isinstance(v, str):
            assert not re.search(r'\b(and|or|so|gives|then|area|water|metal)\b', v), v
            return {k: num(v, k) for k in LANGS}
        return v
    out = [fix(pick[k]) for k in ('tk-units', 'tk-prop', 'tk-quad', 'tk-antideriv', 'tk-explog', 'tk-heat')]
    assert seen == set(WORDS), set(WORDS) - seen
    return out


def num(s, lang):
    """this course writes 0.25 and 10 500 in fr, es and it (review/build_i18n.py, local()); ar and he keep the English digits"""
    if lang in ('fr', 'es', 'it'):
        s = re.sub(r'(?<!\d)0,(?=\d)', '0.', s)   # 0,000 000 602 is a decimal
        s = re.sub(r'(?<=\d),(?=\d{3}(?!\d))(?!,?(?:184|905|627)(?!\d))', '\u00a0', s)   # thousands (4,184, 4,905 and 1,627 are decimals)
        s = re.sub(r'(?<=\d)(?<!\D0)\.(?=(?:600|400|000)(?!\d))', '\u00a0', s) if lang == 'it' else s   # 3.600, 384.400.000, 1.000
        s = re.sub(r'(?<=\d),(?=\d)', '.', s)
    return re.sub(r' (?=[:;?!»])', '\u00a0', s) if lang == 'fr' else s


# ---------------------------------------------------------------- page
def git(path):
    return subprocess.run(['git', 'show', f'{BASE}:{path}'], cwd=ROOT, check=True, capture_output=True, text=True).stdout


def rd(p):
    return (ROOT / p).read_text(encoding='utf-8')


def para(s, lang, cls=''):
    h = f'<p{cls}>{E(num(s, lang))}</p>'
    return tplus.bidi_html(h) if lang in RTL else h


def cite(key):
    return f'\x04{key}\x04'


META = json.loads(rd('scripts/courses/film_meta.json'))
MAN = json.loads(rd('assets/data/media-manifest.json'))


def player(lang, n, k, fid, tier):
    title, series, date = FILMS[fid]
    url = 'https://www.youtube.com/watch?v=' + fid
    p = AW._player(lang, dict(tier=tier, id=fid, length=META[fid]['length'], kind='mit', title=title, page=url, source=series))
    if len(date) == 4:
        apa, mla = date, date
    else:
        y, m, d = map(int, date.split('-'))
        apa, mla = f'{y}, {tplus.MONTHS[m - 1]} {d}', f'{d} {tplus.MON3[m - 1]} {y}'
    p = p.replace('(n.d.)', f'({apa})').replace(', n.d., ', f', {mla}, ')
    p = p.replace(f'<p class="crs-film-note">{E(AW.CITE_ND[lang])}</p>', '', 1)
    p = p.replace('<figure class="crs-film crs-film-deep" data-id=', '<figure class="crs-film crs-film-deep" data-cc="1" data-id=', 1)
    p, c = re.subn(r'src="(?:\.\./)?assets/courses/posters/' + re.escape(fid) + r'\.webp"', f'src="{MAN[f"courses/posters/{fid}.webp"]["url"]}"', p)
    assert c == 1
    cap = (f'<figcaption><span class="crs-film-title"><span class="crs-cap-n">{FN.T[lang]["vid"]} <bdi dir="ltr">{n}.{k}</bdi>.</span> '
           f'<bdi lang="en" dir="ltr">{html.escape(title)}</bdi>{cite("film:" + fid)}</span></figcaption>')
    p, c = re.subn(r'<figcaption>.*?</figcaption>', lambda m: cap, p, flags=re.S)
    assert c == 1 and 'n.d.' not in p, fid
    return p


def films(lang, n):
    Lb, out = AW.LABELS[lang], []
    for k, (fid, why) in enumerate(UNIT_FILMS[n], 1):
        tier = 'start' if k == 1 else 'deep'
        body = (player(lang, n, k, fid, tier) + f'<h4>{E(Lb[tier])}</h4>'
                f'<p><span lang="en" dir="ltr">{html.escape(FILMS[fid][0])}</span> ({E(AW._shared(lang, "in English"))})</p>' + para(why[lang], lang))
        if k == 1:
            out.append(f'<div class="crs-film-feature" id="u{n}-watch">{body}</div>')
        else:
            m = len(UNIT_FILMS[n]) - 1
            lab = E(Lb['box'])
            cnt = {1: T('1 video', '1 vidéo', '1 vídeo', 'مقطع واحد', '1 video', 'סרטון אחד')[lang]}[m]
            out.append(f'<section class="crs-watch" aria-label="{lab}, {E(cnt)}"><h3>{lab} <span class="crs-watch-n"><bdi dir="ltr">{m}</bdi></span></h3>'
                       f'<div class="crs-watch-tier">{body}</div></section>')
    return ''.join(out)


def film_entry(lang, fid):
    title, series, date = FILMS[fid]
    tr, url = FN.T[lang], f'https://www.youtube.com/watch?v={fid}'
    when = date if len(date) == 4 else FN.short_date(date)
    bib = f'{WHO[series].rstrip(".")}. ({when}). <i>{html.escape(title)}</i> [Video]. {PLAT[series]}{"" if PLAT[series] in ("YouTube", "YaleCourses") else ". YouTube"}. {FN.A(url)}'
    frm = f'{tr["series"]} {FN.ltr(html.escape(re.sub(", MIT OpenCourseWare$", "", series)))}. {tr["lic"]}: '
    if series == MIT:
        note = f'<a href="{CC}" rel="noopener license"><bdi dir="ltr">CC BY-NC-SA 4.0</bdi></a> · <a href="{AW.OCW_TERMS}" rel="noopener">{tr["terms"]}</a>. {tr["vidnote"]}'
    elif series == YALE:
        fm = FILM_META['Open Yale Courses']
        note = (f'<a href="{fm["lic_url"]}" rel="noopener license"><bdi dir="ltr">{fm["lic"]}</bdi></a> · '
                f'<a href="{fm["terms_url"]}" rel="noopener">{L(fm["terms"], lang)}</a>. {L(fm["vidnote"], lang)}')
    else:
        note = f'<a href="{NPTEL}" rel="noopener license"><bdi dir="ltr">CC BY-NC-SA</bdi></a>. {E(NPTEL_NOTE[lang])}'
    return f'<span class="crs-bib">{FN.ltr(bib)}</span> <span class="crs-srcnote">{frm}{note}</span>'


BOOKS = {'up1': PHYS['book'], 'ch2e': CHEM['book'], **PHYS['other_books']}
BOOKS['c1'] = dict(BOOKS['c1'], secs={**CALC2['other_books']['c1']['secs'], **BOOKS['c1']['secs']}, slug={**CALC2['other_books']['c1'].get('slug', {}), **BOOKS['c1'].get('slug', {})})


def section(ref):
    """a panel's reading -> (name shown, url, entry(lang))"""
    bk, sec = ref if isinstance(ref, tuple) else ('up1', ref)
    B = BOOKS[bk]
    title = B['secs'][sec]
    slug = B.get('slug', {}).get(sec) or (sec.replace('.', '-') + '-' + re.sub(r'[^a-z0-9]+', '-', title.lower()).strip('-'))
    url = B['pages'] + slug
    return f'{B["short"]}, {sec} {title}', url, lambda lang: FN.osx_entry(FN.T[lang], url, FN.sentence_case(f'{sec} {title}'), B['authors'], B['title'], B.get('yr', '2016'))


def toolkit(lang, s, PAN, extra):
    u = s[s.index('<section class="crs-unit" id="u1"'):]
    g = lambda rx: re.search(rx, u, re.S).group(1)  # noqa: E731
    H = dict(worked=g(r'<h3>([^<]*)</h3><div class="crs-card crs-worked">'), steps=g(r'<summary class="btn">([^<]*)</summary><ol>'),
             ans=g(r'<p class="crs-ans"><strong>(.*?)</strong>'), prac=g(r'<h3>([^<]*)</h3><p>[^<]*</p><ol class="crs-prac">'),
             work=g(r'<h3>[^<]*</h3><p>([^<]*)</p><ol class="crs-prac">'), show=g(r'<ol class="crs-prac">.*?<summary class="btn">(.*?)</summary>'),
             back=g(r'<a class="sol-top-a" href="#top">(.*?)</a>'), out='')
    c = object.__new__(tplus.Course)
    c.cid, c.PANELS = 'thermo', PAN
    c.CFG = {'toolkit': TOOLKIT, 'book': BOOKS['up1'], 'other_books': {k: v for k, v in BOOKS.items() if k != 'up1'}}
    h = tplus.Course.toolkit(c, lang, H)
    for p in PAN:   # the reading is plain text plus a source number (no off-site link in the text)
        name, url, entry = section(p['read'])
        extra['osx:' + url] = entry
        h, k = re.subn(r'<a href="' + re.escape(url) + r'" rel="noopener">(.*?)</a>', lambda m: f'<bdi dir="ltr">{E(name)}</bdi>{cite("osx:" + url)}', h)
        assert k == 1, (lang, url, k)
    assert 'href="http' not in h
    return h


def back(lang, n, i, total):
    if lang == 'en':
        return FN.T['en']['back'].format(n=n) if total == 1 else FN.T['en']['back2'].format(n=n, k=i)
    return UI[lang]['back'].format(n=n) + (f' ({i})' if total > 1 else '')


def renumber(s, lang, extra):
    """every citation, old and new, gets its number in order of first appearance; the list and back-links are rebuilt"""
    a = s.index('<ol class="crs-sources-list">') + len('<ol class="crs-sources-list">')
    b = s.index('</ol>', a)
    old, urls = {}, {}
    for m in re.finditer(r'<li id="src-(\d+)" class="crs-srcitem">(.*?)</li>', s[a:b], re.S):
        body, k = re.subn(r' ?<span class="crs-backs">.*?</a></span></span>$', '</span>', m[2], flags=re.S)
        assert k == 1, m[2][-300:]
        old[m[1]] = body
        urls[html.unescape(re.search(r'href="([^"]+)"', body)[1])] = m[1]
    order, count = {}, {}
    src = FN.T['en']['src'] if lang == 'en' else UI[lang]['src']

    def one(m):
        key = m[2] or 'old:' + m[1]
        if key.startswith('osx:') and key[4:] in urls:
            key = 'old:' + urls[key[4:]]
        n = order.setdefault(key, len(order) + 1)
        count[key] = i = count.get(key, 0) + 1
        return (f'<sup class="crs-cite"><a href="#src-{n}" id="ref-{n}{f"-{i}" if i > 1 else ""}" role="doc-noteref" aria-label="{src.format(n=n)}">{n}</a></sup>')
    rx = re.compile(r'<sup class="crs-cite"><a href="#src-(\d+)"[^>]*>\d+</a></sup>|\x04([^\x04]+)\x04')
    head, tail = rx.sub(one, s[:a]), s[b:]
    assert not rx.search(tail) and '#src-' not in tail
    items = []
    for key, n in order.items():
        kind, ref = key.split(':', 1)
        body = old[ref] if kind == 'old' else film_entry(lang, ref) if kind == 'film' else extra[key](lang)
        t = count[key]
        backs = ' '.join(f'<a class="crs-back" href="#ref-{n}{f"-{i}" if i > 1 else ""}" role="doc-backlink" aria-label="{back(lang, n, i, t)}">'
                         f'<span aria-hidden="true">↩{f"<sup>{i}</sup>" if t > 1 else ""}</span></a>' for i in range(1, t + 1))
        assert body.endswith('</span>')
        items.append(f'<li id="src-{n}" class="crs-srcitem">{body[:-7]} <span class="crs-backs">{backs}</span></span></li>')
    gone = [re.search(r'<i>(.*?)</i>', v)[1] for k, v in old.items() if 'old:' + k not in order]
    return head + '\n' + '\n'.join(items) + '\n' + tail, list(order), gone


def build(lang, PAN):
    path = PAGE if lang == 'en' else f'{lang}/{PAGE}'
    s, extra = git(path), {}
    meta = re.search(r'<meta name="crs-kx" content="([^"]+)">', s)[1]
    cache = json.loads(git('assets/courses/kx/' + meta.rsplit('/', 1)[1].split('?')[0]))
    s = re.sub(r'<template class="crs-kx" data-kx="(\d+)"></template>', lambda m: f'<template class="crs-kx">{cache[int(m[1])]}</template>', s)
    # the film player: the English page never had its script (the translated pages do), so Play would have left the site
    if 'nasa-film.js' not in s:
        assert lang == 'en'
        s, k = re.subn(r'(assets/courses\.js\?v=[^"]+" defer></script>)', r'\1<script src="assets/courses/nasa-film.js?v=20261209a" defer></script>', s)
        assert k == 1
    # video-text.css is not on Calculus I or the Sophomore courses; it gives film captions another size and color
    s, k = re.subn(r'<link rel="preload" as="style" href="[^"]*video-text\.css[^"]*"[^>]*><noscript class="crit-ns"><link rel="stylesheet" href="[^"]*video-text\.css[^"]*"></noscript>', '', s)
    assert k == 1 and 'video-text.css?' not in re.sub(r'<!-- CRIT:START -->.*?<!-- CRIT:END -->', '', s, flags=re.S)
    # companion lists: English gets the heading and lead line approved for the other courses (#843, #844)
    vid = FN.T[lang]['vid']
    if lang == 'en':
        s, k = re.subn(r'<h3>Open video lectures</h3>', '<h3>Companion video lectures</h3><p>These free lectures are on their publishers’ sites. Follow the source number to the Sources list, where the link is. No Saving Planets login is needed.</p>', s)
        assert k == 10
        heads = 'Companion video lectures'
    else:
        heads = UI[lang]['watch']
    left = 0
    nptel = {m[1]: m[2] for m in re.finditer(r'<li id="src-(\d+)".*?lesson/(\d+)"', s)}
    for n in range(1, 11):
        a = s.index(f'<section class="crs-unit" id="u{n}"')
        b = s.index('</section></details>', a)
        x = s[a:b]
        x = re.sub(r'<div class="crs-lec">.*?</div>', '', x, flags=re.S)
        i = x.index('</p>', x.index('<p class="crs-print-row">')) + 4
        short = {p['id']: p['short'][lang] for p in PAN}
        links = [f'<a href="#{pid}">{E(short[pid])}</a>' for pid in REFRESH[n]]
        ref = f'<p class="crs-refresh">{num(L(REFRESH_LINE, lang), lang).format(links=L(PHYS["and"], lang).join(links))}</p>'
        x = x[:i] + ref + films(lang, n) + x[i:]
        m = re.search(r'<h3>' + re.escape(heads) + r'</h3><p>[^<]*</p><ul class="crs-how">(.*?)</ul>', x, re.S)
        rows = []
        for li in re.findall(r'<li>.*?</li>', m[1], re.S):
            if nptel.get(re.search(r'href="#src-(\d+)"', li)[1]) in NOW_FILM:
                continue
            no = f'{n}.{len(UNIT_FILMS[n]) + len(rows) + 1}'
            li, k = re.subn(r'<strong>.*?</strong>', f'<strong>{vid} <bdi dir="ltr">{no}</bdi>.</strong>', li, count=1)
            assert k == 1
            rows.append(li)
        left += len(rows)
        x = x[:m.start()] + (m[0].replace(m[1], ''.join(rows)) if rows else '') + x[m.end():]
        s = s[:a] + x + s[b:]
    assert left == 20 - len(NOW_FILM)
    # toolkit before the course tools, as on the other courses, and first in the outline
    assert s.count('<!-- OCW:START -->') == 1
    s = s.replace('<!-- OCW:START -->', toolkit(lang, s, PAN, extra) + '<!-- OCW:START -->')
    s, k = re.subn(r'(<nav class="cux-toc".*?<ol>)', lambda m: m[1] + f'<li><a class="cux-go" href="#thermo-toolkit">{E(TOOLKIT["title"][lang])}</a></li>', s, count=1, flags=re.S)
    assert k == 1
    s, order, gone = renumber(s, lang, extra)
    return s, order, gone


def render(pages):
    """the toolkit formulas, in the markup the site's KaTeX stylesheet expects: taken from the other courses' formula files when
    they hold the same TeX; otherwise rendered here, with the class names of the site's KaTeX (0.17 writes katex-base,
    katex-strut and katex-sizing where 0.16 writes base, strut and sizing)"""
    known, classes = {}, set()
    for f in sorted((ROOT / 'assets/courses/kx').glob('*.json')):
        if f.name.startswith('Thermodynamics.'):
            continue
        for x in json.loads(f.read_text(encoding='utf-8')):
            m = re.search(r'x-tex">(.*?)</annotation>', x, re.S)
            if m and 'class="katex-base"' in x:
                known.setdefault(html.unescape(m[1]), x)
                classes.update(c for v in re.findall(r'class="([^"]*)"', x) for c in v.split())
    out = []
    for t in tplus.TEX:
        if t not in known:
            r = subprocess.run(['node', 'scripts/katex-render.cjs'], cwd=ROOT, input=json.dumps([t]), capture_output=True, text=True, check=True)
            x = re.sub(r'(class="(?:[^"]* )?)(base|strut|sizing)(?=[ "])', r'\1katex-\2', json.loads(r.stdout)[0])
            assert {c for v in re.findall(r'class="([^"]*)"', x) for c in v.split()} <= classes, 'class unknown to the site: ' + t
            known[t] = x
        out.append(known[t])
    return {k: re.sub(r'\x01EQ(\d+)\x01', lambda m: out[int(m[1])], v) for k, v in pages.items()}


def main():
    PAN = panels()
    pages, orders = {}, {}
    for lang in LANGS:
        pages[lang], orders[lang], gone = build(lang, PAN)
        print(lang, len(orders[lang]), 'sources; left the list:', gone)
    assert all(orders[x] == orders['en'] for x in LANGS), 'source order differs between languages'
    pages = render(pages)
    pages = {k: tplus.sub_html(tplus.lazy_katex(v)) for k, v in pages.items()}
    pages = externalize(pages, PAGE)
    for lang, s in pages.items():
        assert '\x04' not in s and '\x01' not in s
        s = regroup(s)   # course glossary with letter headers and rows; the English one was a bare list (Dec 24 2026)
        if lang == 'fr':
            s = s.replace('Pour approfondir dans le manuel:</strong>', 'Pour approfondir dans le manuel&nbsp;:</strong>')
        s = s.replace('COP<sub>H</sub>P', 'COP<sub>HP</sub>')   # the subscript is HP (heat pump); it showed as COP_H P, 8 places per page
        (ROOT / (PAGE if lang == 'en' else f'{lang}/{PAGE}')).write_text(s, encoding='utf-8')
    for fid, (title, series, _) in FILMS.items():
        p = ROOT / f'assets/courses/watch-meta/{fid}.json'
        if fid != 'DeNBWsZHXTE':  # already there, shared with Propulsion
            p.write_text(json.dumps({'title': title, 'author_name': {MIT: 'MIT OpenCourseWare', IITK: 'NPTEL, IIT Kanpur'}[series], 'width': 480, 'height': 360},
                                    ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()
