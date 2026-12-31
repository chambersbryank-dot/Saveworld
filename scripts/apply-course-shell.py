#!/usr/bin/env python3
"""Put a finished course page into the AERO 101 shell, in one language at a time.

Reads the course page already in the repo, keeps its units, labs, exams, formula sheet,
glossary and rubric, and rebuilds the shell around them the way Intro_to_Aerospace_Engineering.html
has it (same-language copy is the reference for every localized label).

    python3 scripts/apply-course-shell.py calc1            # all languages
    python3 scripts/apply-course-shell.py calc1 fr es      # some languages

Course text (title lines, prerequisites, For Teachers, textbook, formula sticks) lives in
scripts/course-shell-data.py. Pages written by this script are no longer produced by
scripts/build-courses.py (it skips them, like AERO 101 and AERO 410).
"""
import html
import os
import importlib.util
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC_REF = os.environ.get('SRC_REF', 'HEAD')  # git ref the pre-shell pages are read from
LANGS = ['en', 'fr', 'es', 'ar', 'it', 'he']
REF = 'Intro_to_Aerospace_Engineering.html'


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, ROOT / path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


DATA = _load('course_shell_data', 'scripts/course-shell-data.py')


def rd(lang, page):
    return (ROOT / (page if lang == 'en' else f'{lang}/{page}')).read_text(encoding='utf-8')


def wr(lang, page, text):
    (ROOT / (page if lang == 'en' else f'{lang}/{page}')).write_text(text, encoding='utf-8')


def block_end(s, start):
    name = re.compile(r'<([a-z0-9]+)\b').match(s, start).group(1)
    pat = re.compile(r'<(/?)' + name + r'\b[^>]*>')
    depth = 0
    for t in pat.finditer(s, start):
        if t.group(1) == '':
            depth += 1
        else:
            depth -= 1
            if depth == 0:
                return t.end()
    raise ValueError('unbalanced ' + name)


def top_blocks(s, a, b):
    out, i = [], a
    tag = re.compile(r'<!--.*?-->|<([a-z0-9]+)\b[^>]*>', re.S)
    while i < b:
        m = tag.search(s, i, b)
        if not m:
            break
        if m.group(0).startswith('<!--'):
            out.append((m.start(), m.end(), 'comment'))
            i = m.end()
            continue
        if m.group(1) in ('br', 'img', 'input', 'link', 'meta', 'hr'):
            i = m.end()
            continue
        e = block_end(s, m.start())
        out.append((m.start(), e, m.group(1)))
        i = e
    return out


def esc(s):
    return html.escape(s, quote=False)


def fold_blocks(s):
    """Top-level sp-fold blocks of the course container -> list of (heading text, html)."""
    i = s.find('<div class="crs" data-course')
    inner = s.find('>', i) + 1
    e = block_end(s, i)
    return i, inner, e, top_blocks(s, inner, e - 6)


def first_h2(seg):
    m = re.search(r'<h2[^>]*>(.*?)</h2>', seg, re.S)
    return re.sub(r'<[^>]+>', '', m.group(1)) if m else ''


def build(cid, lang):
    cfg = DATA.COURSES[cid]
    page = cfg['page']
    h = rd(lang, page)
    if 'class="crs-acts"' in h:
        # Already converted in the working tree: start again from the committed page.
        rel = page if lang == 'en' else f'{lang}/{page}'
        h = subprocess.check_output(['git', 'show', f'{SRC_REF}:{rel}'], cwd=ROOT).decode('utf-8')
        if 'class="crs-acts"' in h:
            raise SystemExit(f'{rel} is already in the shell at {SRC_REF}; nothing to convert')
    h0 = h
    ref = rd(lang, REF)
    L = lambda d: d[lang]

    # ---------- reference pieces (same language) ----------
    ref_nav = re.search(r'<nav class="crs-acts".*?</nav>', ref, re.S).group(0)
    ref_glance_label = re.search(r'<p class="crs-need" id="glance"><b>(.*?)</b>', ref).group(1)
    ref_teach = re.search(r'<!-- INSTRUCT:START -->.*?<!-- INSTRUCT:END -->', ref, re.S).group(0)
    ref_units_hub = re.search(r'<div id="units" class="crs-ocw-sec" tabindex="-1">(<div class="sp-hub sp-stick" data-stick="aero"><h2 class="crs-units-title".*?</div>)', ref, re.S).group(1).replace(' data-stick="aero"', '')
    ref_wk = re.search(r'<span class="crs-wk-lab">(.*?)&nbsp;', ref).group(1)
    ref_free = re.findall(r'<h3>([^<]*)</h3><ul class="crs-res">', ref[ref.find('id="u1"'):ref.find('id="u2"')])[-1]
    ref_credit = re.search(r'(\S+)\s*<bdi dir="ltr">NASA Glenn Research Center</bdi>', ref[ref.find('id="u1"'):ref.find('id="u2"')]).group(1)
    ref_folds = re.search(r'<style id="course-folds-css">.*?</style>', ref, re.S).group(0)
    ref_head_extra = ref[ref.index(ref_folds) + len(ref_folds):ref.index('</head>')]
    ref_css_v = re.search(r'assets/courses\.css\?v=([0-9a-z]+)', ref).group(1)
    ref_js_v = re.search(r'assets/courses\.js\?v=([0-9a-z]+)', ref).group(1)
    ref_rows_js = re.search(r'<script id="aero-rows-js">.*?</script>', ref, re.S).group(0)
    ref_license = re.search(r'<!-- LICENSE:START -->.*?<!-- LICENSE:END -->', ref, re.S).group(0)
    ref_license = re.sub(r'\s*<!-- OERPUB:START -->.*?<!-- OERPUB:END -->', '', ref_license, flags=re.S)
    ref_glance_style = re.search(r'<style id="aero101-glance">.*?</style>', ref, re.S).group(0)
    ref_book_lbl = re.search(r'<div class="crs-book"><h3>(.*?)</h3>', ref).group(1)
    ref_readings = re.search(r'<section id="readings">(.*?)</section>', ref, re.S).group(1)

    # ---------- head ----------
    cm = re.search(r'(<link rel="preload" as="style" href="(?:\.\./)?assets/courses\.css\?v=)[0-9a-z]+(" onload="this\.onload=null;this\.rel=\'stylesheet\'"><noscript class="crit-ns"><link rel="stylesheet" href="(?:\.\./)?assets/courses\.css\?v=)[0-9a-z]+("></noscript>)', h)
    if not cm:
        raise SystemExit(f'{lang}/{page}: courses.css link not found')
    h = h[:cm.start()] + cm.group(1) + ref_css_v + cm.group(2) + ref_css_v + cm.group(3) + h[cm.end():]
    if 'assets/mobile-fix.css' not in h:
        if ref_folds[:30] not in h:
            raise SystemExit(f'{lang}/{page}: folds style not found in head')
        fm = re.search(r'<style id="course-folds-css">.*?</style>', h, re.S)
        h = h[:fm.start()] + ref_folds + ref_head_extra + h[fm.end():]
    h = re.sub(r'(assets/courses\.js\?v=)[0-9a-z]+', r'\g<1>' + ref_js_v, h)

    mi = h.find('<main')
    head, body = h[:mi], h[mi:]

    # ---------- hero ----------
    hs = body.find('<section class="page-hero hero-learn" id="top">')
    hero = body[hs:block_end(body, hs)]
    desc = re.search(r'</h1>(<p>.*?</p>)', hero, re.S).group(1)
    review = re.search(r'<section class="crs-review".*?</section>', hero, re.S).group(0)
    t1, t2 = L(cfg['title'])
    new_hero = ('<section class="page-hero hero-learn" id="top"><div class="page-hero-content"><h1>'
                f'<span class="crs-t-line crs-t-line1">{t1}</span><span class="crs-t-line crs-t-line2">{t2}</span></h1>{desc}</div></section>')

    # ---------- container ----------
    ci, inner, ce, blocks = fold_blocks(body)
    seg = {}
    for s, e, n in blocks:
        txt = body[s:e]
        key = None
        if n == 'div' and 'class="crs-ocw-sec"' in txt[:60] and 'id="syllabus"' in txt[:80]:
            key = 'syllabus'
        elif n == 'div' and 'id="units"' in txt[:60]:
            key = 'units'
        elif n == 'div' and 'sp-fold' in txt[:30]:
            sec = re.search(r'<section[^>]*id="([^"]+)"', txt)
            key = sec.group(1) if sec else first_h2(txt)
        elif n == 'aside':
            key = 'related'
        elif n == 'section' and 'id="sources"' in txt[:120]:
            key = 'sources'   # a page that already has its Template+ content (Flight Dynamics & Controls)
        if n == 'div' and re.search(r'<details class="crs-fold" id="[a-z0-9]+-toolkit">', txt[:200]):
            key = 'toolkit'
        if key:
            seg[key] = txt
    # sections present in the old page; the ids are the same in every language
    need = ['outcomes', 'readings', 'units', 'related']
    for k in need:
        if k not in seg:
            raise SystemExit(f'{lang}/{page}: block {k} missing; found {sorted(seg)}')

    # prerequisites line
    glance = (f'<p class="crs-need" id="glance"><b>{ref_glance_label}</b> {L(cfg["prereq"])}</p>')

    # download menu
    exports = re.search(r'<!-- EXPORTS:START -->(.*?)<!-- EXPORTS:END -->', body, re.S).group(1)
    pdf = re.search(r'<a class="btn crs-btn" href="([^"]+\.pdf)" download', body)
    can = re.search(r'href="((?:\.\./)?exports/[^"]+\.imscc)"', exports)
    cls = re.search(r'href="((?:\.\./)?exports/[^"]+-classroom\.zip)"', exports)
    links = re.findall(r'<a href="[^"]*"[^>]*>.*?</a>', re.search(r'<span class="crs-dl-pop".*?</span>', ref_nav, re.S).group(0), re.S)
    if len(links) != 4:
        raise SystemExit('reference download menu changed')
    def relink(a, href):
        return re.sub(r'href="[^"]*"', f'href="{href}"', a, count=1)
    menu = []
    if pdf:
        menu.append(relink(links[0], pdf.group(1)))
    if can:
        menu.append(relink(links[2], can.group(1)))
    if cls:
        menu.append(relink(links[3], cls.group(1)))
    nav = re.sub(r'(<span class="crs-dl-pop"[^>]*>).*?(</span></span></nav>)', lambda m: m.group(1) + ''.join(menu) + m.group(2), ref_nav, flags=re.S)

    # teachers
    teach_p1 = L(cfg['teachers'])
    teach = re.sub(r'(<section class="crs-card" id="teachers"[^>]*><span id="instructors"></span><p>).*?(</p><p>)', lambda m: m.group(1) + teach_p1 + m.group(2), ref_teach, count=1, flags=re.S)

    # outcomes
    oc = seg['outcomes']
    rows = re.findall(r'<tr><td>(.*?)</td><td>(.*?)</td><td>(.*?)</td></tr>', oc, re.S)
    if not rows:
        raise SystemExit('outcomes table not found')
    note = rows[0][2]
    th = re.findall(r'<th scope="col">(.*?)</th>', oc)
    new_rows = ''.join(f'<tr><td>{o}</td><td>{re.split(r"[:：]", t, maxsplit=1)[0].strip()}</td></tr>' for o, t, _ in rows)
    outcomes = ('<div class="sp-fold sp-hub sp-stick"><details class="crs-fold"><summary class="btn"><h2>' + first_h2(oc) + '</h2></summary><section id="outcomes"><p>' + note + '</p><div class="crs-tw"><table class="crs-tbl"><thead><tr><th scope="col">' + th[0] + '</th><th scope="col">' + th[1] + '</th></tr></thead><tbody>' + new_rows + '</tbody></table></div></section></details><p class="sol-top"><a class="sol-top-a" href="#top">Back to top</a></p></div>')
    back_top = re.search(r'<p class="sol-top">.*?</p>', ref).group(0)
    outcomes = outcomes.replace('<p class="sol-top"><a class="sol-top-a" href="#top">Back to top</a></p>', back_top)

    # readings: one textbook paragraph, then the standard line
    closing = re.search(r'<section id="readings"><p>(.*?)</p>', seg['readings'], re.S).group(1)
    book_lbl = cfg['book_lbl'][lang] if 'book_lbl' in cfg else ref_book_lbl   # courses without one textbook name their own label
    lic_w = re.search(r'\. ([^<:：]+[:：]) <a href="https://creativecommons[^>]*license"', ref_readings).group(1)
    free_w = re.search(r'</a>\. ([^<]*)</p><p>', ref_readings).group(1)
    book = cfg['book'](lang, lic_w, free_w)
    readings = ('<div class="sp-fold sp-hub sp-stick"><details class="crs-fold"><summary class="btn"><h2>' + first_h2(seg['readings']) + '</h2></summary><section id="readings"><div class="crs-book"><h3>' + book_lbl + '</h3>' + book + '</div><p>' + closing + '</p></section></details>' + back_top + '</div>')

    # units
    units_html = seg['units']
    uhead = units_html
    unit_starts = [m.start() for m in re.finditer(r'<div class="sp-fold sp-hub sp-stick"(?: data-stick="[a-z0-9]+")?><details class="crs-fold"><summary class="btn"><h2 id="u\d+-h">', units_html)]
    units_inner_end = units_html.rfind('</div>')
    new_units = []
    tools = cfg.get('tools', {})
    tool_items = {}
    if 'ptable' in seg:
        for li in re.findall(r'<li>.*?</li>', seg['ptable'], re.S):
            tool_items[li] = li
    for n, st in enumerate(unit_starts):
        en = block_end(units_html, st)
        u = units_html[st:en]
        uid = re.search(r'id="(u\d+)-h"', u).group(1)
        title = re.search(r'<h2 id="u\d+-h">(.*?)</h2>', u).group(1)
        kick = re.search(r'<p class="crs-kicker">(.*?)</p>', u).group(1)
        kword, _, wk = kick.partition(' · ')
        weeks = re.search(r'\d+(?:\s*[–-]\s*\d+)?', wk).group(0).replace(' ', '')
        lead = re.search(r'<p class="crs-lead">(.*?)</p>', u, re.S).group(1)
        sec_open = re.search(r'<section class="crs-unit"[^>]*>', u).group(0)
        sec_body = u[u.find(sec_open) + len(sec_open):u.rfind('</section>')]
        sec_body = sec_body.replace(f'<p class="crs-kicker">{kick}</p>', f'<p class="crs-kicker">{kword}</p>', 1)
        sec_body = re.sub(r'<p class="crs-lead">.*?</p>', '', sec_body, count=1, flags=re.S)
        sec_body = re.sub(r'<p class="crs-done">.*?</p>', '', sec_body, flags=re.S)
        # resources: move after the Classroom slot, rename, add credit
        rm = re.search(r'<h3>([^<]*)</h3><ul class="crs-res">(.*?)</ul>', sec_body, re.S)
        gm = re.search(r'<div class="gc-slot".*?</div>', sec_body, re.S)
        if rm:
            sec_body = sec_body.replace(rm.group(0), '')
            items = rm.group(2)
            for pat, uidx in tools.items():
                if uidx == uid:
                    for li in tool_items:
                        href = re.search(r'href="([^"]+)"', li).group(1)
                        if pat in li and ('href="' + href + '"') not in items:
                            items += li
            items = DATA.add_credits(items, ref_credit)
            res = f'<h3>{ref_free}</h3><ul class="crs-res">{items}</ul>'
            if gm:
                sec_body = sec_body.replace(gm.group(0), gm.group(0) + res)
            else:
                sec_body += res
        new_units.append(
            '<div class="sp-fold sp-hub"><details class="crs-fold crs-urow"><summary class="crs-urow-sum" aria-expanded="false">'
            f'<div class="sp-hub sp-stick"><h2 id="{uid}-h"><span class="btn crs-ubtn"><span class="crs-wk-lab">{ref_wk}&nbsp;<bdi dir="ltr">{weeks}</bdi>:</span> {title}</span></h2></div>'
            f'<span class="crs-umeta">{lead}</span></summary>'
            + sec_open + sec_body + '</section></details>' + back_top + '</div>')
    units = ('<span id="progress"></span><!-- OCW-U:START --><div id="units" class="crs-ocw-sec" tabindex="-1">' + ref_units_hub + ''.join(new_units) + '</div><!-- OCW-U:END -->')

    # the rest of the page, kept as is
    tail_keys = [k for k in ('lab', 'exam', 'formulas', 'glossary', 'rubric') if k in seg]
    tail = ''
    for k in tail_keys:
        t = seg[k]
        t = re.sub(r'<p class="crs-done">.*?</p>', '', t, flags=re.S)
        tail += t.replace('<div class="sp-fold sp-hub sp-stick">', '<div class="sp-fold sp-hub sp-stick">', 1)
    related = seg['related'].replace('class="sp-hub sp-stick crs-related"', 'class="sp-hub sp-stick crs-related"').replace('data-pagefind-ignore>', 'data-pagefind-ignore>') if 'data-stick' not in seg['related'] else seg['related']

    crs_open = body[ci:inner]
    crs = (crs_open + ref_glance_style + glance
           + '<!-- OCW:START --><!-- OCW:END --><!-- FOLDS:BAR -->' + nav
           + '<!-- OCW-SYL:START --><div id="syllabus" class="crs-ocw-sec" tabindex="-1"><span id="about"></span>' + teach
           + '<!-- EXPORTS:START --><!-- EXPORTS:END --><span id="start"></span></div><!-- OCW-SYL:END -->'
           + '<span id="schedule"></span>' + outcomes + readings + units + tail
           + '<!-- CRSREL:START -->' + related + '<!-- CRSREL:END --></div>')

    for k in ('toolkit', 'how-to-solve', 'sources'):   # Template+ blocks stay where Calculus I has them
        if k in seg:
            at = {'toolkit': '<!-- OCW:START --><!-- OCW:END -->', 'how-to-solve': '<span id="progress"></span>', 'sources': '<!-- CRSREL:START -->'}[k]
            assert crs.count(at) == 1, (k, at)
            crs = crs.replace(at, (seg[k] + at))

    # sticks
    sticks = DATA.sticks_html(cid, lang, page)

    main_open = '<main id="main">'
    after_crs = body[ce:]
    # bottom credits + license + scripts
    after_crs = re.sub(r'<p class="wh-photo-credit".*?</p>', '<div class="crs-bottom-credits">' + review + '</div>', after_crs, count=1, flags=re.S)
    if 'crs-bottom-credits' not in after_crs:
        raise SystemExit('photo credit paragraph not found')
    after_crs = re.sub(r'<!-- LICENSE:START -->.*?<!-- LICENSE:END -->', lambda m: ref_license, after_crs, count=1, flags=re.S)
    jm = re.search(r'<script src="(?:\.\./)?assets/courses\.js\?v=[0-9a-z]+" defer></script>', after_crs)
    if 'aero-rows-js' not in after_crs:
        after_crs = after_crs[:jm.end()] + ref_rows_js + after_crs[jm.end():]

    out = head + main_open + sticks + new_hero + crs + after_crs
    # nothing that teaches may get lost: quizzes, worked examples and maths must all still be there
    for k in ('class="crs-quiz', 'crs-nojs', 'class="crs-unit"', 'class="crs-fc'):
        if h0.count(k) > out.count(k):
            raise SystemExit(f'{lang}/{page}: {k} count dropped from {h0.count(k)} to {out.count(k)}')
    # sticks wrapper in old body sat before the hero; drop whatever the old page had there
    return out


def main():
    argv = sys.argv[1:]
    if not argv:
        raise SystemExit(__doc__)
    cid = argv[0]
    langs = argv[1:] or LANGS
    cfg = DATA.COURSES[cid]
    for lang in langs:
        text = build(cid, lang)
        wr(lang, cfg['page'], text)
        print('wrote', lang, cfg['page'], len(text))


if __name__ == '__main__':
    main()

