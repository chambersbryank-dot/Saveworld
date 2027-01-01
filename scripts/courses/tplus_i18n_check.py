#!/usr/bin/env python3
"""Independent check of the five translated pages and their banks of a Template+ course (built by tplus_i18n.py) against the verified English page.

    python3 scripts/courses/tplus_i18n_check.py perf            all checks
    python3 scripts/courses/tplus_i18n_check.py perf --table    the same, and writes <course>_plus/i18n/VERIFICATION.md
    python3 scripts/courses/tplus_i18n_check.py perf --plant    puts errors into copies in memory; every one must be found

It reads only the published files, never the translation tables. For each language:
  text      every heading, line, table cell, caption and glossary meaning has the numbers and mathematical symbols of its English block
  equations every printed calculation (a chain of terms joined by = × + − / ≈) stands in the translated block, character for character
  formulas  the TeX of every formula, in the same order
  words     no English sentence left outside text marked lang="en"
  banks     answer position, type and source of every question; numbers, symbols and calculations of every question, option, explanation
            and card; four different options; no two cards with the same front
  page      ids, films, sources, share and Classroom links, top menu as on Calculus I, no link that leaves the language, canonical, hreflang, text direction, files that exist
Lines whose difference is right (a number written as a word, Physics I = Physics 1) are listed, each read, in <course>_plus/i18n/read.txt:
languages <TAB> start of the English line <TAB> reason. Lines that several courses share are in i18n_read.txt.
"""
import html
import json
import re
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[2]
LANGS, SITE = ['fr', 'es', 'ar', 'it', 'he'], 'https://www.savingplanets.com/'
NUM = r'\d+(?:\.\d+)?'
SYM = r'[₀-₉⁰¹²³⁴⁵⁶⁷⁸⁹⁻√πρμνσηψωφθγδβεαλΔΣΩ×∝≈=−½∂∇°<>≤≥%]'
MARKS = '[\u200e\u200f\u2066-\u2069]'
TAGS = 'p|li|td|th|h[1-4]|figcaption|summary|dt|dd'


def name_of(cid):
    d = ROOT / f'scripts/courses/{cid}_plus'
    b = (d / 'build.py' if (d / 'build.py').exists() else d / 'en_build.py').read_text(encoding='utf-8')
    return re.search(r"([A-Z][A-Za-z_]+\.html)", b[b.index('PAGE'):])[1]


def text(h):
    h = re.sub(r'<(script|style|template|svg)\b.*?</\1>', '', h, flags=re.S)
    h = re.sub(r'<sub>([^<]*)</sub>', r'_\1', h)
    t = html.unescape(re.sub(r'<[^>]+>', '', h))
    return re.sub(r'\s+', ' ', re.sub(MARKS, '', t)).strip()


def flat(t):
    """thousands without a separator: 99,600 = 99 600 = 99600"""
    return re.sub(r'(?<=\d)[,\u00a0\u202f ](?=\d{3}(?!\d))', '', re.sub(r'\s', ' ', t))


def sig(t):
    t = flat(t)
    return Counter(re.findall(NUM, t)) + Counter(re.findall(SYM, t))


def chains(t):
    """printed calculations of an English line, without spaces"""
    out = []
    for m in re.finditer(r'\S+(?: ?[=×+−/·≈∝<>≤≥] ?\S+)+', flat(t)):
        x = re.sub(r'[.,;:?!…]+$', '', m[0]).replace(' ', '')
        if re.search(r'[=≈×]', x) and not re.search(r'[,;:]|[A-Za-z]{3,}', re.sub(r'sin|cos|tan|log|arc|ln', '', x)):
            for o, c in ('()', '[]'):   # a bracket that belongs to the sentence
                while x.count(o) > x.count(c) and x.startswith(o):
                    x = x[1:]
                while x.count(c) > x.count(o) and x.endswith(c):
                    x = x[:-1]
            out.append(x)
    return out


def differ(e, x, lang=''):
    """what is wrong with translation x of English text e, or ''"""
    e, x = (re.sub(r' \([A-Z]{3,4} \d{3}\)', '', t) for t in (e, x))   # course codes after a course name
    e, x = (t.replace('CO₂', 'CO') for t in (e, x))   # a name that a language may need once more, not a number
    if lang in ('ar', 'he') and sig(e) != sig(x):   # these pages write Physics 1 for Physics I
        e = re.sub(r'\b(Physics|Calculus|Aerodynamics|Chemistry) (I{1,3})\b', lambda m: f'{m[1]} {len(m[2])}', e)
    if e and not x:
        return 'empty'
    if sig(e) != sig(x):
        return f'numbers or symbols {dict(sig(e) - sig(x))} / {dict(sig(x) - sig(e))}'
    if lang in ('ar', 'he') and x.count(';') > e.count(';'):
        return 'a semicolon the English does not have'
    f = flat(x).replace(' ', '')
    lost = [c for c in chains(e) if c not in f]
    return f'calculation {lost}' if lost else ''


def blocks(page):
    a, b = page.index('<main'), page.index('id="sources"')
    x = re.sub(r'<(script|style|svg)\b.*?</\1>', '', page[a:b], flags=re.S)
    x = re.sub(r'<sup class="crs-cite">.*?</sup>', '', x, flags=re.S)
    x = re.sub(r'<nav\b.*?</nav>', '', x, flags=re.S)
    return [(m[1], m[2]) for m in re.finditer(rf'<({TAGS})\b[^>]*>((?:(?!<(?:{TAGS}|ul|ol|table|div|details)\b).)*?)</\1>', x, re.S)]


def tex(page, read):
    kx = json.loads(read(re.search(r'name="crs-kx" content="(?:\.\./|/)?([^"]+)"', page)[1]))
    out = []
    for i in re.findall(r'data-kx="(\d+)"', page):
        out.append(html.unescape(re.search(r'x-tex">(.*?)</annotation>', kx[int(i)], re.S)[1]))
    return out


def english_left(h):
    """a run of four or more English words outside text that is marked as English"""
    # a film's citation, APA or MLA: its title and channel stay in English
    h = re.sub(r'(?:&quot;[^<]*&quot; )?YouTube, uploaded by [^<]*|\)\. [^<]*(?:<i>[^<]*</i>)? \[Video\]\. YouTube', ' ', h)
    h = h.replace('National Institute of Standards and Technology', ' ')   # the name of the institute
    h = re.sub(r'<(bdi|span|em|i|cite|a|div|p|q)\b[^>]*\blang="en"[^>]*>.*?</\1>', ' ', h, flags=re.S)
    m = re.search(r"\b(?:[A-Za-z’']+[ ,]+){3,}[A-Za-z’']+", text(h))
    return m[0] if m and re.search(r'\b(the|of|and|is|are|with|from|to|that|this|an|it|at|on|for)\b', m[0]) and len(re.findall(r'\b(the|of|and|is|are|with|from|this|for|that|by|its)\b', m[0])) >= 2 else ''


# titles whose two lines are one name ("Introduzione all’" + "ingegneria aerospaziale"); elsewhere the first line names the field
ONE_NAME = ('Intro_to_Aerospace_Engineering.html', 'General_Chemistry_I.html')


def whole_name(w, page, lang, read):
    """the name in a review link is exactly the course name in the heading of that page, without its code and without the lab part"""
    s = read(f'{lang}/{page}')
    tidy = lambda t: re.sub(r' (I{1,3})\b', lambda m: f' {len(m[1])}', re.sub('[\u200e\u200f\u2066-\u2069]', '', text(t)).replace('\xa0', ' ')).casefold().strip()  # noqa: E731
    core = lambda t: re.split(r'\s*[(+|]', tidy(t))[0]  # noqa: E731
    h1 = re.search(r'<h1\b[^>]*>(.*?)</h1>', s, re.S)[1]
    one = re.search(r'crs-t-line1">(.*?)</span>\s*<span class="crs-t-line', h1, re.S)
    two = re.search(r'crs-t-line2">(.*)</span>', h1, re.S)
    if not (one and two):
        return tidy(w) == core(h1)
    if page == 'Intro_to_Programming.html':   # its second line only says "for engineers"
        return tidy(w) == tidy(one[1])
    if page in ONE_NAME:
        a = tidy(one[1])
        return tidy(w) == a + ('' if a.endswith('’') else ' ') + core(two[1])
    # any other second line must also open the page's title: "العامة 1" under "الكيمياء العامة 1" is half a name, even on a page not listed above
    return tidy(w) == core(two[1]) and core(re.search(r'<title>(.*?)</title>', s, re.S)[1]).startswith(core(two[1]))


def split_ops(s, json_text):
    """∇ and ∮ stay inside one isolate, and an equation is not split at =, <, >, ≈, ≤ or ≥"""
    bad = []
    rel = '=<>≈≤≥'
    if json_text:
        parts = re.split(r'(\u2066[^\u2069]*\u2069)', s)
        bare = ''.join(p for i, p in enumerate(parts) if i % 2 == 0)
        isolates = [re.sub(r'<[^>]+>', '', x) for x in re.findall(r'\u2066([^\u2069]*)\u2069', s)]
        if '\u2069 \u2066' in s:
            bad.append('two isolates separated only by a space')
    else:
        bare = re.sub(r'<bdi\b[^>]*>.*?</bdi>|<p class="crs-eqtext"[^>]*>.*?</p>|aria-label="[^"]*"|data-eq="[^"]*"', '', s, flags=re.S)
        isolates = [re.sub(r'<[^>]+>', '', x) for x in re.findall(r'<bdi dir="ltr">(.*?)</bdi>', s, flags=re.S)]
        if re.search(r'</bdi> <bdi dir="ltr">', s):
            bad.append('two isolates separated only by a space')
    for m in re.finditer(r'.{0,18}[∇∮].{0,18}', bare):
        bad.append(re.sub(r'\s+', ' ', m[0]))
    # a step may start with "=" ("= 90,000 / 3,600"); a relation at the start is wrong only when its symbol stands just outside
    lead = rf'[A-Za-z\u0370-\u03ffℓ]\s*(?:<bdi dir="ltr">|\u2066)\s*[{re.escape(rel)}]'
    if re.search(lead, s):
        bad.append('a relation starts an isolate while its symbol stands outside')
    if not json_text and re.search(r'>\s*[=≈]\s*<bdi dir="ltr">', s):
        bad.append('a continuation step leaves its relation outside the isolate')
    for inner in isolates:
        t = inner.strip()
        if t and t[-1] in rel:
            bad.append(f'isolate ends with a relation: {t[:40]}')
    return bad


def check(cid, read):
    page_name = name_of(cid)
    bad, n = [], Counter()
    en = read(page_name)
    EB, ET = blocks(en), tex(en, read)
    lines = lambda p: [row.split('\t') for row in (p.read_text(encoding='utf-8').splitlines() if p.exists() else []) if row and row[0] != '#']  # noqa: E731
    own = lines(ROOT / f'scripts/courses/{cid}_plus/i18n/read.txt')
    ok = own + lines(ROOT / 'scripts/courses/i18n_read.txt')
    used = set()

    def fine(lang, e):
        for i, (ls, start, _) in enumerate(ok):
            if lang in ls.split() and e.startswith(start):
                used.add((i, lang))
                return True
        return False
    units = sorted(int(x) for x in re.findall(r'<section class="crs-unit" id="u(\d+)"', en))
    ids = lambda s: Counter(re.findall(r'\sid="([^"]+)"', re.sub(r'<(script|svg)\b.*?</\1>', '', s[s.index('<main'):], flags=re.S)))  # noqa: E731
    films = lambda s: Counter(re.findall(r'data-(?:yt|video|id|film)="([^"]+)"', s))  # noqa: E731
    srcs = lambda s: re.findall(r'<li id="src-\d+" class="crs-srcitem">.*?href="([^"]+)"', s)  # noqa: E731
    cites = lambda s: re.findall(r'<sup class="crs-cite">.*?</sup>', s)  # noqa: E731
    for lang in LANGS:
        no = lambda m, lang=lang: bad.append(f'{lang}: {m}')  # noqa: E731
        s = read(f'{lang}/{page_name}')
        LB = blocks(s)
        if lang in ('ar', 'he'):   # y″ = and q″ between right-to-left words: the mark belongs inside the formula
            t = re.sub(r'<(script|style|template|svg)\b.*?</\1>|<p class="crs-eqtext" .*?</p>', '', s[s.index('<main'):s.index('id="sources"')], flags=re.S)
            t += ''.join(read(f'assets/courses/{cid}/u{u}.{lang}.json') for u in sorted({int(x) for x in re.findall(r'<section class="crs-unit" id="u(\d+)"', s)}))
            for m in re.finditer(r'\w(?:</bdi>|\u2069)″|(?<![A-Za-z])[A-Za-z]″ ?(?:<bdi dir="ltr">|\u2066)(?:[=≈<>(]|&[lg]t;)', t):
                no(f'a ″ outside its formula: {text(t[max(0, m.start() - 30):m.end() + 20])}')
        eqs = lambda t: [(m[1], m[3].replace('\u200e', ''), html.unescape(m[2]).startswith(html.unescape(m[3]) + ', ')) for m in re.finditer(r'<a class="sp-stick-link" href="(#u\d+)" aria-label="([^"]*)"[^>]*><span aria-hidden="true" data-eq="([^"]*)"', t)]  # noqa: E731
        if eqs(s) != eqs(en):   # the small formulas around the title, as shown and as read aloud
            no(f'a formula around the title differs from the English: {[b[1] for a, b in zip(eqs(en), eqs(s)) if a != b]}')
        for p in re.findall(r'<p class="crs-refresh">.*?</p>', s, re.S):   # the name of another course in a review link: all of it, no course number, not in capitals
            for page, x in re.findall(r'<a href="(\w+\.html)[^"]*">(.*?)</a>', p, re.S):
                w = re.split('[,،]', text(x))[0].strip()
                if not whole_name(w, page, lang, read):
                    no(f'not the whole name of {page} in a review link: {text(x)}')
                if '(' in w or w.isupper() or re.match(r'(pour|para|per) |للمهندسين|למהנדסים', w):
                    no(f'a cut or odd course name in a review link: {text(x)}')
        gl = lambda b: [text(h) for t, h in b if t == 'dd']  # noqa: E731
        A, Z = ([(t, h) for t, h in b if t not in ('dt', 'dd')] for b in (EB, LB))
        if [t for t, _ in A] != [t for t, _ in Z]:
            k = next((i for i, (x, y) in enumerate(zip(A, Z)) if x[0] != y[0]), min(len(A), len(Z)))
            no(f'other blocks than in English ({len(Z)}, {len(A)}) from {k}: {text(Z[k][1])[:80] if k < len(Z) else ""}')
        for (_, eh), (_, h) in zip(A, Z):
            n['text blocks'] += 1
            e, x = text(eh), text(h)
            d = differ(e, x, lang)
            if d and not fine(lang, e):
                no(f'{d}: {e[:120]} || {x[:120]}')
            w = english_left(h)
            if w and not fine(lang, e):
                no(f'English words: {w[:100]}')
        # glossaries are sorted by each language's alphabet: compare what they hold
        hold = lambda ts: Counter(tuple(sorted(sig(t).elements())) for t in ts)  # noqa: E731
        if hold(gl(EB)) != hold(gl(LB)):
            lost = [t for t in gl(EB) if hold([t]) - hold(gl(LB))]
            if not all(fine(lang, t) for t in lost) or len(gl(EB)) != len(gl(LB)):
                no(f'glossaries: {lost[:3]}')
        n['glossary meanings'] += len(gl(LB))
        T = tex(s, read)
        n['formulas'] += len(T)
        if T != ET:
            no(f'formulas differ: {[(x, y) for x, y in zip(T, ET) if x != y][:2]} ({len(T)}, {len(ET)})')
        # banks
        for u in units:
            z, e = (json.loads(read(f'assets/courses/{cid}/u{u}.{x}.json')) for x in (lang, 'en'))
            if (len(z['quiz']), len(z['cards'])) != (len(e['quiz']), len(e['cards'])) or len(e['quiz']) < 20 or len(e['cards']) < 20:
                no(f'u{u}: {len(z["quiz"])} questions, {len(z["cards"])} cards')
            for i, (x, y) in enumerate(zip(z['quiz'], e['quiz']), 1):
                n['questions'] += 1
                if any(x[k] != y[k] for k in ('ok', 'type', 'src', 'srcName')) or len(x['opts']) != 4:
                    no(f'u{u} question {i}: answer position, type or source')
                if len({text(o).casefold() for o in x['opts']}) != 4:
                    no(f'u{u} question {i}: two options are the same')
                for a, b in ((x['q'], y['q']), (x['why'], y['why']), *zip(x['opts'], y['opts'])):
                    d = differ(text(b), text(a), lang) or (f'English words {english_left(a)}' if english_left(a) else '')
                    if d and not fine(lang, text(b)):
                        no(f'u{u} question {i}: {d}: {text(b)[:100]} || {text(a)[:100]}')
            for i, (x, y) in enumerate(zip(z['cards'], e['cards']), 1):
                n['cards'] += 1
                for k in 'fb':
                    d = differ(text(y[k]), text(x[k]), lang) or (f'English words {english_left(x[k])}' if english_left(x[k]) else '')
                    if d and not fine(lang, text(y[k])):
                        no(f'u{u} card {i}: {d}: {text(y[k])[:100]} || {text(x[k])[:100]}')
            same = [k for k, v in Counter(text(c['f']).casefold() for c in z['cards']).items() if v > 1]
            if same:
                no(f'u{u}: cards with the same front {same}')
        # page
        if ids(s) != ids(en):
            no(f'ids: {list((ids(en) - ids(s)))[:5]} missing, {list((ids(s) - ids(en)))[:5]} new')
        if films(s) != films(en):
            no(f'films: {list((films(en) - films(s)))[:4]} missing, {list((films(s) - films(en)))[:4]} new')
        if srcs(s) != srcs(en) or not srcs(en):
            no('sources differ')
        if len(cites(s)) != len(cites(en)):
            no(f'source numbers: {len(cites(s))}, in English {len(cites(en))}')
        m = re.search(r'<html\b([^>]*)>', s)[1]
        if f'lang="{lang}"' not in m or ('dir="rtl"' in m) != (lang in ('ar', 'he')):
            no(f'html tag {m}')
        if re.search(r'rel="canonical" href="([^"]+)"', s)[1] != f'{SITE}{lang}/{page_name}':
            no('canonical')
        alt = dict(re.findall(r'<link rel="alternate" hreflang="([^"]+)" href="([^"]+)">', s))
        if alt != {'en': SITE + page_name, 'x-default': SITE + page_name, **{x: f'{SITE}{x}/{page_name}' for x in LANGS}}:
            no(f'hreflang {alt}')
        d = html.unescape(re.search(r'<meta name="description" content="([^"]*)"', s)[1])
        if not 70 <= len(d) <= 160:
            no(f'description has {len(d)} characters')
        for x in re.findall(r'(?:url|u)=(https?%3A%2F%2Fwww\.savingplanets\.com[^&"]*)', s) + re.findall(r'data-gc-url="([^"]*)"', s):
            if not unquote(x).startswith(f'{SITE}{lang}/{page_name}'):
                no(f'share or Classroom link to another page: {unquote(x)}')
        if s.count('class="gc-slot"') != en.count('class="gc-slot"'):
            no('Classroom slots: other number than in English')
        have = set(ids(s))
        for x in set(re.findall(r'href="#([^"]+)"', s)):
            if x not in have and f'id="{x}"' not in s:
                no(f'link to a missing place: #{x}')
        for x in set(re.findall(r'(?:src|href)="((?!https?:|#|mailto:|/|data:)[^"?#]+)', s) + re.findall(r'data-src="([^"]+)"', s)):
            if not (ROOT / lang / x).exists():
                no(f'missing file: {x}')
        # a link up to the English site is right only in the language switcher, or where the page has no translation
        # (three links of the shared share bar and footer do so on every page; they are allowed only as they stand on Calculus I)
        calc_up = set(re.findall(r'<a\b[^>]*\bhref="\.\./(?:About\.html#licence|Media_Provenance\.html|Spread_the_Word\.html)"[^>]*>', read(f'{lang}/Calculus_I.html')))
        for m in re.finditer(r'<a\b[^>]*\bhref="\.\./([^"/?#]+\.html)[^"]*"[^>]*>', s):
            if 'hreflang=' not in m[0] and m[0] not in calc_up and (ROOT / lang / m[1]).exists():
                no(f'link leaves the {lang} pages: ../{m[1]}')
        nav = lambda t, x: re.search(r'<nav\b[^>]*id="topnav".*?</nav>', t, re.S)[0].replace(x, 'PAGE')  # noqa: E731
        if nav(s, page_name[:-5]) != nav(read(f'{lang}/Calculus_I.html'), 'Calculus_I'):
            no('top menu differs from Calculus I')
        if lang == 'it' and 'autoverifica' in s.lower():
            no('self-check label is not "autovalutazione"')
        if lang in ('ar', 'he'):
            for m in split_ops(s, json_text=False):
                no(f'a formula operator stands outside its isolate: {m}')
            for u in sorted({int(x) for x in re.findall(r'<section class="crs-unit" id="u(\d+)"', s)}):
                for m in split_ops(read(f'assets/courses/{cid}/u{u}.{lang}.json'), json_text=True):
                    no(f'u{u}.{lang}.json: a formula operator stands outside its isolate: {m}')
        if cid == 'aero1' and lang in ('ar', 'he'):
            import aero1_plus.rtl as A1RTL
            for m in A1RTL.check_page(s, lang):
                no(m)
            for u in sorted({int(x) for x in re.findall(r'<section class="crs-unit" id="u(\d+)"', s)}):
                for m in A1RTL.check_bank(read(f'assets/courses/{cid}/u{u}.{lang}.json'), f'u{u}.{lang}.json'):
                    no(m)
        if lang == 'he':   # "per degree" is «לכל מעלה»; «למעלה» alone means "upward"
            blob = s + ''.join(read(f'assets/courses/{cid}/u{u}.he.json') for u in sorted({int(x) for x in re.findall(r'<section class="crs-unit" id="u(\d+)"', s)}))
            for m in re.finditer(r'(?<!מ)למעלה', blob):
                ctx = blob[max(0, m.start() - 16):m.end() + 4]
                if 'חזרה למעלה' in ctx or 'אף למעלה' in ctx:
                    continue
                no(f'"per degree" written as upward: {ctx}')
    for i, (ls, start, _) in enumerate(own):
        for lang in ls.split():
            if (i, lang) not in used:
                bad.append(f'read.txt: not needed for {lang}: {start[:60]}')
    return bad, n


def plant(cid, read):
    """errors put into copies: a check that finds none of them proves nothing"""
    name = name_of(cid)
    en = json.loads(read(f'assets/courses/{cid}/u3.en.json'))
    i = next(k for k, q in enumerate(en['quiz']) if re.search(r'= \d', q['why']))
    j = next(k for k, q in enumerate(en['quiz']) if re.search(r'\d', q['opts'][0]))

    def bank(f):
        def g(t):
            d = json.loads(t); f(d)
            return json.dumps(d, ensure_ascii=False)
        return g

    def bump(t):   # one digit of the last number
        k = [m.start() for m in re.finditer(r'\d', t)][-1]
        return t[:k] + str((int(t[k]) + 1) % 10) + t[k + 1:]
    Q = f'assets/courses/{cid}/u3.%s.json'
    S = lambda a, b: (lambda t: re.sub(a, b, t, count=1, flags=re.S))  # noqa: E731
    first = next(x for x in re.findall(r'<li>([^<]*\d[^<]*)</li>', read(f'fr/{name}').split('id="u2"', 1)[1]) if len(x) > 9)   # a printed step of Unit 2
    tests = {
        'a wrong digit in an explanation': (Q % 'fr', bank(lambda d: d['quiz'][i].update(why=bump(d['quiz'][i]['why'])))),
        'a wrong digit in an option': (Q % 'ar', bank(lambda d: d['quiz'][j]['opts'].__setitem__(0, bump(d['quiz'][j]['opts'][0])))),
        'a moved answer key': (Q % 'he', bank(lambda d: d['quiz'][4].update(ok=(d['quiz'][4]['ok'] + 1) % 4))),
        'two equal options': (Q % 'it', bank(lambda d: d['quiz'][5]['opts'].__setitem__(1, d['quiz'][5]['opts'][2]))),
        'a stray semicolon after a formula': (Q % 'he', bank(lambda d: d['quiz'][i].update(why=d['quiz'][i]['why'] + ';'))),
        'an English explanation': (Q % 'es', bank(lambda d: d['quiz'][6].update(why='The speed of the aircraft is the same for both of them.'))),
        'a card with a wrong digit': (Q % 'es', bank(lambda d: next(c for c in d['cards'] if re.search(r'\d', c['b'])).update(b='4.44 m/s'))),
        'a wrong number in a Try it': (f'fr/{name}', lambda t: t.replace(first, bump(first), 1)),
        'an equation with its sign changed': (f'fr/{name}', lambda t: t[:t.index('id="u1"')] + t[t.index('id="u1"'):].replace(' × ', ' + ', 1)),
        'a lost id': (f'it/{name}', S(r' id="u4-watch"' if 'id="u4-try2"' not in read(f'it/{name}') else r' id="u4-try2"', '')),
        'a formula in another place': (f'he/{name}', S(r'data-kx="(\d+)"(.*?)data-kx="(\d+)"', r'data-kx="\3"\2data-kx="\1"')),
        'a wrong canonical': (f'ar/{name}', S(r'(rel="canonical" href="[^"]*/)ar/', r'\1')),
        'a menu link to the English site': (f'fr/{name}', S(r'(id="topnav".*?href=")(Oceans\.html)', r'\1../\2')),
        'a text link to the English site': (f'he/{name}', S(r'(<main.*?href=")(\w+\.html)', r'\1../\2')),
        'a course name without its first word': (f'he/{name}', lambda t: re.sub(r'(<p class="crs-refresh">.*?<a href="\w+\.html[^"]*">)[^ <,]+ ', r'\1', t, count=1, flags=re.S)),
        'a course name in capitals': (f'it/{name}', lambda t: re.sub(r'(<p class="crs-refresh">.*?<a href="\w+\.html[^"]*">)([^<,]*)', lambda m: m[1] + m[2].upper(), t, count=1, flags=re.S)),
        'a changed formula beside the title': (f'es/{name}', S(r'(<span aria-hidden="true" data-eq=")([^"]*)', r'\1\2)')),
        'a nabla left outside its isolate': (f'he/{name}', S(r'<bdi dir="ltr">([^<]*∇[^<]*)</bdi>', r'∇<bdi dir="ltr">\1</bdi>')),
        'a split Euler equation': (f'ar/{name}', lambda t: t.replace('−∇p', '−</bdi>∇<bdi dir="ltr">p', 1)),
        'a nabla left outside a bank isolate': (f'assets/courses/{cid}/u3.he.json', lambda t: t.replace('\u2066∇', '∇\u2066', 1)),
        'Euler with its left side outside the isolate': (f'he/{name}', lambda t: t.replace('ρ DV/Dt = −∇p + ρg', '</bdi>ρ DV/Dt <bdi dir="ltr">= −∇p + ρg', 1)),
        'Laplace split at the equals sign': (f'ar/{name}', lambda t: t.replace('∇²φ = 0', '∇²φ</bdi> <bdi dir="ltr">= 0', 1)),
        'a continuation step with its equals sign outside': (f'he/{name}', lambda t: t.replace('<bdi dir="ltr">= 90,000 / 3,600</bdi>', '= <bdi dir="ltr">90,000 / 3,600</bdi>', 1)),
        'Hebrew per degree written as upward': (f'he/{name}', lambda t: t.replace('לכל מעלה', 'למעלה', 1)),
        'a source number removed': (f'es/{name}', S(r'<sup class="crs-cite">.*?</sup>', '')),
    }
    if 'data-eq=' not in read(f'es/{name}'):   # a page without formulas beside its title
        del tests['a changed formula beside the title']
    base = Counter(check(cid, read)[0])
    miss = []
    for what, (f, change) in tests.items():
        t = change(read(f))
        assert t != read(f), what
        new = Counter(check(cid, lambda x, f=f, t=t: t if x == f else read(x))[0]) - base
        print('found' if new else 'NOT FOUND', '-', what, '->', (list(new) or [''])[0][:110])
        miss += [] if new else [what]
    # names in review links, one by one: half names that were once published, and short names that are right
    for w, page, lang, right in (('ingegneria aerospaziale', 'Intro_to_Aerospace_Engineering.html', 'it', False), ('Ingeniería aeroespacial', 'Intro_to_Aerospace_Engineering.html', 'es', False),
                                 ('l’ingénierie aérospatiale', 'Intro_to_Aerospace_Engineering.html', 'fr', False), ('العامة 1', 'General_Chemistry_I.html', 'ar', False), ('כללית 1', 'General_Chemistry_I.html', 'he', False),
                                 ('Introduzione all’ingegneria aerospaziale', 'Intro_to_Aerospace_Engineering.html', 'it', True), ('Circuits', 'Circuits.html', 'fr', True), ('الكيمياء العامة 1', 'General_Chemistry_I.html', 'ar', True)):
        ok = whole_name(w, page, lang, read) == right
        print('found' if ok else 'NOT FOUND', '-', 'the right name' if right else 'half a course name', '->', lang, w)
        miss += [] if ok else [w]
    return miss


def table(cid, read, bad, n):
    """six columns: what the five pages show, against a second count from the English page (whose own values are in <course>_plus/VERIFICATION.md)"""
    name = name_of(cid)
    en, rows = read(name), []
    nums = lambda t: Counter(re.findall(NUM, flat(t)))  # noqa: E731

    def add(where, item, got, want):
        rows.append(f'| {where} | {item} | {got} | {want} | {"Pass" if got == want else "Fail"} | {"None" if got == want else "Correct it"} |')
    units = sorted(int(x) for x in re.findall(r'<section class="crs-unit" id="u(\d+)"', en))
    for u in units:
        def total(lang):
            d = json.loads(read(f'assets/courses/{cid}/u{u}.{lang}.json'))
            t = [text(x) for q in d['quiz'] for x in (q['why'], q['opts'][q['ok']])] + [text(c['b']) for c in d['cards']]
            v = nums(' '.join(t).replace('  ', ' '))
            return f'{len(d["quiz"])} questions, {len(d["cards"])} cards, key {"".join("ABCD"[q["ok"]] for q in d["quiz"])}', v
        k, v = total('en')
        for lang in LANGS:
            g, w = total(lang)
            add(f'assets/courses/{cid}/u{u}.{lang}.json', 'Questions, cards and answer key', g, k)
        # every Try it: the numbers of its answer
        for t in re.findall(rf'<div id="(u{u}-try\d+)"', en):
            f = lambda s: ' '.join(sorted(nums(text(re.search(rf'<div id="{t}".*?<p class="crs-ans">(.*?)</p>', s, re.S)[1])).elements(), key=float))  # noqa: E731
            want = f(en)
            got = {f(read(f'{lang}/{name}')) for lang in LANGS}
            add(f'Unit {u}, all 5 pages', f'Try it {t[1:].replace("-try", ".")}, numbers in the answer', ' / '.join(sorted(got)), want)
    kinds = (('Formulas', lambda s: len(tex(s, read))), ('Sources', lambda s: s.count('class="crs-srcitem"')), ('Films', lambda s: s.count('class="crs-film-feature"')),
             ('Glossary terms', lambda s: s[s.index('<section id="glossary">'):s.index('</section>', s.index('<section id="glossary">'))].count('<dt>')))
    for what, f in kinds:
        for lang in LANGS:
            add(f'{lang}/{name}', what, f(read(f'{lang}/{name}')), f(en))
    out = (f'# {name}: French, Spanish, Arabic, Italian and Hebrew\n\n"Published" is read from the translated files; "Recalculated" is worked out again from the verified English page.\n\n'
           '| File / Section | Item Checked | Published Value | Recalculated Value | Status (Pass / Fail) | Fix Required |\n|---|---|---|---|---|---|\n' + '\n'.join(rows)
           + f'\n\nBlock by block: {len(bad)} differences in ' + ', '.join(f'{v:,} {k}' for k, v in n.items()) + '. Lines that differ on purpose are in read.txt.\n')
    (ROOT / f'scripts/courses/{cid}_plus/i18n/VERIFICATION.md').write_text(out, encoding='utf-8')
    print(len(rows), 'rows,', sum('| Fail |' in r for r in rows), 'fail')


if __name__ == '__main__':
    memo = {}

    def rd(p):
        if p not in memo:
            memo[p] = (ROOT / p).read_text(encoding='utf-8')
        return memo[p]
    if '--plant' in sys.argv:
        sys.exit(1 if plant(sys.argv[1], rd) else 0)
    problems, count = check(sys.argv[1], rd)
    print('\n'.join(problems))
    if '--table' in sys.argv:
        table(sys.argv[1], rd, problems, count)
    print(f'{sys.argv[1]}: {len(problems)} problems;', ', '.join(f'{v} {k}' for k, v in count.items()))
    sys.exit(1 if problems else 0)
