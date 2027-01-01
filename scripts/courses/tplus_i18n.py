#!/usr/bin/env python3
"""Template+ courses in fr, es, ar, it, he, matched to their verified English page (the translation pass, dispatch board #871).

    NODE_PATH=<folder with katex> python3 scripts/courses/tplus_i18n.py perf            build the five pages and 50 banks
    python3 scripts/courses/tplus_i18n.py perf --missing                                write the strings still to translate (i18n/todo_*.txt)
    then: python3 scripts/build-critical.py --only <Page>.html ; python3 scripts/courses/tplus_i18n_check.py perf

Input, read from git at the English builder's BASE: the English page and its five translations, which match block by block.
1. The English corrections (build.py sync()) are found by comparing that English page before and after; every block that did not
   change keeps its translation, every changed or new block takes one from the tables below.
2. The Template+ layer (films, companions, toolkit, refreshers, glossary, Try its, banks with the English answer positions).
3. Every off-site link becomes a source number; the Sources list has the entries of the English page, in the same order.
Tables: <course>_plus/i18n/u1.txt … u10.txt and page.txt, and i18n_common.txt for lines that several courses share.
fix.txt (optional): wording of the old translated pages to replace, each found exactly once: language <TAB> old text <TAB> new text;
a fourth column says how many times when it is not once.
A line that starts with dt: is a glossary heading that needs other words than the same English text in a quiz.
A line is: English <TAB> fr <TAB> es <TAB> ar <TAB> it <TAB> he. The English page, its banks and its formula file are never written.
"""
import copy
import hashlib
import html
import importlib
import json
import re
import sys
from collections import Counter
from difflib import SequenceMatcher
from pathlib import Path
from urllib.parse import urlparse

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path[:0] = [str(ROOT / 'scripts'), str(HERE)]
import aero101_bank  # noqa: E402
import course_ux  # noqa: E402
import tplus  # noqa: E402
import thermo_plus.review.build_i18n as R  # noqa: E402
import fluids_plus.tr_course as FT  # noqa: E402
from dynamics_plus.common import wordless  # noqa: E402

E, FN, UI = tplus.E, tplus.FN, R.UI
LANGS, RTL = ['fr', 'es', 'ar', 'it', 'he'], ('ar', 'he')
CID = sys.argv[1]
DRAFT = '--missing' in sys.argv
B = importlib.import_module(f'{CID}_plus.build')
W, PAGE, UNITS, one = B.W, B.PAGE, B.UNITS, B.one
DIR = HERE / f'{CID}_plus' / 'i18n'
OWN_FILMS = not hasattr(B, 'UNIT_FILMS')   # Propulsion: its films were on the page before Template+


# ---------------------------------------------------------------- tables
def read(p):
    out = {}
    for i, row in enumerate(p.read_text(encoding='utf-8').splitlines() if p.exists() else [], 1):
        if row and not row.startswith('# '):
            en, *t = row.split('\t')
            t = [en] * 5 if t == ['='] else t
            assert len(t) == 5 and all(x.strip() for x in t), (p.name, i, len(t), en[:60])
            assert en not in out or list(out[en].values()) == t, (p.name, i, en[:60])
            out[en] = dict(zip(LANGS, t))
    return out


COMMON, PAGE_T = read(HERE / 'i18n_common.txt'), read(DIR / 'page.txt')
UNIT_T = {n: read(DIR / f'u{n}.txt') for n in UNITS}
MISSING = {}


def look(en, lang, n=None):
    """the translation of one English line; formulas and numbers stay as they are"""
    for tab in ([UNIT_T[n]] if n else []) + [PAGE_T, COMMON]:
        if en in tab:
            return tidy(tab[en][lang], lang)
    if not wordless(en):
        MISSING.setdefault(n or 'page', {}).setdefault(en)
    return tidy(en, lang)


def heading(t, n):
    return 'dt:' + t if 'dt:' + t in UNIT_T[n] else t


def tidy(s, lang):
    """number and punctuation spacing of these pages: 0.25, 10 500 and 50 % (fr, es), thousands with a comma in ar and he"""
    if lang not in RTL:
        s = re.sub(r'(?<=\d),(?=\d{3}(?!\d))', '\u00a0', s)
    if lang in ('fr', 'es'):
        s = re.sub(r'(?<=\d) ?%', '\u00a0%', s)
    if lang == 'fr':
        s = re.sub(r' (?=[:;?!»])', '\u00a0', s).replace('« ', '«\u00a0')
    return s


PWORDS = re.compile('(P\\((?=[^()]*[\u0590-\u06ff])(?:[^()]|\\([^()]*\\))*\\))')


def p_words(s, iso, a, b):
    """P(A or B) with a right-to-left word inside: the whole sum runs right to left, so P stands alone, its brackets hold plain text,
    the signs beside it are bare and only the other formulas are isolated; iso marks one ordinary piece, a and b are the marks"""
    out = PWORDS.split(s)
    for i in range(1, len(out), 2):
        out[i] = f'{a}P{b}{E(out[i][1:]) if a[0] == "<" else out[i][1:]}'
    for i in range(0, len(out), 2):
        x, pre, post = out[i], '', ''
        if i and (m := re.match(r'\s*[×+−=≈<>≤≥/]\s*', x)):
            pre, x = m[0], x[m.end():]
        if i + 1 < len(out) and (m := re.search(r'\s*(?:(?<=\s)[×+−=≈<>≤≥]|(?<=[)\d])/)\s*$', x)):
            post, x = m[0], x[:m.start()]
            k = max((j.end() for j in re.finditer('[\u0590-\u06ff][\u0590-\u06ff،؛:,;.]*\\s*', x)), default=0)
            x = (iso(x[:k]) if k else '') + ''.join(y if j % 2 or not y else a + (E(y) if a[0] == '<' else y) + b for j, y in enumerate(re.split(r'(\s+[×+−=≈]\s+)', x[k:])))
        elif re.search(r'\w', x):
            if not re.search('[\u0590-\u06ff]', x) and (m := re.search(r'[.,;:،؛؟?…]+\s*$', x)):
                x, post = x[:m.start()], m[0]
            # a chain of equals signs is cut at each one, so a line that wraps does not show "= ="
            x = iso(x) if re.search('[\u0590-\u06ff]', x) else ' = '.join(iso(y) if y else '' for y in x.split(' = '))
        elif a[0] == '<':
            x = E(x)
        out[i] = pre + x + post
    return ''.join(out)


def H(s, lang):
    """plain text -> page markup (left-to-right isolates around formulas in ar and he); subscripts are set at the end"""
    if lang in RTL and PWORDS.search(s):
        return p_words(s, lambda x: tplus.bidi_html(f'<i>{E(x)}</i>')[3:-4], '<bdi dir="ltr">', '</bdi>').replace('\u00a0', '&nbsp;')
    h = f'<i>{E(s)}</i>'
    if lang in RTL:
        h = tplus.bidi_html(h)
    return h[3:-4].replace('\u00a0', '&nbsp;')


def plain(h):
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', h))).strip()


def seg(h, lang, n=None):
    """one run of English page text between tags, its outer spaces kept"""
    m = re.fullmatch(r'(\s*)(.*?)(\s*)', h, re.S)
    if not m[2]:
        return h
    return m[1] + H(look(html.unescape(m[2]), lang, n), lang) + m[3]


# ---------------------------------------------------------------- the translated page, block by block
BLOCK = r'(?:h[1-6]|p|li|td|th|dt|dd|figcaption|summary|button|label|option|caption)'
RX = re.compile(rf'(<({BLOCK})\b[^>]*>)((?:(?!<{BLOCK}\b).)*?)(</\2>)', re.S)
TAG = re.compile(r'(<[^>]*>)')


def split(x):
    """markup, block, markup, block, …; a block is (open tag, inside, close tag)"""
    out, i = [], 0
    for m in RX.finditer(x):
        out += [x[i:m.start()], (m[1], m[3], m[4])]
        i = m.end()
    return out + [x[i:]]


class Memory:
    """what the approved translation of this page already says for each English block, tag and run of text"""

    def __init__(self, en, tr):
        self.block, self.tag, self.run, self.lead = {}, {}, {}, {}
        for a, b in zip(en, tr, strict=True):
            if isinstance(a, str):
                self.tags(a, b)
                continue
            self.tag.setdefault(a[0], b[0])
            self.block.setdefault(a[1], b[1])
            m = [re.match(r'\s*<(strong|span)\b([^>]*)>(.*?)</\1> ?(?=.)', z[1], re.S) for z in (a, b)]
            if all(m):
                self.lead.setdefault(re.sub(r'\d+\.\d+', '#', m[0][0]), m[1][0])
            p, q = TAG.split(a[1]), TAG.split(b[1])
            if [re.match(r'</?\w+', x)[0] for x in p[1::2]] == [re.match(r'</?\w+', x)[0] for x in q[1::2]]:   # the same tags in the same order
                for i, (s, t) in enumerate(zip(p, q)):
                    if i % 2 == 0 and s.strip():
                        self.run.setdefault(s.strip(), t.strip())
                    elif i % 2:
                        self.tag.setdefault(s, t)

    def tags(self, a, b):
        self.block.setdefault(a, b)
        p, q = (re.findall(r'<(?!/?bdi\b)[^>]*>', x) for x in (a, b))   # ar and he add isolates
        assert len(p) == len(q), (a[:200], b[:200])
        for s, t in zip(p, q):
            self.tag.setdefault(s, t)

    def inner(self, x, lang, n=None):
        """a changed or new English block, translated"""
        if x in self.block:
            return self.block[x]
        out, m = '', re.match(r'\s*<(strong|span)\b([^>]*)>(.*?)</\1> ?(?=.)', x, re.S)
        if m and (k := re.sub(r'\d+\.\d+', '#', m[0])) in self.lead:
            num = re.search(r'\d+\.\d+', m[0])
            out = re.sub(r'\d+\.\d+', num[0], self.lead[k]) if num else self.lead[k]
            x = x[m.end():]
        for i, t in enumerate(TAG.split(x)):
            if i % 2:
                out += self.tag.get(t, t)
            elif t.strip() in self.run:
                out += re.sub(re.escape(t.strip()), lambda _: self.run[t.strip()], t, count=1)
            else:
                out += seg(t, lang, n)
        return out


def carry(old, new, tr, lang):
    """the translated page `tr` of `old`, moved to the corrected English `new`"""
    a, b, t = split(old), split(new), split(tr)
    mem = Memory(a, t)
    out = []
    for op, i1, i2, j1, j2 in SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op == 'equal':
            out += [x if isinstance(x, str) else ''.join(x) for x in t[i1:i2]]
        elif op != 'delete':
            for x in b[j1:j2]:
                if isinstance(x, str):
                    if x in mem.block:
                        out.append(mem.block[x])
                        continue
                    out.append(''.join(mem.tag.get(t, t) if i % 2 else t if re.fullmatch(r'\s*(?:\x01EQ\d+\x01)?\s*', t) else seg(t, lang) for i, t in enumerate(TAG.split(x))))
                elif 'crs-eqtext' in x[0]:
                    out.append(''.join(x))
                else:
                    out.append(mem.tag.get(x[0], x[0]) + mem.inner(x[1], lang) + x[2])
    return ''.join(out)


def sync(tr, en_old, en_new, lang):
    """all of <main> but the course glossary, which every language sorts by its own alphabet: there, a changed meaning is found by its term"""
    f = lambda s: (s.index('<main'), g := s.index('<section id="glossary">'), s.index('</section>', g), s.index('</main>'))  # noqa: E731
    t, o, n = f(tr), f(en_old), f(en_new)
    a = carry(en_old[o[0]:o[1]], en_new[n[0]:n[1]], tr[t[0]:t[1]], lang)
    b = carry(en_old[o[2]:o[3]], en_new[n[2]:n[3]], tr[t[2]:t[3]], lang)
    g = tr[t[1]:t[2]]
    dl = lambda x: dict(re.findall(r'<dt>(.*?)</dt><dd>(.*?)</dd>', x, re.S))  # noqa: E731
    old, new = dl(en_old[o[1]:o[2]]), dl(en_new[n[1]:n[2]])
    assert list(old) == list(new) and len(re.findall('<dt>', g)) == len(old)
    for k, v in new.items():
        if v != old[k]:
            term, text = seg('dt:' + k if 'dt:' + k in PAGE_T else k, lang), seg(v, lang)
            hit = [m for m in re.finditer(r'<dt>(.*?)</dt><dd>(.*?)</dd>', g, re.S) if plain(m[1]).casefold() == plain(term).casefold()]
            if DRAFT and not hit:
                print('glossary term to match:', lang, k, '| changed to:', v, '| terms:', ' · '.join(map(plain, dl(g))))
                continue
            assert len(hit) == 1, (lang, k, term)
            g = g[:hit[0].start(2)] + text + g[hit[0].end(2):]
    return tr[:t[0]] + a + g + b + tr[t[3]:]


# ---------------------------------------------------------------- sources: the English entry, with its note translated
def note(entry, lang):
    k = entry.index('<span class="crs-srcnote">')
    head, tail = entry[:k], entry[k:]
    out = []
    for i, t in enumerate(re.split(r'(<bdi lang="en".*?</bdi>|<bdi dir="ltr">.*?</bdi>|<span lang="en".*?</span>|<[^>]*>)', tail)):
        if i % 2 or not t.strip():
            out.append(t)
        elif not re.search(r'\w', t):
            out.append(t)
        else:
            out.append(seg(t, lang))
    return head + ''.join(out)


# ---------------------------------------------------------------- toolkit panels
def panels():
    glue = lambda x: re.sub(r'(?<=\d) (?=\d{3}(?!\d))', '\u00a0', x)  # noqa: E731

    def fix(v):
        if isinstance(v, dict):
            if set(v) == set(W.LANGS):
                if v['fr'] == v['en'] and not wordless(v['en']):   # an English line written for this course
                    return {k: v['en'] if k == 'en' else glue(look(v['en'], k)) for k in v}
                return {k: glue(W.num(x, k)) for k, x in v.items()}
            return {k: (x if k in ('id', 'read', 'tex', 'textx') else fix(x)) for k, x in v.items()}
        if isinstance(v, (list, tuple)):
            return type(v)(fix(x) for x in v)
        if isinstance(v, str):
            v = W.WORDS.get(v, v)
            if isinstance(v, dict):
                return {k: W.num(x, k) for k, x in v.items()}
            if not wordless(v) or re.search(r'\b(and|or|so|gives|then|area)\b', v):
                return {k: v if k == 'en' else look(v, k) for k in W.LANGS}
            return {k: W.num(v, k) for k in W.LANGS}
        return v
    return [fix(copy.deepcopy(p)) for p in B.panels()]


# ---------------------------------------------------------------- unit content and banks
def content(n, lang, ans, extra):
    """build.py content(), translated: companion videos, unit glossary, Try it cards"""
    d, ui, LAB = UNITS[n], UI[lang], tplus.LAB
    p = lambda x: H(look(x, lang, n), lang)  # noqa: E731
    en, o = B.content(n, extra), []
    m = re.match(r'<h3>[^<]*</h3><p>([^<]*)</p><ul class="crs-how">(.*?)</ul>', en, re.S)
    if m:
        li = re.sub(r'<strong>Video <bdi dir="ltr">([\d.]+)</bdi>\.</strong> (.*?)(?=\x04)',
                    lambda k: f'<strong>{FN.T[lang]["vid"]} <bdi dir="ltr">{k[1]}</bdi>.</strong> <span lang="en" dir="ltr">{k[2]}</span>', m[2])
        assert li != m[2]
        o.append(f'<h3>{ui["watch"]}</h3><p>{seg(m[1], lang)}</p><ul class="crs-how">{li}</ul>')
    o.append(f'<h3>{ui["glossary"]}</h3>' + B.glossary_dl([(p(heading(a, n)), p(b)) for a, b in d['gloss']]))
    for j, (q, hint, steps, a) in enumerate(d['tryit'], 1):
        o.append(f'<div id="u{n}-try{j}" class="crs-card crs-worked crs-tryit"><p class="crs-q"><strong>{ui["tryit"]} <bdi dir="ltr">{n}.{j}</bdi>.</strong> {p(q)}</p>'
                 f'<details><summary class="btn">{LAB["hint"][lang]}</summary><p>{p(hint)}</p></details>'
                 f'<details><summary class="btn">{LAB["full"][lang]}</summary><ol>' + ''.join(f'<li>{p(x)}</li>' for x in steps)
                 + f'</ol><p class="crs-ans"><strong>{ans}</strong> {p(a)}</p></details></div>')
    return ''.join(o)


def bank(n, lang, topic):
    en = json.loads((ROOT / f'assets/courses/{B.CID}/u{n}.en.json').read_text(encoding='utf-8'))
    pre = getattr(B, 'pre', lambda t: t)
    fe = lambda t: B.sub(tplus.sub_text(pre(t)))  # noqa: E731
    one_iso = lambda x: tplus.iso(x, lang)  # noqa: E731
    # the subscript tags go in after the isolates: a tag at the end of a formula would be cut inside its "&gt;"
    f = lambda t: B.sub(tplus.sub_text(pre((lambda x: p_words(x, one_iso, '\u2066', '\u2069') if lang in RTL and PWORDS.search(x) else one_iso(x))(look(t, lang, n)))))  # noqa: E731
    quiz = []
    for z, (q, key, a, b, c, why) in zip(en['quiz'], UNITS[n]['quiz'], strict=True):
        by = {fe(x): x for x in (key, a, b, c)}
        assert z['q'] == fe(q) and by[z['opts'][z['ok']]] == key and z['why'] == fe(why), (n, q)
        opts = [f(by[o]) for o in z['opts']]
        assert len({o.strip().casefold() for o in opts}) == 4, (n, lang, opts)
        quiz.append({**z, 'topic': topic, 'q': f(q), 'opts': opts, 'why': f(why)})
    return dict(quiz=quiz, cards=[dict(f=f(a), b=f(b)) for a, b in UNITS[n]['cards']])


# ---------------------------------------------------------------- page
def course_name(page, lang):
    h1 = re.search(r'<h1\b[^>]*>(.*?)</h1>', W.rd(f'{lang}/{page}'), re.S)[1]
    line2 = re.search(r'<span class="crs-t-line crs-t-line2">(.*)</span>', h1, re.S)   # line 1 is the name of the field, but on these three pages the name runs over both lines
    if page in ('General_Chemistry_I.html', 'Engineering_Graphics_CAD.html', 'Intro_to_Aerospace_Engineering.html') and line2:
        h1 = re.sub(r'(?<=’) ', '', plain(h1))
        line2 = None
    if page == 'Intro_to_Programming.html':   # here the second line only says "for engineers"
        name = plain(re.search(r'<span class="crs-t-line crs-t-line1">(.*?)</span>', h1, re.S)[1])
    else:
        name = re.sub(r'\s*\u2066?\((?:[A-Z]{3,4}\s?)?\d+\)\u2069?\s*$', '', plain(line2[1] if line2 else h1))
    name = re.split(r'\s\+\s', name)[0]   # "Physics I + Lab (PHYS 110/110L)" is called "Physics I" in a link
    if lang in RTL:   # Physics 2, as the other courses are called there
        name = re.sub(r' (I{1,3})$', lambda m: f' {len(m[1])}', name)
    return name.capitalize() if name.isupper() else name   # some pages write their title in capitals


def players(s, calc):
    """the film player, the quiz app and its styles, for a page that does not have them yet"""
    s = one(r'<link rel="preload" as="style" href="[^"]*video-text\.css[^"]*"[^>]*><noscript class="crit-ns"><link rel="stylesheet" href="[^"]*video-text\.css[^"]*"></noscript>', '', s)
    s = one(r'(assets/courses\.js\?v=[^"]+" defer></script>)', r'\1<script src="../assets/courses/nasa-film.js?v=20261209a" defer></script>', s)
    ver = re.search(r'/check\.js\?v=([\w.-]+)', calc)[1]
    s = s.replace('<!-- SPFB-JS:START -->', f'<script src="../assets/courses/check.js?v={ver}" defer></script><!-- SPFB-JS:START -->', 1)
    s = s.replace('<!-- SPFB:START -->', f'<style id="{B.CID}-check-style">{aero101_bank.CHECK_CSS}</style><!-- SPFB:START -->', 1)
    assert f'{B.CID}-check-style' in s and 'check.js?v=' in s
    return s


STICK = r'(<a class="sp-stick-link" href="(#u\d+)" aria-label=")([^"]*)("[^>]*><span aria-hidden="true" data-eq=")([^"]*)(")'


def stickers(s, en, lang):
    """the small formulas around the title: as on today's English page, with the unit name of this language"""
    now = {m[2]: m[5] for m in re.finditer(STICK, en)}

    def one_of(m):
        label, old = html.unescape(m[3]), html.unescape(m[5])
        assert label.startswith(old + ', '), label
        new = now[m[2]] + ('\u200e' if lang in RTL and now[m[2]][-1] == '|' else '')   # |x|: the last bar stays at the end
        return m[1] + new + html.escape(label[len(old):]) + m[4] + new + m[6]
    s, k = re.subn(STICK, one_of, s)
    assert k == len(now), (k, len(now))
    return s


def build(lang, PAN, en_old, en_new):
    extra = {}
    s = stickers(sync(W.git(f'{lang}/{PAGE}'), en_old, en_new, lang), W.rd(PAGE), lang)
    calc = W.rd(f'{lang}/Calculus_I.html')
    # the text comes from BASE, the site around it does not: today's top menu (as on Calculus I) and today's footer of this page
    nav, foot = r'<nav\b[^>]*id="topnav".*?</nav>', r'<footer\b.*?</footer>'
    s = one(nav, lambda m: re.search(nav, calc, re.S)[0].replace('Calculus_I', PAGE[:-5]), s)
    s = one(foot, lambda m: re.search(foot, W.rd(f'{lang}/{PAGE}'), re.S)[0], s)
    for name in ('courses.css', 'mobile-fix.css', 'courses.js', 'course-ux.css', 'course-ux.js', 'print-unit.css', 'print-unit.js'):
        m = re.search(r'/' + re.escape(name) + r'\?v=([\w.-]+)', EN_PAGE if OWN_FILMS else calc)
        if m:
            s = re.sub(r'(/' + re.escape(name) + r'\?v=)[\w.-]+', lambda x: x[1] + m[1], s)
    if OWN_FILMS:   # a page from the senior design pass already has the film player, the quiz app and the banks: only their versions change
        for name in ('nasa-film.js', 'check.js'):
            s = one(r'(/' + re.escape(name) + r'\?v=)[\w.-]+', lambda m: m[1] + re.search(r'/' + re.escape(name) + r'\?v=([\w.-]+)', EN_PAGE)[1], s)
    else:
        s = players(s, calc)

    p = DIR / 'fix.txt'
    for row in p.read_text(encoding='utf-8').splitlines() if p.exists() else []:
        if row and row[0] != '#':
            lg, old, new, *times = row.split('\t')
            if lg == lang:
                assert s.count(old) == int((times or ['1'])[0]), (lang, old, s.count(old))
                s = s.replace(old, new)

    short, banks, gloss = {p['id']: p['short'][lang] for p in PAN}, {}, []
    ans = re.search(r'<p class="crs-ans"><strong>(.*?)</strong>', s)[1]
    src_h, AND = course_ux.PU['sources'][lang], W.PHYS['and'][lang]
    en_ref = re.search(r'<p>Need a refresher\?|Need a refresher\? Review \{links\} in the (.*?), or go back to', (HERE / f'{CID}_plus/build.py').read_text(encoding='utf-8'))
    line = f'Need a refresher? Review {{links}} in the {en_ref[1]}, or go back to {{back}}.'
    for n in UNITS:
        a = s.index(f'<section class="crs-unit" id="u{n}"'); b = s.index('</section></details>', a)
        x = re.sub(r'<div class="crs-lec">.*?</div>', '', s[a:b], flags=re.S)
        topic = re.sub(r'^[^:]*:\s*', '', plain(re.search(rf'<h2 id="u{n}-h">(.*?)</h2>', s, re.S)[1]), count=1)
        banks[n] = bank(n, lang, topic)
        src = f'../assets/courses/{B.CID}/u{n}.{lang}.json'
        go = f'<button type="button" class="btn crs-btn crs-go">{FT.START[lang]}</button></div>'
        x = x if OWN_FILMS else one(r'<h3>([^<]*)</h3><div class="crs-fc"[^>]*>.*?</div><h3>([^<]*)</h3><form\b[^>]*>.*?</form>',
                lambda m: (f'<h3>{m[1]}</h3><div class="crs-deck" data-unit="u{n}" data-src="{src}"><p class="crs-start-lead">{FT.CARDS20[lang]}</p>{go}'
                           f'<h3>{m[2]}</h3><div class="crs-quizapp" data-unit="u{n}" data-src="{src}"><p class="crs-start-lead">{FT.QUEST20[lang]}</p>{go}'), x)
        links = AND.join(f'<a href="#{i}">{E(short[i])}</a>' for i in B.REFRESH[n])
        back = AND.join(f'<a href="{p}#u{u}">' + FT.UNIT_REF[lang].format(c=course_name(p, lang), u=u) + '</a>' for (_, p), u in B.EARLIER[n])
        t = look(line, lang).replace('\u00a0', '&nbsp;')
        ref = '<p class="crs-refresh">' + t.replace('{links}', links).replace('{back}', back) + '</p>'
        i = x.index('</p>', x.index('<p class="crs-print-row">')) + 4
        if OWN_FILMS:
            x = x[:i] + ref + x[i:]
            x = B.films(n, x, lang, FN.T[lang]['vid'])[0]
        f = '' if OWN_FILMS else W.films(lang, n).replace('<span class="crs-film-time"><bdi dir="ltr">None</bdi></span>', '')
        for fid, _ in [] if OWN_FILMS else B.UNIT_FILMS[n]:   # the lecturer, as in the English citation
            w = re.search(r'id="cite-apa-' + re.escape(fid) + r'"[^>]*>([^<]*?) (?=\(\d{4})', EN_PAGE)[1]
            f = one(r'(id="cite-apa-' + re.escape(fid) + r'"[^>]*>)[^<]*?\. (?=\(\d{4})', lambda m: m[1] + w + ' ', f)
        x = x if OWN_FILMS else x[:i] + ref + f + x[i:]
        k = x.rfind('<h3', 0, x.index('<ol class="crs-prac">'))
        x = x[:k] + content(n, lang, ans, extra) + x[k:]
        s = s[:a] + x + s[b:]
        gloss += [(H(look(heading(t, n), lang, n), lang), H(look(m, lang, n), lang)) for t, m in UNITS[n]['gloss']]

    a = s.index('<section id="glossary">'); a = s.index('<dl class="crs-gl">', a); b = s.index('</dl>', a)
    terms = [plain(t).casefold() for t in re.findall(r'<dt>(.*?)</dt>', s[a:b])] + [plain(t).casefold() for t, _ in gloss]
    dup = [t for t, k in Counter(terms).items() if k > 1]
    assert DRAFT or not dup, (lang, dup)
    s = s[:b] + ''.join(f'<dt>{t}</dt><dd>{m}</dd>' for t, m in gloss) + s[b:]

    assert s.count('<!-- OCW:START -->') == 1
    stick = re.search(r'''replace\('data-stick="calc"', '(data-stick="\w+")'\)''', (HERE / f'{CID}_plus/build.py').read_text(encoding='utf-8'))
    kit = W.toolkit(lang, s, PAN, extra)
    kit = kit.replace('data-stick="calc"', stick[1]) if stick else kit
    s = s.replace('<!-- OCW:START -->', kit + '<!-- OCW:START -->')
    s = one(r'(<nav class="cux-toc".*?<ol>)', lambda m: m[1] + f'<li><a class="cux-go" href="#{B.TOOLKIT["id"]}">{W.TOOLKIT["title"][lang]}</a></li>', s)
    s = one(r'(<li><a class="cux-go" href="#rubric">[^<]*</a></li>)(</ol></nav>)', lambda m: f'{m[1]}<li><a href="#sources">{src_h}</a></li>{m[2]}', s)

    # off-site links in the text -> their words and a source number
    known = {re.sub(r'\W+', '', plain(w)).casefold() for w in re.findall(r'<a\b(?=[^>]*\bhref="https?://[^"]+")[^>]*>(.*?)</a>', en_new, re.S)}
    a = s.index('<main'); b = s.index('<div class="cux-ribbon cux-ribbon-bottom"')

    def off(m):
        if 'crs-film-poster' in m[0]:
            return m[0]
        url, words = html.unescape(m[1]), m[2]
        u = urlparse(url)
        if u.scheme == 'https' and u.hostname == 'www.savingplanets.com':
            return m[0]
        if u.hostname in ('creativecommons.org', 'www.creativecommons.org', 'www.usa.gov'):
            return words
        key = 'osx:' + url if 'osx:' + url in extra else 'web:' + url   # already a source of the toolkit
        if key[:4] == 'web:':
            extra[key] = lambda lg, u=url: B.web_entry(u)
        if re.sub(r'\W+', '', plain(words)).casefold() in known or re.fullmatch(r'[\x20-\x7e’–]+', plain(words)):
            w = E(plain(words))
            words = f'<bdi lang="en" dir="ltr">{w}</bdi>' if lang in RTL else f'<span lang="en">{w}</span>'
        return words + f'\x04{key}\x04'
    main_ = re.sub(r'<a\b(?=[^>]*\bhref="(https?://[^"]+)")[^>]*>(.*?)</a>', off, s[a:b], flags=re.S)
    box = (f'<section class="sp-hub sp-stick crs-sources" id="sources" role="doc-endnotes" aria-labelledby="sources-h" data-pagefind-ignore><h2 id="sources-h">{src_h}</h2>'
           f'<p>{FT.SOURCES_LEAD[lang]} <a rel="license noopener" href="{B.CC}"><bdi dir="ltr">CC BY-NC-SA 4.0</bdi></a>.</p><ol class="crs-sources-list"></ol></section>')
    s = s[:a] + main_ + box + s[b:]
    for k, f in list(extra.items()):
        if k.startswith('web:'):
            extra[k] = lambda lg, f=f: note(f(lg), lg)
    s, order, gone = W.renumber(s, lang, extra)
    assert not gone
    return s, order, banks


ARITH = '×+−·÷=≈≤≥'
EDGE_A = re.compile(rf'(\s*)((?:[{ARITH}]|&[lg]t;)(?=\s|$)|/)(\s*)')
COUNT = re.compile(r'(\d+)(: )(?=.*[=≈])')   # "row 1: 2y + z = 5": the number belongs to the word before it
EDGE_B = re.compile(rf'(\s*)((?<!\S)(?:[{ARITH}]|&[lg]t;)|/|\()(\s*)$')

AFTER_P = re.compile('P\\([^()<>]*[\u0590-\u06ff][^()<>]*\\)\\s*[=≈]\\s*$')


def word_sums(s, a, b, stop):
    """a sum written partly in words, such as "old value − 2 × (left)": between right-to-left words its operators run right to left too,
    so only its numbers and symbols are isolated, not a whole piece such as "− 2 ×"; a and b are the marks of an isolate"""
    rx = re.compile(re.escape(a) + f'([^{stop}]*(?:<sub>[^<]*</sub>[^{stop}]*)*)' + re.escape(b))

    def fix(m):
        x, before, after = m[1], s[:m.start()].rstrip()[-1:], s[m.end():].lstrip()[:1]
        rtl = lambda c: bool(re.match('[\u0590-\u06ff]', c))  # noqa: E731
        lead = EDGE_A.match(x) if rtl(before) or before == ')' else None
        pre, x = (lead[0], x[lead.end():]) if lead else ('', x)
        post = ''
        if rtl(before) and (k := COUNT.match(x)):
            lead, pre, x = k, a + k[1] + b + k[2], x[k.end():]
        tail = EDGE_B.search(x) if rtl(after) or after == '(' else None
        t = tail
        while t:   # "cos i = −(" ends with two signs
            post, x = t[0] + post, x[:t.start()]
            t = EDGE_B.search(x)
        parts = re.split(rf'(\s+[{ARITH}]\s+)', x) if tail else [x]
        if any(q.count('(') != q.count(')') for q in parts):   # a bracket stays whole: cut at the equals signs only
            parts = re.split(r'(\s+[=≈]\s+)', x)
        chain = not tail and AFTER_P.search(s[:m.start()] + pre)   # "P(word) = a = b": cut at each equals sign, so a wrapped line does not show "= ="
        if chain:
            parts = re.split(r'(\s+[=≈]\s+)', x)
        return pre + ''.join(q if i % 2 or not q else a + q + b for i, q in enumerate(parts)) + post if lead or tail or chain else m[0]
    return rx.sub(fix, s)


BARE = r'√\w+|v∞²?(?!\s*=)'   # a symbol on its own between right-to-left words: √2 and v∞ would show their sign on the wrong side


def primes(x, o, c):
    """q″ and R″ (per unit area) between right-to-left words: the mark stays with its letter, and "R″ = 5" is one formula"""
    if '″' not in x:
        return x
    x = re.sub(rf'(\b[A-Za-z]){c}″', rf'\1″{c}', x)
    x = re.sub(rf'\. ([A-Za-z]″{c})', rf'{c}. {o}\1', x)   # "0.2 m. q″": two sentences
    x = re.sub(rf'(\b[A-Za-z]″){c} {o}(?=[=≈])', r'\1 ', x)
    parts = re.split(rf'({o}.*?{c}|<(?:script|style|template|svg|p class="crs-eqtext")(?![\w-]).*?</(?:script|style|template|svg|p)>|<[^>]*>)', x, flags=re.S)
    for i in range(0, len(parts), 2):
        m = re.search(r'(?<![A-Za-z])[A-Za-z]″ ?$', parts[i])
        if m and i + 1 < len(parts) and re.match(o + r'(?:[=≈(<>]|&[lg]t;)', parts[i + 1]):
            parts[i], parts[i + 1] = parts[i][:m.start()], o + m[0] + parts[i + 1][len(o):]
        parts[i] = re.sub(r'(?<![A-Za-z])[A-Za-z]″(?:\([\w.]+\))?', lambda m: o + m[0] + c, parts[i])
    return ''.join(parts)


def isolate(v):
    """the same for the question files, where the marks are characters"""
    if isinstance(v, str):
        v = primes(word_sums(v, '\u2066', '\u2069', '\u2066\u2069'), '\u2066', '\u2069')
        return ''.join(p if i % 2 else re.sub(BARE, lambda m: f'\u2066{m[0]}\u2069', p) for i, p in enumerate(re.split(r'(\u2066[^\u2069]*\u2069)', v)))
    return {k: isolate(x) for k, x in v.items()} if isinstance(v, dict) else [isolate(x) for x in v] if isinstance(v, list) else v


def join_formula_ops(s):
    """∇ and ∮ belong inside the left-to-right formula. An older isolate left them outside, so the equation broke in two."""
    s = re.sub(r'</bdi>(\s*[∇∮]\s*)<bdi dir="ltr">', r'\1', s)
    s = re.sub(r'</bdi>(\s*(?:−)?∮[A-Za-z0-9Α-ω·().+\-−/= ]*?)(?= |<|$)', r'\1</bdi>', s)
    s = re.sub(r'([∇∮])\s*<bdi dir="ltr">', r'<bdi dir="ltr">\1', s)

    def wrap(m):
        before = s[:m.start()]
        if before.rfind('<bdi') > before.rfind('</bdi>'):
            return m[0]
        if before.rfind('crs-eqtext') > before.rfind('</p>'):
            return m[0]
        return f'<bdi dir="ltr">{m[0]}</bdi>'
    s = re.sub(r'∇φ|(?:−)?∮[A-Za-z0-9Α-ω·().+\-−/= ]*', wrap, s)
    sym = r'[A-Za-zΑ-ωℓ]+'
    rhs = r'[A-Za-zΑ-ωℓ0-9·/()+\-−]+'
    s = re.sub(rf'({sym})\s*<bdi dir="ltr">([=≈<>≤≥][^<]*)</bdi>', r'<bdi dir="ltr">\1 \2</bdi>', s)
    s = re.sub(rf'<bdi dir="ltr">([^<]*[=≈<>≤≥])</bdi>\s*({rhs})', r'<bdi dir="ltr">\1 \2</bdi>', s)
    s = re.sub(r'<bdi dir="ltr">([^<]*)</bdi> <bdi dir="ltr">([^<]*)</bdi>', r'<bdi dir="ltr">\1 \2</bdi>', s)
    return s


def finish(s, lang):
    s = B.sub_page(tplus.lazy_katex(s), B.pre) if hasattr(B, 'pre') else tplus.lazy_katex(s)
    s = B.regroup(B.sub_page(tplus.sub_html(s)))
    assert '\x04' not in s and '\x01' not in s
    s, k = re.subn(r'(<!-- CRSREL:END -->)</div>(<section class="sp-hub sp-stick crs-sources".*?</section>)', r'\1\2</div>', s, flags=re.S)
    assert k == 1
    if lang in RTL:   # "√W" and "ratio = 2 × 3" between right-to-left words: the root sign stays before its letter, the = beside the word
        s = join_formula_ops(s)
        a = s.index('<main'); b = s.index('id="sources"')
        parts = re.split(r'(<(?:script|style|template|svg|bdi|p class="crs-eqtext")\b.*?</(?:script|style|template|svg|bdi|p)>|<[^>]*>)', s[a:b], flags=re.S)
        x = ''.join(p if i % 2 else re.sub(BARE, lambda m: f'<bdi dir="ltr">{m[0]}</bdi>', p) for i, p in enumerate(parts))
        x = re.sub(r'(>√\w+)</bdi>(<sub>[^<]*</sub>)', r'\1\2</bdi>', x)
        x = re.sub(r'(?<=\d)</bdi>([″′])', r'\1</bdi>', x)   # 11.6″: the arcsecond sign stays with its number
        x = re.sub(r'(?<=[\u0590-\u06ff]) <bdi dir="ltr">([=≈]) ', r' \1 <bdi dir="ltr">', x)
        x = re.sub(r'(?<=\d)\.</bdi>(?= \()', '</bdi>.', x)   # "γ = 1.4. (…": the full stop belongs to the sentence
        s = s[:a] + primes(word_sums(x, '<bdi dir="ltr">', '</bdi>', '<>'), '<bdi dir="ltr">', '</bdi>') + s[b:]
    else:   # 99,600 reads as a decimal on a page that writes 0.0216: thousands get a space, as in the rest of the text
        a = s.index('<main'); b = s.index('id="sources"')
        parts = re.split(r'(<(?:script|style|template|p class="crs-eqtext"|svg)\b.*?</(?:script|style|template|p|svg)>|<[^>]*>)', s[a:b], flags=re.S)
        s = s[:a] + ''.join(p if i % 2 else re.sub(r'(?<=\d),(?=\d{3}(?!\d))', '&nbsp;', p) for i, p in enumerate(parts)) + s[b:]
    if lang == 'it':
        s = s.replace('Quiz di autoverifica', 'Quiz di autovalutazione')
    if lang == 'fr':
        s = re.sub(r'(<span class="crs-srcnote">[^<]*Licence): ', r'\1&nbsp;: ', s)
        s = s.replace('Pour approfondir dans le manuel:</strong>', 'Pour approfondir dans le manuel&nbsp;:</strong>')
    return s


DRAWN = read(DIR / 'drawn.txt')


def drawn(x, lang):
    """English words inside a drawn formula ("cost"), translated; its TeX source stays the one of the English file"""
    for en, t in DRAWN.items():
        en = en.replace(' ', '\u00a0')
        x = x.replace(f'<mtext>{en}</mtext>', f'<mtext>{t[lang]}</mtext>').replace(f'<span class="mord text"><span class="mord">{en}</span></span>', f'<span class="mord text"><span class="mord">{t[lang]}</span></span>')
    return x


def formulas_out(pages):
    """one formula file for the five pages, starting with the English file's own list; the English file stays as it is"""
    name = re.search(r'<meta name="crs-kx" content="/?([^"]+)"', EN_PAGE)[1]
    uniq = json.loads(W.rd(name))
    idx = {x: i for i, x in enumerate(uniq)}
    n_en, out = len(uniq), {}
    rx = re.compile(r'<template class="crs-kx">(.*?)</template>', re.S)
    for lang, s in pages.items():
        s = rx.sub(lambda m: f'<template class="crs-kx">{drawn(m[1], lang)}</template>', s)
        for x in rx.findall(s):
            if x not in idx:
                idx[x] = len(uniq); uniq.append(x)
        out[lang] = rx.sub(lambda m: f'<template class="crs-kx" data-kx="{idx[m[1]]}"></template>', s)
    f = name
    if len(uniq) > n_en:
        data = json.dumps(uniq, ensure_ascii=False, separators=(',', ':'))
        f = f'assets/courses/kx/{PAGE[:-5]}_i18n.{hashlib.sha1(data.encode()).hexdigest()[:10]}.json'
        for old in (ROOT / 'assets/courses/kx').glob(f'{PAGE[:-5]}_i18n.*.json'):
            old.unlink()
        (ROOT / f).write_text(data, encoding='utf-8')
    print(len(uniq), 'formulas,', len(uniq) - n_en, 'not in the English file ->', f)
    return {k: re.sub(r'<meta name="crs-kx"[^>]*>', '', s).replace('</head>', f'<meta name="crs-kx" content="../{f}"></head>', 1) for k, s in out.items()}


def main():
    global EN_PAGE
    EN_PAGE = W.rd(PAGE)
    L = lambda en: {'en': en, **{k: look(en, k) for k in LANGS}}  # noqa: E731
    W.UNIT_FILMS = {n: [(f, L(t)) for f, t in v] for n, v in getattr(B, 'UNIT_FILMS', {}).items()}
    W.TOOLKIT = {'id': B.TOOLKIT['id'], 'title': L(B.TOOLKIT['title']['en']), 'intro': L(B.TOOLKIT['intro']['en'])}
    W.film_entry = lambda lang, fid: note(B.film_entry('en', fid), lang)
    en_old = W.git(PAGE)
    en_new = B.sync(en_old)
    for n in UNITS if OWN_FILMS else ():   # the source entry of each film
        a = en_new.index(f'<section class="crs-unit" id="u{n}"')
        B.films(n, en_new[a:en_new.index('</section></details>', a)])
    PAN, pages, orders, banks = panels(), {}, {}, {}
    for lang in LANGS:
        pages[lang], orders[lang], banks[lang] = build(lang, PAN, en_old, en_new)
    if DRAFT:
        DIR.mkdir(exist_ok=True)
        for k, v in MISSING.items():
            (DIR / f'todo_{k}.txt').write_text('\n'.join(v) + '\n', encoding='utf-8')
            print(k, len(v), 'lines,', sum(map(len, v)), 'characters')
        return
    assert not MISSING, {k: (len(v), list(v)[:4]) for k, v in MISSING.items()}
    pages = {k: finish(s, k) for k, s in (getattr(B, 'overlay', lambda p: p)({k: B.render(s) for k, s in pages.items()})).items()}
    pages = formulas_out(pages)
    urls = lambda s: re.findall(r'<li id="src-\d+" class="crs-srcitem">.*?href="([^"]+)"', s)  # noqa: E731
    want = urls(EN_PAGE)
    for lang, s in pages.items():
        got = urls(s)
        assert got == want, (lang, len(got), len(want), [x for x in zip(got, want) if x[0] != x[1]][:2])
        (ROOT / lang / PAGE).write_text(s, encoding='utf-8')
        for n, d in banks[lang].items():
            d = isolate(d) if lang in RTL else d
            fr = Counter(re.sub(r'\W+', ' ', c['f'].lower()).strip() for c in d['cards'])
            assert max(fr.values()) == 1, (lang, n, fr.most_common(2))
            (ROOT / f'assets/courses/{B.CID}/u{n}.{lang}.json').write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        print(lang, len(got), 'sources, same order as in English;', len(banks[lang]), 'banks')
    if CID == 'aero1':   # coordinates, freestream symbols and lab quantities stay left-to-right
        import aero1_plus.rtl as A1RTL
        A1RTL.apply(ROOT)


if __name__ == '__main__':
    main()
