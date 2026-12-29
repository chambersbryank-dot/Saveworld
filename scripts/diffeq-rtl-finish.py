#!/usr/bin/env python3
"""Differential Equations, Arabic and Hebrew (Dec 19 2026): finishing steps after the Template+ build.

    TPLUS_LANGS="ar he" NODE_PATH=... python3 scripts/tplus.py diffeq
    NODE_PATH=... python3 scripts/diffeq-rtl-finish.py

tplus.py builds ar/he from the 4e470856 base pages plus scripts/courses/diffeq_plus (strings in i18n.json). A few
site-wide passes ran on the live pages after that base, so this script brings the two RTL pages level with
ar/he Calculus_I.html and the English page:

1. KaTeX cache. tplus.externalize writes one shared kx file and deletes the others, including the English cache
   that only the English page uses. The English file is restored unchanged. The site's vendored KaTeX CSS uses the
   0.18 class names (katex-base, katex-strut, katex-sizing); the build machine's KaTeX 0.16 emits base/strut/sizing,
   so those class tokens are renamed (checked: this reproduces the English cache byte for byte). Formula 12 (the
   mass-balance law) has prose inside \\text, so Arabic and Hebrew each get their own cache
   (assets/courses/kx/Differential_Equations.<first 10 hex of SHA-1 of the file>.json) with that one formula
   localized, and the plain-text line under it is localized too. KaTeX strict mode rejects non-Latin text, so that
   formula is rendered with strict: "ignore".
2. Top navigation: copied from <lang>/Calculus_I.html (Future Programs menu row, Dec 18), page links renamed.
3. Keywords tag: rebuilt from the page's own title and unit titles (scripts/course-keywords.py, Dec 17).
4. Print labels follow the page's own headings (owner rule from the Statics review, Dec 19: no mixed headings vs
   print config). The Calc I chrome these pages copy says "بطاقات المراجعة" (ar cards) and "בוחן עצמי" (he quiz) in its
   print config while its unit headings say "بطاقات تعليمية" and "בוחן לבדיקה עצמית"; here the print config uses the
   headings. (ar/he Calculus_I.html have the same mismatch; not changed here.)
5. Title formulas, and the marks in y″ and y′ (Dec 29 2026): scripts/courses/diffeq_plus/marks.py, on all six pages and the ar/he banks.
"""
import glob
import hashlib
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
PAGE = 'Differential_Equations.html'
STEM = PAGE[:-5]
LANGS = ['ar', 'he']
NODE_PATH = os.environ.get('NODE_PATH', '/opt/npm-tools/node_modules')
MAP = {'base': 'katex-base', 'strut': 'katex-strut', 'sizing': 'katex-sizing'}
RATE_TEX = r'\frac{dx}{dt}=(\text{rate in})-(\text{rate out})'
RATE = {  # formula 12 and its plain-text line
    'ar': (r'\frac{dx}{dt}=(\text{معدل الدخول})-(\text{معدل الخروج})', '(dx)/(dt)=(معدل الدخول)-(معدل الخروج)'),
    'he': (r'\frac{dx}{dt}=(\text{קצב כניסה})-(\text{קצב יציאה})', '(dx)/(dt)=(קצב כניסה)-(קצב יציאה)'),
}
RATE_TEXT = '(dx)/(dt)=(rate in)-(rate out)'
META = re.compile(r'<meta name="crs-kx" content="[^"]*">')


def kfix(s):
    return re.sub(r'class="([^"]*)"', lambda m: 'class="' + ' '.join(MAP.get(t, t) for t in m.group(1).split(' ')) + '"', s)


def render(tex):
    js = ("const k=require('katex');let s='';process.stdin.on('data',c=>s+=c).on('end',()=>{"
          "process.stdout.write(JSON.stringify(JSON.parse(s).map(t=>k.renderToString(t,{displayMode:true,"
          "output:'htmlAndMathml',throwOnError:true,strict:'ignore'}))))});")
    r = subprocess.run(['node', '-e', js], input=json.dumps([tex]), capture_output=True, text=True, check=True,
                       env=dict(os.environ, NODE_PATH=NODE_PATH))
    return kfix(json.loads(r.stdout)[0])


def main():
    en = open(PAGE, encoding='utf8').read()
    en_kx = re.search(r'<meta name="crs-kx" content="(assets/courses/kx/[^"]+)">', en).group(1)
    built = [p for p in glob.glob(f'assets/courses/kx/{STEM}.*.json') if p != en_kx]
    pages = {l: open(f'{l}/{PAGE}', encoding='utf8').read() for l in LANGS}
    refs = {re.search(r'<meta name="crs-kx" content="\.\./(assets/courses/kx/[^"]+)">', s).group(1) for s in pages.values()}
    if len(refs) == 2:   # each page already has its own translated formula file: only the English page was rebuilt
        print('ar and he were finished before; nothing to do for their formulas')
        return
    assert len(refs) == 1, refs
    src = refs.pop()
    if not os.path.exists(en_kx):
        subprocess.run(['git', 'checkout', 'HEAD', '--', en_kx], check=True)
    en_recs = json.load(open(en_kx, encoding='utf8'))
    recs = [kfix(r) for r in json.load(open(src, encoding='utf8'))]
    assert recs == [kfix(r) for r in en_recs], 'ar/he formulas differ from the English cache'
    i_rate = next(i for i, r in enumerate(recs) if 'application/x-tex">' + RATE_TEX.replace("'", '&#x27;') + '</annotation>' in r)
    for p in built:
        if p != en_kx:
            os.remove(p)
    for l in LANGS:
        s = pages[l]
        tex, text = RATE[l]
        loc = list(recs)
        loc[i_rate] = render(tex)
        data = json.dumps(loc, ensure_ascii=False, separators=(',', ':'))
        name = f'assets/courses/kx/{STEM}.{hashlib.sha1(data.encode()).hexdigest()[:10]}.json'
        with open(name, 'w', encoding='utf8') as f:
            f.write(data)
        s = META.sub(f'<meta name="crs-kx" content="../{name}">', s)
        assert s.count(RATE_TEXT) == 1
        s = s.replace(RATE_TEXT, text)
        # 2. top navigation from Calculus I
        c1 = open(f'{l}/Calculus_I.html', encoding='utf8').read()
        nav = re.search(r'<nav id="topnav">.*?</nav>', c1, re.S).group(0).replace('Calculus_I.html', PAGE)
        s = re.sub(r'<nav id="topnav">.*?</nav>', lambda m: nav, s, count=1, flags=re.S)
        open(f'{l}/{PAGE}', 'w', encoding='utf8').write(s)
        # 3. keywords from the page's own title and unit titles
        sys.path.insert(0, os.path.join(ROOT, 'scripts'))
        import importlib.util
        spec = importlib.util.spec_from_file_location('ckw', os.path.join(ROOT, 'scripts', 'course-keywords.py'))
        ckw = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(ckw)
        kw, _ = ckw.kw(STEM, l)
        s = open(f'{l}/{PAGE}', encoding='utf8').read()
        s = re.sub(r'<meta name="keywords" content="[^"]*">', f'<meta name="keywords" content="{kw}">', s, count=1)
        # 4. print labels = unit headings
        m = re.search(r'(<script type="application/json" id="crs-pu-i18n">)(.*?)(</script>)', s, re.S)
        cfg = json.loads(m.group(2))
        qh = set(re.findall(r'<h3>([^<]*)</h3><div class="crs-quizapp"', s))
        ch = set(re.findall(r'<h3>([^<]*)</h3><div class="crs-deck"', s))
        assert len(qh) == 1 and len(ch) == 1, (qh, ch)
        new = m.group(2)
        for key, head in (('quiz', qh.pop()), ('cards', ch.pop())):
            new = new.replace(json.dumps({key: cfg[key]}, ensure_ascii=False)[1:-1], json.dumps({key: head}, ensure_ascii=False)[1:-1])
        assert json.loads(new)['quiz'] in s and json.loads(new)['cards'] in s
        s = s[:m.start(2)] + new + s[m.end(2):]
        open(f'{l}/{PAGE}', 'w', encoding='utf8').write(s)
        print(l, 'kx', name, 'keywords', kw[:80], '…')


if __name__ == '__main__':
    main()
    subprocess.run([sys.executable, 'scripts/courses/diffeq_plus/marks.py'], check=True)
