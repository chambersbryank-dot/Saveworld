"""TOOLKIT-001: one source for the four general toolkit panels (logarithms, scaling, integrals for motion, heat).

The science lives in one place only: calc2_plus/toolkit.py (tk-explog), phys1_plus/toolkit.py (tk-prop, tk-antideriv) and chem1_plus/toolkit.py (tk-heat).
A course may add its own application, never change the general text. The applications are in extras.json: course page, panel, language.

  canon()            the four panels, as the source modules hold them
  with_extra(p, page)  a copy of a panel with the course's own paragraph added, for the course builders
  sync(html, page, lang)  a published page with the four panels brought to the source; everything around them stays byte for byte
"""
import copy
import html as H
import json
import re
import subprocess
import sys
from pathlib import Path

def L(x, lang):
    return x[lang] if isinstance(x, dict) else x


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
for _p in (str(ROOT / 'scripts'), str(ROOT / 'scripts' / 'courses')):
    if _p not in sys.path:
        sys.path.append(_p)
LANGS = ('en', 'fr', 'es', 'ar', 'it', 'he')
RTL = ('ar', 'he')
IDS = ('tk-explog', 'tk-prop', 'tk-antideriv', 'tk-heat')
SOURCE = {'tk-explog': 'calc2_plus/toolkit.py', 'tk-prop': 'phys1_plus/toolkit.py', 'tk-antideriv': 'phys1_plus/toolkit.py', 'tk-heat': 'chem1_plus/toolkit.py'}
OTHER = {('Calculus_II', 'tk-antideriv'), ('Calculus_III', 'tk-antideriv')}   # same id, another panel: the antiderivative table of Calculus II
AFTER = {'tk-explog': 1}   # the course's paragraph follows the first general one here; elsewhere it comes last
EXTRAS = json.loads((HERE / 'extras.json').read_text(encoding='utf-8'))


def canon():
    from calc2_plus.toolkit import PANELS as C2
    from chem1_plus.toolkit import PANELS as CH1
    from phys1_plus.toolkit import PANELS as P1
    src = {'calc2_plus/toolkit.py': C2, 'phys1_plus/toolkit.py': P1, 'chem1_plus/toolkit.py': CH1}
    return {i: next(p for p in src[SOURCE[i]] if p['id'] == i) for i in IDS}


def plain(x):
    x = re.sub(r'<sub>(.*?)</sub>', r'_\1', x)   # the builders write W_f and draw the small letter themselves
    return H.unescape(re.sub(r'<[^>]+>', '', x))


def with_extra(p, page):
    """for a course builder: the general panel, plus this course's own paragraph (all six languages; one that is not on a page yet is missing)"""
    p = copy.deepcopy(p)
    own = EXTRAS.get(page, {}).get(p['id'])
    if own:
        t = {k: plain(own.get(k, own['en'])) for k in LANGS}
        p['explain'].insert(AFTER.get(p['id'], len(p['explain'])), t)
    return p


# ---------------------------------------------------------------- the published panel
def span(s, pid):
    """start and end of one panel in a page"""
    m = re.search(r'<details class="crs-deeper crs-tk" id="%s">' % pid, s)
    if not m:
        return None
    d = 0
    for k in re.finditer(r'<(/?)details\b[^>]*>', s[m.start():]):
        d += -1 if k[1] else 1
        if d == 0:
            return m.start(), m.start() + k.end()
    raise ValueError(pid)


SLOT = re.compile(r'(<div class="crs-tk-body">)(?P<explain>.*?)(<h4>)|(<div class="crs-math">)(?P<math>.*?)(</div>)|(<p class="crs-eqtext" dir="ltr">)(?P<eq>.*?)(</p>)'
                  r'|(<p class="crs-q"><strong>.*?</strong> )(?P<exq>.*?)(</p>)|(<ol>)(?P<steps>.*?)(</ol>)|(<p class="crs-ans"><strong>.*?</strong> )(?P<exa>.*?)(</p>)'
                  r'|(<ol class="crs-prac">)(?P<prac>.*?)(</ol>)|(<span class="crs-x">.*?</span> )(?P<bad>.*?)(</p>)|(<span class="crs-ok">.*?</span> )(?P<good>.*?)(</p>)', re.S)
PRAC = re.compile(r'(<li><p>)(.*?)(</p><details><summary class="btn">.*?</summary><p>)(.*?)(</p></details><details><summary class="btn">.*?</summary><p>)(.*?)(</p></details></li>)', re.S)


def slots(x):
    """(name, start, end) of every piece of text in a panel, in page order"""
    out, ex = [], 0
    for m in SLOT.finditer(x):
        k = m.lastgroup if m.lastgroup else next(n for n, v in m.groupdict().items() if v is not None)
        a, b = m.span(k)
        if k == 'explain':
            out += [(f'explain{i}', a + p.start(1), a + p.end(1)) for i, p in enumerate(re.finditer(r'<p>(.*?)</p>', m[k], re.S))]
        elif k == 'prac':
            for i, p in enumerate(PRAC.finditer(m[k])):
                out += [(f'prac{i}.{j}', a + p.start(g), a + p.end(g)) for j, g in enumerate((2, 4, 6))]
        elif k == 'steps':
            out += [(f'step{ex}.{i}', a + p.start(1), a + p.end(1)) for i, p in enumerate(re.finditer(r'<li>(.*?)</li>', m[k], re.S))]
        else:
            ex += k == 'exq'
            out.append((k + str(ex) if k in ('exq', 'exa') else k, a, b))
    return out


def frame(x):
    """everything in a published panel that is not one of the slots: title, headings, buttons, "Common mistake:", the textbook line, the markup.
    The number of the textbook in the page's Sources list differs from page to page; it must be the same in all its places."""
    for name, a, b in reversed(slots(x)):
        x = x[:a] + '\x01' + ('explain' if name.startswith('explain') else name) + '\x02' + x[b:]
    x = re.sub('(<p>\x01explain\x02</p>)+', '<p>\x01explain\x02</p>', x)   # how many there are is checked with the slots
    return re.sub(r'<a href="#src-(\d+)" id="ref-\1((?:-\d+)?)" role="doc-noteref" aria-label="([^"\d]*)\1([^"\d]*)">(<bdi dir="ltr">)?\1(</bdi>)?</a>', r'<a SOURCE "\3#\4">\5#\6</a>', x)


def texts(p, own):
    """the same names, from the source panel; `own` is ready HTML and is marked as such"""
    t = {}
    ex = list(p['explain'])
    if own is not None:
        ex.insert(AFTER.get(p['id'], len(ex)), ('html', own))
    t.update({f'explain{i}': v for i, v in enumerate(ex)})
    t['eq'] = p['textx']
    for i, e in enumerate(p['examples'], 1):
        t[f'exq{i}'], t[f'exa{i}'] = e['q'], e['a']
        t.update({f'step{i}.{j}': v for j, v in enumerate(e['steps'])})
    for i, row in enumerate(p['practice']):
        t.update({f'prac{i}.{j}': v for j, v in enumerate(row)})
    t['bad'], t['good'] = p['mistake']
    return t


def style(x, lang):
    """how this page writes 9.81: with a point or with a comma (each course keeps its own habit)"""
    if lang not in ('fr', 'es', 'it'):
        return 'point'
    x = re.sub(r'<template.*?</template>|<p class="crs-eqtext".*?</p>|<ol>.*?</ol>|<p class="crs-ans">.*?</p>|<p class="crs-tk-deeper">.*', '', x, flags=re.S)
    x = re.sub(r'(Show answer|<p>)[^<A-Za-z]*[=×÷][^<]*</p>', '', x)   # a line that is only arithmetic is the same in every language
    return 'comma' if len(re.findall(r'\d,\d', x)) > len(re.findall(r'\d\.\d', x)) else 'point'


def render(v, lang, dec):
    """one piece of source text as the pages print it"""
    import tplus
    if isinstance(v, tuple):
        return v[1]
    x = v[lang] if isinstance(v, dict) else v
    if lang in ('fr', 'es', 'it') and dec == 'point':
        from thermo_plus.wrapup import num
        x = num(x, lang)
    if lang == 'fr':
        x = re.sub(r' (?=[:;?!»])', '\u00a0', x)
    x = H.escape(x, quote=False)
    x = tplus.bidi_html(f'<p>{x}</p>')[3:-4] if lang in RTL else x
    return re.sub(r'(?<![\w/^])([abxyt]) (&gt;|≠) (0)(?![\w.])', '\\1\u00a0\\2\u00a0\\3', x)   # "x > 0" stays on one line


def keep(x):
    """how many short conditions such as x > 0 are held on one line"""
    return len(re.findall('[abxyt](?:\u00a0|&nbsp;)(?:>|&gt;|≠)(?:\u00a0|&nbsp;)0', x))


def same(x, y):
    """is a published line the source line? The two pieces of HTML are compared as they stand, never decoded, so no sign can be lost: "<" is &lt; in both.
    Only two things may differ: where a left-to-right isolate starts and ends, and the kind of space. Small letters, signs, digits and marks may not."""
    raw = lambda t: re.sub(r'\s+', ' ', t.replace('<bdi dir="ltr">', '').replace('</bdi>', '').replace('&nbsp;', ' ').replace('\u00a0', ' ')).strip()  # noqa: E731
    return raw(x) == raw(y)


def norm(x):
    """what a reader sees of a piece of HTML, without its marks. Tags go first and signs are decoded afterwards: the other way round, "q &lt; 0</bdi>"
    turned into "q " and any other limit read the same (found by ChatGPT in 6ad86d8a). Plain source text must go through plain_norm."""
    x = re.sub(r'<sup>(?=[^<])', '^', x)   # a power is not a small letter: V<sup>e</sup> must not read like V<sub>e</sub>
    x = H.unescape(re.sub(r'</?[A-Za-z][^<>]*>', '', x))
    return re.sub(r'\s+', ' ', x.replace('\u00a0', ' ').replace('\u200f', '').replace('\u200e', '').replace('\u2066', '').replace('\u2069', '')).strip()


def plain_norm(x):
    """the same for source text that is not HTML, where < and > are signs"""
    return norm(H.escape(x, quote=False))


_KX = {}


def katex(tex):
    """what stands inside <div class="crs-math">: the drawn formula, parked in its template"""
    if tex not in _KX:
        r = subprocess.run(['node', 'scripts/katex-render.cjs'], input=json.dumps([tex]), capture_output=True, text=True, check=True, cwd=ROOT).stdout
        r = json.loads(r)[0]
        # KaTeX 0.18 renamed its classes (strut -> katex-strut), and the site's stylesheet has only the new names: a formula drawn by an older KaTeX
        # loses its layout on the page. The first version of this branch (ed9b0da2) had that fault in its four new formulas.
        css = (ROOT / 'assets/vendor/katex/katex.min.css').read_text(encoding='utf-8')
        assert '.katex-strut' in css and 'class="katex-strut"' in r and 'class="strut"' not in r, 'this KaTeX does not match assets/vendor/katex/katex.min.css: use the version in package.json (0.18.2)'
        _KX[tex] = '<template class="crs-kx">' + r + '</template>'
    return _KX[tex]


def inline(s):
    """the page with its drawn formulas back inside their templates (they live in one shared file)"""
    m = re.search(r'<meta name="crs-kx" content="(?:\.\./)?([^"]+)">', s)
    if not m:
        return s
    data = json.loads((ROOT / m[1]).read_text(encoding='utf-8'))
    return re.sub(r'<template class="crs-kx" data-kx="(\d+)"></template>', lambda k: f'<template class="crs-kx">{data[int(k[1])]}</template>', s)


def compare(s, page, lang, pid, src=None):
    """[(slot, on the page, in the source)] for each piece of one panel that differs. `s` must be inlined."""
    p = (src or canon())[pid]; a, b = span(s, pid); x = s[a:b]
    own = EXTRAS.get(page, {}).get(pid)
    if own and lang not in own:
        return [('extra', '', f'{page} has no {lang} text for {pid} in extras.json')]
    t, dec, seen, out = texts(p, own[lang] if own else None), style(x, lang), set(), []
    for name, u, v in slots(x):
        seen.add(name)
        if name == 'math':
            if x[u:v] != katex(p['tex']):
                out.append((name, 'another formula', p['tex']))
        elif name not in t:
            out.append((name, x[u:v], None))
        elif not same(x[u:v], r := render(t[name], lang, dec)) or keep(x[u:v]) != keep(r):
            out.append((name, x[u:v], r))
    return out + [(k, None, render(v, lang, dec)) for k, v in t.items() if k not in seen]


def sync(s, page, lang, src=None):
    """an inlined page with its panels as in the source; a line that already reads the same keeps its bytes"""
    src = src or canon()
    for pid in IDS:
        if (page, pid) in OTHER or not span(s, pid) or not compare(s, page, lang, pid, src):
            continue
        a, b = span(s, pid); x = s[a:b]; p = src[pid]
        own = EXTRAS.get(page, {}).get(pid)
        t, dec, sl = texts(p, own[lang] if own else None), style(x, lang), slots(x)
        have = {n for n, _, _ in sl if not n.startswith('explain')} - {'math'}
        assert have == {k for k in t if not k.startswith('explain')}, (page, lang, pid, have ^ {k for k in t if not k.startswith('explain')})
        for name, u, v in reversed(sl):
            if name == 'math':
                x = x[:u] + katex(p['tex']) + x[v:]
            elif not name.startswith('explain') and (not same(x[u:v], r := render(t[name], lang, dec)) or keep(x[u:v]) != keep(r)):
                x = x[:u] + r + x[v:]
        i = x.index('<div class="crs-tk-body">') + len('<div class="crs-tk-body">'); j = x.index('<h4>', i)
        x = x[:i] + ''.join(f'<p>{render(v, lang, dec)}</p>' for k, v in t.items() if k.startswith('explain')) + x[j:]
        s = s[:a] + x + s[b:]
    return s


def pages():
    """{page name: [languages]} of every page that holds one of the four panels, found by reading the pages, not from a list"""
    out = {}
    for lang in LANGS:
        for f in sorted((ROOT if lang == 'en' else ROOT / lang).glob('*.html')):
            s = f.read_text(encoding='utf-8')
            ids = [i for i in IDS if f'id="{i}"' in s and (f.stem, i) not in OTHER]
            if ids:
                out.setdefault(f.stem, {})[lang] = ids
    return out


def path(page, lang):
    return ROOT / (f'{page}.html' if lang == 'en' else f'{lang}/{page}.html')


def git(rev, p):
    r = subprocess.run(['git', 'show', f'{rev}:{p}'], cwd=ROOT, capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else None
