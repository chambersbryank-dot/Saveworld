"""Mechanics of Materials Template+ data helpers. English first (owner, Dec 17 2026): T(en) holds the English text; the translation
pass (owner OK on the English, Dec 17 10:17 HST) fills fr, es, ar, it, he from the tables in tr_*.py, keyed by the English.
Plain strings with words (quiz options, worked steps) are translated the same way when the table has them."""
import importlib
from calc2_plus.common import Q, TF, C, W  # noqa: F401

LANGS = ['en', 'fr', 'es', 'ar', 'it', 'he']
_TR = None


def T(en, *rest):
    return dict(zip(LANGS, (en,) + rest))


def table():
    global _TR
    if _TR is None:
        _TR = {}
        for name in ['tr_course'] + [f'tr_u{n}' for n in range(1, 11)]:
            try:
                m = importlib.import_module(f'{__package__}.{name}')
            except ModuleNotFoundError:
                continue
            for en, rest in m.TR.items():
                assert len(rest) == 5 and all(rest), (name, en)
                assert 'same' not in rest, ('write the formula out, not "same"', name, en)  # "same" reached the live page (Dec 17; rebuilt Dec 31)
                _TR[en] = rest
    return _TR


def tr(x, _key=None):
    """fill the other five languages of every English-only string (and worded plain string) that the tables hold"""
    TRT = table()
    if isinstance(x, dict):
        if set(x) == {'en'} and x['en'] in TRT:
            return T(x['en'], *TRT[x['en']])
        return {k: tr(v) for k, v in x.items()}
    if isinstance(x, list):
        return [tr(v) for v in x]
    if isinstance(x, tuple):
        return tuple(tr(v) for v in x)
    if isinstance(x, str) and x in TRT:
        return T(x, *TRT[x])
    return x


def missing(x, out):
    """English-only strings left after tr(): what the translation pass still has to cover"""
    if isinstance(x, dict):
        if set(x) == {'en'}:
            out.append(x['en'])
        else:
            for v in x.values():
                missing(v, out)
    elif isinstance(x, (list, tuple)):
        for v in x:
            missing(v, out)
    return out


import re as _re
_UNITWORDS = {'kHz', 'MHz', 'GHz', 'rad', 'sin', 'cos', 'tan', 'RMS', 'rms', 'emf', 'kWh', 'enc', 'total', 'final', 'photon', 'kPa', 'MPa', 'GPa', 'max'}


_SHORT = {'in', 'as', 'so', 'of', 'to', 'at', 'by', 'on', 'is', 'or', 'if', 'it', 'be', 'an', 'up', 'no', 'we', 'do'}


def wordless(t):
    return not ([w for w in _re.findall(r'[A-Za-z]{3,}', t) if w not in _UNITWORDS]
                or [w for w in _re.findall(r'\b[A-Za-z]{2}\b', t) if w.lower() in _SHORT])


def num(t, lang):
    """fr, es, it: decimal comma and grouped thousands (as Physics I); ar and he keep the English digits"""
    if lang not in ('fr', 'es', 'it'):
        return t
    t = _re.sub(r'(?<=\d),(?=\d{3}(?!\d))', '\x01', t)
    t = _re.sub(r'(?<=\d)\.(?=\d)', ',', t)
    return t.replace('\x01', '.' if lang == 'it' else '\u00a0')


def loc(en):
    """English -> all six: from the tables if it has words, the same formula (with local decimals) if it has none"""
    TRT = table()
    if en in TRT:
        return {'en': en, **{l: num(x, l) for l, x in zip(LANGS[1:], TRT[en])}}
    if wordless(en):
        return {'en': en, **{l: num(en, l) for l in LANGS[1:]}}
    return {'en': en}


def _d(x):
    if isinstance(x, dict) and set(x) == {'en'}:
        return loc(x['en'])
    if isinstance(x, str):
        return loc(x)
    return x


def tr_unit(U):
    """translate one unit's data; ids, section numbers, film keys and code-like algebra lines are left as they are"""
    V = dict(U)
    for k in ('title',):
        V[k] = _d(U[k])
    V['films'] = [(f, tier, _d(w)) for f, tier, w in U['films']]
    V['roadmap'] = [_d(r) for r in U['roadmap']]
    from .tr_alg import ALG  # worded algebra lines become (formula, words) tuples, as Statics writes them
    V['algebra'] = [ALG.get(a, a) if isinstance(a, str) else tuple(p if isinstance(p, str) else _d(p) for p in a) for a in U['algebra']]
    ti = dict(U['tryit'])
    for k in ('q', 'hint', 'a'):
        ti[k] = _d(ti[k])
    for k in ('given', 'sol'):
        ti[k] = [_d(x) for x in ti[k]]
    V['tryit'] = ti
    V['hints'] = [_d(h) for h in U['hints']]
    V['quiz_why'] = {k: _d(v) for k, v in U.get('quiz_why', {}).items()}
    qa = []
    for q in U['quiz_add']:
        q = dict(q)
        q['q'] = _d(q['q']); q['why'] = _d(q['why'])
        if 'opts' in q:
            q['opts'] = [_d(o) for o in q['opts']]
        qa.append(q)
    V['quiz_add'] = qa
    V['cards_add'] = [{'f': _d(c['f']), 'b': _d(c['b'])} for c in U['cards_add']]
    V['deeper'] = [(nm, url, _d(d)) for nm, url, d in U['deeper']]
    for k in ('obj_add', 'misc_add', 'worked_add', 'prac_add'):
        if k in U:
            raise SystemExit('tr_unit: add ' + k)
    return V
