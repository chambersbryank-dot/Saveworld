"""Run every ENGR 130 Template+ code listing that has an 'out' and check it prints exactly that (Dec 15 2026).

    python3 scripts/courses/prog101_plus/check.py      exit 1 on any mismatch

Same rule as the course page's own examples (scripts/courses/prog101.py CHECKS): nothing goes live unless it runs as shown.
"""
import importlib
import os
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
for p in ('scripts/courses', 'scripts'):
    sys.path.insert(0, os.path.join(ROOT, p))


def listings():
    tk = importlib.import_module('prog101_plus.toolkit').PANELS
    for p in tk:
        for k, e in enumerate(p['examples'], 1):
            yield f'toolkit {p["id"]} example {k}', e.get('code'), e.get('out')
    for n in range(1, 10):
        try:
            u = importlib.import_module(f'prog101_plus.u{n}').U
        except ModuleNotFoundError:
            continue
        for k, w in enumerate(u.get('worked_add', []), 1):
            yield f'unit {n} worked_add {k}', w.get('code'), w.get('out')
        ti = u['tryit']
        yield f'unit {n} tryit', ti.get('sol_code') or ti.get('code'), ti.get('out')


def run(code):
    with tempfile.TemporaryDirectory() as d:  # some listings write files
        r = subprocess.run([sys.executable, '-c', code], capture_output=True, text=True, cwd=d, timeout=60)
    return r.stdout.rstrip('\n'), r.stderr


def main():
    bad = n = 0
    for name, code, out in listings():
        if not code or out is None:
            continue
        n += 1
        got, err = run(code)
        if got != out:
            bad += 1
            print(f'MISMATCH {name}\n  expected: {out!r}\n  got:      {got!r}\n  {err.strip()[-300:]}')
    print(f'{n} listings run, {bad} mismatches')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
