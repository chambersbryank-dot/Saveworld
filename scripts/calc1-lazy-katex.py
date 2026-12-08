#!/usr/bin/env python3
"""Dec 8 (Lighthouse mobile speed, Calculus I in six languages): every pre-rendered KaTeX formula (div.crs-math) is wrapped in
<template class="crs-kx">. Before this the 65 formulas were 7,467 of the page's 13,300 elements and 270 KB of its HTML, and
every style pass walked them although they sit inside closed sections. assets/courses.js puts a formula in place as soon as
its section opens (summary click, a script opening it, a #hash jump) and before printing; formulas outside closed sections are
filled at load. The plain-text line under each formula (p.crs-eqtext) never moves.
Idempotent. Re-run after any script that re-renders the Calculus I KaTeX (katex-render.cjs callers).
Usage: python3 scripts/calc1-lazy-katex.py"""
import os
os.chdir(os.path.join(os.path.dirname(__file__), '..'))
OPEN = '<div class="crs-math">'
def wrap(s):
    out, i, n = [], 0, 0
    while True:
        j = s.find(OPEN, i)
        if j < 0: out.append(s[i:]); break
        k = j + len(OPEN); e = s.find('</div>', k); inner = s[k:e]
        assert '<div' not in inner, 'unexpected nested div in crs-math'
        out.append(s[i:k])
        if inner.startswith('<template'): out.append(inner)
        else: out.append('<template class="crs-kx">' + inner + '</template>'); n += 1
        out.append('</div>'); i = e + 6
    return ''.join(out), n
for lang in ('', 'fr/', 'es/', 'ar/', 'he/', 'it/'):
    f = lang + 'Calculus_I.html'
    s = open(f, encoding='utf8').read(); s2, n = wrap(s)
    if s2 != s: open(f, 'w', encoding='utf8').write(s2)
    print(f, 'wrapped', n, 'total', s2.count('<template class="crs-kx">'))
