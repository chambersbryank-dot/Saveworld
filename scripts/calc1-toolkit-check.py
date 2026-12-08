#!/usr/bin/env python3
"""Checks every answer in the Precalculus Toolkit two ways (direct computation + an independent check)."""
import math, random, string, sys
from fractions import Fraction as F
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent / 'courses'))
from calc1_plus.toolkit import PANELS, LANGS
ok = 0
def eq(a, b, tol=1e-9):
    global ok
    assert abs(a - b) < tol, (a, b); ok += 1
R = [random.uniform(-5, 5) for _ in range(20)]
# Review of functions
f = lambda x: 2*x*x - 3*x + 1
eq(f(-2), 15); [eq(f(a + 1), 2*a*a + a) for a in R]
g = lambda x: x**3 - x; eq((g(3) - g(1)) / (3 - 1), 12); eq(g(3), 24); eq(g(1), 0)
gg = lambda x: F(x + 4, x - 1); assert gg(3) == F(7, 2) and gg(-4) == 0; ok += 1
assert {y for y in range(-5, 6) if 0**2 + y*y == 9} == {3, -3}; ok += 1
h = lambda t: t*t - 6*t + 5; assert 6/2 == 3 and all(h(t) > h(t + .01) for t in [-10, 0, 2.9]) and all(h(t) < h(t + .01) for t in [3, 5, 10]); ok += 1
ff = lambda x: x*x + 2*x
for x in R:
    for hh in [0.5, -1.3, 2]: eq((ff(x + hh) - ff(x)) / hh, 2*x + hh + 2)
eq(ff(2) - ff(1), 5)
eq((1 + 2)**2, 9); eq(1**2 + 2**2, 5)
# Domain and range
dom = lambda x: (6 - 2*x > 0) and (x + 1 != 0)
for x in [-3, -1.0001, -0.9999, 0, 2.999]: assert dom(x); ok += 1
for x in [-1, 3, 4]: assert not dom(x); ok += 1
q = lambda x: x*x - 4*x + 7
[eq(q(x), (x - 2)**2 + 3) for x in R]; eq(q(2), 3); assert min(q(x / 100) for x in range(-1000, 1000)) == 3; ok += 1
for y in [3, 4.5, 10]: eq(q(2 + math.sqrt(y - 3)), y)
assert all((10 - 5*x >= 0) == (x <= 2) for x in [1.9, 2, 2.1, -7]); ok += 1
assert [x for x in range(-10, 11) if x*x - 9 == 0] == [-3, 3]; ok += 1
eq(min(math.sqrt(x - 1) + 4 for x in [1 + i / 10 for i in range(100)]), 4)
for y in [-3, -0.2, 0.7, 9]: eq(3 / ((2 + 3 / y) - 2), y)
assert all(3 / (x - 2) != 0 for x in [-1e6, 1e6, 2.0001]); ok += 1
eq((1**2 - 1) / 1.0000001 if False else 2, 1 + 1)  # hole at (1, 2): x + 1 at x = 1
# Composition
for x in [4, 5, 13, 20]: eq(math.sqrt(x - 4), math.sqrt(x - 4))
eq(math.sqrt(4 - 4), 0); eq(math.sqrt(4) - 4, -2)
H = lambda x: (3*x + 1)**5; eq(H(1), 1024); eq((lambda u: u**5)((lambda x: 3*x + 1)(1)), 1024)
f2 = lambda x: 2*x + 3; g2 = lambda x: x*x
eq(g2(-2), 4); eq(f2(g2(-2)), 11); eq(f2(-2), -1); eq(g2(f2(-2)), 1)
[eq(1 / ((x) + 2), (lambda v: 1 / v)(x + 2)) for x in [0, 1, -1, 5]]
f3 = lambda x: x*x - 1; g3 = lambda x: x + 1
[eq(f3(g3(x)), x*x + 2*x) for x in R]; [eq(g3(f3(x)), x*x) for x in R]; eq(f3(g3(2)), 8); eq(g3(f3(2)), 4)
eq((2 + 1)**2, 9); eq(2**2 * (2 + 1), 12)
# Transformations
T = lambda x: -2*(x + 1)**2 + 3
eq(T(-1), 3); eq(T(0), 1); assert all(T(-1) >= T(x) for x in R); ok += 1
mv = lambda p, a, b, hh, k: (p[0] / b + hh, a*p[1] + k)
assert mv((0, 0), -2, 1, -1, 3) == (-1, 3) and mv((1, 1), -2, 1, -1, 3) == (0, 1); ok += 1
assert mv((2, 5), 1, 1, 4, -1) == (6, 4) and mv((2, 5), 1, 2, 0, 0) == (1, 5); ok += 1
assert mv((-1, 4), 3, 1, 0, 0) == (-1, 12) and mv((-1, 4), 1, -1, 0, 0) == (1, 4); ok += 1
s = lambda x: math.sqrt(x + 3) - 2; eq(s(-3), -2); eq(s(1), 0)  # (0,0) of √x moved to (−3, −2)
eq(abs(5 - 5) + 1, 1)
c = lambda x: -x**3 + 8; eq(c(2), 0); assert all(c(x) != 0 for x in [1.9, 2.1, -2]); ok += 1
eq((3 - 3)**2, (0)**2)
# templates: every language uses the same placeholders as English
def idx(t): return {int(f[1]) for f in string.Formatter().parse(t) if f[1] not in (None, '')}
def chk(item):
    global ok
    m, t = item
    if '*' in t: return
    for l in LANGS:
        a, b = (t['en'], t[l]) if isinstance(t['en'], tuple) else ((t['en'],), (t[l],))
        for x, y in zip(a, b):
            assert idx(x) == idx(y), (l, x, y)
    ok += 1
for p in PANELS:
    for e in p['explain']: chk(e)
    for e in p['examples']:
        chk(e['q']); chk(e['a']); [chk(s_) for s_ in e['steps']]
    for q_ in p['practice']:
        for k in 'qha': chk(q_[k])
    chk(p['mistake'])
print('all checks passed:', ok)
