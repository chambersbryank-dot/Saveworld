#!/usr/bin/env python3
"""Pre-review checklist for a course page (owner rule, Dec 16 2026; Chief of Staff's list, Dec 17 2026), Calculus I as the model.
REPORT ONLY. Prints one line per checklist item: ✔ or a note, ready to paste with a "ready for review" message.

    python3 scripts/pre-review-check.py <Page.html> <data-course id> [--langs en] [--no-browser]

Items: styling vs Calc I at 390/820 px · course id in Calc I's courses.css and mobile-fix.css rules · ?v= versions match
Calc I · glossary table (letter headers and a row per term) · formulas render and banner formulas link · no underscore subscripts · quiz answer positions
spread · no duplicate flashcards · films, links and print · six languages and RTL. (Branch with green CI is read from GitHub.)
"""
import collections, glob, html, json, os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from glossary_dl import key as glossary_key  # noqa: E402

LANGS = ['en', 'fr', 'es', 'ar', 'it', 'he']
RTL = ('ar', 'he')
# Calc I rules a course is not meant to share: Calc I's own watermark image, and the Arabic/Hebrew banner-direction rule
# that stays on Calc I until the owner checks it (#766).
CALC1_ONLY = [r'main::after', r'a\.sp-stick-link>span\[data-eq\]']


def P(lang, page):
    return page if lang == 'en' else f'{lang}/{page}'


def read(p):
    return open(p, encoding='utf8').read()


def vers(s):
    return dict(re.findall(r'/((?:courses|mobile-fix|course-ux|print-unit|check)\.(?:css|js))\?v=([\w.-]+)', s))


def visible(s):
    s = re.sub(r'<(script|style|template|svg|code|pre)\b.*?</\1>', ' ', s, flags=re.S)
    s = re.sub(r'<[^>]+>', ' ', s)
    return html.unescape(s)


def main():
    a = sys.argv[1:]
    page, cid = a[0], a[1]
    langs = a[a.index('--langs') + 1].split(',') if '--langs' in a else LANGS
    out = []

    def item(name, notes):
        out.append(f'{"✔" if not notes else "✗"} {name}' + ('' if not notes else ': ' + '; '.join(notes)))

    # course id lists
    notes = []
    for css in ('assets/courses.css', 'assets/mobile-fix.css'):
        rules = [m.group(1) for m in re.finditer(r'([^{}]+)\{[^{}]*\}', re.sub(r'/\*.*?\*/', '', read(css), flags=re.S))]
        c1 = [r for r in rules if 'calc1' in r and not any(re.search(x, r) for x in CALC1_ONLY)]
        miss = [r.strip()[:90] for r in c1 if not re.search(rf'\b{re.escape(cid)}\b', r)]
        notes += [f'{os.path.basename(css)}: missing from {len(miss)} of {len(c1)} Calc I rules (e.g. {miss[0]})'] if miss else []
        out_note = f'{os.path.basename(css)} {len(c1) - len(miss)}/{len(c1)}'
        notes_ok = out_note
    item(f'Course-id lists: "{cid}" in every Calc I rule of courses.css and mobile-fix.css (Calc I\'s own watermark and its RTL banner rule left out)', notes)

    # a course's own regression check, if it has one (planted errors included)
    own = f'scripts/courses/{cid}_plus/marks.py'
    if os.path.exists(own):
        r = subprocess.run([sys.executable, own, '--check'], capture_output=True, text=True)
        item(f'{own} --check', [] if r.returncode == 0 else ((r.stdout + r.stderr).strip().splitlines() or ['failed'])[-1:])

    # versions
    notes = []
    for l in langs:
        v, c = vers(read(P(l, page))), vers(read(P(l, 'Calculus_I.html')))
        diff = [f'{k} {v.get(k)} vs {c[k]}' for k in c if v.get(k) != c[k]]
        if diff:
            notes.append(f'{l}: ' + ', '.join(diff))
    v = vers(read(P('en', page)))
    item('?v= versions match Calc I (' + ', '.join(f'{k} {x}' for k, x in sorted(v.items())) + ')', notes)

    # glossary
    notes = []; counts = {}
    for l in langs:
        s = read(P(l, page)); m = re.search(r'<section id="glossary"><dl class="crs-gl">(.*?)</dl>', s, re.S)
        if not m:
            notes.append(f'{l}: no glossary table'); continue
        terms = [html.unescape(re.sub('<[^>]+>', '', t)) for t in re.findall(r'<dt>(.*?)</dt>', m.group(1))]
        counts[l] = len(terms)
        dup = [t for t, n in collections.Counter(x.lower() for x in terms).items() if n > 1]
        if dup: notes.append(f'{l}: repeated terms {dup}')
        if not terms: notes.append(f'{l}: empty')
        # Dec 24 2026: a bare <dt>/<dd> list passed on English Thermodynamics; every term needs its row, under a letter header
        g = m.group(1)
        rows = len(re.findall(r'<div class="crs-gl-row"><dt>.*?</dt>\s*<dd>.*?</dd></div>', g, re.S)); ltrs = len(re.findall(r'<div class="crs-gl-ltr">[^<]+</div>', g))
        n_dt, need = len(re.findall(r'<dt\b', g)), len({glossary_key(t)[:1] for t in terms})
        if rows != n_dt: notes.append(f'{l}: {rows} .crs-gl-row wrappers for {n_dt} terms')
        if ltrs != need: notes.append(f'{l}: {ltrs} .crs-gl-ltr letter headers, {need} expected')
    if len(set(counts.values())) > 1: notes.append('term counts differ ' + str(counts))
    item(f'Glossary table (AERO 101 form, letter headers and a row per term, {counts.get("en", 0)} terms in en)', notes)

    # underscores
    notes = []
    for l in langs:
        s = read(P(l, page)); t = re.sub(r'(?:https?://|www\.)\S+', ' ', visible(s))
        hits = sorted(set(re.findall(r'[A-Za-zΑ-ω0-9)\]]_\{?[A-Za-z0-9]', t)))
        bank = ''.join(read(f) for f in glob.glob(f'assets/courses/{cid}/u*.{l}.json'))
        bhits = sorted(set(re.findall(r'(?<![/\w.-])[A-Za-zΑ-ω]_\{?[A-Za-z0-9]', re.sub(r'https?://\S+', '', bank))))
        if hits or bhits: notes.append(f'{l}: page {hits[:5]} banks {bhits[:5]}')
    item('No underscore subscripts (page text and quiz/flashcard banks)', notes)

    # quiz positions and duplicate cards
    qn, cn = [], []
    for l in langs:
        pos = collections.Counter(); fronts = collections.Counter(); nq = nc = 0
        files = sorted(glob.glob(f'assets/courses/{cid}/u*.{l}.json'))
        for f in files:
            d = json.load(open(f, encoding='utf8'))
            for q in d.get('quiz', []):
                if q.get('type') == 'mc' and 'ok' in q:
                    pos[q['ok']] += 1
                nq += 1
            for c in d.get('cards', []):
                fronts[re.sub(r'\s+', ' ', c['f']).strip().lower()] += 1; nc += 1
        if l == 'en':
            qline = f'{nq} questions, correct answer in positions 1–4: ' + ' / '.join(str(pos[i]) for i in range(4))
            cline = f'{nc} cards'
        if pos and (min(pos[i] for i in range(4)) < 0.15 * sum(pos.values())):
            qn.append(f'{l}: ' + '/'.join(str(pos[i]) for i in range(4)))
        dup = [f for f, n in fronts.items() if n > 1]
        if dup: cn.append(f'{l}: {dup[:4]}')
        if not files: qn.append(f'{l}: no banks'); cn.append(f'{l}: no banks')
    item(f'Quiz answer positions spread ({qline})', qn)
    item(f'No duplicate flashcards across all units ({cline} in en)', cn)

    # films, links, print
    notes = []
    for l in langs:
        s = read(P(l, page)); ids = set(re.findall(r'\bid="([^"]+)"', s))
        films = re.findall(r'<figure class="crs-film[^"]*"[^>]*data-id="([\w-]+)"', s)
        caps = re.findall(r'class="crs-cap-n">(?:Video|Vidéo|Vídeo|فيديو|סרטון|[^<]{0,12})\s*<bdi dir="ltr">([\d.]+)</bdi>', s)
        if len(caps) < len(films): notes.append(f'{l}: {len(films)} films, {len(caps)} numbered captions')
        for fid in films:
            if not os.path.exists(f'assets/courses/watch-meta/{fid}.json'): notes.append(f'{l}: no watch-meta for {fid}')
        src = s[s.find('id="sources"'):] if 'id="sources"' in s else ''
        nosrc = [f for f in films if f not in src]
        if nosrc: notes.append(f'{l}: films not in Sources {nosrc}')
        bad = sorted({h for h in re.findall(r'href="#([^"]+)"', s) if h not in ids and h != 'top'})
        if bad: notes.append(f'{l}: in-page links with no target {bad[:5]}')
        base = os.path.dirname(P(l, page))
        for u in re.findall(r'(?:href|src)="((?!https?:|mailto:|#|data:|//|javascript:)[^"]+)"', s):
            q = u.split('#')[0].split('?')[0]
            loc = q.lstrip('/') if q.startswith('/') else os.path.normpath(os.path.join(base, q))
            if q and not os.path.exists(loc):
                notes.append(f'{l}: missing local {u}')
        units = sorted(set(re.findall(r'<section class="crs-unit[^"]*"[^>]*id="(u\d+)"', s)) | set(re.findall(r'id="(u\d+)"', s)))
        pr = set(re.findall(r'crs-print-unit" data-unit="(u\d+)"', s))
        if set(units) - pr: notes.append(f'{l}: no Print this unit in {sorted(set(units) - pr)}')
        if l == 'en':
            nfilm, nunits = len(films), len(units)
    item(f'Films, links and print ({nfilm} films with numbered captions and Sources entries; in-page and local links resolve; Print this unit in all {nunits} units)', notes)

    # languages
    notes = []
    for l in LANGS:
        p = P(l, page)
        if not os.path.exists(p): notes.append(f'{l}: page missing'); continue
        s = read(p)
        d = re.search(r'<html[^>]*\bdir="(\w+)"', s); lang = re.search(r'<html[^>]*\blang="([\w-]+)"', s)
        if (l in RTL) != bool(d and d.group(1) == 'rtl'): notes.append(f'{l}: dir is {d.group(1) if d else "unset"}')
        if not lang or not lang.group(1).startswith(l): notes.append(f'{l}: lang="{lang.group(1) if lang else ""}"')
        if not glob.glob(f'assets/courses/{cid}/u*.{l}.json'): notes.append(f'{l}: no quiz/flashcard banks (translation pass not done)')
    item('Six languages and RTL (dir="rtl" on ar and he, lang set, banks in every language)', notes)

    if '--no-browser' not in a:
        browser(page, cid, langs, item)
    print('\n'.join(out))


def browser(page, cid, langs, item):
    import http.server, socketserver, threading, functools
    from playwright.sync_api import sync_playwright
    H = functools.partial(http.server.SimpleHTTPRequestHandler, directory='.')
    H.log_message = lambda *x: None
    srv = socketserver.TCPServer(('127.0.0.1', 0), H); port = srv.server_address[1]
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    SEL = ['body', '.crs h2', '.crs-fold > summary', '.crs-gl dt', '.crs-film figcaption', '.crs-print-unit', '.sp-stick-link']
    PROPS = ['fontFamily', 'fontSize', 'fontWeight', 'color', 'backgroundColor', 'borderRadius']
    style_n, kx_n, err_n = [], [], []; kx_tot = {}
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome')
        for l in langs:
            for w in (390, 820):
                got = {}
                for pg_name in (page, 'Calculus_I.html'):
                    pg = b.new_page(viewport={'width': w, 'height': 900}); errs = []
                    pg.on('pageerror', lambda e, errs=errs: errs.append(str(e)[:120]))
                    pg.goto(f'http://127.0.0.1:{port}/{P(l, pg_name)}', wait_until='load'); pg.wait_for_timeout(1200)
                    pg.evaluate('document.querySelectorAll("details").forEach(d=>d.open=true)'); pg.wait_for_timeout(1500)
                    got[pg_name] = pg.evaluate('''([sel, props]) => { const o = {}; for (const s of sel) { const e = document.querySelector(s);
                        if (!e) { o[s] = null; continue } const c = getComputedStyle(e); o[s] = props.map(p => c[p]).join(' | ') } return o }''', [SEL, PROPS])
                    sw = pg.evaluate('[document.documentElement.scrollWidth, document.documentElement.clientWidth]')
                    got[pg_name]['_sw'] = sw
                    if pg_name == page:
                        r = pg.evaluate('() => ({ kx: document.querySelectorAll(".katex").length, kerr: document.querySelectorAll(".katex-error").length })')
                        kx_tot[(l, w)] = r['kx']
                        if r['kerr'] or not r['kx']: kx_n.append(f'{l} {w}px: {r["kx"]} rendered, {r["kerr"]} errors')
                        if errs: err_n.append(f'{l} {w}px: {errs[0]}')
                    elif errs: pass
                    pg.close()
                cw, c1w = got[page].pop('_sw'), got['Calculus_I.html'].pop('_sw')
                if cw[0] > cw[1] and cw[0] > c1w[0]: err_n.append(f'{l} {w}px: page is {cw[0]} px wide on a {cw[1]} px screen (Calc I {c1w[0]})')
                diff = [s for s in SEL if got[page].get(s) and got['Calculus_I.html'].get(s) and got[page][s] != got['Calculus_I.html'][s]]
                if diff: style_n.append(f'{l} {w}px differs from Calc I on {diff}')
        b.close()
    srv.shutdown()
    en = kx_tot.get(('en', 390), 0)
    item(f'Styling vs Calc I at 390 and 820 px (body, headings, folds, glossary, films, print buttons, banner: same fonts, sizes, colors, radius)', style_n)
    item(f'Formulas render (KaTeX, {en} in en, no errors in any language or width)', kx_n)
    item('No script errors, and the page is no wider than the screen (or than Calc I) at 390 and 820 px', err_n)


if __name__ == '__main__':
    main()
