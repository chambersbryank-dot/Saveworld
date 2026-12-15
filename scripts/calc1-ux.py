#!/usr/bin/env python3
"""Calculus I design and usability, batch 1 (Dec 14 2026; owner + Chief of Staff note). Design only: no course content changes.

Reads the six Calculus_I.html pages at BASE (env CALC1_UX_BASE) and writes them with:
  1. a solid header (assets/courses/calc1-ux.css);
  2. the Earth kept as it is, the formula wallpaper behind the text removed, and the eight formula links (each already a
     labeled link to its Formula Help section) moved into a ribbon in the top banner and one at the bottom of the page;
  3. a "Course at a glance" card under the banner (free self-study, not for credit; length; textbook; free, no account;
     last-reviewed date from the page's own review line; Start Unit 1);
  4. a course outline (sticky on wide screens, a Contents button on phones) and Previous / Next links under each unit;
  5. equations: the plain-text copy visually hidden but kept for screen readers and the PDF; no empty scroll bars (CSS);
  6. polish: one title style, sentence-case buttons, one arrow on every fold-out (CSS), "Unit" everywhere instead of
     "Week", films play only when pressed (they already do: no data-autoplay on this page), a language menu.
Assets: assets/courses/calc1-ux.css and calc1-ux.js, linked only from these six pages.
    python3 scripts/calc1-ux.py [--check]
"""
import html
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
BASE = os.environ.get('CALC1_UX_BASE', 'f97eafb6d8a2e8ecdc6baca79001bc2511017ab4')
PAGE = 'Calculus_I.html'
LANGS = ['en', 'fr', 'es', 'ar', 'it', 'he']
VER = '20261214a'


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
    'length_v': T('10 units over 14 weeks', '10 unités sur 14 semaines', '10 unidades en 14 semanas', '10 وحدات على مدى 14 أسبوعًا',
                  '10 unità in 14 settimane', '10 יחידות במשך 14 שבועות'),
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
}
TITLE2 = {'en': ('CALCULUS I (MATH 110)', 'Calculus I (MATH 110)'), 'fr': ('ANALYSE I (MATH 110)', 'Analyse I (MATH 110)'),
          'es': ('CÁLCULO I (MATH 110)', 'Cálculo I (MATH 110)'), 'it': ('ANALISI I (MATH 110)', 'Analisi I (MATH 110)')}
TITLE1 = {'en': ('Single-Variable', 'Single-variable')}
FOLD_EN = [('>Expand Sections<', '>Expand sections<'), ('>Collapse Sections<', '>Collapse sections<')]
# week -> unit (the units' own week ranges: 1, 2, 3, 4, 5-6, 7, 8-9, 10, 11, 12-14)
WEEK_UNIT = {1: 1, 2: 2, 3: 3, 4: 4, 5: 5, 6: 5, 7: 6, 8: 7, 9: 7, 10: 8, 11: 9, 12: 10, 13: 10, 14: 10}
OUTLINE_BEFORE = ['precalc-toolkit', 'teachers-h', 'outcomes', 'readings', 'how-to-solve', 'units-dimensions']
OUTLINE_AFTER = ['design-exercise', 'lab', 'exam', 'formulas', 'glossary', 'rubric']


# ---------- 7. off-site links only through the numbered sources (owner, Dec 14) ----------
import importlib.util as _ilu  # noqa: E402
from urllib.parse import urlparse  # noqa: E402
sys.path.insert(0, os.path.join(ROOT, 'scripts', 'courses'))
_spec = _ilu.spec_from_file_location('fn', os.path.join(ROOT, 'scripts', 'calc1-footnotes.py'))
FN = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(FN)
SUP = re.compile(r'<sup class="crs-cite"><a href="#src-(\d+)" id="ref-[\d-]+" role="doc-noteref" aria-label="[^"]*">\d+</a></sup>')
EN_TITLES = {}  # url -> link text on the English page (the Sources entries are in English on every page, as the rest)


def new_entry(tr, url):
    t = EN_TITLES[url]
    host = urlparse(url).hostname or ''
    if host == 'activecalculus.org':
        bib = (f'Boelkins, M., Austin, D., &amp; Schlicker, S. (n.d.). <i>{html.escape(re.sub(r"^Active Calculus, ", "", t))}</i>. '
               f'In <i>Active calculus</i>. {FN.A(url)}')
    elif host == 'mathworld.wolfram.com':
        bib = (f'Weisstein, E. W. (n.d.). <i>{html.escape(re.sub(r"^Wolfram MathWorld: ", "", t))}</i>. '
               f'In <i>MathWorld: A Wolfram web resource</i>. {FN.A(url)}')
    else:
        raise KeyError('no Sources entry for ' + url)
    return f'<span class="crs-bib">{FN.ltr(bib)}</span> <span class="crs-srcnote">{tr["web"]}</span>'


def sources_only(s, lang):
    """Unwrap every off-site link in the course text (not the film play buttons, not Saving Planets' own files): its words
    stay, and its source is reached through a superscript number. Links with no Sources entry get one. Numbers are then
    given again in page order, so the Sources list stays in order of first appearance, with back-links."""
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
            if 'creativecommons.org' not in u and 'ocw.mit.edu/pages/privacy' not in u:
                url_n.setdefault(u, n)
    body = s[a:b]
    keep = []

    def hold(m):
        keep.append(m.group(0))
        return f'\x03{len(keep) - 1}\x03'
    body = re.sub(r'<template\b.*?</template>|<a class="crs-film-poster".*?</a>|<nav id="topnav".*?</nav>', hold, body, flags=re.S)
    body = SUP.sub(lambda m: f'\x05o{m.group(1)}\x05', body)

    def unlink(m):
        url, inner = m.group(2), m.group(4)
        if re.match(r'https?://(?:[\w-]+\.)*savingplanets\.com', url) or 'license' in (m.group(1) + m.group(3)):
            return m.group(0)
        if 'youtube.com/watch' in url:
            return inner  # the film above already carries its number
        return inner + '\x04' + (f'\x05o{url_n[url]}\x05' if url in url_n else f'\x05u{url}\x05')
    body = re.sub(r'<a ([^>]*)href="(https?://[^"]+)"([^>]*)>(.*?)</a>', unlink, body, flags=re.S)

    def tidy(m):  # a number already in the same item or paragraph is enough; otherwise the new number stays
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
        return reg.cite(('u', url), lambda url=url: new_entry(tr, url))
    body = re.sub('\x05([^\x05]+)\x05', cite, body)
    assert '\x05' not in body and not re.search(r'<a [^>]*href="https?://(?!(?:[\w-]+\.)*savingplanets\.com|www\.youtube\.com/watch)', re.sub(r'<template\b.*?</template>|<nav id="topnav".*?</nav>|<a class="crs-film-poster".*?</a>', '', body, flags=re.S).replace('rel="noopener license"', '')) or lang, 'off-site link left'
    s = s[:a] + body + s[b:]
    lo = s.index('<ol class="crs-sources-list">')
    lc = s.index('</ol>', lo)
    s = s[:lo] + '<ol class="crs-sources-list">\n' + reg.render() + '\n' + s[lc:]
    return s, len(reg.order), sum(reg.cites.values())


def path(lang):
    return PAGE if lang == 'en' else f'{lang}/{PAGE}'


def text(h):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', h))).strip()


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


def build(lang):
    s = subprocess.run(['git', 'show', f'{BASE}:{path(lang)}'], capture_output=True, text=True, check=True).stdout
    assert 'c1ux' not in s, 'BASE already has the batch'
    pre = '' if lang == 'en' else '../'
    L = {k: v[lang] for k, v in S.items()}
    # assets and the body hook
    s = s.replace('</head>', f'<link rel="stylesheet" href="{pre}assets/courses/calc1-ux.css?v={VER}"></head>', 1)
    s, k = re.subn(r'<body class="pranjay crs-page', '<body class="pranjay crs-page c1ux', s, count=1)
    assert k == 1
    s = s.replace('</body>', f'<script src="{pre}assets/courses/calc1-ux.js?v={VER}" defer></script></body>', 1)
    # 6a. "Unit" everywhere: unit cards and lab kickers use the unit word from the units' own kickers
    word = re.search(r'<p class="crs-kicker">([^<\d]+?)\s*\d+</p>', s).group(1)
    cnt = iter(range(1, 11))
    s, k = re.subn(r'<span class="crs-wk-lab">[^<]*<bdi dir="ltr">[\d–-]+</bdi>:</span>',
                   lambda m: f'<span class="crs-wk-lab">{word}&nbsp;<bdi dir="ltr">{next(cnt)}</bdi>:</span>', s)
    assert k == 10, k
    def lab_k(m):
        wk = int(m.group(2))
        return f'{m.group(1)}<p class="crs-kicker">{word} {WEEK_UNIT[wk]}</p>'
    s, k = re.subn(r'(<div class="crs-card crs-lab" id="lab\w+"><h3>[^<]*</h3>)<p class="crs-kicker">[^<\d]*?(\d+)</p>', lab_k, s)
    assert k == 4, k
    # 6b. one title style
    if lang in TITLE2:
        a, b = TITLE2[lang]
        assert s.count(f'crs-t-line2">{a}<') == 1
        s = s.replace(f'crs-t-line2">{a}<', f'crs-t-line2">{b}<')
    if lang in TITLE1:
        a, b = TITLE1[lang]
        s = s.replace(f'crs-t-line1">{a}<', f'crs-t-line1">{b}<', 1)
    # the two title lines are separate words for screen readers and search ("Single-variable Calculus I", not run together)
    s, k = re.subn(r'(<span class="crs-t-line crs-t-line1">[^<]*</span>)(<span class="crs-t-line crs-t-line2">)', r'\1 \2', s, count=1)
    assert k == 1
    if lang == 'en':
        for a, b in FOLD_EN:
            assert s.count(a) == 1, a
            s = s.replace(a, b)
    # 6c. language menu around the six existing language links (site.js keeps working on them)
    m = re.search(r'<li class="lang-switch">(<span class="spn-lt" role="group" aria-label="[^"]*">.*?</span>)</li>', s, re.S)
    cur = re.search(r'<a class="spn-ls"[^>]*aria-current="true"[^>]*aria-label="([^"]+)"', m.group(1)).group(1)
    s = s[:m.start()] + (f'<li class="lang-switch"><details class="c1-lang"><summary aria-label="{L["lang"]}: {cur}">'
                         f'<span lang="{lang}">{cur}</span></summary>{m.group(1)}</details></li>') + s[m.end():]
    # 2. formula links: out of the wallpaper layer, into a ribbon in the banner and one at the bottom
    m = re.search(r'<div class="crs-study-sticks"[^>]*>(<a class="sp-stick-link".*?</a>)</div>((?:<a class="sp-stick-link".*?</a>)+)\n?', s, re.S)
    links = re.findall(r'<a class="sp-stick-link".*?</a>', m.group(1) + m.group(2), re.S)
    assert len(links) == 8, len(links)
    s = s[:m.start()] + s[m.end():]
    tilt = ['-6deg', '5deg', '-4deg', '6deg']
    links = [re.sub(r' style="[^"]*"', f' style="--a:{tilt[i % 4]}"', a, count=1) for i, a in enumerate(links)]
    rib = lambda part, cls: f'<div class="c1-ribbon {cls}" role="group" aria-label="{L["formulas"]}">' + ''.join(part) + '</div>'  # noqa: E731
    i = s.index('<div class="page-hero-content">', s.index('<section class="page-hero'))
    j = s.index('</div></section>', i)
    s = s[:j] + rib(links[:4], 'c1-ribbon-top') + s[j:]
    k = s.rindex('</main>')
    s = s[:k] + rib(links[4:], 'c1-ribbon-bottom') + s[k:]
    # review date (owner re-approved Calculus I on Dec 14, 2026): the footer CAO line, which the glance card repeats
    DT14 = {'en': 'December 14, 2026', 'fr': '14 décembre 2026', 'es': '14 de diciembre de 2026', 'ar': '14 ديسمبر 2026',
            'it': '14 dicembre 2026', 'he': '14 בדצמבר 2026'}
    s, k = re.subn(r'<time datetime="2026-12-13">[^<]*</time>', f'<time datetime="2026-12-14">{DT14[lang]}</time>', s)
    assert k == 1, k
    # 3. course at a glance (the review date is the page's own review line)
    t = re.search(r'Current as Of[^<]*<time datetime="([^"]+)">([^<]+)</time>|\(CAO\):\s*<time datetime="([^"]+)">([^<]+)</time>', s)
    dt, dl = (t.group(1), t.group(2)) if t.group(1) else (t.group(3), t.group(4))
    book = '<bdi dir="ltr"><a href="https://openstax.org/details/books/calculus-volume-1" rel="noopener" lang="en">OpenStax Calculus Volume 1</a></bdi>'
    glance = (f'<section class="c1-glance" aria-labelledby="c1-glance-h"><h2 id="c1-glance-h">{L["glance"]}</h2><dl>'
              f'<dt>{L["level"]}</dt><dd>{L["level_v"]}</dd><dt>{L["length"]}</dt><dd>{L["length_v"]}</dd>'
              f'<dt>{L["book"]}</dt><dd>{book} ({L["book_v"]})</dd><dt>{L["cost"]}</dt><dd>{L["cost_v"]}</dd>'
              f'<dt>{L["rev"]}</dt><dd><time datetime="{dt}">{dl}</time></dd></dl>'
              f'<a class="btn crs-btn c1-start c1-go" href="#u1">{L["start"]}</a></section>')
    # 4. outline
    items = [f'<li><a class="c1-go" href="#{i_}">{html.escape(label_of(s, i_))}</a></li>' for i_ in OUTLINE_BEFORE]
    items.append(f'<li><a class="c1-go" href="#units">{html.escape(label_of(s, "unit-index"))}</a><ol>')
    titles = {}
    for u in range(1, 11):
        h = re.search(rf'<h2 id="u{u}-h">(.*?)</h2>', s, re.S).group(1)
        titles[u] = text(h)
        items.append(f'<li class="c1-toc-u"><a class="c1-go" href="#u{u}">{html.escape(titles[u])}</a></li>')
    items.append('</ol></li>')
    items += [f'<li><a class="c1-go" href="#{i_}">{html.escape(label_of(s, i_))}</a></li>' for i_ in OUTLINE_AFTER]
    items.append(f'<li><a href="#sources">{html.escape(label_of(s, "sources-h"))}</a></li>')
    toc = (f'<nav class="c1-toc" id="c1-toc" aria-labelledby="c1-toc-h"><h2 id="c1-toc-h">{L["toc"]}</h2><ol>' + ''.join(items) + '</ol></nav>'
           f'<button type="button" class="c1-toc-btn" aria-controls="c1-toc" aria-expanded="false">{L["toc_btn"]}</button>')
    k = s.index('<div class="crs" data-course="calc1"')
    s = s[:k] + glance + s[k:]
    k = s.rindex('<script src="' + pre + 'assets/courses/calc1-ux.js')
    s = s[:k] + toc + s[k:]  # outside main, so position:fixed is not trapped by main's own stacking
    # 4b. Previous / Next under each unit
    for u in range(1, 11):
        a = s.index(f'<section class="crs-unit" id="u{u}"')
        b = s.index('</section></details>', a)
        pv = (f'<a class="c1-go c1-prev" href="#u{u - 1}"><small>{L["prev"]}</small><span>{html.escape(titles[u - 1])}</span></a>' if u > 1 else '')
        nx = (f'<a class="c1-go c1-next" href="#u{u + 1}"><small>{L["next"]}</small><span>{html.escape(titles[u + 1])}</span></a>' if u < 10 else '')
        nav = f'<nav class="c1-pn" aria-label="{L["prev"]} / {L["next"]}">{pv}{nx}</nav>'
        s = s[:b] + nav + s[b:]
    s, nsrc, ncit = sources_only(s, lang)
    STATS[lang] = (nsrc, ncit)
    return s


STATS = {}


def run(write=True):
    en = subprocess.run(['git', 'show', f'{BASE}:{PAGE}'], capture_output=True, text=True, check=True).stdout
    for m in re.finditer(r'<a [^>]*href="(https?://[^"]+)"[^>]*>(.*?)</a>', en, re.S):
        EN_TITLES.setdefault(m.group(1), text(m.group(2)))
    for lang in LANGS:
        s = build(lang)
        print(lang, 'ok', len(s) // 1024, 'KB', 'toc links', s.count('class="c1-go"'), 'sources', STATS[lang][0], 'citations', STATS[lang][1])
        if write:
            open(path(lang), 'w', encoding='utf8').write(s)


if __name__ == '__main__':
    run(write='--check' not in sys.argv)
