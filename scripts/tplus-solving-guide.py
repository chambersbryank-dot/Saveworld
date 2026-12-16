#!/usr/bin/env python3
"""Template+ Solving Guide for any course (Dec 13 2026). Reuses scripts/calc1-solving-guide.py (same layout, same
sections, answer key) with per-course strings. Usage: python3 scripts/tplus-solving-guide.py calc2 [lang ...]
Output: assets/courses/<Page>_Solving_Guide[_lang].pdf (local only; upload to R2 with scripts/r2-upload.py --prefix courses/)."""
import importlib.util, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = open(os.path.join(ROOT, 'scripts', 'calc1-solving-guide.py'), encoding='utf8').read()

def T(en, fr, es, ar, it, he): return dict(en=en, fr=fr, es=es, ar=ar, it=it, he=he)

COURSES = {
 'calc2': dict(page='Calculus_II.html', units=7, book='calculus-volume-2', prefix='OpenStax Calculus 2, ',
   osb='https://openstax.org/details/books/calculus-volume-2',
   keywords='calculus, Calculus II, solving guide, worked examples, practice problems, answer key, OpenStax Calculus Volume 2, integration techniques, applications of integration, differential equations, sequences, series, power series, parametric equations, polar coordinates',
   title=T('Saving Planets Calculus II Solving Guide', 'Guide de résolution Saving Planets, Analyse II', 'Guía de resolución Saving Planets de Cálculo II',
           'دليل الحل من Saving Planets للتفاضل والتكامل 2', 'Guida alla risoluzione Saving Planets di Analisi II', 'מדריך הפתרון של Saving Planets לחשבון אינפיניטסימלי 2'),
   lead=T('Step-by-step roadmaps, worked examples, “Try it” checkpoints, practice sets and common mistakes for all 7 units of the free Calculus II course, each tied to the exact sections of the free OpenStax Calculus Volume 2 textbook. Answer key at the end.',
          'Feuilles de route pas à pas, exemples résolus, exercices « À vous », séries d’exercices et erreurs courantes pour les 7 unités du cours gratuit Analyse II, chacun relié aux sections exactes du manuel gratuit OpenStax Calculus Volume 2. Corrigé à la fin.',
          'Hojas de ruta paso a paso, ejemplos resueltos, puntos de control «Inténtalo», series de práctica y errores comunes para las 7 unidades del curso gratuito Cálculo II, cada uno vinculado a las secciones exactas del libro gratuito OpenStax Calculus Volume 2. Clave de respuestas al final.',
          'خرائط طريق خطوة بخطوة، وأمثلة محلولة، ونقاط تحقق «جرّب بنفسك»، ومجموعات تمارين، وأخطاء شائعة لكل الوحدات السبع في مقرر التفاضل والتكامل 2 المجاني، وكلٌّ منها مرتبط بالأقسام الدقيقة من الكتاب المجاني OpenStax Calculus Volume 2. مفتاح الإجابات في النهاية.',
          'Percorsi passo per passo, esempi svolti, verifiche «Prova tu», serie di esercizi ed errori comuni per tutte le 7 unità del corso gratuito Analisi II, ciascuno collegato alle sezioni esatte del libro gratuito OpenStax Calculus Volume 2. Soluzioni alla fine.',
          'מפות דרכים שלב אחר שלב, דוגמאות פתורות, נקודות בדיקה „נסו בעצמכם”, סדרות תרגול וטעויות נפוצות לכל 7 היחידות של הקורס החינמי חשבון אינפיניטסימלי 2, כל אחד מקושר לסעיפים המדויקים בספר החינמי OpenStax Calculus Volume 2. מפתח תשובות בסוף.'),
   read=T('Read first (OpenStax)', 'À lire d’abord (OpenStax)', 'Lee primero (OpenStax)', 'اقرأ أولًا (OpenStax)', 'Leggi prima (OpenStax)', 'קראו קודם (OpenStax)'),
   credit=T('Textbook references point to Calculus Volume 2 by Gilbert Strang and Edwin “Jed” Herman, OpenStax, Rice University (2016), free at {u} under CC BY-NC-SA 4.0, and to other free OpenStax books where noted. This guide is original Saving Planets work, created with SI assistance. It is not affiliated with, sponsored by or endorsed by OpenStax or Rice University. Original text © Saving Planets, licensed CC BY-NC-SA 4.0 (https://creativecommons.org/licenses/by-nc-sa/4.0/). Free; not for sale. No university credit.',
            'Les références renvoient à Calculus Volume 2 de Gilbert Strang et Edwin “Jed” Herman, OpenStax, Rice University (2016), gratuit sur {u} sous licence CC BY-NC-SA 4.0, et à d’autres manuels OpenStax gratuits lorsque c’est indiqué. Ce guide est une œuvre originale de Saving Planets, créée avec l’aide de l’IS. Il n’est ni affilié à OpenStax ou à Rice University, ni parrainé ni approuvé par eux. Texte original © Saving Planets, licence CC BY-NC-SA 4.0 (https://creativecommons.org/licenses/by-nc-sa/4.0/). Gratuit ; ne peut être vendu. Aucun crédit universitaire.',
            'Las referencias remiten a Calculus Volume 2 de Gilbert Strang y Edwin “Jed” Herman, OpenStax, Rice University (2016), gratis en {u} con licencia CC BY-NC-SA 4.0, y a otros libros gratuitos de OpenStax cuando se indica. Esta guía es obra original de Saving Planets, creada con ayuda de IS. No está afiliada a OpenStax ni a Rice University, ni patrocinada ni avalada por ellas. Texto original © Saving Planets, licencia CC BY-NC-SA 4.0 (https://creativecommons.org/licenses/by-nc-sa/4.0/). Gratis; no se vende. Sin créditos universitarios.',
            'تشير مراجع الكتاب إلى Calculus Volume 2 من تأليف Gilbert Strang وEdwin “Jed” Herman، OpenStax، Rice University (2016)، مجانًا على {u} بترخيص CC BY-NC-SA 4.0، وإلى كتب OpenStax مجانية أخرى حيث يُذكر ذلك. هذا الدليل عمل أصلي من Saving Planets، أُعدّ بمساعدة الذكاء المصطنع (SI). وهو غير تابع لـ OpenStax أو Rice University ولا برعايتهما ولا بتزكيتهما. النص الأصلي © Saving Planets، بترخيص CC BY-NC-SA 4.0 (https://creativecommons.org/licenses/by-nc-sa/4.0/). مجاني؛ لا يُباع. لا يمنح ساعات جامعية.',
            'I riferimenti rimandano a Calculus Volume 2 di Gilbert Strang ed Edwin “Jed” Herman, OpenStax, Rice University (2016), gratuito su {u} con licenza CC BY-NC-SA 4.0, e ad altri libri OpenStax gratuiti dove indicato. Questa guida è un’opera originale di Saving Planets, creata con l’aiuto dell’IS. Non è affiliata a OpenStax o alla Rice University, né sponsorizzata o approvata da esse. Testo originale © Saving Planets, licenza CC BY-NC-SA 4.0 (https://creativecommons.org/licenses/by-nc-sa/4.0/). Gratuita; non in vendita. Nessun credito universitario.',
            'ההפניות לספר הן ל־Calculus Volume 2 מאת Gilbert Strang ו־Edwin “Jed” Herman, OpenStax, Rice University (2016), חינם ב־{u} ברישיון CC BY-NC-SA 4.0, ולספרי OpenStax חינמיים אחרים היכן שצוין. מדריך זה הוא יצירה מקורית של Saving Planets, שנוצרה בעזרת SI. הוא אינו קשור ל־OpenStax או ל־Rice University, ואינו ממומן או מאושר על ידן. טקסט מקורי © Saving Planets, ברישיון CC BY-NC-SA 4.0 (https://creativecommons.org/licenses/by-nc-sa/4.0/). חינם; לא למכירה. ללא נקודות זכות אקדמיות.')),
}

def _derive_calc3():
    """Calculus III reuses the Calculus II strings with the course name, unit count, book and topic list swapped."""
    c2 = COURSES['calc2']
    def sw(t, pairs):
        out = {}
        for k, v in t.items():
            for a, b in pairs.get(k, []) + pairs.get('*', []):
                v = v.replace(a, b)
            out[k] = v
        return out
    names = {'en': [('Calculus II', 'Calculus III')], 'fr': [('Analyse II', 'Analyse III')], 'es': [('Cálculo II', 'Cálculo III')],
             'ar': [('والتكامل 2', 'والتكامل 3')], 'it': [('Analisi II', 'Analisi III')],
             'he': [('חשבון דיפרנציאלי ואינטגרלי 2', 'חשבון אינפיניטסימלי 3'), ('חשבון אינפיניטסימלי 2', 'חשבון אינפיניטסימלי 3')]}
    units = {'en': [('all 7 units', 'all 8 units')], 'fr': [('les 7 unités', 'les 8 unités')], 'es': [('las 7 unidades', 'las 8 unidades')],
             'ar': [('الوحدات السبع', 'الوحدات الثماني')], 'it': [('tutte le 7 unità', 'tutte le 8 unità')], 'he': [('7 היחידות', '8 היחידות')]}
    book = {l: [('Calculus Volume 2', 'Calculus Volume 3')] for l in names}
    pairs = {l: names[l] + units[l] + book[l] for l in names}
    d = dict(c2, page='Calculus_III.html', units=8, book='calculus-volume-3', prefix='OpenStax Calculus 3, ',
             osb='https://openstax.org/details/books/calculus-volume-3',
             keywords='calculus, Calculus III, multivariable calculus, solving guide, worked examples, practice problems, answer key, OpenStax Calculus Volume 3, vectors, partial derivatives, multiple integrals, vector fields, line integrals, Green\u2019s theorem, Stokes\u2019 theorem, divergence theorem')
    for k in ('title', 'lead', 'credit'):
        d[k] = sw(c2[k], pairs)
    return d
COURSES['calc3'] = _derive_calc3()

def _derive_phys1():
    """Physics I reuses the Calculus II strings with the course name, unit count, book and authors swapped (Dec 13 2026)."""
    c2 = COURSES['calc2']
    def sw(t, pairs):
        out = {}
        for k, v in t.items():
            for a, b in pairs.get(k, []):
                v = v.replace(a, b)
            out[k] = v
        return out
    names = {'en': [('Calculus II', 'Physics I')], 'fr': [('Analyse II', 'Physique I')], 'es': [('Cálculo II', 'Física I')],
             'ar': [('للتفاضل والتكامل 2', 'للفيزياء 1'), ('التفاضل والتكامل 2', 'الفيزياء 1')], 'it': [('Analisi II', 'Fisica I')],
             'he': [('חשבון דיפרנציאלי ואינטגרלי 2', 'פיזיקה 1'), ('חשבון אינפיניטסימלי 2', 'פיזיקה 1')]}
    units = {'en': [('all 7 units', 'all 8 units')], 'fr': [('les 7 unités', 'les 8 unités')], 'es': [('las 7 unidades', 'las 8 unidades')],
             'ar': [('الوحدات السبع', 'الوحدات الثماني')], 'it': [('tutte le 7 unità', 'tutte le 8 unità')], 'he': [('7 היחידות', '8 היחידות')]}
    authors = {'en': ' by Gilbert Strang and Edwin “Jed” Herman', 'fr': ' de Gilbert Strang et Edwin “Jed” Herman', 'es': ' de Gilbert Strang y Edwin “Jed” Herman',
               'ar': ' من تأليف Gilbert Strang وEdwin “Jed” Herman', 'it': ' di Gilbert Strang ed Edwin “Jed” Herman', 'he': ' מאת Gilbert Strang ו־Edwin “Jed” Herman'}
    new = {'en': ' by Samuel J. Ling, Jeff Sanny and William Moebs', 'fr': ' de Samuel J. Ling, Jeff Sanny et William Moebs', 'es': ' de Samuel J. Ling, Jeff Sanny y William Moebs',
           'ar': ' من تأليف Samuel J. Ling وJeff Sanny وWilliam Moebs', 'it': ' di Samuel J. Ling, Jeff Sanny e William Moebs', 'he': ' מאת Samuel J. Ling, Jeff Sanny ו־William Moebs'}
    book = {l: [('Calculus Volume 2', 'University Physics Volume 1'), (authors[l], new[l])] for l in names}
    pairs = {l: names[l] + units[l] + book[l] for l in names}
    d = dict(c2, page='Physics_I.html', units=8, book='university-physics-volume-1', prefix='OpenStax University Physics 1, ',
             osb='https://openstax.org/details/books/university-physics-volume-1',
             keywords='physics, Physics I, mechanics, solving guide, worked examples, practice problems, answer key, OpenStax University Physics Volume 1, kinematics, Newton\u2019s laws, work and energy, momentum, rotation, gravitation, oscillations, fluids')
    for k in ('title', 'lead', 'credit'):
        d[k] = sw(c2[k], pairs)
    return d
COURSES['phys1'] = _derive_phys1()

def _derive_chem1():
    """General Chemistry I reuses the Calculus II strings with the course name, unit count, book and authors swapped (Dec 13 2026)."""
    c2 = COURSES['calc2']
    def sw(t, pairs):
        out = {}
        for k, v in t.items():
            for a, b in pairs.get(k, []):
                v = v.replace(a, b)
            out[k] = v
        return out
    names = {'en': [('Calculus II', 'General Chemistry I')], 'fr': [('Analyse II', 'Chimie générale I')], 'es': [('Cálculo II', 'Química general I')],
             'ar': [('للتفاضل والتكامل 2', 'للكيمياء العامة 1'), ('التفاضل والتكامل 2', 'الكيمياء العامة 1')], 'it': [('Analisi II', 'Chimica generale I')],
             'he': [('חשבון דיפרנציאלי ואינטגרלי 2', 'כימיה כללית 1'), ('חשבון אינפיניטסימלי 2', 'כימיה כללית 1')]}
    units = {'en': [('all 7 units', 'all 5 units')], 'fr': [('les 7 unités', 'les 5 unités')], 'es': [('las 7 unidades', 'las 5 unidades')],
             'ar': [('الوحدات السبع', 'الوحدات الخمس')], 'it': [('tutte le 7 unità', 'tutte le 5 unità')], 'he': [('7 היחידות', '5 היחידות')]}
    authors = {'en': ' by Gilbert Strang and Edwin “Jed” Herman', 'fr': ' de Gilbert Strang et Edwin “Jed” Herman', 'es': ' de Gilbert Strang y Edwin “Jed” Herman',
               'ar': ' من تأليف Gilbert Strang وEdwin “Jed” Herman', 'it': ' di Gilbert Strang ed Edwin “Jed” Herman', 'he': ' מאת Gilbert Strang ו־Edwin “Jed” Herman'}
    new = {'en': ' by Paul Flowers, Klaus Theopold, Richard Langley and William R. Robinson', 'fr': ' de Paul Flowers, Klaus Theopold, Richard Langley et William R. Robinson',
           'es': ' de Paul Flowers, Klaus Theopold, Richard Langley y William R. Robinson', 'ar': ' من تأليف Paul Flowers وKlaus Theopold وRichard Langley وWilliam R. Robinson',
           'it': ' di Paul Flowers, Klaus Theopold, Richard Langley e William R. Robinson', 'he': ' מאת Paul Flowers, Klaus Theopold, Richard Langley ו־William R. Robinson'}
    book = {l: [('Calculus Volume 2', 'Chemistry 2e'), (authors[l], new[l]), ('(2016)', '(2019)')] for l in names}
    pairs = {l: names[l] + units[l] + book[l] for l in names}
    d = dict(c2, page='General_Chemistry_I.html', units=5, book='chemistry-2e', prefix='OpenStax Chemistry 2e, ',
             osb='https://openstax.org/details/books/chemistry-2e',
             keywords='chemistry, General Chemistry I, solving guide, worked examples, practice problems, answer key, OpenStax Chemistry 2e, atomic theory, stoichiometry, molecular geometry and bonding, gases and solutions, thermodynamics')
    for k in ('title', 'lead', 'credit'):
        d[k] = sw(c2[k], pairs)
    return d
COURSES['chem1'] = _derive_chem1()

def _derive_fdc():
    """Flight Dynamics & Controls (Dec 13 2026): readings are MIT OpenCourseWare lecture notes, not an OpenStax book, so the
    lead, credit, use_p and read strings are written fresh and each unit's reading comes from its CFG sec (READS)."""
    cdir = os.path.join(ROOT, 'scripts', 'courses'); sys.path.append(cdir)  # appended: scripts/courses/struct.py must not shadow the stdlib
    import importlib
    course = importlib.import_module('fdc_plus.course')
    notes = course.CFG['book']['secs']
    reads = {}
    for n in range(1, 11):
        sec = importlib.import_module(f'fdc_plus.u{n}').U['sec']
        reads[n] = [notes[sec]]
    sys.path.remove(cdir)
    c2 = COURSES['calc2']
    return dict(c2, page='Flight_Dynamics_Controls.html', units=10, book='__none__', prefix='MIT OpenCourseWare, ',
        osb='https://ocw.mit.edu/', reads=reads,
        keywords='flight dynamics, flight controls, aircraft stability and control, solving guide, worked examples, practice problems, answer key, MIT OpenCourseWare, static stability, trim, dynamic modes, transfer functions, PID control, root locus, Bode plots, spacecraft attitude control',
        title=T('Saving Planets Flight Dynamics & Controls Solving Guide', 'Guide de résolution Saving Planets, Dynamique du vol et commandes', 'Guía de resolución Saving Planets de Dinámica de vuelo y control',
                'دليل الحل من Saving Planets لديناميكا الطيران والتحكم', 'Guida alla risoluzione Saving Planets di Dinamica del volo e controlli', 'מדריך הפתרון של Saving Planets לדינמיקת טיסה ובקרה'),
        lead=T('Step-by-step roadmaps, worked examples, “Try it” checkpoints, practice sets and common mistakes for all 10 units of the free Flight Dynamics & Controls course, each tied to the free MIT OpenCourseWare lecture notes it builds on. Answer key at the end.',
               'Feuilles de route pas à pas, exemples résolus, exercices « À vous », séries d’exercices et erreurs courantes pour les 10 unités du cours gratuit Dynamique du vol et commandes, chacun relié aux notes de cours gratuites du MIT OpenCourseWare sur lesquelles il s’appuie. Corrigé à la fin.',
               'Hojas de ruta paso a paso, ejemplos resueltos, puntos de control «Inténtalo», series de práctica y errores comunes para las 10 unidades del curso gratuito Dinámica de vuelo y control, cada uno vinculado a los apuntes gratuitos de MIT OpenCourseWare en los que se basa. Clave de respuestas al final.',
               'خرائط طريق خطوة بخطوة، وأمثلة محلولة، ونقاط تحقق «جرّب بنفسك»، ومجموعات تمارين، وأخطاء شائعة لكل الوحدات العشر في مقرر ديناميكا الطيران والتحكم المجاني، وكلٌّ منها مرتبط بملاحظات المحاضرات المجانية من MIT OpenCourseWare التي يستند إليها. مفتاح الإجابات في النهاية.',
               'Percorsi passo per passo, esempi svolti, verifiche «Prova tu», serie di esercizi ed errori comuni per tutte le 10 unità del corso gratuito Dinamica del volo e controlli, ciascuno collegato agli appunti gratuiti di MIT OpenCourseWare su cui si basa. Soluzioni alla fine.',
               'מפות דרכים שלב אחר שלב, דוגמאות פתורות, נקודות בדיקה „נסו בעצמכם”, סדרות תרגול וטעויות נפוצות לכל 10 היחידות של הקורס החינמי דינמיקת טיסה ובקרה, כל אחד מקושר לרשימות ההרצאה החינמיות של MIT OpenCourseWare שעליהן הוא נשען. מפתח תשובות בסוף.'),
        read=T('Read first (MIT OpenCourseWare)', 'À lire d’abord (MIT OpenCourseWare)', 'Lee primero (MIT OpenCourseWare)', 'اقرأ أولًا (MIT OpenCourseWare)', 'Leggi prima (MIT OpenCourseWare)', 'קראו קודם (MIT OpenCourseWare)'),
        use_p=T('For each unit: read the listed lecture notes, follow the roadmap, study the worked examples line by line, finish the Try it on paper, then work the practice set without looking. Check your answers in the key, and reread the common misconceptions for anything you missed.',
                'Pour chaque unité : lisez les notes de cours indiquées, suivez la feuille de route, étudiez les exemples résolus ligne par ligne, terminez le « À vous » sur papier, puis faites la série d’exercices sans regarder. Vérifiez vos réponses dans le corrigé et relisez les erreurs courantes pour tout ce que vous avez manqué.',
                'En cada unidad: lee los apuntes indicados, sigue la hoja de ruta, estudia los ejemplos resueltos línea por línea, termina el «Inténtalo» en papel y luego resuelve la serie de práctica sin mirar. Comprueba tus respuestas en la clave y relee los errores comunes en lo que hayas fallado.',
                'في كل وحدة: اقرأ ملاحظات المحاضرة المذكورة، واتبع خريطة الطريق، وادرس الأمثلة المحلولة سطرًا سطرًا، وأكمل «جرّب بنفسك» على الورق، ثم حلّ مجموعة التمارين دون النظر إلى الحلول. راجع إجاباتك في المفتاح، وأعد قراءة الأخطاء الشائعة فيما أخطأت فيه.',
                'Per ogni unità: leggi gli appunti indicati, segui il percorso, studia gli esempi svolti riga per riga, completa il «Prova tu» su carta, poi risolvi la serie di esercizi senza guardare. Controlla le risposte nelle soluzioni e rileggi gli errori comuni per ciò che hai sbagliato.',
                'בכל יחידה: קראו את רשימות ההרצאה המצוינות, עקבו אחר מפת הדרכים, למדו את הדוגמאות הפתורות שורה אחר שורה, השלימו את „נסו בעצמכם” על נייר, ואז פתרו את סדרת התרגול בלי להציץ. בדקו את התשובות במפתח וקראו שוב את הטעויות הנפוצות בכל מה שפספסתם.'),
        credit=T('Reading references point to MIT OpenCourseWare lecture notes from 16.333 Aircraft Stability and Control (Fall 2004) and 16.30 Feedback Control Systems (Fall 2010), free at {u} under CC BY-NC-SA 4.0. This guide is original Saving Planets work, created with SI assistance. It is not affiliated with, sponsored by or endorsed by MIT or MIT OpenCourseWare. Original text © Saving Planets, licensed CC BY-NC-SA 4.0 (https://creativecommons.org/licenses/by-nc-sa/4.0/). Free; not for sale. No university credit.',
                 'Les références de lecture renvoient aux notes de cours du MIT OpenCourseWare de 16.333 Aircraft Stability and Control (automne 2004) et 16.30 Feedback Control Systems (automne 2010), gratuites sur {u} sous licence CC BY-NC-SA 4.0. Ce guide est une œuvre originale de Saving Planets, créée avec l’aide de l’IS. Il n’est ni affilié au MIT ou à MIT OpenCourseWare, ni parrainé ni approuvé par eux. Texte original © Saving Planets, licence CC BY-NC-SA 4.0 (https://creativecommons.org/licenses/by-nc-sa/4.0/). Gratuit ; ne peut être vendu. Aucun crédit universitaire.',
                 'Las referencias de lectura remiten a los apuntes de MIT OpenCourseWare de 16.333 Aircraft Stability and Control (otoño de 2004) y 16.30 Feedback Control Systems (otoño de 2010), gratis en {u} con licencia CC BY-NC-SA 4.0. Esta guía es obra original de Saving Planets, creada con ayuda de IS. No está afiliada al MIT ni a MIT OpenCourseWare, ni patrocinada ni avalada por ellos. Texto original © Saving Planets, licencia CC BY-NC-SA 4.0 (https://creativecommons.org/licenses/by-nc-sa/4.0/). Gratis; no se vende. Sin créditos universitarios.',
                 'تشير مراجع القراءة إلى ملاحظات محاضرات MIT OpenCourseWare من المقررين 16.333 Aircraft Stability and Control (خريف 2004) و16.30 Feedback Control Systems (خريف 2010)، مجانًا على {u} بترخيص CC BY-NC-SA 4.0. هذا الدليل عمل أصلي من Saving Planets، أُعدّ بمساعدة الذكاء المصطنع (SI). وهو غير تابع لـ MIT أو MIT OpenCourseWare ولا برعايتهما ولا بتزكيتهما. النص الأصلي © Saving Planets، بترخيص CC BY-NC-SA 4.0 (https://creativecommons.org/licenses/by-nc-sa/4.0/). مجاني؛ لا يُباع. لا يمنح ساعات جامعية.',
                 'I riferimenti di lettura rimandano agli appunti di MIT OpenCourseWare di 16.333 Aircraft Stability and Control (autunno 2004) e 16.30 Feedback Control Systems (autunno 2010), gratuiti su {u} con licenza CC BY-NC-SA 4.0. Questa guida è un’opera originale di Saving Planets, creata con l’aiuto dell’IS. Non è affiliata al MIT o a MIT OpenCourseWare, né sponsorizzata o approvata da essi. Testo originale © Saving Planets, licenza CC BY-NC-SA 4.0 (https://creativecommons.org/licenses/by-nc-sa/4.0/). Gratuita; non in vendita. Nessun credito universitario.',
                 'הפניות הקריאה הן לרשימות ההרצאה של MIT OpenCourseWare מהקורסים 16.333 Aircraft Stability and Control (סתיו 2004) ו־16.30 Feedback Control Systems (סתיו 2010), חינם ב־{u} ברישיון CC BY-NC-SA 4.0. מדריך זה הוא יצירה מקורית של Saving Planets, שנוצרה בעזרת SI. הוא אינו קשור ל־MIT או ל־MIT OpenCourseWare, ואינו ממומן או מאושר על ידם. טקסט מקורי © Saving Planets, ברישיון CC BY-NC-SA 4.0 (https://creativecommons.org/licenses/by-nc-sa/4.0/). חינם; לא למכירה. ללא נקודות זכות אקדמיות.'))
COURSES['fdc'] = _derive_fdc()

def _derive_cad():
    """Engineering Graphics & CAD (Dec 13 2026): readings are free course pages (NPTEL, ISO, Onshape, FreeCAD, NIST, EPA), not an
    OpenStax book, so the lead, credit, use_p and read strings are written fresh; each unit's reading comes from its CFG sec."""
    cdir = os.path.join(ROOT, 'scripts', 'courses'); sys.path.append(cdir)
    import importlib
    course = importlib.import_module('cad_plus.course')
    notes = course.CFG['book']['secs']
    reads = {}
    for n in range(1, 10):
        sec = importlib.import_module(f'cad_plus.u{n}').U['sec']
        reads[n] = [notes[sec]]
    sys.path.remove(cdir)
    f = COURSES['fdc']
    return dict(f, page='Engineering_Graphics_CAD.html', units=9, reads=reads, prefix='',
        keywords='engineering graphics, CAD, technical drawing, orthographic projection, isometric, sectional views, dimensioning, GD&T, tolerances and fits, parametric modelling, assemblies, 3D printing, design for sustainability, solving guide, worked examples, practice problems, answer key',
        title=T('Saving Planets Engineering Graphics & CAD Solving Guide', 'Guide de résolution Saving Planets, Dessin technique et CAO', 'Guía de resolución Saving Planets de Dibujo técnico y CAD',
                'دليل الحل من Saving Planets للرسم الهندسي والتصميم بمساعدة الحاسوب', 'Guida alla risoluzione Saving Planets di Disegno tecnico e CAD', 'מדריך הפתרון של Saving Planets לשרטוט הנדסי ו־CAD'),
        lead=T('Step-by-step roadmaps, worked examples, “Try it” checkpoints, practice sets and common mistakes for all 9 units of the free Engineering Graphics & CAD course, each tied to the free course page it builds on. Answer key at the end.',
               'Feuilles de route pas à pas, exemples résolus, exercices « À vous », séries d’exercices et erreurs courantes pour les 9 unités du cours gratuit Dessin technique et CAO, chacun relié à la page de cours gratuite sur laquelle il s’appuie. Corrigé à la fin.',
               'Hojas de ruta paso a paso, ejemplos resueltos, puntos de control «Inténtalo», series de práctica y errores comunes para las 9 unidades del curso gratuito Dibujo técnico y CAD, cada uno vinculado a la página de curso gratuita en la que se basa. Clave de respuestas al final.',
               'خرائط طريق خطوة بخطوة، وأمثلة محلولة، ونقاط تحقق «جرّب بنفسك»، ومجموعات تمارين، وأخطاء شائعة لكل الوحدات التسع في مقرر الرسم الهندسي والتصميم بمساعدة الحاسوب المجاني، وكلٌّ منها مرتبط بصفحة المقرر المجانية التي يستند إليها. مفتاح الإجابات في النهاية.',
               'Percorsi passo per passo, esempi svolti, verifiche «Prova tu», serie di esercizi ed errori comuni per tutte le 9 unità del corso gratuito Disegno tecnico e CAD, ciascuno collegato alla pagina di corso gratuita su cui si basa. Soluzioni alla fine.',
               'מפות דרכים שלב אחר שלב, דוגמאות פתורות, נקודות בדיקה „נסו בעצמכם”, סדרות תרגול וטעויות נפוצות לכל 9 היחידות של הקורס החינמי שרטוט הנדסי ו־CAD, כל אחד מקושר לעמוד הקורס החינמי שעליו הוא נשען. מפתח תשובות בסוף.'),
        read=T('Read first (free course page)', 'À lire d’abord (page de cours gratuite)', 'Lee primero (página de curso gratuita)', 'اقرأ أولًا (صفحة مقرر مجانية)', 'Leggi prima (pagina di corso gratuita)', 'קראו קודם (עמוד קורס חינמי)'),
        credit=T('Reading references point to free public pages named in each unit (NPTEL, ISO, Onshape, FreeCAD, NIST and the U.S. EPA); each source keeps its own terms. This guide is original Saving Planets work, created with SI assistance. It is not affiliated with, sponsored by or endorsed by those organizations. Original text © Saving Planets, licensed CC BY-NC-SA 4.0 (https://creativecommons.org/licenses/by-nc-sa/4.0/). Free; not for sale. No university credit.',
                 'Les références de lecture renvoient aux pages publiques gratuites citées dans chaque unité (NPTEL, ISO, Onshape, FreeCAD, NIST et l’EPA américaine) ; chaque source garde ses propres conditions. Ce guide est une œuvre originale de Saving Planets, créée avec l’aide de l’IS. Il n’est ni affilié à ces organisations, ni parrainé ni approuvé par elles. Texte original © Saving Planets, licence CC BY-NC-SA 4.0 (https://creativecommons.org/licenses/by-nc-sa/4.0/). Gratuit ; ne peut être vendu. Aucun crédit universitaire.',
                 'Las referencias de lectura remiten a las páginas públicas gratuitas citadas en cada unidad (NPTEL, ISO, Onshape, FreeCAD, NIST y la EPA de EE. UU.); cada fuente conserva sus propias condiciones. Esta guía es obra original de Saving Planets, creada con ayuda de IS. No está afiliada a esas organizaciones, ni patrocinada ni avalada por ellas. Texto original © Saving Planets, licencia CC BY-NC-SA 4.0 (https://creativecommons.org/licenses/by-nc-sa/4.0/). Gratis; no se vende. Sin créditos universitarios.',
                 'تشير مراجع القراءة إلى صفحات عامة مجانية مذكورة في كل وحدة (NPTEL وISO وOnshape وFreeCAD وNIST ووكالة حماية البيئة الأمريكية EPA)، ولكل مصدر شروطه الخاصة. هذا الدليل عمل أصلي من Saving Planets، أُعدّ بمساعدة الذكاء المصطنع (SI). وهو غير تابع لتلك الجهات ولا برعايتها ولا بتزكيتها. النص الأصلي © Saving Planets، بترخيص CC BY-NC-SA 4.0 (https://creativecommons.org/licenses/by-nc-sa/4.0/). مجاني؛ لا يُباع. لا يمنح ساعات جامعية.',
                 'I riferimenti di lettura rimandano alle pagine pubbliche gratuite citate in ogni unità (NPTEL, ISO, Onshape, FreeCAD, NIST ed EPA degli Stati Uniti); ogni fonte mantiene le proprie condizioni. Questa guida è un’opera originale di Saving Planets, creata con l’aiuto dell’IS. Non è affiliata a tali organizzazioni, né sponsorizzata o approvata da esse. Testo originale © Saving Planets, licenza CC BY-NC-SA 4.0 (https://creativecommons.org/licenses/by-nc-sa/4.0/). Gratuita; non in vendita. Nessun credito universitario.',
                 'הפניות הקריאה הן לעמודים ציבוריים חינמיים הנזכרים בכל יחידה (NPTEL, ISO, Onshape, FreeCAD, NIST וסוכנות הגנת הסביבה של ארה״ב EPA); לכל מקור תנאים משלו. מדריך זה הוא יצירה מקורית של Saving Planets, שנוצרה בעזרת SI. הוא אינו קשור לארגונים אלה, ואינו ממומן או מאושר על ידם. טקסט מקורי © Saving Planets, ברישיון CC BY-NC-SA 4.0 (https://creativecommons.org/licenses/by-nc-sa/4.0/). חינם; לא למכירה. ללא נקודות זכות אקדמיות.'))
COURSES['cad'] = _derive_cad()

def _derive_aero101():
    """AERO 101 (Dec 14 2026). The original course shell: each unit has Key equations, worked examples, practice and
    misconceptions but no roadmap, algebra refresher or Try it, so load() skips what is missing and adds Key equations.
    Readings are the unit's own free NASA / FAA links (Free texts and simulators); unit 10 has none, so it gets the
    NASA sustainable-aviation page from its Go Deeper list."""
    return dict(COURSES['cad'], page='Intro_to_Aerospace_Engineering.html', units=10, book='', prefix='', osb='https://www.nasa.gov/',
        reads={10: [('NASA: Sustainable aviation', 'https://www.nasa.gov/aeronautics/sustainable-aviation/')]}, shell=True,
        keywords='aerospace engineering, AERO 101, introduction to aerospace engineering, atmosphere, lift, drag, airfoils, aircraft performance, stability, propulsion, rocket equation, orbits, sustainable aviation, solving guide, worked examples, practice problems, answer key',
        title=T('Saving Planets AERO 101 Solving Guide', 'Guide de résolution Saving Planets, AERO 101', 'Guía de resolución Saving Planets de AERO 101',
                'دليل الحل من Saving Planets لمقرر AERO 101', 'Guida alla risoluzione Saving Planets di AERO 101', 'מדריך הפתרון של Saving Planets ל־AERO 101'),
        lead=T('The six-step method, then the key equations, worked examples, practice problems and common misconceptions for all 10 units of the free AERO 101: Introduction to Aerospace Engineering course, each unit with its free NASA or FAA reading. Answer key at the end.',
               'La méthode en six étapes, puis les équations clés, les exemples résolus, les exercices et les erreurs courantes des 10 unités du cours gratuit AERO 101 : Introduction à l’ingénierie aérospatiale, chaque unité avec sa lecture gratuite de la NASA ou de la FAA. Corrigé à la fin.',
               'El método de seis pasos y, después, las ecuaciones clave, los ejemplos resueltos, los ejercicios y los errores comunes de las 10 unidades del curso gratuito AERO 101: Introducción a la ingeniería aeroespacial, cada unidad con su lectura gratuita de la NASA o la FAA. Clave de respuestas al final.',
               'طريقة الخطوات الست، ثم المعادلات الأساسية والأمثلة المحلولة والتمارين والأخطاء الشائعة لكل الوحدات العشر في مقرر AERO 101 المجاني: مدخل إلى هندسة الطيران والفضاء، ولكل وحدة قراءتها المجانية من NASA أو FAA. مفتاح الإجابات في النهاية.',
               'Il metodo in sei passi, poi le equazioni chiave, gli esempi svolti, gli esercizi e gli errori comuni di tutte le 10 unità del corso gratuito AERO 101: Introduzione all’ingegneria aerospaziale, ogni unità con la sua lettura gratuita della NASA o della FAA. Soluzioni alla fine.',
               'שיטת ששת השלבים, ואחריה המשוואות המרכזיות, הדוגמאות הפתורות, התרגילים והטעויות הנפוצות של כל 10 היחידות של הקורס החינמי AERO 101: מבוא להנדסת תעופה וחלל, לכל יחידה הקריאה החינמית שלה מ־NASA או מ־FAA. מפתח תשובות בסוף.'),
        use_p=T('For each unit: open the listed free source, study the key equations and the worked examples line by line, then work the practice set on paper without looking. Check your answers in the key, and reread the common misconceptions for anything you missed.',
                'Pour chaque unité : ouvrez la source gratuite indiquée, étudiez les équations clés et les exemples résolus ligne par ligne, puis faites les exercices sur papier sans regarder. Vérifiez vos réponses dans le corrigé et relisez les erreurs courantes pour tout ce que vous avez manqué.',
                'En cada unidad: abre la fuente gratuita indicada, estudia las ecuaciones clave y los ejemplos resueltos línea por línea y luego resuelve los ejercicios en papel sin mirar. Comprueba tus respuestas en la clave y relee los errores comunes en lo que hayas fallado.',
                'في كل وحدة: افتح المصدر المجاني المذكور، وادرس المعادلات الأساسية والأمثلة المحلولة سطرًا سطرًا، ثم حلّ التمارين على الورق دون النظر إلى الحلول. راجع إجاباتك في المفتاح، وأعد قراءة الأخطاء الشائعة في كل ما فاتك.',
                'Per ogni unità: apri la fonte gratuita indicata, studia le equazioni chiave e gli esempi svolti riga per riga, poi risolvi gli esercizi su carta senza guardare. Controlla le risposte nelle soluzioni e rileggi gli errori comuni per ciò che hai sbagliato.',
                'בכל יחידה: פתחו את המקור החינמי המצוין, למדו את המשוואות המרכזיות ואת הדוגמאות הפתורות שורה אחר שורה, ואז פתרו את התרגילים על נייר בלי להציץ. בדקו את התשובות במפתח וקראו שוב את הטעויות הנפוצות בכל מה שפספסתם.'),
        read=T('Read first (free source)', 'À lire d’abord (source gratuite)', 'Lee primero (fuente gratuita)', 'اقرأ أولًا (مصدر مجاني)', 'Leggi prima (fonte gratuita)', 'קראו קודם (מקור חינמי)'),
        credit=T('Reading references point to free public sources named in each unit (NASA and the U.S. Federal Aviation Administration); each source keeps its own terms. This guide is original Saving Planets work, created with SI assistance. It is not affiliated with, sponsored by or endorsed by NASA or the FAA. Original text © Saving Planets, licensed CC BY-NC-SA 4.0 (https://creativecommons.org/licenses/by-nc-sa/4.0/). Free; not for sale. No university credit.',
                 'Les références de lecture renvoient aux sources publiques gratuites citées dans chaque unité (la NASA et la Federal Aviation Administration des États-Unis) ; chaque source garde ses propres conditions. Ce guide est une œuvre originale de Saving Planets, créée avec l’aide de l’IS. Il n’est ni affilié à la NASA ou à la FAA, ni parrainé ni approuvé par elles. Texte original © Saving Planets, licence CC BY-NC-SA 4.0 (https://creativecommons.org/licenses/by-nc-sa/4.0/). Gratuit ; ne peut être vendu. Aucun crédit universitaire.',
                 'Las referencias de lectura remiten a las fuentes públicas gratuitas citadas en cada unidad (la NASA y la Administración Federal de Aviación de EE. UU.); cada fuente conserva sus propias condiciones. Esta guía es obra original de Saving Planets, creada con ayuda de IS. No está afiliada a la NASA ni a la FAA, ni patrocinada ni avalada por ellas. Texto original © Saving Planets, licencia CC BY-NC-SA 4.0 (https://creativecommons.org/licenses/by-nc-sa/4.0/). Gratis; no se vende. Sin créditos universitarios.',
                 'تشير مراجع القراءة إلى مصادر عامة مجانية مذكورة في كل وحدة (NASA وإدارة الطيران الفيدرالية الأمريكية FAA)، ولكل مصدر شروطه الخاصة. هذا الدليل عمل أصلي من Saving Planets، أُعدّ بمساعدة الذكاء المصطنع (SI). وهو غير تابع لـ NASA أو FAA ولا برعايتهما ولا بتزكيتهما. النص الأصلي © Saving Planets، بترخيص CC BY-NC-SA 4.0 (https://creativecommons.org/licenses/by-nc-sa/4.0/). مجاني؛ لا يُباع. لا يمنح ساعات جامعية.',
                 'I riferimenti di lettura rimandano alle fonti pubbliche gratuite citate in ogni unità (la NASA e la Federal Aviation Administration degli Stati Uniti); ogni fonte mantiene le proprie condizioni. Questa guida è un’opera originale di Saving Planets, creata con l’aiuto dell’IS. Non è affiliata alla NASA o alla FAA, né sponsorizzata o approvata da esse. Testo originale © Saving Planets, licenza CC BY-NC-SA 4.0 (https://creativecommons.org/licenses/by-nc-sa/4.0/). Gratuita; non in vendita. Nessun credito universitario.',
                 'הפניות הקריאה הן למקורות ציבוריים חינמיים הנזכרים בכל יחידה (NASA ומינהל התעופה הפדרלי של ארה״ב, FAA); לכל מקור תנאים משלו. מדריך זה הוא יצירה מקורית של Saving Planets, שנוצרה בעזרת SI. הוא אינו קשור ל־NASA או ל־FAA, ואינו ממומן או מאושר על ידן. טקסט מקורי © Saving Planets, ברישיון CC BY-NC-SA 4.0 (https://creativecommons.org/licenses/by-nc-sa/4.0/). חינם; לא למכירה. ללא נקודות זכות אקדמיות.'))
COURSES['aero101'] = _derive_aero101()

def _derive_prog101():
    """Intro to Programming (ENGR 130), Dec 15 2026. Readings are the free Python tutorial and NumPy pages each unit names
    (CFG sec); "Python you need" takes the place of "Algebra you need"; code and output boxes keep their monospace look."""
    sp = os.path.join(ROOT, 'scripts'); cdir = os.path.join(sp, 'courses'); sys.path.append(sp); sys.path.append(cdir)
    import importlib
    course = importlib.import_module('prog101_plus.course')
    notes = course.CFG['book']['secs']
    reads = {}
    for n in range(1, 10):
        sec = importlib.import_module(f'prog101_plus.u{n}').U['sec']
        tt, uu = notes[sec]
        reads[n] = [(f'{sec}: {tt}', uu)]
    sys.path.remove(cdir); sys.path.remove(sp)
    return dict(COURSES['cad'], page='Intro_to_Programming.html', units=9, reads=reads, prefix='', alg='Python you need', code=True,
        keywords='Python, programming, ENGR 130, intro to programming for engineers, solving guide, worked examples, practice problems, answer key, variables, loops, functions, lists, dictionaries, CSV files, NumPy, Matplotlib, testing, debugging, algorithms, Big-O, simulation, Euler method',
        title=T('Saving Planets ENGR 130 Intro to Programming Solving Guide', 'Guide de résolution Saving Planets, ENGR 130 Initiation à la programmation',
                'Guía de resolución Saving Planets de ENGR 130 Introducción a la programación', 'دليل الحل من Saving Planets لمقرر ENGR 130 مدخل إلى البرمجة',
                'Guida alla risoluzione Saving Planets di ENGR 130 Programmazione di base', 'מדריך הפתרון של Saving Planets ל־ENGR 130 מבוא לתכנות'),
        lead=T('Step-by-step roadmaps, worked examples with their code and output, “Try it” checkpoints, practice sets and common mistakes for all 9 units of the free Intro to Programming for Engineers (ENGR 130) course, each tied to the free Python reference it builds on. Answer key at the end.',
               'Feuilles de route pas à pas, exemples résolus avec leur code et leur sortie, exercices « À vous », séries d’exercices et erreurs courantes pour les 9 unités du cours gratuit Initiation à la programmation pour ingénieurs (ENGR 130), chacun relié à la référence Python gratuite sur laquelle il s’appuie. Corrigé à la fin.',
               'Hojas de ruta paso a paso, ejemplos resueltos con su código y su salida, puntos de control «Inténtalo», series de práctica y errores comunes para las 9 unidades del curso gratuito Introducción a la programación para ingenieros (ENGR 130), cada uno vinculado a la referencia gratuita de Python en la que se basa. Solucionario al final.',
               'خرائط طريق خطوة بخطوة، وأمثلة محلولة مع شيفرتها وناتجها، ونقاط تحقق «جرّب بنفسك»، ومجموعات تمارين، وأخطاء شائعة لكل الوحدات التسع في المقرر المجاني مدخل إلى البرمجة للمهندسين (ENGR 130)، وكل وحدة مرتبطة بمرجع بايثون المجاني الذي تستند إليه. مفتاح الإجابات في النهاية.',
               'Percorsi passo per passo, esempi svolti con codice e output, verifiche «Prova tu», serie di esercizi ed errori comuni per tutte le 9 unità del corso gratuito Programmazione di base per ingegneri (ENGR 130), ciascuno collegato al riferimento Python gratuito su cui si basa. Soluzioni alla fine.',
               'מפות דרכים שלב אחר שלב, דוגמאות פתורות עם הקוד והפלט שלהן, נקודות בדיקה „נסו בעצמכם”, סדרות תרגול וטעויות נפוצות לכל 9 היחידות של הקורס החינמי מבוא לתכנות למהנדסים (ENGR 130), כל אחת קשורה למקור Python החינמי שעליו היא נשענת. מפתח תשובות בסוף.'),
        read=T('Read first (free Python reference)', 'À lire d’abord (référence Python gratuite)', 'Lee primero (referencia gratuita de Python)', 'اقرأ أولًا (مرجع بايثون مجاني)', 'Leggi prima (riferimento Python gratuito)', 'קראו קודם (מקור Python חינמי)'),
        use_p=T('For each unit: read the listed reference, follow the roadmap, study the worked examples line by line, then predict the output of each program before you look. Finish the Try it, run it in a free notebook (Google Colab or JupyterLite), then work the practice set without looking. Check your answers in the key, and reread the common misconceptions for anything you missed.',
                'Pour chaque unité : lisez la référence indiquée, suivez la feuille de route, étudiez les exemples résolus ligne par ligne, puis prédisez la sortie de chaque programme avant de regarder. Terminez le « À vous », exécutez-le dans un notebook gratuit (Google Colab ou JupyterLite), puis faites la série d’exercices sans regarder. Vérifiez vos réponses dans le corrigé et relisez les erreurs courantes pour ce qui vous a échappé.',
                'En cada unidad: lee la referencia indicada, sigue la hoja de ruta, estudia los ejemplos resueltos línea por línea y predice la salida de cada programa antes de mirarla. Termina el «Inténtalo», ejecútalo en un cuaderno gratuito (Google Colab o JupyterLite) y luego resuelve la serie de práctica sin mirar. Comprueba tus respuestas en el solucionario y relee los errores comunes de lo que se te haya escapado.',
                'في كل وحدة: اقرأ المرجع المذكور، واتبع خريطة الطريق، وادرس الأمثلة المحلولة سطرًا سطرًا، وتوقّع ناتج كل برنامج قبل أن تنظر إليه. أكمل «جرّب بنفسك» وشغّله في دفتر مجاني (Google Colab أو JupyterLite)، ثم حلّ مجموعة التمارين دون النظر. تحقّق من إجاباتك في المفتاح، وأعد قراءة الأخطاء الشائعة في ما فاتك.',
                'Per ogni unità: leggi il riferimento indicato, segui il percorso, studia gli esempi svolti riga per riga e prevedi l’output di ogni programma prima di guardarlo. Completa il «Prova tu», eseguilo in un notebook gratuito (Google Colab o JupyterLite), poi risolvi la serie di esercizi senza guardare. Controlla le risposte nelle soluzioni e rileggi gli errori comuni per ciò che ti è sfuggito.',
                'בכל יחידה: קראו את המקור המצוין, עקבו אחר מפת הדרכים, למדו את הדוגמאות הפתורות שורה אחר שורה, ונחשו את הפלט של כל תוכנית לפני שאתם מסתכלים. השלימו את „נסו בעצמכם”, הריצו אותו במחברת חינמית (Google Colab או JupyterLite), ואז פתרו את סדרת התרגול בלי להסתכל. בדקו את תשובותיכם במפתח, וקראו שוב את הטעויות הנפוצות במה שפספסתם.'),
        credit=T('Reading references point to the free official Python tutorial (Python Software Foundation) and the NumPy documentation; each keeps its own terms. Every program in this guide was run and its printed output checked. This guide is original Saving Planets work, licensed CC BY-NC-SA 4.0.',
                 'Les références de lecture renvoient au tutoriel officiel gratuit de Python (Python Software Foundation) et à la documentation NumPy ; chacun garde ses propres conditions. Chaque programme de ce guide a été exécuté et sa sortie vérifiée. Ce guide est une œuvre originale de Saving Planets, sous licence CC BY-NC-SA 4.0.',
                 'Las referencias de lectura remiten al tutorial oficial gratuito de Python (Python Software Foundation) y a la documentación de NumPy; cada uno conserva sus propias condiciones. Cada programa de esta guía se ejecutó y se comprobó su salida. Esta guía es obra original de Saving Planets, con licencia CC BY-NC-SA 4.0.',
                 'تشير مراجع القراءة إلى دليل بايثون الرسمي المجاني (Python Software Foundation) وإلى توثيق NumPy، ولكل منهما شروطه. شُغّل كل برنامج في هذا الدليل وتُحقّق من ناتجه. هذا الدليل عمل أصلي من Saving Planets، مرخّص بموجب CC BY-NC-SA 4.0.',
                 'I riferimenti di lettura rimandano al tutorial ufficiale gratuito di Python (Python Software Foundation) e alla documentazione di NumPy; ciascuno mantiene le proprie condizioni. Ogni programma di questa guida è stato eseguito e il suo output verificato. Questa guida è un’opera originale di Saving Planets, con licenza CC BY-NC-SA 4.0.',
                 'הפניות הקריאה הן למדריך Python הרשמי החינמי (Python Software Foundation) ולתיעוד של NumPy; לכל אחד תנאים משלו. כל תוכנית במדריך הזה הורצה והפלט שלה נבדק. המדריך הוא עבודה מקורית של Saving Planets, ברישיון CC BY-NC-SA 4.0.'))
COURSES['prog101'] = _derive_prog101()

def load(cid):
    C = COURSES[cid]
    stem = C['page'][:-5]
    src = SRC
    for a, b in [("'Calculus_I.html'", repr(C['page'])), ("f'{lang}/Calculus_I.html'", "f'{lang}/" + C['page'] + "'"),
                 ('range(1, 11)', f"range(1, {C['units'] + 1})"),
                 ("'openstax.org/books/calculus-volume-1'", repr('openstax.org/books/' + C['book'])),
                 ("'OpenStax Calculus 1, '", repr(C['prefix'])),
                 ("'https://openstax.org/details/books/calculus-volume-1'", repr(C['osb'])),
                 ("'assets/courses/Calculus_I_Solving_Guide'", repr(f'assets/courses/{stem}_Solving_Guide')),
                 ("'Saving Planets Calculus I Solving Guide generator'", repr(f'Saving Planets {stem.replace("_", " ")} Solving Guide generator'))]:
        assert a in src, a
        src = src.replace(a, b)
    # practice items may carry a hint <details> before the answer: print the hint inline, send only the answer to the key
    a = """                    d = li.find('details')
                    if d:
                        sm = d.find('summary'); sm and sm.decompose()
                        answers.append(d.decode_contents()); d.decompose()"""
    b = """                    ds = li.find_all('details')
                    for h in ds[:-1]:
                        sm = h.find('summary'); sm and sm.decompose()
                        hp = soup.new_tag('div'); hp['class'] = 'g-phint'
                        hp.append(BeautifulSoup(f'<strong>{E(S["hint"][lang])}:</strong> ' + h.decode_contents(), 'html.parser'))
                        h.replace_with(hp)
                    d = ds[-1] if ds else None
                    if d:
                        sm = d.find('summary'); sm and sm.decompose()
                        answers.append(d.decode_contents()); d.decompose()"""
    assert a in src; src = src.replace(a, b)
    src = src.replace('.g-hint{margin-bottom:0}', '.g-hint{margin-bottom:0}\n.g-phint{font-size:.9em;color:#333}.g-phint p{display:inline;margin:0}')
    src = src.replace("if __name__ == '__main__':", "if False:")
    if C.get('reads'):
        x1 = "        _, res = get('Free texts and simulators')"
        assert x1 in src; src = src.replace(x1, "        res = get('Free texts and simulators')[1] if 'Free texts and simulators' in L else []")
        x2 = '        u.append(f\'<h3>{E(S["read"][lang])}</h3>'
        assert x2 in src
        src = src.replace(x2, "        if not links: links = [f'<li><a href=\"{E(uu)}\" lang=\"en\"><bdi dir=\"ltr\">{E(tt)}</bdi></a></li>' for tt, uu in READS.get(n, [])]\n" + x2, 1)
    if C.get('shell'):  # AERO 101: the course shell has no roadmap / algebra / Try it; add Key equations; any free link is a reading
        for a, b in [("if 'openstax.org/books/' in a['href']:", "if a['href'].startswith('http'):"),
                     ("        for lab in ['Problem-solving roadmap', 'Algebra you need']:\n            t, els = get(lab)\n            frag = ''.join(str(e) for e in els if e.name in ('ol', 'ul'))",
                      "        for lab in ['Key equations', 'Problem-solving roadmap', 'Algebra you need']:\n            if lab not in L: continue\n            t, els = get(lab)\n            frag = ''.join(str(e) for e in els if e.name in ('ol', 'ul', 'figure'))"),
                     ("        t, els = get('Try it: finish the steps')\n        u.append(f'<h3>{E(t)}</h3>')\n        for el in els:",
                      "        t, els = get('Try it: finish the steps') if 'Try it: finish the steps' in L else ('', [])\n        if t: u.append(f'<h3>{E(t)}</h3>')\n        for el in els:"),
                     ('.katex-mathml{display:none}', '.katex-mathml{display:none}\n.crs-eqtext{display:none}')]:
            assert a in src, a
            src = src.replace(a, b)
    if C.get('alg'):  # ENGR 130: the unit section is "Python you need"
        assert "'Algebra you need'" in src
        src = src.replace("'Algebra you need'", repr(C['alg']))
    if C.get('code'):  # code and output boxes: monospace, kept left to right, never split across pages
        src = src.replace('.g-hint{margin-bottom:0}', '.g-hint{margin-bottom:0}\n.g-card pre,.g-try pre{direction:ltr;text-align:left;unicode-bidi:isolate;white-space:pre-wrap;word-break:break-word;font:400 9pt/1.45 \"DejaVu Sans Mono\",Menlo,Consolas,monospace;background:#f8fafc;border:1px solid #d9dee5;border-radius:6px;padding:6pt 8pt;margin:4pt 0;break-inside:avoid}\n.g-card pre.crs-out,.g-try pre.crs-out{background:#ecfdf5;border-color:#a7dcc6}\n.crs-out-lab{margin:4pt 0 2pt}', 1)
    import re
    src = re.sub(r"'/Keywords': '[^']*'", "'/Keywords': " + repr(C['keywords']), src)
    m = type(sys)('guide_' + cid); m.__file__ = os.path.join(ROOT, 'scripts', 'calc1-solving-guide.py')
    m.READS = C.get('reads', {})
    exec(compile(src, m.__file__, 'exec'), m.__dict__)
    for k in ('title', 'lead', 'read', 'credit', 'use_p'):
        if k in C: m.S[k] = C[k]
    return m

if __name__ == '__main__':
    import asyncio
    m = load(sys.argv[1])
    asyncio.run(m.build(sys.argv[2:] or m.LANGS))
