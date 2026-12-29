#!/usr/bin/env python3
"""Checks the 50 translated question banks of AERO 101 as published against the English banks, without importing bank_i18n.py.
Order, answers, sources, every number and symbol, every printed calculation, four different options, no repeated question or flashcard,
no English left over, unbroken direction marks; planted errors must be caught.
python3 scripts/courses/aero101_plus/bank_i18n_checks.py [--table]"""
import copy
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
LANGS, RTL = ('fr', 'es', 'ar', 'it', 'he'), ('ar', 'he')
SCRIPT = {'ar': '[\u0621-\u064a]', 'he': '[\u05d0-\u05ea]'}
SAME = {(lang, w) for w, langs in {'Wright Flyer': 'fr es it', 'Moment': 'fr', 'newtons': 'fr es', 'watts': 'fr', 'Turbine': 'fr', '9 minutes': 'fr', '92 minutes': 'fr',
                                 'Winglet': 'es it', 'zero': 'it', 'Turbofan': 'it'}.items() for lang in langs.split()}   # the same word in both languages
NAMES = {'NASA', 'EPA', 'Landsat', 'Wright', 'Flyer', 'Kitty', 'Hawk', 'Mach', 'SAF', 'CG', 'trim', 'vis', 'viva', 'ln', 'tan', 'max', 'hp', 'cm', 'km', 'kg', 'kN', 'kW', 'MN', 'Pa', 'kPa',
         'kJ', 'mol', 'rad', 'sp', 'cg', 'np', 'AR', 'KC', 'SC', 'pRT', 'qSC', 'mg', 'gh', 'mgh', 'cos', 'sin', 'ρV', 'πeAR', 'RT', 'ρRT', 'γRT', 'DV', 'GM', 'Vc', 'eAR', 'μr', 'ρVc', 'ρSC', 'πα', 'Δv', 'μT', 'ṁg', 'ṁv'}
ENGLISH = {'the', 'of', 'and', 'is', 'with', 'about', 'to', 'at', 'which', 'what', 'why', 'how', 'give', 'your', 'answer', 'find', 'use', 'from', 'its', 'than', 'thrust', 'lift', 'drag', 'weight', 'speed', 'fuel', 'aircraft', 'wing'}


def plain(t):
    return re.sub('<[^>]+>|[\u2066-\u2069\u200e\u200f]', '', t)


def num(t):
    t = re.sub(r'(?<=\d)[,\u00a0\u202f ](?=\d{3}(?!\d))', '', re.sub(r'\s', ' ', plain(t)))
    return Counter(re.findall(r'\d+(?:\.\d+)?|[₀-₉⁰¹²³⁴⁵⁶⁷⁸⁹⁻√πρμγαηΔ×≈=−+%°/()^]', re.sub(r'(?<=[^\W\d_]{3})/(?=[^\W\d_]{3})', '', t)))


def strict(t):
    """the same without brackets, which a sentence may add"""
    return Counter({k: v for k, v in num(t).items() if k not in '()'})


def sums(t):
    """calculations with a sign between numbers, without spaces"""
    t = re.sub(r'(?<=\d)[,\u00a0\u202f ](?=\d{3}(?!\d))', '', re.sub(r'\s', ' ', plain(t)))
    return [re.sub(r'\s', '', m).rstrip('.') for m in re.findall(r'[\d.()πe√^/²³]+(?: ?[×+−=/] ?[\d.()πe√^/²³]+)+', t) if re.search('[=×]', m)]


def check(en, tr):
    bad = []
    say = lambda *a: bad.append(' '.join(map(str, a)))  # noqa: E731
    for n in range(1, 11):
        e = en[n]
        for lang in LANGS:
            t = tr[lang, n]
            if (len(t['quiz']), len(t['cards'])) != (len(e['quiz']), len(e['cards'])):
                say(lang, n, 'count'); continue
            pairs = []
            for i, (a, b) in enumerate(zip(e['quiz'], t['quiz']), 1):
                w = f'{lang} u{n} q{i}'
                if list(a) != list(b) or any(a[k] != b[k] for k in ('type', 'ok', 'tol', 'src', 'srcName') if k in a):
                    say(w, 'answer, tolerance or source')
                pairs += [(f'{w} {k}', a[k], b[k]) for k in ('q', 'why')] + [(f'{w} option {j}', x, y) for j, (x, y) in enumerate(zip(a.get('opts', []), b.get('opts', [])), 1)]
                if 'opts' in a and (len(b['opts']) != 4 or len({plain(o).casefold().strip() for o in b['opts']}) != 4):
                    say(w, 'options')
                if 'unit' in a and a['unit'] != b['unit'] and not a['unit'].startswith('million'):
                    say(w, 'unit')
                if a['q'].endswith('?') != (b['q'].rstrip('\u2069')[-1] in '?؟') or a['q'].endswith('…') and '…' not in b['q']:
                    say(w, 'question mark')
            for i, (a, b) in enumerate(zip(e['cards'], t['cards']), 1):
                pairs += [(f'{lang} u{n} card {i} {k}', a[k], b[k]) for k in 'fb']
            for w, a, b in pairs:
                if not b.strip():
                    say(w, 'empty'); continue
                if strict(a) != strict(b):
                    say(w, 'numbers', dict(strict(a) - strict(b)), dict(strict(b) - strict(a)))
                if sorted(sums(a)) != sorted(sums(b)):
                    say(w, 'calculation', sums(a), sums(b))
                if a.count('<sub>') != b.count('<sub>') or re.search(r'[A-Za-zη]_[A-Za-z0-9]', b):
                    say(w, 'subscripts')
                words = [x for x in re.findall(r'[^\W\d_]{2,}', plain(re.sub('<sub>.*?</sub>', ' ', b))) if x not in NAMES]
                if {x.lower() for x in words} & (ENGLISH - ({'a', 'at', 'to'} if lang != 'he' else set())):
                    say(w, 'English left', words[:6])
                if lang in RTL:
                    if [x for x in words if re.search('[A-Za-z]{3}', x)]:
                        say(w, 'Latin word', [x for x in words if re.search('[A-Za-z]{3}', x)])
                    if re.search('[A-Za-z]{4}', re.sub('|'.join(sorted(NAMES, key=len, reverse=True)), '', plain(a))) and not re.search(SCRIPT[lang], b):
                        say(w, 'not translated')
                    if re.search('\u2066[^\u2069]*(\u2066|$)', b) or b.count('\u2066') != b.count('\u2069') or re.search('\u2069[\u0300-\u036f]', b):
                        say(w, 'direction marks')
                    if re.search(SCRIPT['he' if lang == 'ar' else 'ar'], b):
                        say(w, 'wrong script')
                elif plain(a) == plain(b) and re.search('[a-z]{4}', plain(a)) and (lang, plain(a)) not in SAME:
                    say(w, 'not translated')
                if lang == 'fr' and re.search(r'(?<![\u00a0\d]) ?[?;!](?!\w)|\w:(?= )', plain(b)):
                    say(w, 'French spacing')
                if re.search(r'  | [.,]|\.\.', plain(b)):
                    say(w, 'spacing')
            for kind, xs in (('question', [q['q'] for q in t['quiz']]), ('flashcard', [c['f'] for c in t['cards']])):
                if len({re.sub(r'\W+', ' ', plain(x)).casefold().strip() for x in xs}) != len(xs):
                    say(lang, n, 'repeated', kind)
    for lang in LANGS:   # one English topic is one topic everywhere
        seen = {}
        for n in range(1, 11):
            for a, b in zip(en[n]['quiz'], tr[lang, n]['quiz']):
                if seen.setdefault(a['topic'], b['topic']) != b['topic']:
                    say(lang, n, 'topic', a['topic'])
        if len(set(seen.values())) != len(seen):
            say(lang, 'two topics with one name', [k for k, v in Counter(seen.values()).items() if v > 1])
    return bad


def edit(t, lang, n, part, i, key, f):
    t = copy.deepcopy(t); x = t[lang, n][part][i]; old = json.dumps(x)
    x[key] = f(x[key]); assert json.dumps(x) != old, (lang, n, key)
    return t


def swap(o):
    return [o[1], o[1], *o[2:]]


def main():
    rd = lambda n, lang: json.loads((ROOT / f'assets/courses/aero101/u{n}.{lang}.json').read_text(encoding='utf-8'))  # noqa: E731
    en = {n: rd(n, 'en') for n in range(1, 11)}
    tr = {(lang, n): rd(n, lang) for lang in LANGS for n in range(1, 11)}
    bad = check(en, tr)
    P = {
        'a changed number': edit(tr, 'fr', 8, 'quiz', 16, 'q', lambda s: s.replace('450', '405')),
        'a changed sign': edit(tr, 'es', 6, 'quiz', 16, 'why', lambda s: s.replace('−', '+')),
        'a moved answer': edit(tr, 'it', 3, 'quiz', 0, 'ok', lambda k: (k + 1) % 4),
        'two equal options': edit(tr, 'he', 4, 'quiz', 1, 'opts', swap),
        'an English line': edit(tr, 'ar', 5, 'cards', 3, 'b', lambda s: en[5]['cards'][3]['b']),
        'a lost subscript': edit(tr, 'he', 3, 'quiz', 1, 'q', lambda s: re.sub('</?sub>', '', s)),
        'a lost direction mark': edit(tr, 'ar', 9, 'quiz', 16, 'q', lambda s: s.replace('\u2069', '', 1)),
        'another tolerance': edit(tr, 'fr', 1, 'quiz', 17, 'tol', lambda x: x * 10),
        'another source': edit(tr, 'es', 10, 'quiz', 2, 'src', lambda s: s + 'x'),
        'a repeated flashcard': edit(tr, 'it', 7, 'cards', 1, 'f', lambda s: tr['it', 7]['cards'][0]['f']),
        'a changed unit': edit(tr, 'he', 9, 'quiz', 16, 'unit', lambda s: 'm/s'),
        'an empty explanation': edit(tr, 'ar', 2, 'quiz', 0, 'why', lambda s: ' '),
    }
    miss = [k for k, t in P.items() if len(check(en, t)) <= len(bad)]
    lines = sum(len(q.get('opts', [])) + 2 for lang in LANGS for n in en for q in tr[lang, n]['quiz']) + sum(2 * len(tr[lang, n]['cards']) for lang in LANGS for n in en)
    if '--table' in sys.argv:
        print('| Unit | English | French | Spanish | Arabic | Italian | Hebrew |\n|---|' + '---|' * 6)
        for n in en:
            print(f'| {n} | {len(en[n]["quiz"])} questions, {len(en[n]["cards"])} cards | ' + ' | '.join('match' if not [b for b in bad if re.match(rf'{lang} u?{n}\b', b)] else 'differ' for lang in LANGS) + ' |')
    for b in bad:
        print(b)
    print(f'{len(bad)} problems in {lines} translated lines (1,000 questions, 1,000 flashcards); {len(P) - len(miss)} of {len(P)} planted errors caught', miss or '')
    sys.exit(bool(bad or miss))


if __name__ == '__main__':
    main()
