#!/usr/bin/env python3
"""Calculus I: insert "Additional Studies: Precalculus Toolkit" (update 1) in all six languages, add the
"Need a refresher?" link at the top of Unit 1, cite the OpenStax sections through the footnote system, and
renumber the Sources list in order of first citation. Idempotent (skips pages that already have it).
Content: scripts/courses/calc1_plus/toolkit.py; answer checks: scripts/calc1-toolkit-check.py.
"""
import html, importlib.util, json, os, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts' / 'courses'))
from calc1_plus.toolkit import PANELS, UI, LANGS  # noqa: E402
spec = importlib.util.spec_from_file_location('fn', ROOT / 'scripts' / 'calc1-footnotes.py')
FN = importlib.util.module_from_spec(spec); spec.loader.exec_module(FN)
NODE_PATH = os.environ.get('NODE_PATH', '/workspace/.sp-tools/node_modules')
RTL = {'ar', 'he'}
MATHRUN = re.compile(r'[A-Za-z0-9(\[|√−+](?:[A-Za-z0-9()\[\]|√−\-+=·/∘₀-₉²³⁵⁻ⁿ′.,≥≤≠<>∞⇒∪± ]*[A-Za-z0-9)\]|²³⁵ⁿ∞₀-₉])?')


def esc(t):
    return html.escape(t, quote=False)


def bdi(x):
    # short expressions never break across lines in right-to-left text
    cls = ' class="crs-nw"' if len(x) <= 24 else ''
    return f'<bdi dir="ltr"{cls}>{esc(x)}</bdi>'


def fill(lang, item, extra=()):
    """item = (math list, {lang: template}); returns HTML."""
    m, t = item
    tpl = t.get('*', t.get(lang))
    return render(lang, tpl, list(m) + list(extra))


def render(lang, tpl, m):
    s = tpl
    for i in range(len(m)):
        s = s.replace('{%d}' % i, chr(0xE000 + i))
    if lang in RTL:
        parts, pos = [], 0
        for r in MATHRUN.finditer(s):
            if not re.search(r'[A-Za-z0-9]', r.group(0)):
                continue
            parts.append(esc(s[pos:r.start()])); parts.append(bdi(r.group(0))); pos = r.end()
        parts.append(esc(s[pos:])); s = ''.join(parts)
    else:
        s = esc(s)
    for i, x in enumerate(m):
        rep = x if x.startswith('\x02') else (bdi(x) if lang in RTL else esc(x))
        s = s.replace(chr(0xE000 + i), rep.lstrip('\x02'))
    return s


def katex(texs):
    out = subprocess.run(['node', str(ROOT / 'scripts' / 'katex-render.cjs')], input=json.dumps(texs), capture_output=True,
                         text=True, env=dict(os.environ, NODE_PATH=NODE_PATH), check=True).stdout
    return json.loads(out)


KTX = dict(zip([p['tex'] for p in PANELS], katex([p['tex'] for p in PANELS])))


def page_labels(s):
    i = s.index('id="u1"'); u = s[i:i + 40000]
    h3 = re.findall(r'<h3>([^<]*)</h3>', u)
    lab = dict(worked=h3[5], prac=h3[7])
    lab['steps'] = re.search(r'<div class="crs-card crs-worked"><p class="crs-q">.*?<summary class="btn">([^<]*)</summary>', u).group(1)
    tr = u[u.index('crs-tryit'):]
    lab['hint'] = re.search(r'<summary class="btn">([^<]*)</summary>', tr).group(1)
    pr = u[u.index('<ol class="crs-prac">'):]
    lab['show'] = re.search(r'<summary class="btn">([^<]*)</summary>', pr).group(1)
    lab['ans'] = re.search(r'<p class="crs-ans"><strong>([^<]*)</strong>', u).group(1)
    lab['work'] = re.search(r'<h3>[^<]*</h3><p>([^<]*)</p><ol class="crs-prac">', u).group(1)
    lab['top'] = re.search(r'<p class="sol-top"><a class="sol-top-a" href="#top">([^<]*)</a></p>', s).group(1)
    lab['kicker'] = re.search(r'<p class="crs-kicker">([^<]*)</p>', u).group(0)
    return lab


def cite_tag(key):
    return f'<sup class="crs-cite"><a href="#src-{key}" id="ref-x" role="doc-noteref" aria-label="x">x</a></sup>'


def build(lang, s, keys):
    ui, lab = UI[lang], page_labels(s)
    intro = render(lang, ui['intro'], ['\x02' + cite_tag(keys['book'])])
    out = [f'<div class="sp-fold sp-hub sp-stick" data-stick="aero"><details class="crs-fold" id="precalc-toolkit"><summary class="btn">'
           f'<h2 id="precalc-toolkit-h">{esc(ui["title"])}</h2></summary><section class="crs-toolkit" aria-labelledby="precalc-toolkit-h">'
           f'<p>{intro}</p>']
    for p in PANELS:
        b = [f'<details class="crs-deeper crs-tk" id="{p["id"]}"><summary class="btn"><h3>{esc(p["title"][lang])}</h3></summary><div class="crs-tk-body">']
        b += [f'<p>{fill(lang, e)}</p>' for e in p['explain']]
        b.append(f'<h4>{esc(ui["key"])}</h4><figure class="crs-eq"><div class="crs-math">{KTX[p["tex"]]}</div><p class="crs-eqtext" dir="ltr">{esc(p["textx"])}</p></figure>')
        b.append(f'<h4>{lab["worked"]}</h4>')
        for n, e in enumerate(p['examples'], 1):
            steps = ''.join(f'<li>{fill(lang, st)}</li>' for st in e['steps'])
            b.append(f'<div class="crs-card crs-worked"><p class="crs-q"><strong>{esc(ui["ex"])} <bdi dir="ltr">{n}</bdi></strong> {fill(lang, e["q"])}</p>'
                     f'<details><summary class="btn">{lab["steps"]}</summary><ol>{steps}</ol>'
                     f'<p class="crs-ans"><strong>{lab["ans"]}</strong> {fill(lang, e["a"])}</p></details></div>')
        b.append(f'<h4>{lab["prac"]}</h4><p>{lab["work"]}</p><ol class="crs-prac">')
        for q in p['practice']:
            b.append(f'<li><p>{fill(lang, q["q"])}</p><details><summary class="btn">{lab["hint"]}</summary><p>{fill(lang, q["h"])}</p></details>'
                     f'<details><summary class="btn">{lab["show"]}</summary><p>{fill(lang, q["a"])}</p></details></li>')
        b.append('</ol>')
        m, t = p['mistake']
        wrong, right = t[lang]
        b.append(f'<ul class="crs-mis"><li><p><span class="crs-x">{esc(ui["mis"])}</span> {render(lang, wrong, m)}</p>'
                 f'<p><span class="crs-ok">{esc(ui["fix"])}</span> {render(lang, right, m)}</p></li></ul>')
        # Dec 9 (Bryan): no direct link to the book in the "Go deeper in the textbook" line. The section title is plain text,
        # followed by the clickable superscript; the numbered Sources entry keeps the OpenStax link. Update 2 follows this rule.
        b.append(f'<p class="crs-tk-deeper"><strong>{esc(ui["deeper"])}:</strong> '
                 f'<bdi dir="ltr">{esc(p["link"])}</bdi>{esc(ui["eng"])}.{cite_tag(keys[p["url"]])}</p>')
        b.append('</div></details>')
        out.append(''.join(b))
    out.append(f'</section></details><p class="sol-top"><a class="sol-top-a" href="#top">{lab["top"]}</a></p></div>')
    return ''.join(out), lab


LI = re.compile(r'<li id="src-([\w-]+)" class="crs-srcitem">(.*?) <span class="crs-backs">.*?</span></span></li>', re.S)
REF = re.compile(r'<sup class="crs-cite"><a href="#src-([\w-]+)" id="[^"]*" role="doc-noteref" aria-label="[^"]*">[^<]*</a></sup>')


def renumber(lang, s):
    tr = FN.T[lang]
    a, b = s.index('<ol class="crs-sources-list">'), s.index('</ol>', s.index('<ol class="crs-sources-list">'))
    bodies = {m.group(1): m.group(2) for m in LI.finditer(s[a:b])}
    body_txt = s[:a] + s[b:]
    order, cnt, num = [], {}, {}
    def sub(m):
        k = m.group(1)
        assert k in bodies, k
        if k not in num:
            order.append(k); num[k] = len(order)
        cnt[k] = cnt.get(k, 0) + 1
        n, c = num[k], cnt[k]
        rid = f'ref-{n}' if c == 1 else f'ref-{n}-{c}'
        return f'<sup class="crs-cite"><a href="#src-{n}" id="{rid}" role="doc-noteref" aria-label="{tr["src"].format(n=n)}">{n}</a></sup>'
    head = REF.sub(sub, s[:a]); tail = s[b:]
    assert not REF.search(tail.split('</section>', 1)[0])
    unused = set(bodies) - set(order)
    assert not unused, unused
    lis = []
    for k in order:
        n = num[k]
        # Dec 10 (Bryan): an entry cited more than once labels every back-link (↩¹ ↩² ...), each with its own aria-label.

        backs = [f'<a class="crs-back" href="#ref-{n}" role="doc-backlink" aria-label="{tr["back2"].format(k=1, n=n)}"><span aria-hidden="true">↩<sup>1</sup></span></a>'] if cnt[k] > 1 else [f'<a class="crs-back" href="#ref-{n}" role="doc-backlink" aria-label="{tr["back"].format(n=n)}"><span aria-hidden="true">↩</span></a>']
        for c in range(2, cnt[k] + 1):
            backs.append(f'<a class="crs-back" href="#ref-{n}-{c}" role="doc-backlink" aria-label="{tr["back2"].format(k=c, n=n)}"><span aria-hidden="true">↩<sup>{c}</sup></span></a>')
        lis.append(f'<li id="src-{n}" class="crs-srcitem">{bodies[k]} <span class="crs-backs">{" ".join(backs)}</span></span></li>')
    ol_open = '<ol class="crs-sources-list">'
    return head + ol_open + '\n' + '\n'.join(lis) + '\n' + tail, len(order), sum(cnt.values())


def transform(lang):
    p = ROOT / ('Calculus_I.html' if lang == 'en' else f'{lang}/Calculus_I.html')
    s = p.read_text(encoding='utf8')
    if 'id="precalc-toolkit"' in s:
        print(lang, 'already has the toolkit'); return
    a = s.index('<ol class="crs-sources-list">'); b = s.index('</ol>', a)
    bodies = {m.group(1): m.group(2) for m in LI.finditer(s[a:b])}
    def key_for(url, exact=True):
        for k, v in bodies.items():
            if f'href="{url}"' in v:
                return k
        return None
    keys = {'book': key_for(FN.BOOK_URL)}
    new_lis = []
    for pnl in PANELS:
        u = pnl['url']
        if u in keys: continue
        k = key_for(u)
        if not k:
            k = 'new-' + u.rsplit('/', 1)[1]
            title = FN.sentence_case(pnl['link'].split(', ', 1)[1])
            ent = FN.osx_entry(FN.T[lang], u, title, FN.OSX_CALC, 'Calculus Volume 1')
            assert ent.endswith('</span>')
            new_lis.append(f'<li id="src-{k}" class="crs-srcitem">{ent[:-7]} <span class="crs-backs"></span></span></li>')
        keys[u] = k
    assert keys['book'], 'book entry missing'
    sec, lab = build(lang, s, keys)
    anchor = re.search(r'<p class="crs-need" id="glance">.*?</p>', s).group(0)
    s = s.replace(anchor, anchor + sec, 1)
    ui = UI[lang]
    joiner = '' if lang == 'he' else ' '
    refresh = f'<p class="crs-refresh">{esc(ui["refresh"])}{joiner}<a href="#precalc-toolkit">{esc(ui["refresh_a"])}</a>.</p>'
    i = s.index('<section class="crs-unit" id="u1"'); k = s.index(lab['kicker'], i) + len(lab['kicker'])
    s = s[:k] + refresh + s[k:]
    if new_lis:
        e = s.index('</ol>', s.index('<ol class="crs-sources-list">'))
        s = s[:e] + '\n'.join(new_lis) + '\n' + s[e:]
    s, nsrc, ncit = renumber(lang, s)
    p.write_text(s, encoding='utf8')
    print(lang, 'sources', nsrc, 'citations', ncit)


if __name__ == '__main__':
    for lg in LANGS:
        transform(lg)
