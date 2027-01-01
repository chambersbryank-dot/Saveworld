#!/usr/bin/env python3
"""Blocking SEO gate for Saving Planets pull requests.

Checks every public HTML page (en, fr, es, ar, it, he):

- one canonical URL on https://www.savingplanets.com/, self for indexable pages
- hreflang for every language that has the page, plus x-default, each target existing
  and reciprocal (the other page links back to this URL)
- html lang, and dir="rtl" on Arabic and Hebrew
- a non-empty title; key-page titles at most 65 characters (over 60 is a warning)
- a meta description of at most 155 characters on the homepage, About, Solutions
  and Teachers
- every application/ld+json block parses as JSON
- one site-wide solution count on those four pages, in all six languages

The count is the number of unique solution cards on Solutions.html (the same
directory build-stats.js treats as canonical), and it must match
assets/data/solutions.json site.solutions, taggedSolutions, and the solution pages.
The same catalog total is checked on every public page, so a stale 314 / 305 / 286
cannot ship. Each of the 11 topic hubs must keep a substantive introductory
overview. A page that still shows a draft / fact-checking-pending teacher-sheet
banner must carry noindex.

Course pages (scripts/courses/years.json) and teacher pages (Teachers.html,
Teacher_Guide.html, Lesson_Plan.html, Lesson_Builder.html) must carry their own
meta keywords. A course or teacher page fails when keywords are missing, when a
course page's keywords omit the course name, or when any keywords tag matches
another page's keywords (the Kids Planet Map shell leftover is the usual case).
World_Map.html is not in that course/teacher keyword check.

Every public page must carry at most one meta keywords tag. A second, older
keywords tag is an error.

Homepage hub teasers must not list the same solution twice. Each "additional N"
link and each domain "see all N" link must match the cards on Solutions.html.

Exit 1 on any error. Warnings are printed and do not fail the run.
Usage: python3 scripts/seo-ci-gate.py
"""
import glob
import html
import json
import os
import re
import sys
from collections import defaultdict

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
os.chdir(ROOT)

SITE = 'https://www.savingplanets.com/'
LANGS = ['en', 'fr', 'es', 'ar', 'it', 'he']
KEY = ('index.html', 'About.html', 'Solutions.html', 'Teachers.html')
TITLE_MAX = 65
TITLE_WARN = 60
DESC_MAX = 155
HUB_CARDS = {
    'ocean-card': 'ocean',
    'lakes-card': 'lakes',
    'rivers-card': 'rivers',
    'forests-card': 'forests',
    'space-card': 'space',
}
HUB_PAGE = {
    'ocean': 'Oceans.html',
    'lakes': 'Lakes.html',
    'rivers': 'Rivers.html',
    'forests': 'Deforestation.html',
    'space': 'Space.html',
}
TOPIC_HUBS = (
    'Earth_Observation.html', 'Deforestation.html', 'Lakes.html', 'Oceans.html',
    'Planetary_Defense.html', 'Polar.html', 'Rivers.html', 'Space.html',
    'Space_Disposal.html', 'Space_Weather.html', 'Upcoming_Launches.html',
)
DRAFT_BANNER = re.compile(
    r'<p class="ts-meta">[^<]*(?:\(draft\)|\(pilot draft\)|Review by a person: pending|'
    r'fact-checking pending|brouillon|borrador|bozza|مسودة|טיוטה)',
    re.I,
)
HUB_BLUF = re.compile(r'<p class="(?:hub-bluf|ul-bluf)">(.*?)</p>', re.S)
TEACHER_PAGES = (
    'Teachers.html', 'Teacher_Guide.html', 'Lesson_Plan.html', 'Lesson_Builder.html',
)
KW_TAG = re.compile(r'<meta\b[^>]*\bname=["\']keywords["\'][^>]*>', re.I)
KW_TAG_REV = re.compile(r'<meta\b[^>]*\bcontent=["\'][^"\']*["\'][^>]*\bname=["\']keywords["\'][^>]*>', re.I)
KW_CONTENT = re.compile(r'''content\s*=\s*(?:"([^"]*)"|'([^']*)')''', re.I)
TITLE_STOP = {
    'saving', 'planets', 'free', 'with', 'from', 'that', 'this', 'your', 'pour',
    'avec', 'dans', 'para', 'con', 'del', 'the', 'and', 'course',
}

LINK = re.compile(r'<link\b([^>]*)>', re.I)
META = re.compile(r'<meta\b([^>]*)>', re.I)
ATTR = re.compile(r'''([:\w-]+)\s*=\s*(?:"([^"]*)"|'([^']*)')''')
TITLE = re.compile(r'<title>(.*?)</title>', re.I | re.S)
JSONLD = re.compile(
    r'<script\b[^>]*type=["\']application/ld\+json["\'][^>]*>(.*?)</script>',
    re.I | re.S)
HTML_TAG = re.compile(r'<html\b([^>]*)>', re.I)
ROBOTS = re.compile(r'<meta\b[^>]*name=["\']robots["\'][^>]*>', re.I)
REFRESH = re.compile(r'http-equiv=["\']refresh["\']', re.I)
SOL_WORD = (
    r'(?:solutions?|soluciones?|soluzioni?|حلول|حلًا|حلاً|פתרונות|פתרון)'
)
# Digits, a short gap, then a solution word. "3 new solutions" is skipped below
# because the gap says "new". Grouped thousands ("43 314", "43.305") are excluded
# by the lookbehind.
CATALOG = re.compile(
    r'(?<![\d,.])(?<!\d )(?<!\d\u00a0)(?<!\d\u202f)'
    r'(\d{2,4})(?!\d)'
    r'((?:\s+\S+){0,5}?)'
    r'\s+' + SOL_WORD,
    re.I)
NEW_GAP = re.compile(
    r'(new|nouvelles?|nuevas?|nuova|nuove|plus|más|mais|autres|جديدة|חדשים)',
    re.I)
# Impact-strip labels that name the catalog start with the solution word or its adjective.
# "11 centros de soluciones" is the hub count, not the catalog.
IMP_HEAD = re.compile(
    r'^(?:real|sourced|vetted|solutions?|soluciones?|soluzioni?|حلول|حلًا|حلاً|פתרונות)',
    re.I)
TOTAL_PHRASE = re.compile(
    r'(?:the (\d{2,4})(?!\d) total|total de (\d{2,4})(?!\d)|totale di (\d{2,4})(?!\d)|'
    r'البالغ (\d{2,4})(?![\d.])|בסך של (\d{2,4})(?!\d))',
    re.I)
IMP = re.compile(
    r'class="imp-num">(\d{2,4})</span>\s*<span class="imp-label">([^<]*)')
SOLN = re.compile(r'class="sol-n">(\d{2,4})<')
REGION = re.compile(
    r'<(?:p class="dom-all"|a class="dom-chip"|!-- SOLMORE:START --)[^>]*>.*?'
    r'(?:</p>|</a>|<!-- SOLMORE:END -->)',
    re.I | re.S)


def attrs(tag):
    out = {}
    for m in ATTR.finditer(tag):
        out[m.group(1).lower()] = m.group(2) if m.group(2) is not None else m.group(3)
    return out


def lang_of(path):
    return path.split('/')[0] if '/' in path else 'en'


def url_of(lang, base):
    pre = '' if lang == 'en' else lang + '/'
    return SITE + pre + ('' if base == 'index.html' else base)


def path_of(lang, base):
    return base if lang == 'en' else f'{lang}/{base}'


def pages():
    found = []
    for lang in LANGS:
        folder = '.' if lang == 'en' else lang
        for name in sorted(os.listdir(folder)):
            if name.endswith('.html') and not re.match(r'(?:google|yandex_)[0-9a-f]+\.html$', name):
                found.append(name if lang == 'en' else f'{lang}/{name}')
    return found


def head_of(raw):
    i = raw.find('</head>')
    return raw if i < 0 else raw[:i]


def hub_urls(lang):
    """Solution-card URLs per hub id, from that language's Solutions directory."""
    path = path_of(lang, 'Solutions.html')
    raw = open(path, encoding='utf8').read()
    out = {}
    for m in re.finditer(r'<section\b([^>]*class="[^"]*sol-hub[^"]*"[^>]*)>(.*?)</section>', raw, re.S):
        a = attrs(m.group(1))
        hid = (a.get('id') or '').replace('hub-', '', 1)
        urls = re.findall(r'data-url="(?:\.\./)?([^"#]+)"', m.group(2))
        if hid:
            out[hid] = urls
    return out


def masked(raw):
    """Hide hub-chip, see-all and additional-link regions so their subset counts are not catalog totals."""
    return REGION.sub(lambda m: ' ' * len(m.group(0)), raw)


def course_pages():
    data = json.load(open('scripts/courses/years.json', encoding='utf8'))
    pages = []
    for year in data.get('years', []):
        pages.extend(year.get('pages') or [])
    return pages


def keyword_tags(head):
    found = []
    seen = set()
    for rx in (KW_TAG, KW_TAG_REV):
        for m in rx.finditer(head):
            if m.span() in seen:
                continue
            seen.add(m.span())
            found.append(m)
    found.sort(key=lambda m: m.start())
    return found


def keyword_values(head):
    found = []
    for m in keyword_tags(head):
        c = KW_CONTENT.search(m.group(0))
        found.append(html.unescape((c.group(1) if c and c.group(1) is not None else (c.group(2) if c else '')) or '').strip())
    return found


def title_tokens(title):
    core = re.sub(r'\s*[|·–—-]\s*Saving Planets\s*$', '', title or '', flags=re.I)
    core = re.sub(r'\([^)]*\)', ' ', core)
    toks = []
    for w in re.findall(r"[\w''’-]+", core, flags=re.U):
        wl = w.casefold()
        if len(wl) < 4 or wl in TITLE_STOP:
            continue
        toks.append(wl)
    return toks


def catalog_numbers(raw):
    text = masked(raw)
    found = []
    for m in CATALOG.finditer(text):
        after = text[m.end():m.end() + 24]
        if NEW_GAP.search(m.group(2) or '') or NEW_GAP.search(after):
            continue
        found.append(int(m.group(1)))
    for m in TOTAL_PHRASE.finditer(text):
        found.append(int(next(g for g in m.groups() if g)))
    for m in IMP.finditer(text):
        label = m.group(2).strip()
        # "11 solution hubs" counts hubs. The catalog label names solutions, not hubs.
        if IMP_HEAD.match(label) and not re.search(r'\bhubs?\b', label, re.I):
            found.append(int(m.group(1)))
    for m in SOLN.finditer(text):
        found.append(int(m.group(1)))
    return found


def add(errors, kind, msg):
    errors[kind].append(msg)


def main():
    errors = defaultdict(list)
    warnings = defaultdict(list)
    all_pages = pages()
    exists = set(all_pages)
    parsed = {p: open(p, encoding='utf8').read() for p in all_pages}

    for p, raw in parsed.items():
        lang = lang_of(p)
        base = os.path.basename(p)
        head = head_of(raw)
        U = url_of(lang, base)
        hm = HTML_TAG.search(raw[:800])
        if not hm:
            add(errors, 'html-tag', p)
        else:
            ha = attrs(hm.group(1))
            if ha.get('lang') != lang:
                add(errors, 'html-lang', f'{p} lang={ha.get("lang")}')
            rtl = ha.get('dir') == 'rtl'
            if (lang in ('ar', 'he')) != rtl:
                add(errors, 'html-dir', f'{p} dir={ha.get("dir")}')
        rob = ROBOTS.search(head)
        rc = (attrs(rob.group(0)).get('content', '') if rob else '').replace(' ', '').lower()
        stub = bool(REFRESH.search(head))
        noindex = 'noindex' in rc or stub
        cans = []
        alts = {}
        for m in LINK.finditer(head):
            a = attrs(m.group(1))
            rel = (a.get('rel') or '').lower().split()
            if 'canonical' in rel:
                cans.append(a.get('href', ''))
            if 'alternate' in rel and a.get('hreflang'):
                hl = a['hreflang']
                if hl in alts:
                    add(errors, 'hreflang', f'{p} duplicate {hl}')
                alts[hl] = a.get('href', '')
        if len(cans) != 1 or not cans[0].startswith(SITE):
            add(errors, 'canonical', f'{p} {cans or "missing"}')
        elif not noindex and cans[0] != U:
            add(errors, 'canonical', f'{p} {cans[0]} != {U}')
        elif noindex and not stub and cans and cans[0] != U:
            add(errors, 'canonical', f'{p} noindex canonical {cans[0]} != {U}')
        if not noindex:
            want = {l: url_of(l, base) for l in LANGS if path_of(l, base) in exists}
            if 'en' in [lang_of(path_of(l, base)) for l in want] or path_of('en', base) in exists:
                want_xd = url_of('en', base)
            else:
                want_xd = None
            have = {k: v for k, v in alts.items() if k != 'x-default'}
            if have != want:
                missing = sorted(set(want) - set(have))
                extra = sorted(set(have) - set(want))
                bad = sorted(k for k in want if k in have and have[k] != want[k])
                add(errors, 'hreflang', f'{p} missing={missing} extra={extra} bad={bad}')
            if want_xd and alts.get('x-default') != want_xd:
                add(errors, 'hreflang', f'{p} x-default {alts.get("x-default")} != {want_xd}')
            for hl, target in have.items():
                tp = path_of(hl, base)
                if tp not in parsed:
                    add(errors, 'hreflang', f'{p} {hl} -> {target} missing page')
                    continue
                back = {}
                for m in LINK.finditer(head_of(parsed[tp])):
                    a = attrs(m.group(1))
                    if 'alternate' in (a.get('rel') or '').lower().split() and a.get('hreflang'):
                        back[a['hreflang']] = a.get('href')
                if back.get(lang) != U:
                    add(errors, 'hreflang', f'{p} {tp} does not link back with hreflang={lang}')
        tm = TITLE.search(head)
        title = re.sub(r'\s+', ' ', html.unescape(tm.group(1))).strip() if tm else ''
        if not noindex and not title:
            add(errors, 'title', p + ' empty')
        elif base in KEY and title:
            if len(title) > TITLE_MAX:
                add(errors, 'title', f'{p} {len(title)} > {TITLE_MAX}: {title}')
            elif len(title) > TITLE_WARN:
                add(warnings, 'title', f'{p} {len(title)} > {TITLE_WARN}: {title}')
        desc = ''
        for m in META.finditer(head):
            a = attrs(m.group(1))
            if (a.get('name') or '').lower() == 'description':
                desc = html.unescape(a.get('content') or '')
                break
        if base in KEY and not noindex:
            if not desc.strip():
                add(errors, 'description', p + ' empty')
            elif len(desc) > DESC_MAX:
                add(errors, 'description', f'{p} {len(desc)} > {DESC_MAX}')
        for i, m in enumerate(JSONLD.finditer(raw), 1):
            blob = m.group(1).strip()
            try:
                json.loads(blob)
            except Exception as exc:
                add(errors, 'jsonld', f'{p} block {i}: {exc}')

    # Solution count: the Solutions directory, one card per published solution.
    hubs_en = hub_urls('en')
    directory = []
    for urls in hubs_en.values():
        directory.extend(urls)
    if len(directory) != len(set(directory)):
        dup = sorted({u for u in directory if directory.count(u) > 1})
        add(errors, 'solutions', f'Solutions.html repeats cards: {dup[:8]}')
    n = len(set(directory))
    data = json.load(open('assets/data/solutions.json', encoding='utf8'))
    site_n = data.get('site', {}).get('solutions')
    tagged = data.get('site', {}).get('taggedSolutions')
    typed = [p for p in data.get('pages', []) if p.get('type') == 'solution']
    if site_n != n:
        add(errors, 'solutions', f'solutions.json site.solutions {site_n} != directory {n}')
    if tagged != n:
        add(errors, 'solutions', f'solutions.json taggedSolutions {tagged} != directory {n}')
    if len(typed) != n:
        add(errors, 'solutions', f'solution pages {len(typed)} != directory {n}')
    for lang in LANGS:
        other = []
        for urls in hub_urls(lang).values():
            other.extend(urls)
        if set(other) != set(directory) or len(other) != n:
            add(errors, 'solutions', f'{lang} Solutions.html cards {len(set(other))} != {n}')

    for lang in LANGS:
        hubs = hub_urls(lang)
        for base in KEY:
            path = path_of(lang, base)
            if path not in parsed:
                add(errors, 'solutions', f'missing {path}')
                continue
            nums = catalog_numbers(parsed[path])
            bad = sorted({x for x in nums if x != n})
            if bad:
                add(errors, 'solutions', f'{path} catalog counts {bad} != {n}')
        for path, raw in parsed.items():
            if lang_of(path) != lang:
                continue
            if REFRESH.search(head_of(raw)):
                continue
            nums = catalog_numbers(raw)
            stale = sorted({x for x in nums if x in (246, 286, 305, 314) and x != n})
            if stale:
                add(errors, 'solutions', f'{path} stale catalog counts {stale} != {n}')
        for hub in TOPIC_HUBS:
            path = path_of(lang, hub)
            raw = parsed.get(path)
            if not raw:
                add(errors, 'hubs', f'missing {path}')
                continue
            m = HUB_BLUF.search(raw)
            text = re.sub(r'<[^>]+>', ' ', m.group(1) if m else '')
            text = re.sub(r'\s+', ' ', html.unescape(text)).strip()
            if len(text) < 80:
                add(errors, 'hubs', f'{path} intro {len(text)} chars')
        for path, raw in parsed.items():
            if lang_of(path) != lang:
                continue
            if DRAFT_BANNER.search(raw):
                rob = ROBOTS.search(head_of(raw))
                rc = (attrs(rob.group(0)).get('content', '') if rob else '').replace(' ', '').lower()
                if 'noindex' not in rc:
                    add(errors, 'drafts', f'{path} draft banner without noindex')
        home = path_of(lang, 'index.html')
        raw = parsed[home]
        seen = defaultdict(list)
        for cid, hub in HUB_CARDS.items():
            m = re.search(r'<article\b[^>]*id="' + cid + r'"[^>]*>.*?</article>', raw, re.S)
            if not m:
                add(errors, 'teasers', f'{home} missing {cid}')
                continue
            card = m.group(0)
            ul = re.search(r'<ul class="solution-list">(.*?)</ul>', card, re.S)
            hrefs = re.findall(r'<a href="(?:\.\./)?([^"#]+)"', ul.group(1) if ul else '')
            shown = [h for h in hrefs if h != HUB_PAGE[hub]]
            for h in shown:
                seen[h].append(cid)
            in_hub = [h for h in shown if h in set(hubs.get(hub, []))]
            expect = len(set(hubs.get(hub, [])) - set(in_hub))
            more = re.search(r'<!-- SOLMORE:START -->(.*?)<!-- SOLMORE:END -->', card, re.S)
            if not more:
                add(errors, 'teasers', f'{home} {cid} missing additional link')
            else:
                got = [int(x) for x in re.findall(r'\d+', more.group(1))]
                if not got or any(x != expect for x in got):
                    add(errors, 'teasers', f'{home} {cid} additional {got} != {expect}')
        dups = {h: v for h, v in seen.items() if len(v) > 1}
        if dups:
            add(errors, 'teasers', f'{home} duplicate teasers {dups}')
        for m in re.finditer(r'<section class="domain[^"]*"(.*?)</section>', raw, re.S):
            sec = m.group(0)
            chips = re.findall(r'class="dom-chip" href="[^"]*#hub-([^"]+)"[^>]*>[^<]*\((\d+)\)', sec)
            see = re.search(r'class="dom-all">.*?</p>', sec, re.S)
            see_n = int(re.search(r'\d+', re.sub(r'<[^>]+>', '', see.group(0))).group(0)) if see else None
            chip_sum = sum(int(num) for _, num in chips)
            if see_n != chip_sum:
                add(errors, 'teasers', f'{home} see-all {see_n} != chips {chip_sum}')
            for hid, num in chips:
                real = len(hubs.get(hid, []))
                if int(num) != real:
                    add(errors, 'teasers', f'{home} hub-{hid} chip {num} != {real} cards')

    # A page may carry only one meta keywords tag.
    for p, raw in parsed.items():
        nkw = len(keyword_tags(head_of(raw)))
        if nkw > 1:
            add(errors, 'keywords', f'{p} has {nkw} keywords tags')

    # Course and teacher pages must keep their own keywords, never another page's.
    owned = {}
    for p, raw in parsed.items():
        owned[p] = keyword_values(head_of(raw))
    by_kw = defaultdict(list)
    for p, vals in owned.items():
        for kw in vals:
            if kw:
                by_kw[kw].append(p)
    gated = []
    for base in course_pages() + list(TEACHER_PAGES):
        for lang in LANGS:
            path = path_of(lang, base)
            if path in parsed:
                gated.append(path)
    for path in gated:
        raw = parsed[path]
        if REFRESH.search(head_of(raw)):
            continue
        vals = owned.get(path) or []
        if not vals or not any(vals):
            add(errors, 'keywords', f'{path} missing keywords')
            continue
        title = ''
        tm = TITLE.search(head_of(raw))
        if tm:
            title = re.sub(r'\s+', ' ', html.unescape(tm.group(1))).strip()
        tokens = title_tokens(title)
        blob = ' '.join(vals).casefold()
        if tokens and not any(tok in blob for tok in tokens):
            add(errors, 'keywords', f'{path} keywords do not match this page title')
        base = os.path.basename(path)
        for kw in vals:
            if not kw:
                add(errors, 'keywords', f'{path} empty keywords tag')
                continue
            others = sorted({os.path.basename(q) for q in by_kw.get(kw, []) if os.path.basename(q) != base})
            if others:
                add(errors, 'keywords', f'{path} keywords match {others[0]}')

    print(f'pages: {len(all_pages)}')
    print(f'solution directory: {n}')
    for kind in sorted(warnings):
        print(f'warn  {kind:14} {len(warnings[kind])}')
        for msg in warnings[kind][:30]:
            print('   ', msg)
    # PAPA-001 (Dec 29, 2026): retiring papahanaumokuakea.gov/about links or 'three co-trustees' must not return
    import subprocess
    papa = subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'papa-001-check.py')],
                          capture_output=True, text=True)
    print(papa.stdout.strip())
    if papa.returncode != 0:
        add(errors, 'papa-001', 'scripts/papa-001-check.py failed')
        if papa.stderr.strip():
            print(papa.stderr.strip())
    # AMD-ARGO-001 (Dec 31, 2026): 'drifts for 10 days' must not return; the cycle is 10 days, about 9 of them drifting
    argo = subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'argo-cycle-check.py')],
                          capture_output=True, text=True)
    print(argo.stdout.strip())
    if argo.returncode != 0:
        add(errors, 'argo-cycle', 'scripts/argo-cycle-check.py failed')
        if argo.stderr.strip():
            print(argo.stderr.strip())
    # Static discovery paths must survive every homepage and sitemap rebuild.
    from discovery_links import check as check_discovery
    for message in check_discovery(ROOT):
        add(errors, 'discovery', message)
    if not errors:
        print('SEO gate: pass')
        return 0
    total = sum(len(v) for v in errors.values())
    for kind in sorted(errors):
        print(f'ERROR {kind:14} {len(errors[kind])}')
        for msg in errors[kind][:40]:
            print('   ', msg)
    print(f'SEO gate: {total} errors')
    return 1


if __name__ == '__main__':
    sys.exit(main())
