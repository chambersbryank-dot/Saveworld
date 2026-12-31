#!/usr/bin/env python3
"""Flight Dynamics & Controls (AERO 420) in fr, es, ar, it, he, matched to the verified English page (translation pass, dispatch board #871).

    python3 scripts/courses/fdc_plus/i18n_build.py

The translated pages already have the course's Template+ content. This script gives them the English corrections of en_build.py; it does not rebuild them.
Input = the five pages and their banks at BASE, read from git, so a rerun gives the same result.
i18n/page.txt   the corrected lines (language, old text, new text; each old text is found exactly once)
i18n/bank.txt   the replaced questions and cards; every other question keeps its translation and takes the English answer position
i18n/lines.txt  lines that were still in English on all five pages
i18n/terms.txt  one word for one idea across page and banks, and pieces of formulas that read in the wrong order
Decimal commas become points, as in the rest of these pages. Then run: python3 scripts/build-critical.py --only Flight_Dynamics_Controls.html,
scripts/courses/tplus_i18n_check.py fdc and scripts/quiz-sweep.py
"""
import html
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path[:0] = [str(ROOT / 'scripts'), str(ROOT / 'scripts' / 'courses')]
import tplus  # noqa: E402
from fdc_plus import en_build as EN  # noqa: E402
from fdc_plus.en_bank import CARDS, QUIZ  # noqa: E402

BASE = '58a35498b3b45b8c85e112fb0bd6aef3492aaf40'   # origin/main, Dec 28 2026 (after #949)
LANGS, RTL = ['fr', 'es', 'ar', 'it', 'he'], ('ar', 'he')
git = lambda p, rev=BASE: subprocess.run(['git', 'show', f'{rev}:{p}'], cwd=ROOT, capture_output=True, text=True, check=True).stdout  # noqa: E731
rows = lambda f: [r.split('\t') for r in (HERE / 'i18n' / f).read_text(encoding='utf-8').splitlines() if r and not r.startswith('# ')]  # noqa: E731
LIMIT = 'y(∞) = lim s→0 of sY(s)'
EQ_WORDS = {LIMIT: {'fr': 'y(∞) = lim s→0 de sY(s)', 'es': 'y(∞) = lim s→0 de sY(s)', 'it': 'y(∞) = lim s→0 di sY(s)', 'ar': 'y(∞) = lim(s→0) sY(s)', 'he': 'y(∞) = lim(s→0) sY(s)'},
            'ramp error = 2/K': {'fr': 'erreur de traînage = 2/K', 'es': 'error ante rampa = 2/K', 'it': 'errore alla rampa = 2/K', 'ar': 'خطأ المنحدر = 2/K', 'he': 'שגיאת רמפה = 2/K'}}


# word_sums() and isolate() of the shared translation builder, which cannot be imported here: it loads a course's build.py
_src = (ROOT / 'scripts/courses/tplus_i18n.py').read_text(encoding='utf-8')
SUMS = {'re': re}
exec(_src[_src.index("ARITH = "):_src.index('def finish(s, lang):')], SUMS)


def cbar(s, a, b):
    """c̄ and θ̇ are letters with a combining mark: the mark, and the "= 2.0 m" after it, stay with their letter in one left-to-right piece"""
    s = re.sub(re.escape(b) + '([\u0300-\u036f]+)', r'\1' + b, s)
    s = re.sub(r'(?<![A-Za-z])((?:(?:[A-Za-z]|[½ρ]\S*) )*c\u0304) ' + re.escape(a) + '(?==)', a + r'\1 ', s)
    return re.sub(r'(?<=[\u0590-\u06ff] )(θ\u0308) ' + re.escape(a) + r'(\+ 2θ\u0307)' + re.escape(b) + ' ' + re.escape(a), a + r'\1 \2 ', s)


def rtl_page(s):
    """"ratio = 2 × 3" between right-to-left words: the = stands beside the word"""
    a, b = s.index('<main'), s.index('id="sources"')
    x = cbar(s[a:b], '<bdi dir="ltr">', '</bdi>')
    x = re.sub(r'(?<=[\u0590-\u06ff]) <bdi dir="ltr">([=≈]) ', r' \1 <bdi dir="ltr">', x)
    return s[:a] + SUMS['word_sums'](x, '<bdi dir="ltr">', '</bdi>', '<>') + s[b:]


def table():
    out = {}
    for r in rows('bank.txt'):
        assert len(r) == 6 and all(x.strip() for x in r), r[0]
        assert out.setdefault(r[0], dict(zip(LANGS, r[1:]))) == dict(zip(LANGS, r[1:])), r[0]
    return out


T, USED = table(), set()
TERMS, HIT = rows('terms.txt'), set()


def terms(t, lang):
    for i, (lg, a, b) in enumerate(TERMS):
        if lg == lang and a in t:
            HIT.add(i)
            t = t.replace(a, b)
    return t


def left_over(s, lang):
    for r in rows('lines.txt'):
        en, new = html.escape(r[0], quote=False), tplus.iso(r[1 + LANGS.index(lang)], lang)
        new = html.escape(new, quote=False).replace('\u2066', '<bdi dir="ltr">').replace('\u2069', '</bdi>')
        s, k = re.subn(r'(>\s?)(?:<bdi dir="ltr">)?' + re.escape(en) + r'(?:</bdi>)?(?=</(?:p|li)>)', lambda m: m[1] + new, s)
        assert k == 1 or (en == r[1 + LANGS.index(lang)] and k == 0), (lang, k, en)
    return s


def wordless(t):
    return not re.search(r'[A-Za-z]{3,}', re.sub(r'_\(?[A-Za-zα-ω]+|\b(?:sin|cos|tan|exp|rad|deg)\b|\b(?:N·m|kg|m/s|dB)\b', '', t))


def look(t, lang):
    if t in T:
        USED.add(t)
        return T[t][lang]
    assert wordless(t), t
    return t


def tidy(s, lang):
    """number and punctuation spacing of these pages: 0.25, 10 500 and 50 % (fr, es), thousands with a comma in ar and he"""
    if lang not in RTL:
        s = re.sub(r'(?<=\d),(?=\d{3}(?!\d))', '\u00a0', s)
    if lang in ('fr', 'es'):
        s = re.sub(r'(?<=\d) ?%', '\u00a0%', s)
    return re.sub(r' (?=[:;?!»])', '\u00a0', s) if lang == 'fr' else s


def points(t, en):
    """0,25 -> 0.25 for every decimal number the English text has"""
    num = set(re.findall(r'\d[\d,]*(?:\.\d+)?', en))
    return re.sub(r'(?<![\d,.])(\d+),(\d+)(?![\d,]*\d)', lambda m: f'{m[1]}.{m[2]}' if f'{m[1]}.{m[2]}' in num and m[0] not in num else m[0], t)


def page(lang, en):
    s = git(f'{lang}/{EN.PAGE}')
    a, b = s.index('<main'), s.index('</main>')
    if lang not in RTL:
        s = s[:a] + ''.join(p if i % 2 else points(p, en) for i, p in enumerate(re.split(r'(<(?:script|style|svg|annotation)\b.*?</(?:script|style|svg|annotation)>|<[^>]*>)', s[a:b], flags=re.S))) + s[b:]
    for lg, old, new in rows('page.txt'):
        if lg == lang:
            assert s.count(old) == 1, (lang, s.count(old), old)
            s = s.replace(old, new)
    if lang == 'it':
        s = re.sub(r'(?i)(a)utoverifica', r'\1utovalutazione', s)   # one word for the self-check, as on the other courses
    for x, y in EN.LINKS.items():
        assert x in s
        s = s.replace(x, y)
    for key, lines in EN.EQ.items():
        a = s.index(f'<section class="crs-unit" id="{key}"' if key[0] == 'u' else f'id="{key}"')
        b = s.index('</section></details>', a) if key[0] == 'u' or key == 'labF' else s.index('id="lab' + chr(ord(key[3]) + 1) + '"', a)
        it = iter(lines)

        def line(m):
            t = next(it)
            words = t in EQ_WORDS
            t = html.escape(EQ_WORDS[t][lang] if words else t, quote=False)
            if lang not in RTL:
                return f'<p class="crs-eqtext" dir="ltr">{t}</p>'
            w, eq, rest = t.partition(' = ')
            return f'<p class="crs-eqtext" dir="rtl">{w} = <bdi dir="ltr">{rest}</bdi></p>' if words and tplus.RTL_CH.search(w) else f'<p class="crs-eqtext" dir="ltr"><bdi dir="ltr">{t}</bdi></p>'
        x, k = re.subn(r'<p class="crs-eqtext" dir="ltr">.*?</p>', line, s[a:b], flags=re.S)
        assert k == len(lines), (lang, key, k)
        s = s[:a] + x + s[b:]
    s = EN.deeper(EN.sub_page(s))
    return left_over(terms(rtl_page(s) if lang in RTL else s, lang), lang)


def bank(n, lang):
    old_en = json.loads(git(f'assets/courses/fdc/u{n}.en.json', EN.BASE))
    en = json.loads((ROOT / f'assets/courses/fdc/u{n}.en.json').read_text(encoding='utf-8'))
    tr = json.loads(git(f'assets/courses/fdc/u{n}.{lang}.json'))
    final = lambda t: EN.sub(t)  # noqa: E731
    new = lambda t: final(tplus.iso(tidy(look(t, lang), lang), lang))  # noqa: E731
    quiz, cards = [], []
    for i, (e, o, t) in enumerate(zip(en['quiz'], old_en['quiz'], tr['quiz'], strict=True), 1):
        if i in QUIZ[n]:
            q, key, *wrong, why = QUIZ[n][i]
            by = {EN.sub(x): x for x in (key, *wrong)}
            assert e['q'] == EN.sub(q) and by[e['opts'][e['ok']]] == key
            q, opts, why = new(q), [new(by[x]) for x in e['opts']], new(why)
        else:
            assert (o['type'], o['ok']) == (t['type'], t['ok']) and len(t['opts']) == len(set(o['opts'])) == 4, (n, i)
            fix = lambda x, y: final(points(x, y) if lang not in RTL else x)  # noqa: E731
            j = {EN.sub(x): k for k, x in enumerate(o['opts'])}
            q, why = fix(t['q'], o['q']), re.sub(r'(?<![.!?])(\u2069?)$', r'\1.', fix(t['why'], o['why']).strip())
            opts = [fix(t['opts'][j[x]], o['opts'][j[x]]) for x in e['opts']]
        assert len({x.strip().casefold() for x in opts}) == 4, (n, i, lang, opts)
        quiz.append({**e, 'topic': t['topic'], 'q': q, 'opts': opts, 'why': why})
    for i, (e, o, t) in enumerate(zip(en['cards'], old_en['cards'], tr['cards'], strict=True), 1):
        if i in CARDS.get(n, {}):
            cards.append({**e, 'f': new(CARDS[n][i][0]), 'b': new(CARDS[n][i][1])})
        else:
            c = {k: final(points(t[k], o[k]) if lang not in RTL else t[k]) for k in 'fb'}
            for k in 'fb':   # cards whose text was changed on its own
                if o[k] in EN.CARD_TEXT:
                    c[k] = new(EN.CARD_TEXT[o[k]])
                elif o[k] in T and (n, k) == (1, 'f'):
                    c[k] = new(o[k])
            cards.append({**e, **c})
    if lang in RTL:
        # an "= …" at the end is read after its symbol
        bar = lambda t: re.sub(r' ([=≈])\u2069(?= ?…)', '\u2069 \\1', SUMS['isolate'](cbar(t, '\u2066', '\u2069')))  # noqa: E731
        quiz = [{**q, 'q': bar(q['q']), 'opts': [bar(o) for o in q['opts']], 'why': bar(q['why'])} for q in quiz]
        cards = [{**c, 'f': bar(c['f']), 'b': bar(c['b'])} for c in cards]
    w = lambda v: terms(v, lang)  # noqa: E731
    quiz = [{**q, 'q': w(q['q']), 'opts': [w(o) for o in q['opts']], 'why': w(q['why'])} for q in quiz]
    return dict(quiz=quiz, cards=[{**c, 'f': w(c['f']), 'b': w(c['b'])} for c in cards])


def build():
    en = re.sub(r'<[^>]+>', ' ', EN.git(EN.PAGE))
    for lang in LANGS:
        (ROOT / lang / EN.PAGE).write_text(page(lang, en), encoding='utf-8')
        for n in range(1, 11):
            (ROOT / f'assets/courses/fdc/u{n}.{lang}.json').write_text(json.dumps(bank(n, lang), ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    assert len(HIT) == len(TERMS), [TERMS[i] for i in range(len(TERMS)) if i not in HIT]
    assert not set(T) - USED, sorted(set(T) - USED)[:8]
    print(len(rows('page.txt')), 'corrected lines ·', sum(map(len, EN.EQ.values())), 'formula lines ·', sum(map(len, QUIZ.values())), 'questions and', sum(map(len, CARDS.values())), 'cards replaced in each of five languages')


if __name__ == '__main__':
    build()
