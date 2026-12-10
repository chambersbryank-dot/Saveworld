#!/usr/bin/env python3
"""Saving Planets Calculus I Solving Guide (Dec 7 2026): a free companion PDF in six languages, compiled from the
Calculus I course page itself (How to solve it, and per unit: OpenStax sections, solving roadmap, algebra refresher,
worked examples, Try it checkpoint, practice set, common misconceptions), with an answer key at the end.
Styled like the AERO 101 course / v2 teacher sheets (scripts/teacher-sheet-v2.css.tpl: SPMont, Earth watermark).
Output: assets/courses/Calculus_I_Solving_Guide[_lang].pdf. Usage: python3 scripts/calc1-solving-guide.py [lang ...]
Needs Python Playwright, bs4 and pypdf."""
import asyncio, copy, html, importlib.util, os, re, sys, tempfile
from bs4 import BeautifulSoup

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
spec = importlib.util.spec_from_file_location('tsv2', os.path.join(ROOT, 'scripts', 'teacher-sheet-v2.py'))
TS = importlib.util.module_from_spec(spec); spec.loader.exec_module(TS)
LANGS = ['en', 'fr', 'es', 'ar', 'it', 'he']
SITE = 'https://www.savingplanets.com/'
OSB = 'https://openstax.org/details/books/calculus-volume-1'

S = {
 'title': {'en': 'Saving Planets Calculus I Solving Guide', 'fr': 'Guide de résolution Saving Planets, Analyse I', 'es': 'Guía de resolución Saving Planets de Cálculo I',
           'ar': 'دليل الحل من Saving Planets للتفاضل والتكامل 1', 'it': 'Guida alla risoluzione Saving Planets di Analisi I', 'he': 'מדריך הפתרון של Saving Planets לחשבון דיפרנציאלי ואינטגרלי 1'},
 'kicker': {'en': 'Saving Planets · Free companion guide', 'fr': 'Saving Planets · Guide compagnon gratuit', 'es': 'Saving Planets · Guía complementaria gratuita',
            'ar': 'Saving Planets · دليل مرافق مجاني', 'it': 'Saving Planets · Guida di accompagnamento gratuita', 'he': 'Saving Planets · מדריך נלווה חינמי'},
 'lead': {'en': 'Step-by-step roadmaps, worked examples, “Try it” checkpoints, practice sets and common mistakes for all 10 units of the free Calculus I (MATH 110) course, each tied to the exact sections of the free OpenStax Calculus Volume 1 textbook. Answer key at the end.',
          'fr': 'Feuilles de route pas à pas, exemples résolus, exercices « À vous », séries d’exercices et erreurs courantes pour les 10 unités du cours gratuit Analyse I (MATH 110), chacun relié aux sections exactes du manuel gratuit OpenStax Calculus Volume 1. Corrigé à la fin.',
          'es': 'Hojas de ruta paso a paso, ejemplos resueltos, puntos de control «Inténtalo», series de práctica y errores comunes para las 10 unidades del curso gratuito Cálculo I (MATH 110), cada uno vinculado a las secciones exactas del libro gratuito OpenStax Calculus Volume 1. Clave de respuestas al final.',
          'ar': 'خرائط طريق خطوة بخطوة، وأمثلة محلولة، ونقاط تحقق «جرّب بنفسك»، ومجموعات تمارين، وأخطاء شائعة لكل الوحدات العشر في مقرر التفاضل والتكامل 1 المجاني (MATH 110)، وكلٌّ منها مرتبط بالأقسام الدقيقة من الكتاب المجاني OpenStax Calculus Volume 1. مفتاح الإجابات في النهاية.',
          'it': 'Percorsi passo per passo, esempi svolti, verifiche «Prova tu», serie di esercizi ed errori comuni per tutte le 10 unità del corso gratuito Analisi I (MATH 110), ciascuno collegato alle sezioni esatte del libro gratuito OpenStax Calculus Volume 1. Soluzioni alla fine.',
          'he': 'מפות דרכים שלב אחר שלב, דוגמאות פתורות, נקודות בדיקה „נסו בעצמכם”, סדרות תרגול וטעויות נפוצות לכל 10 היחידות של הקורס החינמי חשבון דיפרנציאלי ואינטגרלי 1 (MATH 110), כל אחד מקושר לסעיפים המדויקים בספר החינמי OpenStax Calculus Volume 1. מפתח תשובות בסוף.'},
 'use': {'en': 'How to use this guide', 'fr': 'Comment utiliser ce guide', 'es': 'Cómo usar esta guía', 'ar': 'كيف تستخدم هذا الدليل', 'it': 'Come usare questa guida', 'he': 'איך להשתמש במדריך'},
 'use_p': {'en': 'For each unit: read the listed OpenStax sections, follow the roadmap, study the worked examples line by line, finish the Try it on paper, then work the practice set without looking. Check your answers in the key, and reread the common misconceptions for anything you missed.',
           'fr': 'Pour chaque unité : lisez les sections OpenStax indiquées, suivez la feuille de route, étudiez les exemples résolus ligne par ligne, terminez le « À vous » sur papier, puis faites la série d’exercices sans regarder. Vérifiez vos réponses dans le corrigé et relisez les erreurs courantes pour tout ce que vous avez manqué.',
           'es': 'En cada unidad: lee las secciones de OpenStax indicadas, sigue la hoja de ruta, estudia los ejemplos resueltos línea por línea, termina el «Inténtalo» en papel y luego resuelve la serie de práctica sin mirar. Comprueba tus respuestas en la clave y relee los errores comunes en lo que hayas fallado.',
           'ar': 'في كل وحدة: اقرأ أقسام OpenStax المذكورة، واتبع خريطة الطريق، وادرس الأمثلة المحلولة سطرًا سطرًا، وأكمل «جرّب بنفسك» على الورق، ثم حلّ مجموعة التمارين دون النظر إلى الحلول. راجع إجاباتك في المفتاح، وأعد قراءة الأخطاء الشائعة في كل ما فاتك.',
           'it': 'Per ogni unità: leggi le sezioni OpenStax indicate, segui il percorso, studia gli esempi svolti riga per riga, completa il «Prova tu» su carta, poi risolvi la serie di esercizi senza guardare. Controlla le risposte nelle soluzioni e rileggi gli errori comuni per ciò che hai sbagliato.',
           'he': 'בכל יחידה: קראו את סעיפי OpenStax המצוינים, עקבו אחר מפת הדרכים, למדו את הדוגמאות הפתורות שורה אחר שורה, השלימו את „נסו בעצמכם” על נייר, ואז פתרו את סדרת התרגול בלי להציץ. בדקו את התשובות במפתח וקראו שוב את הטעויות הנפוצות בכל מה שפספסתם.'},
 'read': {'en': 'Read first (OpenStax Calculus Volume 1)', 'fr': 'À lire d’abord (OpenStax Calculus Volume 1)', 'es': 'Lee primero (OpenStax Calculus Volume 1)', 'ar': 'اقرأ أولًا (OpenStax Calculus Volume 1)', 'it': 'Leggi prima (OpenStax Calculus Volume 1)', 'he': 'קראו קודם (OpenStax Calculus Volume 1)'},
 'key': {'en': 'Answer Key', 'fr': 'Corrigé', 'es': 'Clave de respuestas', 'ar': 'مفتاح الإجابات', 'it': 'Soluzioni', 'he': 'מפתח תשובות'},
 'tryfull': {'en': 'Try it: full solution', 'fr': 'À vous : solution complète', 'es': 'Inténtalo: solución completa', 'ar': 'جرّب بنفسك: الحل الكامل', 'it': 'Prova tu: soluzione completa', 'he': 'נסו בעצמכם: פתרון מלא'},
 'hint': {'en': 'Hint', 'fr': 'Indice', 'es': 'Pista', 'ar': 'تلميح', 'it': 'Suggerimento', 'he': 'רמז'},
 'tryref': {'en': 'Full solution in the Answer Key.', 'fr': 'Solution complète dans le corrigé.', 'es': 'Solución completa en la clave de respuestas.', 'ar': 'الحل الكامل في مفتاح الإجابات.', 'it': 'Soluzione completa nelle soluzioni.', 'he': 'הפתרון המלא במפתח התשובות.'},
 'contents': {'en': 'Contents', 'fr': 'Sommaire', 'es': 'Contenido', 'ar': 'المحتويات', 'it': 'Indice', 'he': 'תוכן'},
 'online': {'en': 'The full course, with videos, quizzes and flashcards:', 'fr': 'Le cours complet, avec vidéos, quiz et cartes mémoire :', 'es': 'El curso completo, con videos, cuestionarios y tarjetas:',
            'ar': 'المقرر الكامل مع الفيديوهات والاختبارات والبطاقات:', 'it': 'Il corso completo, con video, quiz e flashcard:', 'he': 'הקורס המלא, עם סרטונים, בחנים וכרטיסיות:'},
 'credit': {'en': 'Textbook references point to Calculus Volume 1 by Gilbert Strang and Edwin “Jed” Herman, OpenStax, Rice University (2016, revised 2020), free at {u} under CC BY-NC-SA 4.0. This guide is original Saving Planets work, created with SI assistance and reviewed by the Saving Planets curriculum staff (Co-founder; STEM Curriculum Specialist). It is not affiliated with, sponsored by or endorsed by OpenStax or Rice University. Original text © Saving Planets, licensed CC BY-NC-SA 4.0 (https://creativecommons.org/licenses/by-nc-sa/4.0/). Free; not for sale. No university credit.',
            'fr': 'Les références renvoient à Calculus Volume 1 de Gilbert Strang et Edwin “Jed” Herman, OpenStax, Rice University (2016, révisé en 2020), gratuit sur {u} sous licence CC BY-NC-SA 4.0. Ce guide est une œuvre originale de Saving Planets, créée avec l’aide de l’IS et relue par l’équipe pédagogique de Saving Planets (Co-founder ; STEM Curriculum Specialist). Il n’est ni affilié à OpenStax ou à Rice University, ni parrainé ni approuvé par eux. Texte original © Saving Planets, licence CC BY-NC-SA 4.0 (https://creativecommons.org/licenses/by-nc-sa/4.0/). Gratuit ; ne peut être vendu. Aucun crédit universitaire.',
            'es': 'Las referencias remiten a Calculus Volume 1 de Gilbert Strang y Edwin “Jed” Herman, OpenStax, Rice University (2016, revisado en 2020), gratis en {u} con licencia CC BY-NC-SA 4.0. Esta guía es obra original de Saving Planets, creada con ayuda de IS y revisada por el equipo curricular de Saving Planets (Co-founder; STEM Curriculum Specialist). No está afiliada a OpenStax ni a Rice University, ni patrocinada ni avalada por ellas. Texto original © Saving Planets, licencia CC BY-NC-SA 4.0 (https://creativecommons.org/licenses/by-nc-sa/4.0/). Gratis; no se vende. Sin créditos universitarios.',
            'ar': 'تشير مراجع الكتاب إلى Calculus Volume 1 من تأليف Gilbert Strang وEdwin “Jed” Herman، OpenStax، Rice University (2016، مراجَع 2020)، مجانًا على {u} بترخيص CC BY-NC-SA 4.0. هذا الدليل عمل أصلي من Saving Planets، أُعدّ بمساعدة الذكاء المصطنع (SI) وراجعه فريق المناهج في Saving Planets (Co-founder؛ STEM Curriculum Specialist). وهو غير تابع لـ OpenStax أو Rice University ولا برعايتهما ولا بتزكيتهما. النص الأصلي © Saving Planets، بترخيص CC BY-NC-SA 4.0 (https://creativecommons.org/licenses/by-nc-sa/4.0/). مجاني؛ لا يُباع. لا يمنح ساعات جامعية.',
            'it': 'I riferimenti rimandano a Calculus Volume 1 di Gilbert Strang ed Edwin “Jed” Herman, OpenStax, Rice University (2016, rivisto nel 2020), gratuito su {u} con licenza CC BY-NC-SA 4.0. Questa guida è un’opera originale di Saving Planets, creata con l’aiuto dell’IS e rivista dallo staff didattico di Saving Planets (Co-founder; STEM Curriculum Specialist). Non è affiliata a OpenStax o alla Rice University, né sponsorizzata o approvata da esse. Testo originale © Saving Planets, licenza CC BY-NC-SA 4.0 (https://creativecommons.org/licenses/by-nc-sa/4.0/). Gratuita; non in vendita. Nessun credito universitario.',
            'he': 'ההפניות לספר הן ל־Calculus Volume 1 מאת Gilbert Strang ו־Edwin “Jed” Herman, OpenStax, Rice University (2016, עודכן 2020), חינם ב־{u} ברישיון CC BY-NC-SA 4.0. מדריך זה הוא יצירה מקורית של Saving Planets, שנוצרה בעזרת SI ונבדקה על ידי צוות תוכניות הלימוד של Saving Planets (Co-founder; STEM Curriculum Specialist). הוא אינו קשור ל־OpenStax או ל־Rice University, ואינו ממומן או מאושר על ידן. טקסט מקורי © Saving Planets, ברישיון CC BY-NC-SA 4.0 (https://creativecommons.org/licenses/by-nc-sa/4.0/). חינם; לא למכירה. ללא נקודות זכות אקדמיות.'},
 'page': {'en': 'page', 'fr': 'page', 'es': 'página', 'ar': 'صفحة', 'it': 'pagina', 'he': 'עמוד'},
 'of': {'en': 'of', 'fr': 'sur', 'es': 'de', 'ar': 'من', 'it': 'di', 'he': 'מתוך'},
}

def page_path(lang): return 'Calculus_I.html' if lang == 'en' else f'{lang}/Calculus_I.html'
def page_url(lang): return SITE + page_path(lang)

def absolutize(node, lang):
    base = SITE if lang == 'en' else SITE + lang + '/'
    for a in node.find_all('a', href=True):
        h = a['href']
        if h.startswith('#'): a.unwrap(); continue
        if not re.match(r'https?:', h): a['href'] = base + h
    for t in node.find_all(['button', 'script', 'style']): t.decompose()
    for t in node.find_all(class_=['sol-top', 'gc-slot']): t.decompose()

def strip_details(node):
    """Return (shown, hidden): copies of node without <details>, and the contents of its <details> blocks."""
    shown = copy.copy(node); hidden = []
    for d in shown.find_all('details'):
        sm = d.find('summary')
        if sm: sm.decompose()
        hidden.append(''.join(str(c) for c in d.contents)); d.decompose()
    return shown, hidden

def h3_after(sec, text_start):
    for h in sec.find_all('h3'):
        if h.get_text(strip=True) == text_start: return h
    return None

def unit_parts(sec, labels):
    """labels: the localized h3 texts, read from the English page order (by position)."""
    out = {}
    hs = sec.find_all('h3')
    def block(h):
        els = []
        for sib in h.next_siblings:
            if getattr(sib, 'name', None) in ('h3', 'h2') or (getattr(sib, 'get', None) and 'crs-planet' in (sib.get('class') or [])): break
            if getattr(sib, 'name', None): els.append(sib)
        return els
    for h in hs:
        out[h.get_text(strip=True)] = (h, block(h))
    return out

def build_html(lang):
    s = open(page_path(lang), encoding='utf8').read()
    soup = BeautifulSoup(s, 'html.parser')
    en = BeautifulSoup(open('Calculus_I.html', encoding='utf8').read(), 'html.parser')
    rtl = lang in ('ar', 'he')
    E = html.escape
    parts = []
    # How to solve it (six steps)
    how = soup.find(id='how-to-solve')
    how_h = how.find_parent('details').find('summary').get_text(strip=True)
    how_c = copy.copy(how); absolutize(how_c, lang)
    ol = how_c.find('ol')
    intro = how_c.find('p')
    toc = []
    body = [f'<h2 id="how">{E(how_h)}</h2>{intro}{ol}']
    toc.append(f'<li>{E(how_h)}</li>')
    key = []
    for n in range(1, 11):
        sec = soup.find(id=f'u{n}'); sec_en = en.find(id=f'u{n}')
        h2 = soup.find(id=f'u{n}-h')
        title = re.sub(r'\s+', ' ', h2.get_text('')).strip()
        toc.append(f'<li>{E(title)}</li>')
        loc = [h.get_text(strip=True) for h in sec.find_all('h3')]
        eng = [h.get_text(strip=True) for h in sec_en.find_all('h3')]
        assert len(loc) == len(eng), (lang, n)
        L = dict(zip(eng, loc))
        P = unit_parts(sec, None)
        def get(en_label):
            h, els = P[L[en_label]]
            return h.get_text(strip=True), els
        u = [f'<h2 class="g-unit">{E(title)}</h2>']
        # OpenStax sections (from Free texts and simulators)
        _, res = get('Free texts and simulators')
        links = []
        for el in res:
            for a in el.find_all('a', href=True):
                if 'openstax.org/books/calculus-volume-1' in a['href']:
                    links.append(f'<li><a href="{E(a["href"])}" lang="en"><bdi dir="ltr">{E(a.get_text(strip=True).replace("OpenStax Calculus 1, ", ""))}</bdi></a></li>')
        if not links:
            # Dec 9 (Bryan): the course page no longer links to the book in the body; each reading is plain text plus a superscript
            # to its numbered Sources entry. The guide lists the same readings as plain text with that superscript, and the
            # superscript jumps to the Sources entry on the online course page (the guide has no Sources list of its own).
            for el in res:
                for li in (el.find_all('li') if getattr(el, 'name', None) in ('ul', 'ol') else []):
                    sup = li.find('sup', class_='crs-cite')
                    if sup is None or 'OpenStax' not in li.get_text(): continue  # OpenStax readings only, as before
                    a = sup.find('a', href=True)
                    rtitle = ''
                    for c in li.contents:
                        if c is sup: break
                        rtitle += c.get_text() if hasattr(c, 'get_text') else str(c)
                    rtitle = re.split(r'\s*[:：]\s', rtitle.strip(), maxsplit=1)[0].replace('OpenStax Calculus 1, ', '').strip()
                    n = a.get_text(strip=True)
                    links.append(f'<li><bdi dir="ltr" lang="en">{E(rtitle)}</bdi><sup class="g-cite"><a href="{page_url(lang)}{E(a["href"])}">{E(n)}</a></sup></li>')
        u.append(f'<h3>{E(S["read"][lang])}</h3><ul class="g-os">{"".join(links)}</ul>')
        for lab in ['Problem-solving roadmap', 'Algebra you need']:
            t, els = get(lab)
            frag = ''.join(str(e) for e in els if e.name in ('ol', 'ul'))
            u.append(f'<h3>{E(t)}</h3>{frag}')
        t, els = get('Worked examples, step by step')
        u.append(f'<h3>{E(t)}</h3>')
        for el in els:
            el = copy.copy(el); absolutize(el, lang)
            for d in el.find_all('details'):
                sm = d.find('summary'); sm and sm.decompose(); d.unwrap()
            u.append(f'<div class="g-card">{el.decode_contents() if el.name == "div" else str(el)}</div>')
        t, els = get('Try it: finish the steps')
        u.append(f'<h3>{E(t)}</h3>')
        for el in els:
            el = copy.copy(el); absolutize(el, lang)
            ds = el.find_all('details')
            hint = ''.join(str(c) for c in ds[0].contents if getattr(c, 'name', None) != 'summary') if ds else ''
            full = ''.join(str(c) for c in ds[1].contents if getattr(c, 'name', None) != 'summary') if len(ds) > 1 else ''
            for d in ds: d.decompose()
            u.append(f'<div class="g-card g-try">{el.decode_contents()}<p class="g-hint"><strong>{E(S["hint"][lang])}:</strong></p>{hint}<p class="g-ref">{E(S["tryref"][lang])}</p></div>')
            key.append((title, 'try', full))
        t, els = get('Practice problems')
        u.append(f'<h3>{E(t)}</h3>')
        answers = []
        for el in els:
            if el.name == 'ol':
                el = copy.copy(el); absolutize(el, lang)
                for li in el.find_all('li', recursive=False):
                    d = li.find('details')
                    if d:
                        sm = d.find('summary'); sm and sm.decompose()
                        answers.append(d.decode_contents()); d.decompose()
                u.append(str(el))
            elif el.name == 'p':
                u.append(str(el))
        key.append((title, 'prac', (t, answers)))
        t, els = get('Common misconceptions')
        frag = ''.join(str(e) for e in els if e.name == 'ul')
        u.append(f'<h3>{E(t)}</h3>{frag}')
        body.append('<section class="g-u">' + ''.join(u) + '</section>')
    # Answer key
    k = [f'<section class="g-key"><h2>{E(S["key"][lang])}</h2>']
    prac_lab = None
    for title, kind, val in key:
        if kind == 'try':
            k.append(f'<h3>{E(title)}</h3><h4>{E(S["tryfull"][lang])}</h4>{val}')
        else:
            k.append(f'<h4>{E(val[0])}</h4><ol class="g-ans">' + ''.join(f'<li>{a}</li>' for a in val[1]) + '</ol>')
    k.append('</section>')
    toc.append(f'<li>{E(S["key"][lang])}</li>')
    head = (f'<p class="ts-kicker">{E(S["kicker"][lang])}</p><h1>{E(S["title"][lang])}</h1>'
            f'<p class="ts-lead">{E(S["lead"][lang])}</p>'
            f'<div class="ts-made"><h3>{E(S["use"][lang])}</h3><p>{E(S["use_p"][lang])}</p>'
            f'<p>{E(S["online"][lang])} <a href="{page_url(lang)}"><bdi dir="ltr">{page_url(lang)}</bdi></a></p></div>'
            f'<h3>{E(S["contents"][lang])}</h3><ol class="g-toc">{"".join(toc)}</ol>')
    lic = f'<p class="lic">{E(S["credit"][lang]).replace("{u}", f"<a href=\"{OSB}\">openstax.org</a>")}</p>'
    return rtl, head + ''.join(body) + ''.join(k) + lic

FONT = 'file://' + ROOT + '/assets/fonts/'
EXTRA = """
@font-face{font-family:SPMont;font-style:normal;font-weight:500 800;src:url("@F@latin-ext.woff2") format("woff2");unicode-range:U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C4,U+2113,U+2C60-2C7F,U+A720-A7FF}
@font-face{font-family:SPMont;font-style:normal;font-weight:500 800;src:url("@F@latin.woff2") format("woff2");unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}
@page{size:Letter;margin:16mm 15mm 18mm}
html,body{margin:0;background:#fff}
html body.pranjay.soln-page .teacher-box{background:#fff !important;border:0 !important;border-radius:0;padding:0 !important;font-size:10.5pt}
html body.pranjay.soln-page .teacher-box::before{display:none !important}
.g-earth{position:absolute;z-index:-1;top:-4mm;inset-inline-end:-10%;width:140mm;height:auto;opacity:.24;mix-blend-mode:multiply;pointer-events:none}
html body.pranjay.soln-page .teacher-box h2{margin:0 0 .4rem;padding-bottom:.25rem;font-size:1.3rem;line-height:1.2;font-weight:700;color:#111;border-bottom:3px solid #0a4f78;break-after:avoid}
.g-u,.g-key{break-before:page;page-break-before:always}
h3,h4{break-after:avoid}
.g-card{margin:.35rem 0 .55rem;padding:.4rem .7rem;background:#f1f1f1;border:1px solid rgba(23,23,23,.14);border-radius:8px;break-inside:avoid}
.g-try{background:#e8f0f5;border-inline-start:4px solid #0a4f78}
.g-card .crs-q{margin-top:0}
.g-ref{font-style:italic;font-size:.92em}
.g-hint{margin-bottom:0}
.crs-x{font-weight:700;color:#8a1c1c}.crs-ok{font-weight:700;color:#0a5a2a}
ul.crs-mis{list-style:none;padding-inline-start:0}ul.crs-mis li{margin:.25rem 0 .5rem;break-inside:avoid}ul.crs-mis p{margin:.05rem 0}
ol.g-toc{padding-inline-start:2.5rem}
ol.crs-prac li,ol.g-ans li{margin:.2rem 0 .35rem;break-inside:avoid}
ol.crs-prac li p,ol.g-ans li p{margin:.05rem 0}
.crs-how bdi{display:inline-block;max-width:100%}
.katex-mathml{display:none}
sup.g-cite{font-size:.72em;line-height:0}sup.g-cite a{text-decoration:none;color:inherit}
figure{margin:.3rem 0}figcaption{font-size:.9em}
.lic{font-size:8.5pt;margin-top:1.2em;border-top:1px solid #8a9aa6;padding-top:4px;break-inside:avoid}
[dir=rtl] .teacher-box{font-family:SPMont,"Noto Sans Arabic","Noto Sans Hebrew",sans-serif}
""".replace('@F@', FONT + 'montserrat-')

def stamp(path, lang):
    from pypdf import PdfWriter, PdfReader
    from pypdf.generic import NameObject, TextStringObject, BooleanObject, DictionaryObject
    w = PdfWriter(clone_from=PdfReader(path))
    w.add_metadata({'/Title': S['title'][lang], '/Author': 'Saving Planets', '/Subject': S['lead'][lang],
                    '/Keywords': 'calculus, Calculus I, MATH 110, solving guide, worked examples, practice problems, answer key, OpenStax Calculus Volume 1, limits, derivatives, related rates, optimization, integrals',
                    '/Creator': 'Saving Planets Calculus I Solving Guide generator'})
    root = w._root_object
    root[NameObject('/Lang')] = TextStringObject({'en': 'en-US'}.get(lang, lang))
    vp = DictionaryObject(); vp[NameObject('/DisplayDocTitle')] = BooleanObject(True)
    root[NameObject('/ViewerPreferences')] = vp
    w.compress_identical_objects() if hasattr(w, 'compress_identical_objects') else None
    with open(path + '.tmp', 'wb') as f: w.write(f)
    os.replace(path + '.tmp', path)

def out_path(lang): return 'assets/courses/Calculus_I_Solving_Guide' + ('' if lang == 'en' else '_' + lang) + '.pdf'

async def build(langs):
    global EARTH
    from PIL import Image
    fd, EARTH = tempfile.mkstemp(suffix='.jpg'); os.close(fd)
    im = Image.open('assets/hero/earth-watermark.webp').convert('RGB'); im.thumbnail((640, 640)); im.save(EARTH, quality=72)
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        exe = '/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None
        b = await p.chromium.launch(executable_path=exe, args=['--no-sandbox'])
        pg = await b.new_page()
        for lang in langs:
            rtl, body = build_html(lang)
            css = TS.sheet_css().replace('url("assets/', f'url("file://{ROOT}/assets/').replace('.webp?v=20261129a', '.webp') + EXTRA
            katex = f'<link rel="stylesheet" href="file://{ROOT}/assets/vendor/katex/katex.min.css">'
            doc = (f'<!doctype html><html lang="{lang}" dir="{"rtl" if rtl else "ltr"}"><head><meta charset="utf-8"><title>{html.escape(S["title"][lang])}</title>'
                   f'{katex}<style>{css}</style></head><body class="pranjay soln-page"><section class="sp-hub teacher-box"><img class="g-earth" alt="" src="file://{EARTH}">{body}</section></body></html>')
            with tempfile.NamedTemporaryFile('w', suffix='.html', delete=False, encoding='utf8', dir=ROOT) as f:
                f.write(doc); tmp = f.name
            await pg.goto('file://' + tmp); await pg.wait_for_timeout(400)
            out = out_path(lang)
            foot = f'{html.escape(S["title"][lang])} · {S["page"][lang]} <span class="pageNumber"></span> {S["of"][lang]} <span class="totalPages"></span>'
            kw = dict(path=out, format='Letter', print_background=True, display_header_footer=True, header_template='<span></span>',
                      footer_template=f'<div dir="{"rtl" if rtl else "ltr"}" style="font-size:8px;width:100%;text-align:center;color:#555">{foot}</div>',
                      margin=dict(top='16mm', bottom='18mm', left='15mm', right='15mm'))
            try: await pg.pdf(tagged=True, outline=True, **kw)
            except TypeError: await pg.pdf(**kw)
            os.unlink(tmp); stamp(out, lang); print('pdf', out, os.path.getsize(out))
        await b.close()
    os.unlink(EARTH)

if __name__ == '__main__':
    asyncio.run(build(sys.argv[1:] or LANGS))
