#!/usr/bin/env python3
"""Thermodynamics (ENGR 320) in fr, es, ar, it, he: Calculus I design + the #814 review layer, matched to the English page.

    python3 scripts/courses/thermo_plus/review/build_i18n.py --out DIR [--langs fr,ar] [--draft]   write to DIR (test build)
    python3 scripts/courses/thermo_plus/review/build_i18n.py                                       write the five pages and banks

1. Base = the five approved pages at BASE (Oct 25 content, already translated). The course shell (apply-course-shell.py) and
   the course design (course_ux.py) are applied as on the other Junior courses.
2. Review layer, per unit, from units_*.json and lectures.json (the English source): two companion lectures, the refresher
   glossary, three Try-its, the reading line, and the 20-question / 20-card banks with the English answer positions.
   Translations: i18n/uN.txt, one line per English string in strings() order: number|fr|es|ar|it|he.
3. Every off-site link in the course text becomes a source number, numbered as on the English page, with the same Sources list.
The English page and banks are read, never written. --draft leaves units without a table out (test builds only).

After a rebuild, commit, set BASE in ../wrapup.py to that commit and run it: it adds the films, captions and refreshers.
"""
import argparse
from html import escape, unescape
import importlib.util
import json
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import urlsplit

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path[:0] = [str(ROOT / 'scripts'), str(ROOT / 'scripts' / 'courses')]
import course_ux  # noqa: E402
import tplus  # noqa: E402
from courses.ux_courses import UX  # noqa: E402
from dynamics_plus.common import wordless  # noqa: E402
from dynamics_plus.review.build_i18n import UI  # noqa: E402

PAGE = 'Thermodynamics.html'
BASE = 'e220ca8fc661c1578547fb7c8c679b650f3ac463'   # origin/main, Dec 22 2026 08:10 HST
LANGS = ['fr', 'es', 'ar', 'it', 'he']
RTL = ('ar', 'he')


def L5(*x):
    return dict(zip(LANGS, x))


W = {
 'cards': L5('20 cartes mémoire', '20 tarjetas de repaso', '20 بطاقة مراجعة', '20 flashcard', '20 כרטיסיות'),
 'questions': L5('20 questions', '20 preguntas', '20 سؤالًا', '20 domande', '20 שאלות'),
 'go': L5('Commencez', 'Empieza', 'ابدأ', 'Inizia', 'התחילו'),
 'reading': L5('Lecture :', 'Lectura:', 'قراءة:', 'Lettura:', 'קריאה:'),
 'lead': L5('Références du cours et des compléments de révision. Les cours vidéo liés restent soumis à leurs propres conditions. Le contenu original de Saving Planets est sous licence',
            'Referencias del curso y del material de repaso añadido. Las clases enlazadas mantienen sus propias condiciones. El contenido original de Saving Planets tiene licencia',
            'مراجع المقرر ومواد المراجعة المضافة. تبقى المحاضرات المرتبطة خاضعة لشروطها الخاصة. مواد Saving Planets الأصلية مرخّصة بموجب',
            'Riferimenti del corso e del materiale di ripasso aggiunto. Le lezioni collegate restano soggette alle proprie condizioni. I contenuti originali di Saving Planets sono concessi con licenza',
            'מקורות לקורס ולתוכן החזרה שנוסף. ההרצאות המקושרות כפופות לתנאים שלהן. החומר המקורי של Saving Planets ניתן ברישיון'),
}
# the two sentences of the base text that build.py corrected in English (#814): old words -> new words, one hit each
FIX = {
 'fr': [('environ 28.6 % de combustible et de CO₂ en moins.', 'environ 28.6 % d’énergie de combustible en moins ; les émissions directes de CO₂ baissent dans la même proportion seulement avec le même combustible et le même facteur d’émission.'),
        ('L’isolation abaisse k ; c’est pourquoi l’enveloppe des bâtiments compte.', 'Un matériau moins conducteur ou une couche plus épaisse réduit la conduction de chaleur pour un même écart de température.')],
 'es': [('cerca de un 28.6 % menos de combustible y de CO₂.', 'cerca de un 28.6 % menos de energía de combustible; el CO₂ directo baja en la misma proporción solo con el mismo combustible y el mismo factor de emisión.'),
        ('El aislamiento reduce k; por eso importa la envolvente de los edificios.', 'Un material menos conductor o una capa más gruesa reduce la conducción de calor con la misma diferencia de temperatura.')],
 'ar': [('أي أقل بنحو 28.6% من الوقود وCO₂.', 'أي أقل بنحو 28.6% من طاقة الوقود؛ ولا تنخفض انبعاثات CO₂ المباشرة بالنسبة نفسها إلا مع الوقود نفسه ومعامل الانبعاث نفسه.'),
        ('يقلل العزل قيمة k؛ ولهذا تهم أغلفة المباني.', 'مادة أقل موصلية أو طبقة أكثر سمكًا تقلل انتقال الحرارة بالتوصيل عند فرق درجة الحرارة نفسه.')],
 'it': [('circa il 28.6% in meno di combustibile e di CO₂.', 'circa il 28.6% in meno di energia del combustibile; la CO₂ diretta cala nella stessa proporzione solo con lo stesso combustibile e lo stesso fattore di emissione.'),
        ('L’isolamento riduce k; per questo l’involucro degli edifici è importante.', 'Un materiale meno conduttivo o uno strato più spesso riduce la conduzione di calore a parità di differenza di temperatura.')],
 'he': [('כ־28.6% פחות דלק ו־CO₂.', 'כ־28.6% פחות אנרגיית דלק; פליטת ה־CO₂ הישירה יורדת באותו יחס רק עם אותו דלק ואותו מקדם פליטה.'),
        ('בידוד מקטין את k; זו הסיבה שמעטפת המבנה חשובה.', 'חומר פחות מוליך או שכבה עבה יותר מקטינים את הולכת החום באותו הפרש טמפרטורות.')],
}


def read(p):
    return Path(p).read_text(encoding='utf-8')


def git(path):
    return subprocess.run(['git', 'show', f'{BASE}:{path}'], cwd=ROOT, check=True, capture_output=True, text=True).stdout


def data():
    d = {}
    for f in ('1_3', '4_5', '6_8', '9_10'):
        d.update(json.loads(read(HERE / f'units_{f}.json')))
    return d


def strings(u):
    out = []
    for part in ('quiz', 'cards', 'tryits', 'glossary'):
        for row in u[part]:
            for x in row:
                if not wordless(x) and x not in out:
                    out.append(x)
    return out


def table(n, u):
    p = HERE / 'i18n' / f'u{n}.txt'
    if not p.exists():
        return None
    S, rows = strings(u), read(p).strip('\n').split('\n')
    assert len(S) == len(rows), (n, len(S), len(rows))
    out = {}
    for i, (en, row) in enumerate(zip(S, rows)):
        k, *rest = row.split('|')
        assert int(k) == i and len(rest) == 5 and all(x.strip() for x in rest), (n, i)
        out[en] = dict(zip(LANGS, rest))
    return out


def local(en, t, lang):
    if en not in t:
        assert wordless(en), f'not translated: {en}'
        s = en
    else:
        s = t[en][lang]
    if lang not in RTL:  # as in this course's base text: decimal point kept; a comma between thousands would read as a decimal
        s = re.sub(r'(?<=\d),(?=\d{3}(?!\d))', '\u00a0', s)
    return re.sub(r' (?=[:;?!»])', '\u00a0', s) if lang == 'fr' else s


def page_text(s, lang):
    h = f'<i>{escape(s, quote=False)}</i>'
    if lang in RTL:
        h = tplus.bidi_html(h)
    return re.sub(r'>([^<]+)<', lambda m: '>' + tplus.sub_text(m.group(1)) + '<', h)[3:-4].replace('\u00a0', '&nbsp;')


def content(n, u, t, videos, lang):
    ui, L = UI[lang], tplus.LAB
    p = lambda x: page_text(local(x, t, lang), lang)  # noqa: E731
    vid = ''.join(f'<li><strong>{ui["video"]} <bdi dir="ltr">{n}.{j}</bdi>.</strong> <a href="https://nptel.ac.in/courses/101104067/lesson/{num}" rel="noopener">'
                  f'<span lang="en" dir="ltr">{escape(title)} (Jayant K. Singh · IIT Kanpur / NPTEL)</span></a></li>'
                  for j, (title, num) in enumerate(videos, 1))
    out = f'<h3>{ui["watch"]}</h3><p>{ui["watch_p"]}</p><ul class="crs-how">{vid}</ul>'
    rows = ''.join(f'<div class="crs-gl-row"><dt>{p(a)}</dt><dd>{p(b)}</dd></div>' for a, b in u['glossary'])
    out += f'<h3>{ui["glossary"]}</h3><dl class="crs-gl">{rows}</dl>'
    for j, (q, h, a) in enumerate(u['tryits'], 1):
        out += (f'<div id="u{n}-try{j}" class="crs-card crs-worked crs-tryit"><p class="crs-q"><strong>{ui["tryit"]} <bdi dir="ltr">{n}.{j}</bdi>.</strong> {p(q)}</p>'
                f'<details><summary class="btn">{L["hint"][lang]}</summary><p>{p(h)}</p></details>'
                f'<details><summary class="btn">{L["full"][lang]}</summary><p class="crs-ans">{p(a)}</p></details></div>')
    title, _, url = u['source']
    credit = ' · <bdi dir="ltr">CC BY-NC-SA 4.0</bdi> · <span lang="en" dir="ltr">Access for free at openstax.org.</span>' if url.startswith('https://openstax.org/') else ''
    return out + f'<p class="crs-src">{W["reading"][lang].replace(" :", "&nbsp;:")} <a href="{escape(url)}" rel="noopener"><bdi lang="en" dir="ltr">{escape(title)}</bdi></a>{credit}</p>'


def bank(n, u, t, topic, lang):
    en = json.loads(read(ROOT / f'assets/courses/thermo/u{n}.en.json'))
    f = lambda x: tplus.sub_text(tplus.iso(local(x, t, lang), lang))  # noqa: E731
    quiz = []
    for q, (stem, key, d1, d2, d3, why) in zip(en['quiz'], u['quiz']):
        by = {tplus.sub_text(x): x for x in (key, d1, d2, d3)}
        assert q['q'] == tplus.sub_text(stem) and by[q['opts'][q['ok']]] == key, (n, stem)
        opts = [f(by[o]) for o in q['opts']]
        assert len({o.casefold() for o in opts}) == 4, (n, lang, opts)
        quiz.append({**q, 'topic': topic, 'q': f(stem), 'opts': opts, 'why': f(why)})
    return {'quiz': quiz, 'cards': [{'f': f(a), 'b': f(b)} for a, b in u['cards']]}


def shell():
    spec = importlib.util.spec_from_file_location('acs', ROOT / 'scripts/apply-course-shell.py')
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    rd = m.rd
    m.rd = lambda lang, page: git(f'{lang}/{page}' if lang != 'en' else page) if page == PAGE else rd(lang, page)
    return m


def fix(s, lang):
    """replace each FIX sentence, whatever inline tags (bdi, sub) the page has inside it"""
    for old, new in FIX[lang]:
        gap = r'(?:\s|&nbsp;|\u00a0|<[^>]+>)*'
        rx = gap.join(re.escape(escape(c, quote=False)) for c in re.sub(r'\s', '', old))
        hits = list(re.finditer(rx, s))
        assert len(hits) == 1, (lang, old, len(hits))
        m = hits[0]
        h = m.group(0)
        lead = '<bdi dir="ltr">' if h.count('</bdi>') > h.count('<bdi') else ''   # the hit began inside an isolate
        assert not lead or s[:m.start()].rstrip().endswith('<bdi dir="ltr">') or lang in RTL
        new = re.sub(r' (?=[:;?!%»])', '\u00a0', new) if lang == 'fr' else new
        s = s[:m.start()] + ('</bdi>' if lead else '') + page_text(new, lang) + s[m.end():]
    return s


def formulas(s, en):
    """the pages share the English page's formula cache: each template keeps only its index"""
    name = re.search(r'<meta name="crs-kx" content="([^"]*)">', en)
    cache = json.loads(read(ROOT / 'assets/courses/kx' / Path(name.group(1).split('?')[0]).name))
    s = tplus.lazy_katex(s)
    s = re.sub(r'<template class="crs-kx">(.*?)</template>',
               lambda m: f'<template class="crs-kx" data-kx="{cache.index(m.group(1))}"></template>', s, flags=re.S)
    href = name.group(1)
    return s.replace('</head>', f'<meta name="crs-kx" content="{href if href.startswith(("/", "http")) else "../" + href}"></head>', 1)


def en_sources(en):
    lst = re.search(r'<ol class="crs-sources-list">(.*?)</ol>', en, re.S).group(1)
    return [(m[1], m[2]) for m in re.finditer(r'<li id="src-(\d+)" class="crs-srcitem"><span class="crs-bib">(.*?)</span> <span class="crs-srcnote">', lst, re.S)]


def number_sources(s, lang, en):
    """off-site links in the course text -> the English page's source numbers; the Sources section with back-links"""
    ui, tr = UI[lang], course_ux.FN.T[lang]
    src = en_sources(en)
    url_n = {unescape(re.search(r'href="([^"]+)"', b).group(1)): k for k, b in src}
    a, b = s.index('<main'), s.rindex('</main>')
    body, cnt, missing = s[a:b], {}, set()

    def link(m):
        url = unescape(m.group(2))
        if re.search(r'savingplanets\.com|creativecommons\.org|ocw\.mit\.edu/pages/privacy', url) or 'license' in m.group(0)[:m.group(0).index('>')]:
            return m.group(0)
        if url not in url_n:
            missing.add(url)
            return m.group(0)
        k = url_n[url]
        cnt[k] = cnt.get(k, 0) + 1
        rid = f'ref-{k}' + (f'-{cnt[k]}' if cnt[k] > 1 else '')
        return (f'{m.group(4)}<sup class="crs-cite"><a href="#src-{k}" id="{rid}" role="doc-noteref" aria-label="{ui["src"].format(n=k)}">{k}</a></sup>')
    keep = []

    def hold(m):
        keep.append(m.group(0))
        return f'\x03{len(keep) - 1}\x03'
    body = re.sub(r'<template\b.*?</template>|<a class="crs-film-poster".*?</a>|<nav id="topnav".*?</nav>', hold, body, flags=re.S)
    body = re.sub(r'<a ([^>]*)href="(https?://[^"]+)"([^>]*)>(.*?)</a>', link, body, flags=re.S)
    body = re.sub(r'\x03(\d+)\x03', lambda m: keep[int(m.group(1))], body)
    items = []
    for k, bib in src:
        c = cnt.get(k, 0)
        backs = ' '.join(f'<a class="crs-back" href="#ref-{k}{f"-{i}" if i > 1 else ""}" role="doc-backlink" aria-label="{ui["back"].format(n=k)}{f" ({i})" if c > 1 else ""}">'
                         f'<span aria-hidden="true">↩{f"<sup>{i}</sup>" if c > 1 else ""}</span></a>' for i in range(1, c + 1))
        url = re.search(r'href="([^"]+)"', bib).group(1)
        if urlsplit(url).hostname == 'ocw.mit.edu' and urlsplit(url).path.startswith('/courses') and re.search(rf'<li id="src-{k}" .*?privacy-and-terms', next(x for x in en.split('\n') if f'<li id="src-{k}"' in x)):
            note = (f'{tr["lic"]}: <a href="{course_ux.FN.CC}" rel="noopener license"><bdi dir="ltr">CC BY-NC-SA 4.0</bdi></a> · '
                    f'<a href="https://ocw.mit.edu/pages/privacy-and-terms-of-use/" rel="noopener">{tr["terms"]}</a>. {tr["vidnote"]}')
        elif urlsplit(url).hostname == 'openstax.org':
            note = f'{tr["web"]} <span lang="en" dir="ltr">Access for free at openstax.org.</span>'
        else:
            note = tr['web']
        items.append(f'<li id="src-{k}" class="crs-srcitem"><span class="crs-bib">{bib}</span> <span class="crs-srcnote">{note} <span class="crs-backs">{backs}</span></span></li>')
    sec = (f'<section class="sp-hub sp-stick crs-sources" id="sources" role="doc-endnotes" aria-labelledby="sources-h" data-pagefind-ignore><h2 id="sources-h">{course_ux.PU["sources"][lang]}</h2>'
           f'<p>{W["lead"][lang]} <a rel="license" href="https://creativecommons.org/licenses/by-nc-sa/4.0/"><bdi dir="ltr">CC BY-NC-SA 4.0</bdi></a>.</p>'
           '<ol class="crs-sources-list">\n' + '\n'.join(items) + '\n</ol></section>')
    k = body.index('<div class="cux-ribbon cux-ribbon-bottom"')
    body = body[:k] + sec + body[k:]
    unused = [k for k, _ in src if not cnt.get(k)]
    return s[:a] + body + s[b:], missing, unused, cnt


def build(lang, acs, d, videos, en, draft):
    pre = '../'
    s, _ = course_ux.apply(acs.build('thermo', lang), lang, UX['thermo'], {})
    s = formulas(fix(s, lang), en)
    banks = {}
    for n in range(1, 11):
        t = table(n, d[str(n)])
        if t is None:
            assert draft, f'no table for unit {n}'
            continue
        a = s.index(f'<section class="crs-unit" id="u{n}"')
        b = s.index('</section></details>', a)
        unit = s[a:b]
        topic = re.sub(r'^[^:]*:\s*', '', course_ux.text(re.search(rf'<h2 id="u{n}-h">(.*?)</h2>', s, re.S).group(1)), count=1)
        src = f'{pre}assets/courses/thermo/u{n}.{lang}.json'
        ctl = lambda h, cls, extra, w: (f'<h3>{h}</h3><div class="{cls}" data-unit="u{n}" data-src="{src}"{extra}><p class="crs-start-lead">{W[w][lang]}</p>'  # noqa: E731
                                        f'<button type="button" class="btn crs-btn crs-go">{W["go"][lang]}</button></div>')
        unit, k = re.subn(r'<h3>([^<]*)</h3><div class="crs-fc"[^>]*>.*?</div><h3>([^<]*)</h3><form\b[^>]*>.*?</form>',
                          lambda m: ctl(m.group(1), 'crs-deck', '', 'cards') + ctl(m.group(2), 'crs-quizapp', '', 'questions'), unit, count=1, flags=re.S)
        assert k == 1, (lang, n)
        i = unit.rfind('<h3', 0, unit.index('<ol class="crs-prac">'))
        unit = unit[:i] + content(n, d[str(n)], t, videos[str(n)], lang) + unit[i:]
        s = s[:a] + unit + s[b:]
        banks[n] = bank(n, d[str(n)], t, topic, lang)
    s, missing, unused, cnt = number_sources(s, lang, en)
    s = tplus.sub_html(tplus.course_scripts(s, lang))
    calc1 = read(ROOT / lang / 'Calculus_I.html')
    for css in ('courses.css', 'mobile-fix.css', 'courses.js'):   # same shared files as Calculus I in this language
        v = re.search(rf'assets/{re.escape(css)}\?v=(\w+)', calc1).group(1)
        s = re.sub(rf'(assets/{re.escape(css)}\?v=)\w+', lambda m: m.group(1) + v, s)
    return s, banks, missing, unused, cnt


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--out')
    ap.add_argument('--langs', default=','.join(LANGS))
    ap.add_argument('--draft', action='store_true')
    o = ap.parse_args()
    assert o.out or not o.draft, '--draft only with --out'
    out = Path(o.out) if o.out else ROOT
    d, videos, en, acs = data(), json.loads(read(HERE / 'lectures.json')), read(ROOT / PAGE), shell()
    for lang in o.langs.split(','):
        s, banks, missing, unused, cnt = build(lang, acs, d, videos, en, o.draft)
        (out / lang).mkdir(parents=True, exist_ok=True)
        (out / 'assets/courses/thermo').mkdir(parents=True, exist_ok=True)
        (out / lang / PAGE).write_text(s, encoding='utf-8')
        for n, x in banks.items():
            (out / f'assets/courses/thermo/u{n}.{lang}.json').write_text(json.dumps(x, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        print(lang, len(banks), 'units with the review layer;', sum(cnt.values()), 'citations; no source number yet:', sorted(missing), '; unused:', unused)


if __name__ == '__main__':
    main()
