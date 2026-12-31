#!/usr/bin/env python3
"""AERO 101 (Intro_to_Aerospace_Engineering) to full Template+ (Dec 14 2026, owner-approved; the Calculus I standard).

AERO 101 is the original course shell, and its films, 20-item quiz banks, flashcard decks, toolkit, Solving Guide card
and glossary are already in place, so it is not rebuilt with scripts/tplus.py. This script adds, to the six pages as
they are at BASE, the Template+ pieces the page lacks, using tplus.py's own markup, labels and footnote registry:
  1. a numbered Sources list (APA 7) before Related courses, with clickable superscripts in the text (citations inside
     closed units work: assets/courses.js opens the unit when a number or back-link is followed) and back-links;
     OpenStax entries carry CC BY-NC-SA 4.0 and "Access for free at openstax.org.";
  2. "Video U.N" captions on every film and "Figure U.N" on the four-forces animation, each with its source number;
  3. one "Try it: finish the steps" card per unit, after the worked examples;
  4. an "Algebra you need" block per unit, before the worked examples;
  5. a "Need a refresher?" line per unit, linking the Aerospace Math Toolkit panels;
  6. a hint on every practice problem.
The unit text, examples, practice problems, answers, quizzes, flashcards, films, toolkit and glossary are not changed.
Per-unit data: scripts/courses/aero101_plus/units.py; sources: scripts/courses/aero101_plus/sources.py.

    python3 scripts/aero101-tplus.py            write the six pages
    python3 scripts/aero101-tplus.py --check    build in memory, run the checks, print counts only
BASE (env AERO101_TPLUS_BASE) is the commit the pages are read from, so a rerun gives the same result. Change it only
together with a check that nothing else on the page changed since.
"""
import html
import math
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
for p in ('scripts/courses', 'scripts'):
    sys.path.insert(0, os.path.join(ROOT, p))
import importlib.util  # noqa: E402

_spec = importlib.util.spec_from_file_location('tplus', os.path.join(ROOT, 'scripts', 'tplus.py'))
TP = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(TP)
FN, AW, LAB, E, EA, L = TP.FN, TP.AW, TP.LAB, TP.E, TP.EA, TP.L

from aero101_plus.units import UNITS, REFRESH, AND  # noqa: E402
from aero101_plus.sources import BOOKS, WEB, FEATURED  # noqa: E402
from aero101_plus.toolkit import PANELS  # noqa: E402

BASE = os.environ.get('AERO101_TPLUS_BASE', 'fcf9f47ed48b05c57c5857fb6400e6f09a242152')
PAGE = 'Intro_to_Aerospace_Engineering.html'
LANGS = TP.LANGS
RTL = TP.RTL
CC = FN.CC
TERMS = FN.TERMS
PANEL = {p['id']: p for p in PANELS}
FILMS = {v['id']: v for vs in AW.VIDEOS.values() for v in vs}
FILMS.update(FEATURED)
FILM_PAGE = {v['page']: v['id'] for v in FILMS.values() if 'youtube.com' not in v['page']}
# same files, newer cache versions (as on Calculus II)
ASSETS = [(r'assets/courses\.css\?v=\w+', 'assets/courses.css?v=20261213a'), (r'assets/mobile-fix\.css\?v=\w+', 'assets/mobile-fix.css?v=20261213a'),
          (r'assets/courses\.js\?v=\w+', 'assets/courses.js?v=20261213a'), (r'assets/courses/nasa-film\.js\?v=\w+', 'assets/courses/nasa-film.js?v=20261209a')]


def path(lang):
    return PAGE if lang == 'en' else f'{lang}/{PAGE}'


def base(lang):
    return subprocess.run(['git', 'show', f'{BASE}:{path(lang)}'], capture_output=True, text=True, check=True).stdout


def rtl(h, lang):
    return TP.bidi_html(h) if lang in RTL else h


def labels(s):
    i = s.index('<section class="crs-unit" id="u1"')
    u = s[i:s.index('</section></details>', i)]
    pr = u[u.index('<ol class="crs-prac">'):]
    return {'worked': re.search(r'<h3>([^<]*)</h3><div class="crs-card crs-worked">', u).group(1),
            'ans': re.search(r'<p class="crs-ans"><strong>(.*?)</strong>', u).group(1),
            'show': re.search(r'<summary class="btn">(.*?)</summary>', pr).group(1)}


def unit(lang, n, s, H):
    u = UNITS[n]
    t = lambda x: E(L(x, lang))  # noqa: E731
    a = s.index(f'<section class="crs-unit" id="u{n}"')
    b = s.index('</section></details>', a)
    x = s[a:b]
    # 5. Need a refresher? after the unit kicker
    links = [f'<a href="#{pid}">{E(L(PANEL[pid]["title"], lang))}</a>' for pid in u['refresh']]
    joined = links[0] if len(links) == 1 else (', '.join(links[:-1]) + L(AND, lang) + links[-1])
    k = x.index('</p>', x.index('<p class="crs-kicker">')) + 4
    x = x[:k] + rtl(f'<p class="crs-refresh">{E(L(REFRESH, lang)).format(links=joined)}</p>', lang) + x[k:]
    # 4. Algebra you need, before the worked examples
    i = x.index(f'<h3>{H["worked"]}</h3>')
    alg = (f'<h3>{t(LAB["algebra"])}</h3><ul class="crs-how">' + ''.join(f'<li><bdi dir="ltr">{t(al)}</bdi></li>' for al in u['algebra']) + '</ul>')
    x = x[:i] + alg + x[i:]
    # 3. Try it, after the last worked example
    cards = [m.start() for m in re.finditer(r'<div class="crs-card crs-worked"(?: id="[^"]+")?>', x)]
    last = cards[-1] + len(TP.elem(x, cards[-1]))
    ti = u['tryit']
    tri = (f'<h3>{t(LAB["tryit"])}</h3><div class="crs-card crs-worked crs-tryit"><p class="crs-q">{t(ti["q"])}</p>'
           f'<p>{t(LAB["tryit_lead"])}</p><ol>' + ''.join(f'<li>{t(st)}</li>' for st in ti['given']) +
           f'<li>{t(LAB["your_turn"])} …</li></ol>'
           f'<details><summary class="btn">{t(LAB["hint"])}</summary><p>{t(ti["hint"])}</p></details>'
           f'<details><summary class="btn">{t(LAB["full"])}</summary><ol>' + ''.join(f'<li>{t(st)}</li>' for st in ti['given'] + ti['sol']) +
           f'</ol><p class="crs-ans"><strong>{H["ans"]}</strong> {t(ti["a"])}</p></details></div>')
    x = x[:last] + rtl(tri, lang) + x[last:]
    # 6. a hint on every practice problem
    i = x.index('<ol class="crs-prac">')
    blk = TP.elem(x, i)
    items = TP.lis(blk[blk.index('>') + 1:-5])
    assert len(items) == len(u['hints']), (n, len(items), len(u['hints']))
    new = []
    for it, hnt in zip(items, u['hints']):
        d = it.index('<details>')
        hint = rtl(f'<details><summary class="btn">{t(LAB["hint"])}</summary><p>{t(hnt)}</p></details>', lang)
        new.append(f'<li>{it[:d]}{hint}{it[d:]}</li>')
    x = x[:i] + '<ol class="crs-prac">' + ''.join(new) + '</ol>' + x[i + len(blk):]
    return s[:a] + x + s[b:]


# ---------- 1 + 2: captions, citations and the Sources list ----------
def year_of(source):
    m = re.search(r'\((?:\w+ )?(\d{4})', source)
    return m.group(1) if m else 'n.d.'


class Deferred:
    """Collects citations as placeholders; numbers are given afterwards in page order (first appearance), so the
    Sources list really is in the order the sources first appear, films included."""
    def __init__(self):
        self.keys, self.fns = [], {}

    def cite(self, key, fn):
        if key not in self.fns:
            self.keys.append(key)
            self.fns[key] = fn
        return f'\x05{self.keys.index(key)}\x05'


def footnotes(lang, s):
    tr = FN.T[lang]
    reg = Deferred()

    def book_of(url):
        for B in BOOKS.values():
            if url.startswith(B['pages']):
                return B
        raise KeyError(url)

    def book_cite(B):
        def ent():
            bib = f'{B["authors"]} ({B["yr"]}). <i>{B["title"][0].upper() + B["title"][1:]}</i>. OpenStax. {FN.A(B["details"])}'
            return (f'<span class="crs-bib">{FN.ltr(bib)}</span> '
                    f'<span class="crs-srcnote">{tr["lic"]}: <a href="{CC}" rel="noopener license"><bdi dir="ltr">CC BY-NC-SA 4.0</bdi></a>. '
                    f'<span lang="en" dir="ltr">Access for free at openstax.org.</span> {tr["book"]}</span>')
        return reg.cite(('book', B['details']), ent)

    def osx_cite(url):
        B = book_of(url)
        slug = url[len(B['pages']):]
        m = re.match(r'(\d+)-(\d+)-', slug) or re.match(r'(\d+)-introduction', slug)
        sec = '.'.join(g for g in m.groups() if g)
        title = FN.sentence_case(f'{sec} {B["secs"][sec]}')
        book = B['title'][0].upper() + B['title'][1:]
        return reg.cite(('osx', url), lambda: FN.osx_entry(tr, url, title, B['authors'], book, B['yr']))

    def web_cite(url):
        assert url in WEB, 'no Sources entry for ' + url
        who, yr, title, desc, lic = WEB[url]

        def ent():
            sep = '' if desc.startswith('.') else ' '
            bib = f'{who}. ({yr}). <i>{html.escape(title)}</i>{sep + desc if desc else ""}. {FN.A(url)}'
            ln = f' {tr["lic"]}: <a href="{CC}" rel="noopener license"><bdi dir="ltr">CC BY-NC-SA 4.0</bdi></a>.' if lic == 'ccncsa' else ''
            return f'<span class="crs-bib">{FN.ltr(bib)}</span> <span class="crs-srcnote">{tr["web"]}{ln}</span>'
        return reg.cite(('web', url), ent)

    def vid_cite(vid):
        v = FILMS[vid]

        def ent():
            if v['kind'] == 'mit':
                who, yr, plat, url = 'MIT OpenCourseWare', year_of(v['source']), re.sub(r', MIT OpenCourseWare$', '', v['source']), v['page']
            else:
                who, yr, plat, url = ('NASA' if v['kind'] == 'nasa' else 'TU Delft'), 'n.d.', 'YouTube', f'https://www.youtube.com/watch?v={vid}'
            bib = f'{who}. ({yr}). <i>{html.escape(v["title"])}</i> [Video]. {html.escape(plat)}. {FN.A(url)}'
            return f'<span class="crs-bib">{FN.ltr(bib)}</span> <span class="crs-srcnote">{AW._credit(lang, v)}</span>'
        return reg.cite(('vid', vid), ent)

    a = s.index('<div class="crs"')
    b = s.index('<!-- CRSREL:START -->')
    body = s[a:b]
    unit_pos = [(m.start(), int(m.group(1))) for m in re.finditer(r'<section class="crs-unit" id="u(\d+)"', body)]

    def unit_at(pos):
        return max([n for sp, n in unit_pos if sp < pos] or [0])
    # 2a. films: "Video U.N." in front of the title, the film's number after it
    vc, out, pos = {}, [], 0
    for m in re.finditer(r'<figure class="crs-film[^"]*"[^>]*data-id="([^"]+)"', body):
        u = unit_at(m.start())
        assert u, 'film outside a unit'
        vc[u] = vc.get(u, 0) + 1
        ts = body.index('<span class="crs-film-title">', m.start()) + len('<span class="crs-film-title">')
        te = body.index('</span>', ts)
        assert '<span' not in body[ts:te], 'unexpected markup in a film title'
        assert te < body.index('</figure>', m.start()), 'film title outside its figure'
        out.append(body[pos:ts])
        out.append(f'<span class="crs-cap-n">{tr["vid"]} <bdi dir="ltr">{u}.{vc[u]}</bdi>.</span> {body[ts:te]}{vid_cite(m.group(1))}')
        pos = te
    out.append(body[pos:])
    body = ''.join(out)
    # 2b. figures and animations (not the key-equation boxes): "Figure U.N." at the start of the caption
    fc, out, pos = {}, [], 0
    for m in re.finditer(r'<figure class="(?!crs-film|crs-eq)[^"]*"', body):
        u = unit_at(m.start())
        assert u, 'figure outside a unit'
        fc[u] = fc.get(u, 0) + 1
        k = body.index('<figcaption><p>', m.start()) + len('<figcaption><p>')
        assert k < body.index('</figure>', m.start())
        out.append(body[pos:k])
        out.append(f'<span class="crs-cap-n">{tr["fig"]} <bdi dir="ltr">{u}.{fc[u]}</bdi>.</span> ')
        pos = k
    out.append(body[pos:])
    body = ''.join(out)
    nvid, nfig = sum(vc.values()), sum(fc.values())
    # films, nav, templates and the formula templates keep their links as they are
    keep = []

    def hold(m):
        keep.append(m.group(0))
        return f'\x03{len(keep) - 1}\x03'
    body = re.sub(r'<figure class="crs-film.*?</figure>|<nav\b.*?</nav>|<template\b.*?</template>', hold, body, flags=re.S)

    # 3. "Sources:" lines: numbers go on the prose paragraph before, the line itself goes
    def cite_url(url):
        if url in FILM_PAGE:
            return vid_cite(FILM_PAGE[url])
        if url in [B['details'] for B in BOOKS.values()]:
            return book_cite([B for B in BOOKS.values() if B['details'] == url][0])
        if any(url.startswith(B['pages']) for B in BOOKS.values()):
            return osx_cite(url)
        return web_cite(url)
    pieces, pos = [], 0
    for m in re.finditer(r'<p class="crs-src">([^<]*)(<a href="https?://.*?)</p>', body):
        links = re.findall(r'<a href="(https?://[^"]+)"[^>]*>(.*?)</a>', m.group(2))
        if not links:
            continue
        k = body.rfind('</p>', pos, m.start())
        while k != -1 and body[body.rfind('<p', 0, k):k].startswith('<p class="crs-src"'):
            k = body.rfind('</p>', 0, body.rfind('<p', 0, k))
        assert k >= pos, 'no prose paragraph before a Sources line'
        sups = ''.join(cite_url(url) for url, tx in links)
        if re.search(r'<(section|details)\b', body[k:m.start()]):
            k = body.rfind('</h3>', pos, m.start())
            assert k != -1 and not re.search(r'<(section|details)\b', body[k:m.start()]), 'no heading for a Sources line'
        pieces += [body[pos:k], sups, body[k:m.start()]]
        pos = m.end()
    pieces.append(body[pos:])
    body = ''.join(pieces)

    # 4. every other external link, in document order
    def link(m):
        url, attrs, text = m.group(1), m.group(2), m.group(3)
        if ('license' in attrs or url in (CC, TERMS) or url.startswith('https://creativecommons.org/') or url.startswith('https://media.savingplanets.com/')
                or re.match(r'https?://(?:[\w-]+\.)*savingplanets\.com(?:[/?#]|$)', url) or 'youtube.com/watch' in url):
            return m.group(0)
        return m.group(0) + '\x04' + cite_url(url)
    body = re.sub(r'<a href="(https?://[^"]+)"([^>]*)>(.*?)</a>', link, body)

    def li_fix(m):  # inside a resource list item the number goes at the end of the item
        li = m.group(0)
        sups = re.findall(r'\x04(\x05\d+\x05)', li)
        if not sups:
            return li
        li = re.sub(r'\x04\x05\d+\x05', '', li)
        return li[:-5] + ''.join(sups) + '</li>'
    body = re.sub(r'<li>(?:(?!</?li\b).)*\x04(?:(?!</?li\b).)*</li>', li_fix, body, flags=re.S)
    body = body.replace('\x04', '')
    body = re.sub(r'\x03(\d+)\x03', lambda m: keep[int(m.group(1))], body)
    s = s[:a] + body + s[b:]
    real = FN.Reg(tr)
    s = re.sub('\x05(\\d+)\x05', lambda m: real.cite(reg.keys[int(m.group(1))], reg.fns[reg.keys[int(m.group(1))]]), s)
    assert '\x05' not in s
    reg = real
    bt = re.search(r'<a class="sol-top-a" href="#top">([^<]*)</a>', s).group(1)
    sec = (f'<section class="sp-hub sp-stick crs-sources" id="sources" role="doc-endnotes" aria-labelledby="sources-h" data-pagefind-ignore>'
           f'<h2 id="sources-h">{tr["h"]}</h2><p class="crs-sources-lead">{tr["lead"]}</p>\n<ol class="crs-sources-list">\n{reg.render()}\n</ol>'
           f'<p class="sol-top"><a class="sol-top-a" href="#top">{bt}</a></p></section>')
    assert s.count('<!-- CRSREL:START -->') == 1 and 'id="sources"' not in s
    s = s.replace('<!-- CRSREL:START -->', sec + '<!-- CRSREL:START -->')
    return s, len(reg.order), sum(reg.cites.values()), nvid, nfig


def film_captions(s):
    """A film with no caption (TU Delft's Aerofoil Profiles) gets one like the other films of its kind on the page."""
    out, pos = [], 0
    for m in re.finditer(r'<figure class="crs-film[^"]*"[^>]*data-id="([^"]+)"', s):
        fe = s.index('</figure>', m.start())
        if '<figcaption>' in s[m.start():fe]:
            continue
        v = FILMS[m.group(1)]
        same = [x for x in re.finditer(r'<figure class="crs-film[^"]*"[^>]*data-id="([^"]+)"', s)
                if FILMS[x.group(1)]['kind'] == v['kind'] and '<figcaption>' in s[x.start():s.index('</figure>', x.start())]]
        f0 = s[same[0].start():s.index('</figure>', same[0].start())]
        cap = re.search(r'<figcaption>.*?</figcaption>', f0, re.S).group(0)
        cap = re.sub(r'(<span class="crs-film-title"><bdi lang="en" dir="ltr">)[^<]*(</bdi>)', lambda q: q.group(1) + E(v['title']) + q.group(2), cap, count=1)
        k = s.index('<div class="crs-film-tools">', m.start())
        assert k < fe
        out += [s[pos:k], cap]
        pos = k
    out.append(s[pos:])
    return ''.join(out)


def build(lang):
    s = base(lang)
    assert 'id="sources"' not in s and 'crs-tryit' not in s, 'BASE already has Template+ additions'
    for pat, rep in ASSETS:
        s, k = re.subn(pat, rep, s)
        assert k >= 1, pat
    if 'id="crs-closed-skip"' not in s:
        s = s.replace('</head>', TP.CLOSED_SKIP + '</head>', 1)
    s = film_captions(s)
    H = labels(s)
    for n in UNITS:
        s = unit(lang, n, s, H)
    return footnotes(lang, s)


def checks():
    """Recompute every Try it number (the strings in units.py must match)."""
    g, g0, mu = 9.81, 9.80665, 3.986e14
    T = 15.04 - 0.00649 * 3000
    p = 101.29 * ((T + 273.1) / 288.08) ** 5.256
    K4 = 1 / (math.pi * 0.85 * 9)
    r9 = 6371e3 + 800e3
    got = {
        1: round(850 * g, 1), 2: (round(T, 2), round(p, 2), round(p / (0.2869 * (T + 273.1)), 3)),
        3: round(math.sqrt(2 * 900 * g / (1.227 * 15 * 1.5)), 1),
        4: (round(1 / (2 * math.sqrt(0.02 * K4)), 1), round(math.sqrt(0.02 / K4), 2)),
        5: (2000 * 15, round(math.degrees(math.atan(1 / 15)), 1)),
        6: (round(840 / 73, 2), round((14 - 840 / 73) / 9, 2)),
        7: (300 * 60, round(2 / (1 + 300 / 240), 2)),
        8: round(350 * g0 * math.log(6), -1),
        9: (round(math.sqrt(mu / r9)), round(2 * math.pi * math.sqrt(r9 ** 3 / mu))),
        10: (round(12 * 18 / 20, 1), round((12 - 12 * 18 / 20) * 3.16, 1)),
    }
    want = {1: 8338.5, 2: (-4.43, 70.2, 0.911), 3: 25.3, 4: (17.3, 0.69), 5: (30000, 3.8), 6: (11.51, 0.28),
            7: (18000, 0.89), 8: 6150.0, 9: (7456, 6043), 10: (10.8, 3.8)}
    assert got == want, (got, want)
    return len(want)


def run(write=True):
    print('Try it checks', checks())
    for lang in LANGS:
        s, nsrc, ncit, nvid, nfig = build(lang)
        print(lang, 'sources', nsrc, 'citations', ncit, 'video captions', nvid, 'figure captions', nfig,
              'tryit', s.count('crs-tryit'), 'refresh', s.count('<p class="crs-refresh">'), 'algebra', s.count(f'<h3>{E(L(LAB["algebra"], lang))}</h3>'))
        if write:
            open(path(lang), 'w', encoding='utf8').write(s)


if __name__ == '__main__':
    run(write='--check' not in sys.argv)
