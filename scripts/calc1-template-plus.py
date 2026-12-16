#!/usr/bin/env python3
"""Calculus I (MATH 110) to AERO 101 Template+ (Bryan, Dec 7 2026).

Template = AERO 101's style, fonts and layout. Template+ = the template plus at least the same number of
each content element per unit (films, objectives, concepts, equations, worked examples, practice,
misconceptions, flashcards, quiz questions, Go Deeper, free texts). The content is calculus-specific.

    python3 scripts/calc1-template-plus.py            (rebuilds all six languages from the committed page)

Always rebuilds from `git show ceb75caeab:<page>` (the last six-unit page) so it is safe to run twice before the
change is committed. Unit data: scripts/courses/calc1_plus/u1.py … u10.py (SI translations).
"""
import html
import importlib
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
for p in ('scripts/courses/calc1_plus', 'scripts/courses', 'scripts'):
    sys.path.insert(0, os.path.join(ROOT, p))
from courses import aero101_watch as AW  # noqa: E402
from courses import aero101_bank as AB  # noqa: E402
import common as CM  # noqa: E402
from common import L, OLD, LAB, LANGS, OSX, OLD_FH, T  # noqa: E402
from films import FILMS, length  # noqa: E402
import top as TOP  # noqa: E402

PAGE = 'Calculus_I.html'
BASE = os.environ.get('CALC1_BASE', 'ceb75caeab')  # the last six-unit page (main before this change)
UNITS = [importlib.import_module(f'u{i}').U for i in range(1, 11)]
RTL = {'ar', 'he'}
NODE_PATH = os.environ.get('NODE_PATH', '/workspace/.sp-tools/node_modules')


def E(s):
    return html.escape(s, quote=False)


def EA(s):
    return html.escape(s, quote=True)


# RTL helpers: the same run finder build-courses.py uses for ar/he pages.
_src = open('scripts/build-courses.py', encoding='utf8').read()
BIDI = {'re': re}
exec(_src[_src.index('_FTOK = r"'):_src.index('def bidi(h):')], BIDI)


def bidi_html(h):
    keep = []

    def hold(m):
        keep.append(m.group(0))
        return f'\x00{len(keep) - 1}\x00'
    h = re.sub(r'<div class="crs-math">.*?</div>|<(script|style|pre|code)\b.*?</\1>|<bdi\b.*?</bdi>|<svg\b.*?</svg>', hold, h, flags=re.S)
    h = re.sub(r'>([^<\x00]+)<', lambda m: '>' + BIDI['_FRUN'].sub(BIDI['_wrap_run'], m.group(1)) + '<', h)
    return re.sub(r'\x00(\d+)\x00', lambda m: keep[int(m.group(1))], h)


RTL_CH = re.compile('[\u0590-\u06ff]')


def iso(t, lang):
    """Plain text for the JSON banks (check.js uses textContent): LTR isolates around math in ar/he."""
    if lang not in RTL or not t:
        return t
    if not RTL_CH.search(t):
        return '\u2066' + t + '\u2069'
    w = BIDI['_FRUN'].sub(BIDI['_wrap_run'], html.escape(t, quote=False))
    return html.unescape(w.replace('<bdi dir="ltr">', '\u2066').replace('</bdi>', '\u2069'))


def h2t(h, lang):
    if lang in RTL:
        h = re.sub(r'<bdi[^>]*>(.*?)</bdi>', '\u2066\\1\u2069', h, flags=re.S)
    return html.unescape(re.sub(r'<[^>]+>', '', h)).strip()


# ---------- parse the committed six-unit page ----------
def old_page(lang):
    p = PAGE if lang == 'en' else f'{lang}/{PAGE}'
    return subprocess.run(['git', 'show', f'{BASE}:{p}'], capture_output=True, text=True, check=True).stdout


def elem(s, start):
    """Outer HTML of the element whose opening tag starts at index start (nesting-aware)."""
    tag = re.match(r'<(\w+)', s[start:]).group(1)
    depth = 0
    for m in re.finditer(rf'<(/?){tag}\b[^>]*>', s[start:]):
        depth += -1 if m.group(1) else 1
        if depth == 0:
            return s[start:start + m.end()]
    raise ValueError('unclosed ' + tag)


def inner(outer):
    return outer[outer.index('>') + 1:outer.rindex('<')]


def lis(block):
    out, depth, st = [], 0, None
    for m in re.finditer(r'<(/?)li\b[^>]*>', block):
        if not m.group(1):
            if depth == 0:
                st = m.end()
            depth += 1
        else:
            depth -= 1
            if depth == 0:
                out.append(block[st:m.start()])
    return out


def h3_before(u, pos):
    hs = [m for m in re.finditer(r'<h3[^>]*>(.*?)</h3>', u[:pos])]
    return hs[-1].group(1) if hs else ''


def find(u, opener):
    i = u.find(opener)
    if i < 0:
        raise ValueError('missing ' + opener)
    return i


def parse_old(lang):
    s = old_page(lang)
    O, H = {}, {}
    for m in re.finditer(r'<section class="crs-unit" id="u(\d)"[^>]*>(.*?)</section></details>', s, re.S):
        n, u = int(m.group(1)), m.group(2)
        d = {}
        i = find(u, '<ul class="crs-obj">'); d['obj'] = lis(inner(elem(u, i))); H['obj'] = h3_before(u, i)
        H['objlead'] = re.search(r'</h3><p>([^<]*)</p><ul class="crs-obj">', u).group(1)
        i = find(u, '<ul class="crs-key">'); d['concepts'] = lis(inner(elem(u, i))); H['key'] = h3_before(u, i)
        d['eqs'] = re.findall(r'<figure class="crs-eq">.*?</figure>', u, re.S)
        H['eqs'] = h3_before(u, find(u, '<figure class="crs-eq">'))
        d['worked'] = []
        for w in re.finditer(r'<div class="crs-card crs-worked">', u):
            d['worked'].append(elem(u, w.start()))
        H['worked'] = h3_before(u, find(u, '<div class="crs-card crs-worked">'))
        i = find(u, '<ol class="crs-prac">'); d['practice'] = lis(inner(elem(u, i))); H['prac'] = h3_before(u, i)
        H['praclead'] = re.search(r'</h3><p>([^<]*)</p><ol class="crs-prac">', u).group(1)
        i = find(u, '<ul class="crs-mis">'); d['misc'] = lis(inner(elem(u, i))); H['misc'] = h3_before(u, i)
        d['cards'] = re.findall(r'<p class="crs-fc-f">(.*?)</p><p class="crs-fc-b">(.*?)</p>', u, re.S)
        H['fc'] = h3_before(u, find(u, '<div class="crs-fc"'))
        d['quiz'] = []
        for f in re.finditer(r'<fieldset data-ok="(\d+)">(.*?)</fieldset>', u, re.S):
            body = f.group(2)
            q = re.sub(r'^\s*(?:<bdi[^>]*>)?\d+(?:</bdi>)?[.)]\s*', '', re.search(r'<legend>(.*?)</legend>', body, re.S).group(1))
            opts = re.findall(r'<label><input[^>]*>\s*(.*?)</label>', body, re.S)
            why = re.search(r'<p class="crs-why"[^>]*>(.*?)</p>', body, re.S).group(1)
            d['quiz'].append({'q': q, 'opts': opts, 'ok': int(f.group(1)), 'why': why})
        H['quiz'] = h3_before(u, find(u, '<form class="crs-quiz"'))
        i = find(u, '<div class="crs-planet">'); po = elem(u, i)
        H['planet'] = re.search(r'<h3>(.*?)</h3>', po).group(1)
        d['planet'] = [re.sub(r'^<h3>.*?</h3>', '', inner(po))]
        i = u.rfind('<ul class="crs-res">'); d['free'] = lis(inner(elem(u, i))); H['free'] = h3_before(u, i)
        d['kicker'] = re.search(r'<p class="crs-kicker">(.*?)</p>', u).group(1)
        d['gc'] = re.search(r'<div class="gc-slot"[^>]*></div>', u).group(0)
        O[n] = d
        if n == 1:
            w = O[1]['worked'][0]
            H['ex'] = re.search(r'<strong>(.*?)\d+\.\d+</strong>', w).group(1)
            H['steps'] = re.search(r'<summary class="btn">(.*?)</summary>', w).group(1)
            H['ans'] = re.search(r'<p class="crs-ans"><strong>(.*?)</strong>', w).group(1)
            H['show'] = re.search(r'<summary class="btn">(.*?)</summary>', O[1]['practice'][0]).group(1)
            mi = O[1]['misc'][0]
            H['myth'] = re.search(r'<span class="crs-x">(.*?)</span>', mi).group(1)
            H['act'] = re.search(r'<span class="crs-ok">(.*?)</span>', mi).group(1)
            H['kick'] = re.sub(r'\d+', '{n}', d['kicker'])
            pl = d['planet'][0]
            srcs = re.findall(r'<p class="crs-src">([^<]*)<a', pl)
            H['onsp'], H['sources'] = srcs[0], srcs[1]
            H['credit'] = re.search(r'</a>: .*?\. ([^<.]*?)\s*<bdi dir="ltr">OpenStax', d['free'][0]).group(1).strip()
    H['week'] = re.search(r'<span class="crs-wk-lab">(.*?)&nbsp;', s).group(1)
    H['back'] = re.search(r'<a class="sol-top-a" href="#top">(.*?)</a>', s).group(1)
    return s, O, H


CREDIT_FIX = {'fr': 'Crédit :'}  # the committed French free-text lines lost the word before the colon


# ---------- films ----------
MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
MON3 = ['Jan.', 'Feb.', 'Mar.', 'Apr.', 'May', 'June', 'July', 'Aug.', 'Sept.', 'Oct.', 'Nov.', 'Dec.']


def vid(fid, tier, why):
    title, source, sec, date = FILMS[fid]
    return {'tier': tier, 'id': fid, 'length': length(sec), 'kind': 'mit', 'title': title,
            'page': 'https://www.youtube.com/watch?v=' + fid, 'source': source, 'why': why, 'date': date}


CAPTIONS = {
    'en': 'Captions for this lecture are available on YouTube.',
    'fr': 'Les sous-titres de ce cours sont disponibles sur YouTube.',
    'es': 'Los subtítulos de esta clase están disponibles en YouTube.',
    'ar': 'تتوفر الترجمة النصية لهذا الدرس على YouTube.',
    'it': 'I sottotitoli di questa lezione sono disponibili su YouTube.',
    'he': 'הכתוביות להרצאה זו זמינות ב-YouTube.',
}


def player(lang, v):
    p = AW._player(lang, v)
    y, mo, d = (int(x) for x in v['date'].split('-'))
    p = p.replace('(n.d.)', f'({y}, {MONTHS[mo - 1]} {d})').replace(', n.d., ', f', {d} {MON3[mo - 1]} {y}, ')
    p = p.replace(f'<p class="crs-film-note">{E(AW.CITE_ND[lang])}</p>', '', 1)
    # Dec 13 2026 (Bryan, OER Commons): one plain captions line instead of the "could not be retrieved" note.
    p = p.replace(f'<p class="crs-film-note">{E(AW.MISSING[lang])}</p>', f'<p class="crs-film-note">{E(CAPTIONS[lang])}</p>')
    assert 'n.d.' not in p, v['id']
    return p


def feature(lang, n, v):
    Lb = AW.LABELS[lang]
    return (f'<div class="crs-film-feature" id="u{n}-watch">{player(lang, v)}<h4>{E(Lb[v["tier"]])}</h4>'
            f'<p><a href="{EA(v["page"])}" rel="noopener" lang="en">{E(v["title"])}</a> ({E(AW._shared(lang, "in English"))})</p>'
            f'<p>{E(v["why"][lang])}</p><p class="crs-src">{AW._credit(lang, v)}</p></div>')


def more(lang, vids):
    if not vids:
        return ''
    Lb = AW.LABELS[lang]
    label, count, n = E(Lb['box']), E(Lb['count'].format(n=len(vids))), len(vids)
    out = [f'<section class="crs-watch" aria-label="{label}, {count}"><h3>{label} <span class="crs-watch-n"><bdi dir="ltr">{n}</bdi></span></h3>']
    for v in vids:
        t = AW._tier(lang, v).replace(AW._player(lang, v), player(lang, v), 1)
        out.append(t)
    out.append('</section>')
    return ''.join(out)


# ---------- KaTeX ----------
TEX = []


def tex_slot(tex):
    TEX.append(tex)
    return f'\x01EQ{len(TEX) - 1}\x01'


def render_tex(pages):
    if not TEX:
        return pages
    env = dict(os.environ, NODE_PATH=NODE_PATH)
    out = subprocess.run(['node', 'scripts/katex-render.cjs'], input=json.dumps(TEX), capture_output=True, text=True, env=env, check=True).stdout
    rendered = json.loads(out)
    return {k: re.sub(r'\x01EQ(\d+)\x01', lambda m: rendered[int(m.group(1))], v) for k, v in pages.items()}


def fh_href(fid):
    return f'Formula_Help.html?return={PAGE}%23top#{fid}'


def eqfig(lang, tex, cap, fid):
    return (f'<figure class="crs-eq"><div class="crs-math">{tex_slot(tex)}</div><p class="crs-eqtext" dir="ltr"></p>'
            f'<figcaption><a href="{fh_href(fid)}">{E(L(cap, lang))}</a></figcaption></figure>')


def link_old_fig(fig, fid):
    return re.sub(r'<figcaption>(.*?)</figcaption>', lambda m: f'<figcaption><a href="{fh_href(fid)}">{m.group(1)}</a></figcaption>', fig, count=1)


# ---------- example numbers ----------
STEM = {'en': 'Example', 'fr': 'xemple', 'es': 'jemplo', 'ar': 'مثال', 'it': 'sempio', 'he': 'דוגמה'}


def renumber(h, lang, exmap):
    pat = re.compile(rf'({STEM[lang]}\s*(?:<bdi dir="ltr">)?)(\d+)\.(\d+)')
    return pat.sub(lambda m: m.group(1) + exmap.get((int(m.group(2)), int(m.group(3))), f'{m.group(2)}.{m.group(3)}'), h)


def exmap_all():
    """Old example (unit, k) -> new 'N.k', from the OLD('eX','worked',i) references in the unit files."""
    mp = {}
    for n, u in enumerate(UNITS, 1):
        for k, w in enumerate(u['worked'], 1):
            if isinstance(w, OLD):
                mp[(int(w.unit[1]), w.i + 1)] = f'{n}.{k}'
    return mp


EXMAP = exmap_all()


# ---------- one unit ----------
def get(O, x):
    return O[int(x.unit[1])][x.kind][x.i]


def mathli(s):
    return f'<li><bdi dir="ltr">{E(s)}</bdi></li>'


def build_unit(lang, n, u, O, H):
    t = lambda x: E(L(x, lang))  # noqa: E731

    def get(O, x):  # an item already on the page, with its example numbers moved to the ten-unit numbering
        v = O[int(x.unit[1])][x.kind][x.i]
        return renumber(v, lang, EXMAP) if isinstance(v, str) else v
    title = L(u['title'], lang)
    kick = H['kick'].replace('{n}', str(n))
    vids = [vid(f, tier, why) for f, tier, why in u['films']]
    o = [f'<p class="crs-kicker">{kick}</p>', feature(lang, n, vids[0]), more(lang, vids[1:])]
    o.append(f'<h3>{H["obj"]}</h3><p>{H["objlead"]}</p><ul class="crs-obj">')
    o += [f'<li>{get(O, x) if isinstance(x, OLD) else t(x)}</li>' for x in u['obj']]
    o.append(f'</ul><h3>{H["key"]}</h3><ul class="crs-key">')
    o += [f'<li>{get(O, x) if isinstance(x, OLD) else t(x)}</li>' for x in u['concepts']]
    o.append(f'</ul><h3>{H["eqs"]}</h3>')
    for x in u['eqs']:
        if isinstance(x, OLD):
            o.append(link_old_fig(get(O, x), OLD_FH[(x.unit, x.i)]))
        else:
            o.append(eqfig(lang, *x))
    o.append(f'<h3>{t(LAB["roadmap"])}</h3><p>{t(LAB["roadmap_lead"])}</p><ol class="crs-how">')
    o += [f'<li>{t(x)}</li>' for x in u['roadmap']]
    o.append(f'</ol><h3>{t(LAB["algebra"])}</h3><ul class="crs-how">' + ''.join(mathli(a) for a in u['algebra']) + '</ul>')
    o.append(f'<h3>{H["worked"]}</h3>')
    for k, w in enumerate(u['worked'], 1):
        if isinstance(w, OLD):
            card = get(O, w)  # renumbered first, then its own label is forced to N.k
            card = re.sub(r'(<strong>)(.*?)\d+\.\d+(</strong>)', lambda m: f'{m.group(1)}{m.group(2)}{n}.{k}{m.group(3)}', card, count=1)
            o.append(card)
        else:
            o.append(f'<div class="crs-card crs-worked"><p class="crs-q"><strong>{H["ex"]}{n}.{k}</strong> {t(w["q"])}</p>'
                     f'<details><summary class="btn">{H["steps"]}</summary><ol>' + ''.join(f'<li>{t(s)}</li>' for s in w['steps']) +
                     f'</ol><p class="crs-ans"><strong>{H["ans"]}</strong> {t(w["a"])}</p></details></div>')
    ti = u['tryit']
    o.append(f'<h3>{t(LAB["tryit"])}</h3><div class="crs-card crs-worked crs-tryit"><p class="crs-q">{t(ti["q"])}</p>'
             f'<p>{t(LAB["tryit_lead"])}</p><ol>' + ''.join(f'<li>{t(s)}</li>' for s in ti['given']) +
             f'<li>{t(LAB["your_turn"])} …</li></ol>'
             f'<details><summary class="btn">{t(LAB["hint"])}</summary><p>{t(ti["hint"])}</p></details>'
             f'<details><summary class="btn">{t(LAB["full"])}</summary><ol>' + ''.join(f'<li>{t(s)}</li>' for s in ti['sol']) +
             f'</ol><p class="crs-ans"><strong>{H["ans"]}</strong> {t(ti["a"])}</p></details></div>')
    o.append(f'<h3>{H["prac"]}</h3><p>{H["praclead"]}</p><ol class="crs-prac">')
    for x in u['practice']:
        if isinstance(x, OLD):
            o.append(f'<li>{get(O, x)}</li>')
        else:
            q, a = x
            o.append(f'<li><p>{t(q)}</p><details><summary class="btn">{H["show"]}</summary><p>{t(a)}</p></details></li>')
    o.append(f'</ol><h3>{H["misc"]}</h3><ul class="crs-mis">')
    for x in u['misc']:
        if isinstance(x, OLD):
            o.append(f'<li>{get(O, x)}</li>')
        else:
            o.append(f'<li><p><span class="crs-x">{H["myth"]}</span> {t(x[0])}</p><p><span class="crs-ok">{H["act"]}</span> {t(x[1])}</p></li>')
    o.append('</ul>')
    quiz, cards = bank(lang, n, u, O)
    pre = '' if lang == 'en' else '../'
    srcp = f'{pre}assets/courses/calc1/u{n}.{lang}.json'
    o.append(f'<h3>{H["fc"]}</h3><div class="crs-deck" data-unit="u{n}" data-src="{srcp}" data-kind="cards">'
             f'<p class="crs-start-lead">{AB.lead(lang, "cards", len(cards), 8)}</p>'
             f'<button type="button" class="btn crs-btn crs-go">{AB.START[lang]}</button></div>')
    o.append(f'<h3>{H["quiz"]}</h3><div class="crs-quizapp" data-unit="u{n}" data-src="{srcp}">'
             f'<p class="crs-start-lead">{AB.lead(lang, "quiz", len(quiz), 15)}</p>'
             f'<button type="button" class="btn crs-btn crs-go">{AB.START[lang]}</button></div>')
    pl = u['planet']
    if isinstance(pl, OLD):
        body = get(O, pl)
    else:
        body = ''.join(f'<p>{t(p)}</p>' for p in pl['text'])
        body += f'<p class="crs-src">{H["onsp"]}' + ' · '.join(f'<a href="{pg}">{t(nm)}</a>' for nm, pg in pl['site']) + '</p>'
        body += f'<p class="crs-src">{H["sources"]}' + ' · '.join(f'<a href="{EA(url)}" rel="noopener">{E(nm)}</a>' for nm, url in pl['src']) + '</p>'
    o.append(f'<div class="crs-planet"><h3>{H["planet"]}</h3>{body}</div>')
    ine = '' if lang == 'en' else f' ({E(AW._shared(lang, "in English"))})'
    items = ''.join(f'<li><a href="{EA(url)}" rel="noopener" lang="en">{wrapname(nm, lang)}</a>{ine}: {t(desc)}</li>' for nm, url, desc in u['deeper'])
    o.append(f'<details class="crs-deeper"><summary class="btn">{DEEPER_SVG}<h3>{E(DEEPER[lang])}</h3></summary><ul class="crs-res">{items}</ul></details>')
    gc = O[1]['gc']
    gc = re.sub(r'#u1"', f'#u{n}"', gc)
    gc = re.sub(r'data-gc-title="[^"]*"', f'data-gc-title="{EA(kick + ": " + title)}"', gc)
    o.append(gc)
    o.append(f'<h3>{H["free"]}</h3><ul class="crs-res">')
    for x in u['free']:
        if isinstance(x, OLD):
            li = get(O, x)
            if lang in CREDIT_FIX:
                li = li.replace('. : <bdi dir="ltr">', f'. {CREDIT_FIX[lang]} <bdi dir="ltr">')
            o.append(f'<li>{li}</li>')
        else:
            (nm, url), desc = x
            cred = CREDIT_FIX.get(lang, H['credit'])
            inen = '' if lang == 'en' else f' ({E(AW._shared(lang, "in English"))})'
            o.append(f'<li><a href="{EA(url)}" rel="noopener">{wrapname(nm, lang)}{inen}</a>: {t(desc)} {cred} <bdi dir="ltr">OpenStax, Rice University</bdi>.</li>')
    o.append('</ul>')
    sec = ''.join(o)
    head = (f'<div class="sp-fold sp-hub"><details class="crs-fold crs-urow"><summary class="crs-urow-sum" aria-expanded="false">'
            f'<div class="sp-hub sp-stick"><h2 id="u{n}-h"><span class="btn crs-ubtn"><span class="crs-wk-lab">{H["week"]}&nbsp;<bdi dir="ltr">{u["weeks"]}</bdi>:</span> {E(title)}</span></h2></div>'
            f'<span class="crs-umeta">{t(u["meta"])}</span></summary>'
            f'<section class="crs-unit" id="u{n}" data-unit="u{n}" aria-labelledby="u{n}-h">')
    tail = f'</section></details><p class="sol-top"><a class="sol-top-a" href="#top">{H["back"]}</a></p></div>'
    return head + sec + tail, quiz, cards


def wrapname(nm, lang):
    return f'<bdi dir="ltr">{E(nm)}</bdi>' if lang in RTL else E(nm)


DEEPER = {'en': 'Go Deeper', 'fr': 'Pour approfondir', 'es': 'Para profundizar', 'ar': 'للتعمّق', 'it': 'Per approfondire', 'he': 'להעמקה'}
DEEPER_SVG = ('<svg class="crs-deeper-i" viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
              '<path fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" '
              'd="M12 6.2C10.6 4.8 8.4 4 6 4H4.5v14H6c2.2 0 4.2.7 6 2 1.8-1.3 3.8-2 6-2h1.5V4H18c-2.4 0-4.6.8-6 2.2z"/>'
              '<path fill="none" stroke="currentColor" stroke-width="1.6" d="M12 6.2v13.8"/></svg>')


def bank(lang, n, u, O):
    quiz = []
    for x in u['quiz']:
        if isinstance(x, OLD):
            q = get(O, x)
            item = {'type': 'mc', 'topic': L(u['title'], lang), 'q': h2t(q['q'], lang), 'opts': [h2t(a, lang) for a in q['opts']],
                    'ok': q['ok'], 'why': h2t(q['why'], lang)}
            sec = u['sec']
        else:
            item = {'type': x['type'], 'topic': L(x.get('topic') or u['title'], lang), 'q': iso(L(x['q'], lang), lang),
                    'ok': x['ok'], 'why': iso(L(x['why'], lang), lang)}
            if x['type'] == 'mc':
                item['opts'] = [iso(L(a, lang), lang) for a in x['opts']]
            sec = x.get('sec') or u['sec']
        item['src'] = OSX(sec)[1]
        item['srcName'] = f'OpenStax Calculus Volume 1, {sec}'
        quiz.append(item)
    cards = []
    for x in u['cards']:
        if isinstance(x, OLD):
            f, b = get(O, x)
            cards.append({'f': h2t(f, lang), 'b': h2t(b, lang)})
        else:
            cards.append({'f': iso(L(x['f'], lang), lang), 'b': iso(L(x['b'], lang), lang)})
    return quiz, cards


def check_quiz(quiz, n):
    for q in quiz:
        if q['type'] == 'mc':
            assert 0 <= q['ok'] < len(q['opts']), (n, q['q'])
            assert len(set(q['opts'])) == len(q['opts']), (n, q['q'], q['opts'])
        else:
            assert isinstance(q['ok'], bool), (n, q['q'])


# ---------- whole page ----------
def build(lang):
    s, O, H = parse_old(lang)
    a = s.index('<!-- OCW-U:START -->')
    b = s.index('<!-- OCW-U:END -->')
    region = s[a:b]
    first = region.index('<div class="sp-fold sp-hub"><details class="crs-fold crs-urow">')
    lastend = region.rindex('</section></details>')
    lastend = region.index('</div>', region.index('<p class="sol-top">', lastend)) + len('</div>')
    units = []
    os.makedirs('assets/courses/calc1', exist_ok=True)
    for n, u in enumerate(UNITS, 1):
        h, quiz, cards = build_unit(lang, n, u, O, H)
        check_quiz(quiz, n)
        units.append(h)
        with open(f'assets/courses/calc1/u{n}.{lang}.json', 'w', encoding='utf8') as f:
            json.dump({'quiz': quiz, 'cards': cards}, f, ensure_ascii=False, separators=(',', ':'))
    body = ''.join(units)
    if lang in RTL:
        body = bidi_html(body)
    region = region[:first] + body + region[lastend:]
    s = s[:a] + region + s[b:]
    s = TOP.apply(s, lang, O, H, UNITS, EXMAP, bidi_html if lang in RTL else (lambda x: x))
    return s


def main():
    pages = {lang: build(lang) for lang in LANGS}
    pages = render_tex(pages)
    for lang, s in pages.items():
        p = PAGE if lang == 'en' else f'{lang}/{PAGE}'
        open(p, 'w', encoding='utf8').write(s)
        print(lang, len(s))
    subprocess.run([sys.executable, 'scripts/fix-eqtext.py', PAGE], check=True)  # plain-text line under each equation
    for fid in {f for u in UNITS for f, _, _ in u['films']}:
        title, source, sec, date = FILMS[fid]
        with open(f'assets/courses/watch-meta/{fid}.json', 'w', encoding='utf8') as f:
            json.dump({'title': title, 'author_name': 'MIT OpenCourseWare', 'width': 480, 'height': 360}, f, ensure_ascii=False, indent=2)
            f.write('\n')


if __name__ == '__main__':
    main()
