#!/usr/bin/env python3
"""Add a course id to the AERO 101 shell selectors in the stylesheets and courses.js.

    python3 scripts/extend-shell-css.py calc1

Only the shared shell rules are widened. The per-course faint-equation backgrounds
(`main::after`) stay each course's own, so a calculus page keeps calculus equations.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = '[data-course="aero101"],[data-course="prop"]'


def widen(css, cid):
    new = f'[data-course="{cid}"]'
    out, pos, n = [], 0, 0
    # walk selector/body pairs; a rule is only widened if its selector does not end in main::after
    for m in re.finditer(r'([^{}]*)\{', css):
        sel = m.group(1)
        if BASE not in sel:
            continue
        s0, s1 = m.start(1), m.end(1)
        out.append(css[pos:s0])
        parts = sel.split(',')
        # selector lists can be long; widen per comma-group by operating on the whole text
        if sel.rstrip().endswith('main::after') or ('main::after' in sel and sel.count('main::after') == sel.count(BASE)):
            out.append(sel)
        else:
            if f'{BASE},{new}' in sel:
                out.append(sel)
            else:
                out.append(sel.replace(BASE, f'{BASE},{new}'))
                n += sel.count(BASE)
        pos = s1
    out.append(css[pos:])
    return ''.join(out), n


def main():
    cid = sys.argv[1]
    for name in ('assets/courses.css', 'assets/mobile-fix.css'):
        p = ROOT / name
        css = p.read_text(encoding='utf-8')
        css2, n = widen(css, cid)
        p.write_text(css2, encoding='utf-8')
        print(name, 'widened', n)
    p = ROOT / 'assets/courses.js'
    js = p.read_text(encoding='utf-8')
    m = re.search(r'/\^\(([a-z0-9|]+)\)\$/\.test', js)
    ids = m.group(1).split('|')
    if cid not in ids:
        js = js.replace(m.group(0), m.group(0).replace(m.group(1), m.group(1) + '|' + cid))
        p.write_text(js, encoding='utf-8')
        print('courses.js', ids + [cid])


if __name__ == '__main__':
    main()
