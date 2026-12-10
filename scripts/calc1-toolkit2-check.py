#!/usr/bin/env python3
"""Checks every answer in Precalculus Toolkit Part 2 (direct computation + an independent check) and that all six languages
use the same placeholders as English, with 2 worked examples, 4 problems and 1 mistake per panel."""
import math, random, string, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent / 'courses'))
from calc1_plus.toolkit2_a import PANELS_A
from calc1_plus.toolkit2_b import PANELS_B
PANELS = PANELS_A + PANELS_B
LANGS = ['en', 'fr', 'es', 'ar', 'he', 'it']
ok = 0
def eq(a, b, tol=1e-9):
    global ok
    assert abs(a - b) < tol, (a, b); ok += 1
R = [random.uniform(-5, 5) for _ in range(20)]
S, C, T = math.sin, math.cos, math.tan
rad = lambda d: d * math.pi / 180
# Radians
eq(rad(150), 5*math.pi/6); eq(7*math.pi/12 * 180/math.pi, 105); eq(rad(225), 5*math.pi/4); eq(rad(-30), -math.pi/6)
eq(3*math.pi/10 * 180/math.pi, 54); eq(5 * 180/math.pi, 900/math.pi); eq(900/math.pi, 286.4789, 1e-3)
eq(6 * 2*math.pi/3, 4*math.pi); eq(4*math.pi, 12.566, 1e-3); eq(9/6, 1.5); eq(1.5*180/math.pi, 85.944, 1e-3)
eq(80*0.35, 28); eq(S(30), -0.98803, 1e-5); eq(S(math.pi/6), 0.5); eq(3*rad(60), math.pi); eq(math.pi, 3.14159, 1e-4)
# Unit circle
eq(S(5*math.pi/6), 0.5); eq(C(5*math.pi/6), -math.sqrt(3)/2); eq(T(5*math.pi/6), -math.sqrt(3)/3); eq(-1/math.sqrt(3), -math.sqrt(3)/3)
eq(1 - 9/25, 16/25); eq(T(math.atan2(-4, -3)), 4/3); eq(S(math.atan2(-4, -3)), -4/5); eq(C(math.atan2(-4, -3)), -3/5); eq(9/25 + 16/25, 1)
eq(C(7*math.pi/4), math.sqrt(2)/2); eq(S(7*math.pi/4), -math.sqrt(2)/2); eq(T(2*math.pi/3), -math.sqrt(3))
eq(math.sqrt(3)/2 / (-0.5), -math.sqrt(3)); th = math.atan2(5, -12); eq(S(th), 5/13); eq(C(th), -12/13); eq(T(th), -5/12); eq(1 - 25/169, 144/169)
sols = [t for t in [i * math.pi / 6 for i in range(12)] if abs(C(t) + .5) < 1e-9]
assert len(sols) == 2; eq(sols[0], 2*math.pi/3); eq(sols[1], 4*math.pi/3); eq(math.pi - math.pi/3, 2*math.pi/3); eq(math.pi + math.pi/3, 4*math.pi/3)
# Identities
for x in R:
    if abs(S(x)*C(x)) > 1e-3: eq((1 - C(x)**2)/(S(x)*C(x)), T(x), 1e-6)
    if abs(C(x)) > 1e-3: eq(T(x)*C(x), S(x)); eq(1 + T(x)**2, 1/C(x)**2, 1e-6)
    eq(S(2*x), 2*S(x)*C(x)); eq(C(2*x), C(x)**2 - S(x)**2); eq(S(x)**2, (1 - C(2*x))/2); eq(C(2*x), 1 - 2*S(x)**2); eq(C(2*x), 2*C(x)**2 - 1)
eq((1 - 0.5)/0.5, 1); eq(T(math.pi/4), 1)
eq(S(5*math.pi/12), (math.sqrt(6) + math.sqrt(2))/4); eq(S(rad(75)), 0.9659258, 1e-6); eq((2.449 + 1.414)/4, 0.966, 1e-3)
x0 = math.asin(3/5); eq(C(x0), 4/5); eq(S(2*x0), 24/25); eq(C(2*x0), 7/25); eq(2*(3/5)*(4/5), 24/25); eq(16/25 - 9/25, 7/25)
eq(S(math.pi/8)**2, (2 - math.sqrt(2))/4); eq((1 - math.sqrt(2)/2)/2, (2 - math.sqrt(2))/4)
eq(2*0.5*math.sqrt(3)/2, math.sqrt(3)/2); eq(S(2*math.pi/6), math.sqrt(3)/2); eq(2*S(math.pi/6), 1)
# Inverse functions
f = lambda x: (2*x + 1)/(x - 3); fi = lambda x: (3*x + 1)/(x - 2)
for x in [-7, -1, 0, 1, 4, 10, 2.5]:
    eq(fi(f(x)), x, 1e-9); eq(f(fi(x)), x, 1e-9) if abs(x - 2) > 1e-9 else None
eq(f(4), 9); eq(fi(9), 4); eq(28/7, 4)
g = lambda x: x*x + 4; gi = lambda x: math.sqrt(x - 4)
for x in [0, 1, 2, 5.5]: eq(gi(g(x)), x)
for y in [4, 8, 20]: eq(g(gi(y)), y)
eq(g(2), 8); eq(gi(8), 2)
gg = lambda x: 3*x - 7; ggi = lambda x: (x + 7)/3
for x in R: eq(ggi(gg(x)), x); eq(gg(ggi(x)), x)
h = lambda x: math.cbrt(x - 2) + 1; hi = lambda x: (x - 1)**3 + 2
for x in R: eq(hi(h(x)), x, 1e-8); eq(h(hi(x)), x, 1e-8)
q = lambda x: x*x - 6*x; qi = lambda x: 3 + math.sqrt(x + 9)
eq(q(0), q(6)); eq(q(0), 0)
for x in [3, 4, 7, 12]: eq(qi(q(x)), x)
for y in [-9, 0, 5]: eq(q(qi(y)), y)
eq(math.asin(0.5), math.pi/6); eq(math.asin(-math.sqrt(2)/2), -math.pi/4)
fx = lambda x: 2*x; eq(fx(4), 8); eq(8/2, 4); eq(1/(2*4), .125)
# Exponentials
for x in [0, 1, -2, 3.3]: eq((4**(x+1) * 2**x)/8**x, 4, 1e-9); eq((9**x * 3**(x+1))/27**x, 3, 1e-9)
eq((16*2)/8, 4)
N = lambda t: 500 * 2**(t/3); eq(N(12), 8000); eq(N(0), 500); eq(8000/500, 16)
x1 = (1 + math.log(20)/math.log(3))/2; eq(3**(2*x1 - 1), 20, 1e-9); eq(x1, 1.8634, 1e-3)
for u in [2, 3]: eq(u*u - 5*u + 6, 0)
for xx in [math.log(2), math.log(3)]: eq(math.exp(2*xx) - 5*math.exp(xx) + 6, 0, 1e-9)
t1 = math.log(2)/0.05; eq(t1, 20*math.log(2)); eq(1000*math.exp(0.05*t1), 2000, 1e-9); eq(t1, 13.86, 5e-3)
eq(math.exp(2), 7.389, 1e-3); eq(2*math.e, 5.437, 1e-3); assert abs(math.exp(2) - 2*math.e) > 1; ok += 1
# structure: same placeholders in every language, 2 examples, 4 problems, 1 mistake
def idx(t): return {int(x[1]) for x in string.Formatter().parse(t) if x[1] not in (None, '')}
def chk(item, where):
    global ok
    m, t = item
    for lg in LANGS:
        tpl = t.get('*', t.get(lg)); assert tpl is not None, (where, lg)
        assert idx(tpl) <= set(range(len(m))), (where, lg, idx(tpl))
        if lg != 'en' and '*' not in t:
            assert idx(tpl) == idx(t['en']), (where, lg, idx(tpl), idx(t['en']))
        ok += 1
for p in PANELS:
    assert len(p['examples']) == 2 and len(p['practice']) == 4, p['id']
    for e in p['explain']: chk(e, p['id'] + ' explain')
    for n, e in enumerate(p['examples']):
        chk(e['q'], f'{p["id"]} ex{n} q'); chk(e['a'], f'{p["id"]} ex{n} a')
        for k, st in enumerate(e['steps']): chk(st, f'{p["id"]} ex{n} step{k}')
    for n, q in enumerate(p['practice']):
        for key in 'qha': chk(q[key], f'{p["id"]} p{n} {key}')
    m, t = p['mistake']
    for lg in LANGS:
        wr, ri = t[lg]
        for tpl in (wr, ri): assert idx(tpl) <= set(range(len(m))), (p['id'], lg)
        assert idx(wr) == idx(t['en'][0]) and idx(ri) == idx(t['en'][1]), (p['id'], lg, 'mistake placeholders')
    assert set(p['title']) == set(LANGS)
print('toolkit part 2: ok,', ok, 'checks;', len(PANELS), 'panels,', sum(len(p['examples']) for p in PANELS), 'examples,', sum(len(p['practice']) for p in PANELS), 'problems')
