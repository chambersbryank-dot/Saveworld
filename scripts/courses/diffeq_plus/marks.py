#!/usr/bin/env python3
"""Differential Equations: the title formulas, and ′ and ″ kept inside their formula on the Arabic and Hebrew pages.

    python3 scripts/courses/diffeq_plus/marks.py            write the pages and question banks (running it again changes nothing)
    python3 scripts/courses/diffeq_plus/marks.py --check    only look; planted errors must be found

1. The small formulas around the title were cut at a comma or lost their brackets ("y' = f(x", "1/s-a"). STICK holds the right ones.
2. "y″" stood outside the left-to-right part of its equation ("y″" then "+ 4y = 8"), so between right-to-left words the mark could land on
   the wrong side. The letter, its marks and the rest of the equation are now one left-to-right part.
scripts/diffeq-rtl-finish.py calls write() after each rebuild."""
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
PAGE = 'Differential_Equations.html'
LANGS = ('en', 'fr', 'es', 'ar', 'it', 'he')
STICK = {'u1': ("y' = f(x", 'y′ = f(x, y)'), 'u5': ('L{eᵃᵗ} = 1/s-a', 'L{eᵃᵗ} = 1/(s − a)')}
LINK = r'(<a class="sp-stick-link" href="#(u\d+)" aria-label=")([^"]*)("[^>]*><span aria-hidden="true" data-eq=")([^"]*)(")'
TERM = r'(?:ℒ\{)?(?:\d+|m )?[A-Za-z]{1,2}[″′]+(?:\([\w.]+\))?'   # y″, 2x″, m x″, y′(0), ℒ{y″
TAG = r'</?[A-Za-z][^>]*>'   # a real tag; "y < 4" in a question is not one
SKIP = r'<(?:script|style|template|svg|p class="crs-eqtext")(?![\w-]).*?</(?:script|style|template|svg|p)\b[^>]*>|' + TAG


def path(lang):
    return ROOT / (PAGE if lang == 'en' else f'{lang}/{PAGE}')


def stickers(s):
    def one(m):
        label, eq = html.unescape(m[3]), html.unescape(m[5])
        old, new = STICK.get(m[2], (None, None))
        if eq != old:
            return m[0]
        assert label.startswith(old), label
        return m[1] + html.escape(new + label[len(old):], quote=True) + m[4] + html.escape(new, quote=True) + m[6]
    return re.sub(LINK, one, s)


def join(x, o, c):
    """one text with left-to-right parts o…c, until a further pass changes nothing (y″ alone, then y″ | =y)"""
    while (y := join_once(x, o, c)) != x:
        x = y
    return x


def join_once(x, o, c):
    O, C = re.escape(o), re.escape(c)
    x = re.sub(rf'{C}([″′]+)( ?){O}', r'\1\2', x)                                   # L[y] = ay | ″ | + by′
    x = re.sub(rf'{C}([″′]+)', rf'\1{c}', x)
    x = re.sub(rf'(?<![A-Za-z0-9])({TERM})( ?){O}(?=[-+−=≈<>}})]|&[lg]t;)', rf'{o}\1\2', x)   # y″ | + 4y = 8
    x = re.sub(rf'([″′]){C}(=[-−+\w]+)', rf'\1\2{c}', x)                               # y″ | =y
    parts = re.split(rf'({O}.*?{C}|{SKIP})', x, flags=re.S)
    for i in range(0, len(parts), 2):                                                # y″ alone in a sentence
        parts[i] = re.sub(rf'(?<![A-Za-z0-9]){TERM}', lambda m: o + m[0] + c, parts[i])
    return ''.join(parts)


def join_page(s):
    a = s.index('<main')
    out, inside = [], s[a:]
    for i, p in enumerate(re.split(r'(<(?:script|style|template|svg)\b.*?</(?:script|style|template|svg)\b[^>]*>|<p class="crs-eqtext".*?</p>)', inside, flags=re.S | re.I)):
        out.append(p if i % 2 else join(p, '<bdi dir="ltr">', '</bdi>'))
    return s[:a] + ''.join(out)


def join_bank(v):
    if isinstance(v, str):
        return v if v.startswith('http') else join(v, '\u2066', '\u2069')
    return {k: join_bank(x) for k, x in v.items()} if isinstance(v, dict) else [join_bank(x) for x in v] if isinstance(v, list) else v


def write():
    for lang in LANGS:
        s = path(lang).read_text(encoding='utf-8')
        t = stickers(s)
        if lang in ('ar', 'he'):
            t = join_page(t)
            for f in sorted((ROOT / 'assets/courses/diffeq').glob(f'u*.{lang}.json')):
                old = f.read_text(encoding='utf-8')
                new = json.dumps(join_bank(json.loads(old)), ensure_ascii=False, separators=(',', ':')) + ('\n' if old.endswith('\n') else '')
                if new != old:
                    f.write_text(new, encoding='utf-8')
        if t != s:
            path(lang).write_text(t, encoding='utf-8')


# ---- the check reads what is published and uses none of the functions above -------------------------------------------------------------
def files():
    out = {f'page {lang}': path(lang).read_text(encoding='utf-8') for lang in LANGS}
    for lang in ('ar', 'he'):
        for f in sorted((ROOT / 'assets/courses/diffeq').glob(f'u*.{lang}.json')):
            out[f'bank {f.name}'] = f.read_text(encoding='utf-8')
    return out


def look(F):
    bad = []
    want = None
    for name, t in F.items():
        if name.startswith('page'):
            eqs = {}
            for label, unit, eq in [(html.unescape(m[2]), m[1], html.unescape(m[3])) for m in re.finditer(r'<a class="sp-stick-link" href="#(u\d+)" aria-label="([^"]*)"[^>]*><span aria-hidden="true" data-eq="([^"]*)"', t)]:
                eqs[unit] = eq
                if not re.match(re.escape(eq) + r'\s*[,،·]', label):
                    bad.append(f'{name}: title formula {eq} is read aloud as {label}')
                if any(eq.count(a) != eq.count(b) for a, b in ('()', '{}', '[]')) or "'" in eq:
                    bad.append(f'{name}: broken title formula {eq}')
            want = want or eqs
            if eqs != want or eqs.get('u5') != 'L{eᵃᵗ} = 1/(s − a)' or eqs.get('u1') != 'y′ = f(x, y)':
                bad.append(f'{name}: title formulas {eqs}')
        if name[-2:] in ('ar', 'he') or re.search(r'\.(ar|he)\.json$', name):
            if name.startswith('page'):
                t = re.sub(r'<(script|style|template|svg)\b.*?</\1\b[^>]*>|<p class="crs-eqtext".*?</p>', ' ', t[t.index('<main'):], flags=re.S | re.I)
                t = re.sub('<bdi[^>]*>', '\u2066', t).replace('</bdi>', '\u2069')
                t = re.sub(r'</?[A-Za-z][^>]*>', '', t)
            else:   # a question may hold a literal "<": only the tags the questions use are taken out
                t = re.sub(r'</?(?:sub|sup|b|i|em|strong)>', '', t)
            bad += [f'{name}: an equation cut after its marks: {m[0]}' for m in re.finditer('.{0,12}[″′]\u2069=\\w', t)]
            depth, run = 0, ''
            for i, ch in enumerate(t):
                run = (run + ch)[-30:]
                depth += (ch == '\u2066') - (ch == '\u2069')
                if ch in '″′' and depth < 1:
                    bad.append(f'{name}: a mark outside its formula: {run}')
                if depth < 0 or depth > 1:
                    bad.append(f'{name}: direction marks: {run}'); break
    return bad


def check():
    F = files()
    bad = look(F)
    P = {
        'the old Unit 1 title formula': ('page en', lambda t: t.replace('data-eq="y′ = f(x, y)"', 'data-eq="y&#x27; = f(x"')),
        'a title formula without brackets': ('page he', lambda t: t.replace('1/(s − a)', '1/s-a')),
        'a title formula read aloud wrongly': ('page ar', lambda t: t.replace('aria-label="y′ = f(x, y)', 'aria-label="y′ = f(x')),
        'a mark after its formula': ('page ar', lambda t: re.sub(r'″([^<]*)</bdi>', r'\1</bdi>″', t, count=1)),
        'a letter and mark before the formula': ('page he', lambda t: t.replace('<bdi dir="ltr">y″', 'y″<bdi dir="ltr">', 1)),
        'the same in a question': ('bank u3.ar.json', lambda t: re.sub('\u2066(\\w″)', '\\1\u2066', t, count=1)),
        'a lone y′ in a question': ('bank u3.he.json', lambda t: t.replace('"q":"', '"q":"y′ ', 1)),
        'a mark hidden behind a literal <': ('bank u5.ar.json', lambda t: t.replace('"q":"', '"q":"x < 4 y″ > 2 ', 1)),
        'an equation cut after its mark': ('bank u9.he.json', lambda t: t.replace('y″=y\u2069', 'y″\u2069=y')),
    }
    miss = []
    for k, (name, f) in P.items():
        if f(F[name]) == F[name] or len(look({**F, name: f(F[name])})) <= len(bad):   # nothing to damage there (the old text) also counts as missed
            miss.append(k)
    for b in bad:
        print(b)
    print(f'{len(bad)} problems on 6 pages and {len(F) - 6} question banks; {len(P) - len(miss)} of {len(P)} planted errors caught', miss or '')
    return not bad and not miss


if __name__ == '__main__':
    if '--check' not in sys.argv:
        write()
    sys.exit(not check())
