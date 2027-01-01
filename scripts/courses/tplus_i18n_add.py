#!/usr/bin/env python3
"""Add a finished set of translations to a Template+ course's tables, and check it against the English.

    python3 scripts/courses/tplus_i18n.py aero1 --missing              writes <course>_plus/i18n/todo_<unit>.txt, what is still to translate
    python3 scripts/courses/tplus_i18n_add.py aero1 5 --questions      shows each question of Unit 5 with its options, and the wording already on file for an option
    python3 scripts/courses/tplus_i18n_add.py aero1 5 lines.tsv        adds the translations of todo_5.txt (or of todo_page.txt, with "page" instead of 5)
    python3 scripts/courses/tplus_i18n_add.py aero1 5 own.tsv --set    sets lines for this unit only, for options whose gender or case does not fit the question

lines.tsv: one line for each line of the to-do file, in the same order: fr <TAB> es <TAB> ar <TAB> it <TAB> he.
own.tsv:   English <TAB> fr <TAB> es <TAB> ar <TAB> it <TAB> he. Nothing is written if a line, number or symbol does not match."""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
cid, unit = sys.argv[1:3]
DIR = HERE / f'{cid}_plus' / 'i18n'
F = DIR / ('page.txt' if unit == 'page' else f'u{unit}.txt')
rd = lambda p: [x for x in Path(p).read_text(encoding='utf-8').splitlines() if x.strip()]  # noqa: E731
num = lambda t: sorted(re.findall(r'\d+(?:\.\d+)?', t))  # noqa: E731
sym = lambda t: sorted(re.findall(r'[₀-₉²³⁴½√ρμνγπσψφωθΓΛδηα∞∇×÷=≈%<>≤≥]', t))  # noqa: E731

if '--questions' in sys.argv:
    have = {c[0]: c[1:] for p in (HERE / 'i18n_common.txt', DIR / 'page.txt', F) for c in (x.split('\t') for x in rd(p)) if len(c) == 6}
    for q in json.loads((HERE.parents[1] / f'assets/courses/{cid}/u{unit}.en.json').read_text(encoding='utf-8'))['quiz']:
        print('\n' + q['q'])
        for x in q['opts']:
            print('   ', x, '|', ' / '.join(have.get(x, ['to do'])))
    sys.exit()
new = [x.split('\t') for x in rd(sys.argv[3])]
if '--set' in sys.argv:
    rows = new
else:
    en = rd(DIR / f'todo_{unit}.txt')
    if len(en) != len(new):
        sys.exit(f'{len(en)} English lines, {len(new)} translated')
    rows = [[e, *t] for e, t in zip(en, new)]
bad = [f'{r[0]}: {len(r) - 1} languages' for r in rows if len(r) != 6 or not all(x.strip() for x in r)]
bad = bad or [f'{g}: {r[0]} | {x}' for r in rows for g, x in zip(('fr', 'es', 'ar', 'it', 'he'), r[1:]) if '--set' not in sys.argv and (num(x) != num(r[0]) or sym(x) != sym(r[0]))]
if bad:
    sys.exit('\n'.join(bad) + f'\n{len(bad)} problems, nothing written')
names = {r[0] for r in rows}
old = [x for x in rd(F) if x.split('\t')[0] not in names]
F.write_text('\n'.join(old + ['\t'.join(r) for r in rows]) + '\n', encoding='utf-8')
print(len(rows), 'lines in', F.name)
