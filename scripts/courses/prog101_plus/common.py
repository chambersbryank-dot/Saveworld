"""Intro to Programming (ENGR 130) Template+ data helpers: the same as Calculus II's (every string is T(en, fr, es, ar, it, he)).
L('en ¦ fr ¦ es ¦ ar ¦ it ¦ he') is shorthand for T(...): the six languages in that order, split on the broken bar."""
from calc2_plus.common import T, Q, TF, C, W, YES, NO, DIFF, FIND, SOLVE, SIMP, FACT  # noqa: F401


def L(s):
    p = [x.strip() for x in s.split('¦')]
    assert len(p) == 6, (len(p), s[:80])
    return T(*p)
