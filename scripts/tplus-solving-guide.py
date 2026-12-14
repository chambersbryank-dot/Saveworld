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
           'دليل الحل من Saving Planets للتفاضل والتكامل 2', 'Guida alla risoluzione Saving Planets di Analisi II', 'מדריך הפתרון של Saving Planets לחשבון דיפרנציאלי ואינטגרלי 2'),
   lead=T('Step-by-step roadmaps, worked examples, “Try it” checkpoints, practice sets and common mistakes for all 7 units of the free Calculus II course, each tied to the exact sections of the free OpenStax Calculus Volume 2 textbook. Answer key at the end.',
          'Feuilles de route pas à pas, exemples résolus, exercices « À vous », séries d’exercices et erreurs courantes pour les 7 unités du cours gratuit Analyse II, chacun relié aux sections exactes du manuel gratuit OpenStax Calculus Volume 2. Corrigé à la fin.',
          'Hojas de ruta paso a paso, ejemplos resueltos, puntos de control «Inténtalo», series de práctica y errores comunes para las 7 unidades del curso gratuito Cálculo II, cada uno vinculado a las secciones exactas del libro gratuito OpenStax Calculus Volume 2. Clave de respuestas al final.',
          'خرائط طريق خطوة بخطوة، وأمثلة محلولة، ونقاط تحقق «جرّب بنفسك»، ومجموعات تمارين، وأخطاء شائعة لكل الوحدات السبع في مقرر التفاضل والتكامل 2 المجاني، وكلٌّ منها مرتبط بالأقسام الدقيقة من الكتاب المجاني OpenStax Calculus Volume 2. مفتاح الإجابات في النهاية.',
          'Percorsi passo per passo, esempi svolti, verifiche «Prova tu», serie di esercizi ed errori comuni per tutte le 7 unità del corso gratuito Analisi II, ciascuno collegato alle sezioni esatte del libro gratuito OpenStax Calculus Volume 2. Soluzioni alla fine.',
          'מפות דרכים שלב אחר שלב, דוגמאות פתורות, נקודות בדיקה „נסו בעצמכם”, סדרות תרגול וטעויות נפוצות לכל 7 היחידות של הקורס החינמי חשבון דיפרנציאלי ואינטגרלי 2, כל אחד מקושר לסעיפים המדויקים בספר החינמי OpenStax Calculus Volume 2. מפתח תשובות בסוף.'),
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
    import re
    src = re.sub(r"'/Keywords': '[^']*'", "'/Keywords': " + repr(C['keywords']), src)
    m = type(sys)('guide_' + cid); m.__file__ = os.path.join(ROOT, 'scripts', 'calc1-solving-guide.py')
    exec(compile(src, m.__file__, 'exec'), m.__dict__)
    for k in ('title', 'lead', 'read', 'credit'):
        m.S[k] = C[k]
    return m

if __name__ == '__main__':
    import asyncio
    m = load(sys.argv[1])
    asyncio.run(m.build(sys.argv[2:] or m.LANGS))
