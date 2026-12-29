#!/usr/bin/env python3
"""Course Template+ design and usability (the Calculus I master, owner-approved Dec 14 2026), for any Template+ course.

Design only: the course content is not changed. apply(s, lang, cfg) takes a course page as Template+ left it (before
this step) and returns it with:
  1. a solid header and a language menu (the same .spn-ls links, so site.js keeps working);
  2. the Earth as it is, the formula wallpaper behind the text removed, and the page's own Formula Help links (if any)
     in a ribbon in the top banner and one at the bottom (labeled, 44 px);
  3. a "Course at a glance" card: free self-study, not for credit or a degree; N units over M weeks; the textbook (if
     the course has one); free, no account; last reviewed (the page's own review date); Start Unit 1;
  4. a course outline (fixed on wide screens once the banner has scrolled away, hidden again at the footer; a Contents
     button on phones) and Previous / Next links under each unit;
  5. equations: the plain-text copy visually hidden (kept for screen readers and the PDF); no empty scroll bars;
  6. polish: one title style, sentence-case buttons, one arrow on fold-outs, "Unit N · Week(s) a–b" on unit cards and
     lab kickers, French spacing before colons;
  7. off-site links only through the numbered Sources (links with no entry get one, numbers in page order).
Everything that differs between courses is read from the page itself (unit word, week ranges, sections, formulas, review
date, sources); scripts/courses/ux_courses.py holds the rest (page, base commit, textbook). Styles and script:
assets/courses/course-ux.css and course-ux.js. scripts/tplus.py calls apply() when a course's CFG has 'ux'.

    python3 scripts/course_ux.py <cid> [--check]     rebuild that course's six pages from its pinned base commit
"""
import html
import importlib.util
import os
import re
import subprocess
import sys
from urllib.parse import urlparse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
for _p in ('scripts/courses', 'scripts'):
    if os.path.join(ROOT, _p) not in sys.path:
        sys.path.insert(0, os.path.join(ROOT, _p))
_spec = importlib.util.spec_from_file_location('fn', os.path.join(ROOT, 'scripts', 'calc1-footnotes.py'))
FN = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(FN)

LANGS = ['en', 'fr', 'es', 'ar', 'it', 'he']
VER = '20261214d'
FB_VER = '20261219b'  # visitor feedback form (assets/sp-feedback.js); Template+ courses inherit it


def T(en, fr, es, ar, it, he):
    return {'en': en, 'fr': fr, 'es': es, 'ar': ar, 'it': it, 'he': he}


S = {
    'glance': T('Course at a glance', 'Le cours en bref', 'El curso de un vistazo', 'المقرر في لمحة', 'Il corso in breve', 'הקורס במבט מהיר'),
    'level': T('Level', 'Niveau', 'Nivel', 'المستوى', 'Livello', 'רמה'),
    'level_v': T('Free self-study, first-year university level. Not for credit or a degree.',
                 'Autoformation gratuite, niveau première année d’université. Ne donne ni crédits ni diplôme.',
                 'Autoestudio gratuito, nivel de primer año universitario. No otorga créditos ni título.',
                 'تعلّم ذاتي مجاني بمستوى السنة الجامعية الأولى. لا يمنح ساعات معتمدة ولا شهادة.',
                 'Autoapprendimento gratuito, livello primo anno di università. Non dà crediti né titoli.',
                 'לימוד עצמי חינמי ברמת שנה ראשונה באוניברסיטה. לא מקנה נקודות זכות או תואר.'),
    'length': T('Length', 'Durée', 'Duración', 'المدة', 'Durata', 'משך'),
    'length_v': T('{u} units over {w} weeks', '{u} unités sur {w} semaines', '{u} unidades en {w} semanas', '{u} وحدات على مدى {w} أسبوعًا',
                  '{u} unità in {w} settimane', '{u} יחידות במשך {w} שבועות'),
    'book': T('Textbook', 'Manuel', 'Libro de texto', 'الكتاب المقرر', 'Libro di testo', 'ספר לימוד'),
    'book_v': T('free online', 'gratuit en ligne', 'gratis en línea', 'مجاني على الإنترنت', 'gratuito online', 'חינמי ברשת'),
    'cost': T('Cost', 'Coût', 'Costo', 'التكلفة', 'Costo', 'עלות'),
    'cost_v': T('Free, no account needed', 'Gratuit, sans compte', 'Gratis, sin cuenta', 'مجاني، دون حساب', 'Gratuito, senza account', 'חינם, בלי חשבון'),
    'rev': T('Last reviewed', 'Dernière relecture', 'Última revisión', 'آخر مراجعة', 'Ultima revisione', 'נבדק לאחרונה'),
    'start': T('Start Unit 1', 'Commencer l’unité 1', 'Empezar la unidad 1', 'ابدأ الوحدة 1', 'Inizia l’unità 1', 'התחילו ביחידה 1'),
    'toc': T('Course contents', 'Sommaire du cours', 'Contenido del curso', 'محتويات المقرر', 'Indice del corso', 'תוכן הקורס'),
    'toc_btn': T('Contents', 'Sommaire', 'Contenido', 'المحتويات', 'Indice', 'תוכן'),
    'prev': T('Previous unit', 'Unité précédente', 'Unidad anterior', 'الوحدة السابقة', 'Unità precedente', 'היחידה הקודמת'),
    'next': T('Next unit', 'Unité suivante', 'Unidad siguiente', 'الوحدة التالية', 'Unità successiva', 'היחידה הבאה'),
    'lang': T('Language', 'Langue', 'Idioma', 'اللغة', 'Lingua', 'שפה'),
    'formulas': T('Formula Help links', 'Liens vers l’aide aux formules', 'Enlaces a la ayuda de fórmulas', 'روابط مساعدة الصيغ',
                  'Link all’aiuto per le formule', 'קישורים לעזרה בנוסחאות'),
    'week': T('Week', 'Semaine', 'Semana', 'الأسبوع', 'Settimana', 'שבוע'),
    'weeks': T('Weeks', 'Semaines', 'Semanas', 'الأسابيع', 'Settimane', 'שבועות'),
    'colon': T(':', '&nbsp;:', ':', ':', ':', ':'),
}
DATES = {  # localized review dates set by a course's 'review' entry
    '2026-12-14': T('December 14, 2026', '14 décembre 2026', '14 de diciembre de 2026', '14 ديسمبر 2026', '14 dicembre 2026', '14 בדצמבר 2026'),
    '2026-12-16': T('December 16, 2026', '16 décembre 2026', '16 de diciembre de 2026', '16 ديسمبر 2026', '16 dicembre 2026', '16 בדצמבר 2026'),
    '2026-12-20': T('December 20, 2026', '20 décembre 2026', '20 de diciembre de 2026', '20 ديسمبر 2026', '20 dicembre 2026', '20 בדצמבר 2026'),
    '2026-12-29': T('December 29, 2026', '29 décembre 2026', '29 de diciembre de 2026', '29 ديسمبر 2026', '29 dicembre 2026', '29 בדצמבר 2026'),
}
FOLD_EN = [('>Expand Sections<', '>Expand sections<'), ('>Collapse Sections<', '>Collapse sections<')]
SUP = re.compile(r'<sup class="crs-cite"><a href="#src-(\d+)" id="ref-[\d-]+" role="doc-noteref" aria-label="[^"]*">\d+</a></sup>')


def text(h):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', h))).strip()


def sentence_en(t):
    """'Calculus-Based' -> 'Calculus-based', 'Integration and Series' -> 'Integration and series' (acronyms kept)."""
    out = []
    for i, w in enumerate(re.split(r'(\s+|-)', t)):
        out.append(w if (i == 0 or w.isupper() and len(w) > 1 or not w.strip() or w == '-') else w.lower())
    return ''.join(out)


def label_of(s, id_):
    """The page's own heading for a section id: an h2 with that id, else the summary of the fold that holds it."""
    m = re.search(r'<h2[^>]*id="' + re.escape(id_) + r'"[^>]*>(.*?)</h2>', s, re.S)
    if m:
        return text(m.group(1))
    i = s.index(f'id="{id_}"')
    j = s.rfind('<summary', max(0, i - 600), i)
    if j < 0:
        j = s.index('<summary', i)
    return text(s[j:s.index('</summary>', j)])


def fold_ids(s, before):
    """Section ids of the course's top-level folds, in page order, before or after the units."""
    u = s.index('id="units"')
    end = s.find('id="sources"')
    if end < 0:  # no numbered Sources yet (Sophomore design pass, Dec 16 2026): the folds end at the related courses
        end = s.find('<!-- CRSREL:START -->', u)
    part = s[:u] if before else s[u:end]
    ids = []
    for m in re.finditer(r'<details class="crs-fold"(?: id="([^"]+)")?[^>]*>\s*<summary[^>]*>\s*<h2(?: id="([^"]+)")?', part):
        if 'crs-urow' in m.group(0):
            continue
        id_ = m.group(1) or m.group(2)
        if not id_:
            k = re.search(r'</summary>\s*<(?:section|div)[^>]*\sid="([^"]+)"', part[m.end():m.end() + 900])
            id_ = k.group(1) if k else None
        if id_:
            ids.append(id_)
    return ids


# ---------- 7. off-site links only through the numbered sources ----------
def new_entry(tr, url, title, extra):
    host = urlparse(url).hostname or ''
    if host == 'activecalculus.org':
        bib = (f'Boelkins, M., Austin, D., &amp; Schlicker, S. (n.d.). <i>{html.escape(re.sub(r"^Active Calculus, ", "", title))}</i>. '
               f'In <i>Active calculus</i>. {FN.A(url)}')
    elif host == 'mathworld.wolfram.com':
        bib = (f'Weisstein, E. W. (n.d.). <i>{html.escape(re.sub(r"^Wolfram MathWorld: ", "", title))}</i>. '
               f'In <i>MathWorld: A Wolfram web resource</i>. {FN.A(url)}')
    elif url in extra:
        who, yr, t, desc = extra[url][:4]
        bib = f'{who}. ({yr}). <i>{html.escape(t)}</i>{" " + desc if desc else ""}. {FN.A(url)}'
        if extra[url][4:] == ('ocw',):  # MIT OpenCourseWare material: its licence and terms, as the page credited it
            note = (f'{tr["lic"]}: <a href="{FN.CC}" rel="noopener license"><bdi dir="ltr">CC BY-NC-SA 4.0</bdi></a> · '
                    f'<a href="https://ocw.mit.edu/pages/privacy-and-terms-of-use/" rel="noopener">{tr["terms"]}</a>. {tr["vidnote"]}')
            return f'<span class="crs-bib">{FN.ltr(bib)}</span> <span class="crs-srcnote">{note}</span>'
    else:
        raise KeyError('no Sources entry for ' + url)
    return f'<span class="crs-bib">{FN.ltr(bib)}</span> <span class="crs-srcnote">{tr["web"]}</span>'


def sources_only(s, lang, titles, extra):
    tr = FN.T[lang]
    a = s.index('<main')
    b = s.index('<section class="sp-hub sp-stick crs-sources" id="sources"')
    lo = s.index('<ol class="crs-sources-list">', b)
    lc = s.index('</ol>', lo)
    old = {}
    for m in re.finditer(r'<li id="src-(\d+)" class="crs-srcitem">(.*?) <span class="crs-backs">.*?</span></span></li>', s[lo:lc], re.S):
        old[m.group(1)] = m.group(2) + '</span>'
    url_n = {}
    for n, ent in old.items():
        for u in re.findall(r'href="(https?://[^"]+)"', ent):
            if (urlparse(u).hostname or '') != 'creativecommons.org' and 'ocw.mit.edu/pages/privacy' not in u:
                url_n.setdefault(u, n)
    body = s[a:b]
    keep = []

    def hold(m):
        keep.append(m.group(0))
        return f'\x03{len(keep) - 1}\x03'
    body = re.sub(r'<template\b.*?</template>|<a class="crs-film-poster".*?</a>|<nav id="topnav".*?</nav>', hold, body, flags=re.S)
    body = SUP.sub(lambda m: f'\x05o{m.group(1)}\x05', body)
    missing = set()

    def unlink(m):
        url, inner = m.group(2), m.group(4)
        host = urlparse(url).hostname or ''
        if host == 'savingplanets.com' or host.endswith('.savingplanets.com') or 'license' in (m.group(1) + m.group(3)):
            return m.group(0)
        if host == 'ocw.mit.edu' and urlparse(url).path.startswith('/pages/privacy-and-terms-of-use'):
            return m.group(0)  # part of a film's licence credit ("License: CC BY-NC-SA 4.0 · Terms of use"), kept beside the film
        if host in ('www.youtube.com', 'youtube.com') and '/watch' in url:
            return inner  # the film already carries its number in its caption
        if url in url_n:
            return inner + '\x04' + f'\x05o{url_n[url]}\x05'
        if url not in titles:
            titles[url] = text(inner)
        try:
            new_entry(tr, url, titles[url], extra)
        except KeyError:
            missing.add(url)
        return inner + '\x04' + f'\x05u{url}\x05'
    body = re.sub(r'<a ([^>]*)href="(https?://[^"]+)"([^>]*)>(.*?)</a>', unlink, body, flags=re.S)
    if missing:
        raise SystemExit('No Sources entry for:\n  ' + '\n  '.join(sorted(missing)))

    def tidy(m):  # a number already in the same item or paragraph is enough
        blk = m.group(0)
        for k in re.findall(r'\x04(\x05o\d+\x05)', blk):
            if blk.replace('\x04' + k, '', 1).count(k):
                blk = blk.replace('\x04' + k, '', 1)
        return blk
    body = re.sub(r'<(li|p|dd)\b(?:(?!</?\1\b).)*\x04(?:(?!</?\1\b).)*</\1>', tidy, body, flags=re.S)
    body = body.replace('\x04', '')
    body = re.sub(r'\x03(\d+)\x03', lambda m: keep[int(m.group(1))], body)
    reg = FN.Reg(tr)

    def cite(m):
        k = m.group(1)
        if k[0] == 'o':
            return reg.cite(('o', k[1:]), lambda k=k: old[k[1:]])
        url = k[1:]
        return reg.cite(('u', url), lambda url=url: new_entry(tr, url, titles[url], extra))
    body = re.sub('\x05([^\x05]+)\x05', cite, body)
    assert '\x05' not in body
    s = s[:a] + body + s[b:]
    lo = s.index('<ol class="crs-sources-list">')
    lc = s.index('</ol>', lo)
    s = s[:lo] + '<ol class="crs-sources-list">\n' + reg.render() + '\n' + s[lc:]
    return s, len(reg.order), sum(reg.cites.values())


# Owner decision, Dec 15 2026: no Study Guide or Solving Guide PDFs on courses marked 'no_guide_pdfs' in
# scripts/courses/ux_courses.py (first Calculus I, Calculus II, ENGR 130). The PDF files stay on the media server and can
# still be built on request (study-guide.yml / course-guide.yml); the page carries no link or mention of them. Canvas and
# Google Classroom downloads stay. Other courses follow when Template+ is updated or on March 15, 2027, whichever is first.
GUIDE_PDF_LINK = re.compile(r'<a\b[^>]*href="[^"]*_Study_Guide[^"]*\.pdf"[^>]*>.*?</a>', re.S)
GUIDE_CARD = re.compile(r'<div class="crs-book" id="solving-guide">.*?</div>', re.S)


def drop_guide_pdfs(s):
    """remove the Study Guide link (Download menu) and the Solving Guide card; idempotent"""
    s = GUIDE_PDF_LINK.sub('', s)
    s = GUIDE_CARD.sub('', s)
    assert not re.search(r'_(?:Study|Solving)_Guide[^"]*\.pdf', s), 'a guide PDF link is still on the page'
    return s


# "Print this unit" + "Print whole course" (owner approved Dec 15 2026; Calculus I first: 'print_unit' in ux_courses.py).
# assets/courses/print-unit.js builds the print copy; this adds the buttons, the menu entry, the labels and the two files.
PU_VER = '20261216d'  # Dec 16 2026: <sub>/<sup> in quiz and card text
PU = {
 'unit': T('Print this unit', 'Imprimer cette unité', 'Imprimir esta unidad', 'اطبع هذه الوحدة', 'Stampa questa unità', 'הדפיסו את היחידה הזו'),
 'course': T('Print whole course', 'Imprimer tout le cours', 'Imprimir todo el curso', 'اطبع المقرر كاملًا', 'Stampa tutto il corso', 'הדפיסו את כל הקורס'),
 'answers': T('Answers', 'Réponses', 'Respuestas', 'الإجابات', 'Risposte', 'תשובות'),
 'practice': T('Practice problems', 'Exercices', 'Ejercicios', 'التمارين', 'Esercizi', 'תרגילים'),
 'tryit_sol': T('Try it: full solution', 'À vous : solution complète', 'Inténtalo: solución completa', 'جرّب بنفسك: الحل الكامل', 'Prova tu: soluzione completa', 'נסו בעצמכם: פתרון מלא'),
 'key': T('Quiz answer key', 'Corrigé du quiz', 'Clave de respuestas del cuestionario', 'مفتاح إجابات الاختبار', 'Soluzioni del quiz', 'מפתח התשובות לבוחן'),
 'quiz': T('Self-check quiz', 'Quiz d’autoévaluation', 'Cuestionario de autoevaluación', 'اختبار ذاتي', 'Quiz di autoverifica', 'בוחן עצמי'),
 'cards': T('Flashcards', 'Cartes mémoire', 'Tarjetas de repaso', 'بطاقات المراجعة', 'Flashcard', 'כרטיסיות'),
 'hint': T('Hint', 'Indice', 'Pista', 'تلميح', 'Suggerimento', 'רמז'),
 'watch': T('Watch online:', 'À regarder en ligne :', 'Ver en línea:', 'شاهد عبر الإنترنت:', 'Guarda online:', 'לצפייה ברשת:'),
 'sources': T('Sources', 'Sources', 'Fuentes', 'المصادر', 'Fonti', 'מקורות'),
 'reviewed': T('Reviewed', 'Relu le', 'Revisado el', 'روجع في', 'Rivisto il', 'נבדק ב-'),
 'licence': T('Free self-study course by Saving Planets · CC BY-NC-SA 4.0', 'Cours gratuit en autoformation de Saving Planets · CC BY-NC-SA 4.0',
              'Curso gratuito de autoaprendizaje de Saving Planets · CC BY-NC-SA 4.0', 'مقرر مجاني للتعلم الذاتي من Saving Planets · CC BY-NC-SA 4.0',
              'Corso gratuito di autoapprendimento di Saving Planets · CC BY-NC-SA 4.0', 'קורס חינמי ללמידה עצמית של Saving Planets · CC BY-NC-SA 4.0'),
 'truth': T('True', 'Vrai', 'Verdadero', 'صح', 'Vero', 'נכון'),
 'fals': T('False', 'Faux', 'Falso', 'خطأ', 'Falso', 'לא נכון'),
}


def add_print_unit(s, lang):
    """idempotent: remove any earlier copy, then add everything again"""
    import json as _json
    pre = '' if lang == 'en' else '../'
    s = re.sub(r'<p class="crs-print-row">.*?</p>', '', s, flags=re.S)
    s = re.sub(r'<button type="button" data-print-course>.*?</button>', '', s, flags=re.S)
    s = re.sub(r'<!-- PRINTUNIT:START -->.*?<!-- PRINTUNIT:END -->', '', s, flags=re.S)
    lab = PU['unit'][lang]

    def btn(m):
        return m.group(0) + f'<p class="crs-print-row"><button type="button" class="btn crs-btn crs-print-unit" data-unit="{m.group(1)}">{lab}</button></p>'
    s, k = re.subn(r'<section class="crs-unit" id="(u\d+)"[^>]*>(?:<p class="crs-kicker">.*?</p>)?', btn, s, flags=re.S)
    assert k >= 1, 'no units'
    s, k = re.subn(r'(<span class="crs-dl-pop"[^>]*>)', lambda m: m.group(1) + f'<button type="button" data-print-course>{PU["course"][lang]}</button>', s, count=1)
    assert k == 1, 'no Download menu'
    cfg = _json.dumps({k2: v[lang] for k2, v in PU.items()}, ensure_ascii=False).replace('</', '<\\/')
    s = s.replace('</head>', f'<!-- PRINTUNIT:START --><link rel="stylesheet" href="{pre}assets/courses/print-unit.css?v={PU_VER}"><!-- PRINTUNIT:END --></head>', 1)
    s = s.replace('</body>', f'<!-- PRINTUNIT:START --><script type="application/json" id="crs-pu-i18n">{cfg}</script>'
                  f'<script src="{pre}assets/courses/print-unit.js?v={PU_VER}" defer></script><!-- PRINTUNIT:END --></body>', 1)
    return s


# Leftover keywords tag from the old page template (Kids Planet Map), found on course pages Dec 16 2026: never on a course
KIDS_KW = re.compile(r'<meta\b(?=[^>]*\bname="keywords")(?=[^>]*\bcontent="Kids Planet Map, playful, Oceans, Forests, Lakes, Rivers, Space, solutions")[^>]*>\n?')


LEVEL2 = T('Free self-study, second-year university level. Not for credit or a degree.',
           'Autoformation gratuite, niveau deuxième année d’université. Ne donne ni crédits ni diplôme.',
           'Autoestudio gratuito, nivel de segundo año universitario. No otorga créditos ni título.',
           'تعلّم ذاتي مجاني بمستوى السنة الجامعية الثانية. لا يمنح ساعات معتمدة ولا شهادة.',
           'Autoapprendimento gratuito, livello secondo anno di università. Non dà crediti né titoli.',
           'לימוד עצמי חינמי ברמת שנה שנייה באוניברסיטה. לא מקנה נקודות זכות או תואר.')
LEVEL3 = T('Free self-study, third-year university level. Not for credit or a degree.',
           'Autoformation gratuite, niveau troisième année d’université. Ne donne ni crédits ni diplôme.',
           'Autoestudio gratuito, nivel de tercer año universitario. No otorga créditos ni título.',
           'تعلّم ذاتي مجاني بمستوى السنة الجامعية الثالثة. لا يمنح ساعات معتمدة ولا شهادة.',
           'Autoapprendimento gratuito, livello terzo anno di università. Non dà crediti né titoli.',
           'לימוד עצמי חינמי ברמת שנה שלישית באוניברסיטה. לא מקנה נקודות זכות או תואר.')
LEVEL4 = T('Free self-study, fourth-year university level. Not for credit or a degree.',
           'Autoformation gratuite, niveau quatrième année d’université. Ne donne ni crédits ni diplôme.',
           'Autoestudio gratuito, nivel de cuarto año universitario. No otorga créditos ni título.',
           'تعلّم ذاتي مجاني بمستوى السنة الجامعية الرابعة. لا يمنح ساعات معتمدة ولا شهادة.',
           'Autoapprendimento gratuito, livello quarto anno di università. Non dà crediti né titoli.',
           'לימוד עצמי חינמי ברמת שנה רביעית באוניברסיטה. לא מקנה נקודות זכות או תואר.')

def apply(s, lang, cfg, titles=None):
    """One page (one language) of a Template+ course, before this step -> the page with the course design."""
    assert ' cux' not in s[s.index('<body'):s.index('<body') + 200] and 'c1ux' not in s, 'page already has the course design'
    titles = {} if titles is None else titles
    s = KIDS_KW.sub('', s)
    if '<dl class="crs-gl">' in s:  # glossary in the AERO 101 letter-grouped form (Sophomore design pass, Dec 16 2026)
        from glossary_dl import regroup
        s = regroup(s)
    if cfg.get('no_guide_pdfs'):
        s = drop_guide_pdfs(s)
    pre = '' if lang == 'en' else '../'
    L = {k: v[lang] for k, v in S.items()}
    colon = L['colon']
    # review date set by the owner for this course (the footer line; the glance card repeats it)
    if cfg.get('review'):
        iso = cfg['review']
        s, k = re.subn(r'(\(CAO\)(?:&nbsp;| )?:\s*)<time datetime="[^"]+">.*?</time>', lambda m: f'{m.group(1)}<time datetime="{iso}">{DATES[iso][lang]}</time>', s)
        assert k == 1, k
    # assets and the body hook
    s = s.replace('</head>', f'<link rel="stylesheet" href="{pre}assets/courses/course-ux.css?v={VER}"></head>', 1)
    s, k = re.subn(r'<body class="pranjay crs-page', '<body class="pranjay crs-page cux', s, count=1)
    assert k == 1
    s = s.replace('</body>', f'<script src="{pre}assets/courses/course-ux.js?v={VER}" defer></script></body>', 1)
    # Visitor feedback: collapsed unit strips + Course contents trigger, injected by sp-feedback.js
    if 'data-sp-feedback="course"' not in s:
        s, k = re.subn(r'<body\b([^>]*)>', r'<body\1 data-sp-feedback="course">', s, count=1)
        assert k == 1
    if 'assets/sp-feedback.css' not in s:
        s = s.replace('</head>', f'<!-- SPFB:START --><link rel="stylesheet" href="{pre}assets/sp-feedback.css?v={FB_VER}"><!-- SPFB:END --></head>', 1)
    if 'assets/sp-feedback.js' not in s:
        s = s.replace('</body>', f'<!-- SPFB-JS:START --><script src="{pre}assets/sp-feedback.js?v={FB_VER}" defer></script><!-- SPFB-JS:END --></body>', 1)
    # 6a. unit cards: "Unit N · Week(s) a–b"; lab kickers the same (week -> unit from the units' own ranges)
    word = re.search(r'<p class="crs-kicker">([^<\d]+?)\s*\d+</p>', s).group(1)
    ranges = re.findall(r'<span class="crs-wk-lab">[^<]*<bdi dir="ltr">([\d–-]+)</bdi>:</span>', s)
    assert ranges, 'no week labels'
    order = [int(x) for x in re.findall(r'<section class="crs-unit" id="u(\d+)"', s)]  # the page's own unit numbers, in page order (Propulsion: 1–4, 11, 5–7, 12, 8–10, 13)
    assert len(order) == len(ranges), (order, ranges)
    week_unit = {}
    for n, r in zip(order, ranges):
        a_, b_ = (int(x) for x in (re.split('[–-]', r) * 2)[:2])
        for w in range(a_, b_ + 1):
            week_unit[w] = n
    weeks_total = max(week_unit)

    def wk(r):
        return f'<span class="cux-wk"> · {L["weeks"] if re.search("[–-]", r) else L["week"]} <bdi dir="ltr">{r}</bdi></span>'
    cnt = iter(order)
    s, k = re.subn(r'<span class="crs-wk-lab">[^<]*<bdi dir="ltr">([\d–-]+)</bdi>:</span>',
                   lambda m: f'<span class="crs-wk-lab">{word}&nbsp;<bdi dir="ltr">{next(cnt)}</bdi>{wk(m.group(1))}{colon}</span>', s)

    def lab_k(m):
        w = int(m.group(2))
        return f'{m.group(1)}<p class="crs-kicker">{word} {week_unit[w]} · {L["week"]} {w}</p>'
    s = re.sub(r'(<div class="crs-card crs-lab" id="lab\w+"><h3>[^<]*</h3>)<p class="crs-kicker">[^<\d]*?(\d+)</p>', lab_k, s)
    # 6b. one title style: the page title in normal case; the first line, if it adds something, as a small label above
    m = re.search(r'<h1><span class="crs-t-line crs-t-line1">([^<]*)</span>\s*<span class="crs-t-line crs-t-line2">(.*?)</span></h1>', s)
    l1, l2 = m.group(1), m.group(2)
    if lang in ('en', 'fr', 'es', 'it') and html.unescape(l2).replace('\xa0', ' ').upper() == html.unescape(l2).replace('\xa0', ' '):
        l2 = html.escape(html.unescape(re.search(r'<title>([^<|]*)', s).group(1)).strip(), quote=False)
    if lang == 'en':
        l1 = sentence_en(l1)
    lbl = '' if text(l2).lower().startswith(text(l1).lower()) else f'<span class="crs-t-line crs-t-line1">{l1}</span> '
    s = s[:m.start()] + f'<h1>{lbl}<span class="crs-t-line crs-t-line2">{l2}</span></h1>' + s[m.end():]
    if lang == 'en':
        for a_, b_ in FOLD_EN:
            s = s.replace(a_, b_)
    # 6c. (removed Dec 14 2026, owner) the language switch row stays exactly as on the home page: no drop-down
    # 2. formula links: out of the wallpaper layer, into a ribbon in the banner and one at the bottom (if the course has any)
    m = re.search(r'<div class="crs-study-sticks"[^>]*>(<a class="sp-stick-link".*?</a>)</div>((?:<a class="sp-stick-link".*?</a>)*)\n?', s, re.S)
    if m:
        links = re.findall(r'<a class="sp-stick-link".*?</a>', m.group(1) + m.group(2), re.S)
        s = s[:m.start()] + s[m.end():]
        tilt = ['-6deg', '5deg', '-4deg', '6deg']
        links = [re.sub(r' style="[^"]*"', f' style="--a:{tilt[i % 4]}"', x, count=1) for i, x in enumerate(links)]
        half = (len(links) + 1) // 2
        rib = lambda part, cls: f'<div class="cux-ribbon {cls}" role="group" aria-label="{L["formulas"]}">' + ''.join(part) + '</div>'  # noqa: E731
        i = s.index('<div class="page-hero-content">', s.index('<section class="page-hero'))
        j = s.index('</div></section>', i)
        s = s[:j] + rib(links[:half], 'cux-ribbon-top') + s[j:]
        k = s.rindex('</main>')
        s = s[:k] + rib(links[half:], 'cux-ribbon-bottom') + s[k:]
    has_f = bool(m)
    # 3. course at a glance
    t = re.search(r'\(CAO\)(?:&nbsp;| )?:\s*<time datetime="([^"]+)">(.*?)</time>', s)
    lv = LEVEL4[lang] if cfg.get('year') == 4 else LEVEL3[lang] if cfg.get('year') == 3 else LEVEL2[lang] if cfg.get('year') == 2 else L['level_v']  # Sophomore courses (Dec 16 2026); junior when year is 3
    rows = (f'<dt>{L["level"]}</dt><dd>{lv}</dd>'
            f'<dt>{L["length"]}</dt><dd>{L["length_v"].format(u=len(ranges), w=weeks_total)}</dd>')
    if cfg.get('book'):
        name, url = cfg['book']
        rows += f'<dt>{L["book"]}</dt><dd><bdi dir="ltr"><a href="{url}" rel="noopener" lang="en">{name}</a></bdi> ({L["book_v"]})</dd>'
    rows += f'<dt>{L["cost"]}</dt><dd>{L["cost_v"]}</dd><dt>{L["rev"]}</dt><dd><time datetime="{t.group(1)}">{t.group(2)}</time></dd>'
    glance = (f'<section class="cux-glance" aria-labelledby="cux-glance-h"><h2 id="cux-glance-h">{L["glance"]}</h2><dl>{rows}</dl>'
              f'<a class="btn crs-btn cux-start cux-go" href="#u1">{L["start"]}</a></section>')
    # 4. outline (the units' own titles, as "Unit N: Title")
    nunits = len(ranges)
    titles_u = {}
    for u in order:
        h = re.search(rf'<h2 id="u{u}-h">(.*?)</h2>', s, re.S).group(1)
        name = re.sub(r'^[^:]*:\s*', '', text(h), count=1)  # the card says "Unit N · Week(s) …: Title"; keep the title
        titles_u[u] = html.escape(f'{word} {u}') + colon + ' ' + html.escape(name)
    items = [f'<li><a class="cux-go" href="#{i_}">{html.escape(label_of(s, i_))}</a></li>' for i_ in fold_ids(s, True)]
    items.append(f'<li><a class="cux-go" href="#units">{html.escape(label_of(s, "unit-index"))}</a><ol>')
    items += [f'<li class="cux-toc-u"><a class="cux-go" href="#u{u}">{titles_u[u]}</a></li>' for u in order]
    items.append('</ol></li>')
    items += [f'<li><a class="cux-go" href="#{i_}">{html.escape(label_of(s, i_))}</a></li>' for i_ in fold_ids(s, False)]
    if 'id="sources-h"' in s:  # not yet on Sophomore pages in the design pass
        items.append(f'<li><a href="#sources">{html.escape(label_of(s, "sources-h"))}</a></li>')
    toc = (f'<nav class="cux-toc" id="cux-toc" aria-labelledby="cux-toc-h"><h2 id="cux-toc-h">{L["toc"]}</h2><ol>' + ''.join(items) + '</ol></nav>'
           f'<button type="button" class="cux-toc-btn" aria-controls="cux-toc" aria-expanded="false">{L["toc_btn"]}</button>')
    k = s.index('<div class="crs" data-course=')
    s = s[:k] + glance + s[k:]
    k = s.rindex('<script src="' + pre + 'assets/courses/course-ux.js')
    s = s[:k] + toc + s[k:]  # outside main, so position:fixed is not trapped
    # 4b. Previous / Next under each unit
    for u, before, after in zip(order, [None, *order], [*order[1:], None]):
        a_ = s.index(f'<section class="crs-unit" id="u{u}"')
        b_ = s.index('</section></details>', a_)
        pv = (f'<a class="cux-go cux-prev" href="#u{before}"><small>{L["prev"]}</small><span>{titles_u[before]}</span></a>' if before else '')
        nx = (f'<a class="cux-go cux-next" href="#u{after}"><small>{L["next"]}</small><span>{titles_u[after]}</span></a>' if after else '')
        s = s[:b_] + f'<nav class="cux-pn" aria-label="{L["prev"]} / {L["next"]}">{pv}{nx}</nav>' + s[b_:]
    # 7. off-site links only through the numbered sources
    if 'id="sources"' in s:
        s, nsrc, ncit = sources_only(s, lang, titles, cfg.get('extra_sources', {}))
    else:  # Sophomore design pass (Dec 16 2026): numbered Sources come with the course's content phase; links stay as they are
        nsrc, ncit = 0, 0
    if lang == 'fr':
        s = french_colons(s)
    if cfg.get('print_unit'):
        s = add_print_unit(s, lang)
    return s, {'units': nunits, 'weeks': weeks_total, 'sources': nsrc, 'citations': ncit, 'formulas': has_f}


# ---------- French typography: a no-break space before colons in text (never in code, formulas, URLs or times) ----------
_SKIP = re.compile(r'<(pre|code|script|style|template|math|svg|textarea)\b.*?</\1>|<bdi dir="ltr"[^>]*>.*?</bdi>|<[^>]+>', re.S)


def french_colons(s):
    out, pos = [], 0
    for m in _SKIP.finditer(s):
        out.append(_fr_text(s[pos:m.start()]))
        out.append(m.group(0))
        pos = m.end()
    out.append(_fr_text(s[pos:]))
    return ''.join(out)


def _fr_text(t):
    # "Licence:" / "Licence :" / "(CAO):" -> no-break space + colon, when the colon ends a label (space or end of text after it)
    return re.sub(r'(?<=[^\s\d:/&;\u00a0\u202f])[ \t]?:(?=\s|$)', '&nbsp;:', t)


def align_sources(s, s_en, lang):
    """Give a page the English page's citation numbers, position by position, and the same Sources list in the same
    order (entries in this language where the page has them; English entries with this language's notes otherwise).
    Used when a language's footnote build cited a whole book where English cites its sections."""
    tr = FN.T[lang]
    num_en = [int(x) for x in re.findall(r'<sup class="crs-cite"><a href="#src-(\d+)"', s_en)]
    sups = list(SUP.finditer(s))
    assert len(sups) == len(num_en), (lang, len(sups), len(num_en))

    def entries(page):
        lo = page.index('<ol class="crs-sources-list">')
        lc = page.index('</ol>', lo)
        out = {}
        for m in re.finditer(r'<li id="src-(\d+)" class="crs-srcitem">(.*?) <span class="crs-backs">.*?</span></span></li>', page[lo:lc], re.S):
            out[int(m.group(1))] = m.group(2) + '</span>'
        return out
    mine, eng = entries(s), entries(s_en)
    by_url = {}
    for n, ent in mine.items():
        u = re.search(r'<span class="crs-bib">.*?href="(https?://[^"]+)"', ent, re.S)
        if u:
            by_url.setdefault(u.group(1), ent)

    def local(n):
        ent = eng[n]
        u = re.search(r'<span class="crs-bib">.*?href="(https?://[^"]+)"', ent, re.S).group(1)
        if u in by_url:
            return by_url[u]
        bib = re.match(r'(<span class="crs-bib">.*?</span>) <span class="crs-srcnote">', ent, re.S).group(1)
        if 'Access for free at openstax.org.' in ent:
            note = (f'{tr["lic"]}: <a href="{FN.CC}" rel="noopener license"><bdi dir="ltr">CC BY-NC-SA 4.0</bdi></a>. '
                    f'<span lang="en" dir="ltr">Access for free at openstax.org.</span> {tr["osx"]}')
        else:
            note = tr['web']
        return f'{bib} <span class="crs-srcnote">{note}</span>'
    reg = FN.Reg(tr)
    out, pos = [], 0
    for m, n in zip(sups, num_en):
        out += [s[pos:m.start()], reg.cite(n, lambda n=n: local(n))]
        pos = m.end()
    out.append(s[pos:])
    s = ''.join(out)
    lo = s.index('<ol class="crs-sources-list">')
    lc = s.index('</ol>', lo)
    return s[:lo] + '<ol class="crs-sources-list">\n' + reg.render() + '\n' + s[lc:], len(reg.order)


def path(page, lang):
    return page if lang == 'en' else f'{lang}/{page}'


def run(cid, write=True):
    built_stats = {}
    from courses.ux_courses import UX
    cfg = UX[cid]
    pages = {l: subprocess.run(['git', 'show', f'{cfg["base"]}:{path(cfg["page"], l)}'], capture_output=True, text=True, check=True,
                               cwd=ROOT).stdout for l in LANGS}
    if cfg.get('pre'):  # course-specific steps before the design (scripts/courses/<module>.py: pre(s, lang, root))
        mod = __import__('courses.' + cfg['pre'], fromlist=['pre'])
        pages = {l: mod.pre(pages[l], l, ROOT) for l in LANGS}
        cfg = dict(cfg, extra_sources={**getattr(mod, 'EXTRA', {}), **cfg.get('extra_sources', {})})
    titles = {}  # English link texts name the new Sources entries on every page
    for m in re.finditer(r'<a [^>]*href="(https?://[^"]+)"[^>]*>(.*?)</a>', pages['en'], re.S):
        titles.setdefault(m.group(1), text(m.group(2)))
    built = {}
    for lang in LANGS:
        built[lang], st = apply(pages[lang], lang, cfg, titles)
        if lang != 'en' and st['sources'] != built_stats['en']:
            built[lang], st['sources'] = align_sources(built[lang], built['en'], lang)
            st['aligned'] = True
        if lang == 'en':
            built_stats['en'] = st['sources']
        if cfg.get('pre') and hasattr(mod, 'post'):  # course-specific steps after the design
            built[lang] = mod.post(built[lang], lang, ROOT)
        print(cid, lang, st)
    if write:
        for lang in LANGS:
            open(os.path.join(ROOT, path(cfg['page'], lang)), 'w', encoding='utf8').write(built[lang])


if __name__ == '__main__':
    if sys.argv[1] == '--fr-colons':  # French typography only, on pages that do not have the course design yet
        for f in sys.argv[2:]:
            p = os.path.join(ROOT, f)
            src = open(p, encoding='utf8').read()  # read first: opening for writing empties the file
            open(p, 'w', encoding='utf8').write(french_colons(src))
    else:
        run(sys.argv[1], write='--check' not in sys.argv)
