#!/usr/bin/env python3
"""Writes the 50 translated question banks of AERO 101 (assets/courses/aero101/uN.<lang>.json) from the English banks as published.

    python3 scripts/courses/aero101_plus/bank_i18n.py          then: python3 scripts/courses/aero101_plus/bank_i18n_checks.py

Same questions, order, answer positions, answers, tolerances and sources as in English. Tables: i18n/u1.txt … u10.txt and topics.txt
(topics, units, and card: lines for a flashcard that needs other words than the same English text in a quiz).
A line is: English <TAB> fr <TAB> es <TAB> ar <TAB> it <TAB> he, with subscripts written C_L. Pages are never written."""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path[:0] = [str(HERE.parent), str(ROOT / 'scripts')]
_argv, sys.argv = sys.argv, [sys.argv[0], 'perf']   # the shared helpers want a course name; nothing of that course is used
import tplus_i18n as T  # noqa: E402
sys.argv = _argv
LANGS, RTL = T.LANGS, T.RTL
SUB = re.compile(r'(?<=[A-Za-zη])_([A-Za-z0-9]+(?:,max)?)')
TOPICS = T.read(HERE / 'i18n/topics.txt')


def raw(t):
    return re.sub(r'<sub>(.*?)</sub>', r'_\1', t)


def unit(n, lang):
    en = json.loads((ROOT / f'assets/courses/aero101/u{n}.en.json').read_text(encoding='utf-8'))
    table, used = T.read(HERE / f'i18n/u{n}.txt'), set()

    def f(t, kind=''):
        t = raw(t)
        used.add(t)
        row = TOPICS[kind + t] if kind and kind + t in TOPICS else table.get(t)
        assert row or not re.search(r'[A-Za-z]{4}', t), (n, t)
        s = T.tidy(row[lang] if row else t, lang)
        if lang in RTL:
            s = T.isolate(T.tplus.iso(s, lang))
            s = re.sub('\u2069([\u0300-\u036f]+)', '\\1\u2069', s)   # the bar of c̄ stays with its letter
        return SUB.sub(r'<sub>\1</sub>', s)

    word = lambda t: TOPICS[t][lang] if t in TOPICS else t  # noqa: E731
    quiz = []
    for z in en['quiz']:
        x = {**z, 'topic': word(z['topic']), 'q': f(z['q']), 'why': f(z['why'])}
        if 'opts' in z:
            x['opts'] = [f(o) for o in z['opts']]
        else:
            x['unit'] = word(z['unit'])
        quiz.append(x)
    cards = [{'f': f(c['f'], 'card:'), 'b': f(c['b'])} for c in en['cards']]
    assert not set(table) - used, (n, list(set(table) - used)[:3])
    return {'quiz': quiz, 'cards': cards}


def main():
    for lang in LANGS:
        for n in range(1, 11):
            (ROOT / f'assets/courses/aero101/u{n}.{lang}.json').write_text(json.dumps(unit(n, lang), ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print('50 banks written')


if __name__ == '__main__':
    main()
