"""Calculus II Template+ data helpers (Dec 13 2026). Every string is T(en, fr, es, ar, it, he); a plain str is math that reads the same everywhere."""


def T(en, fr, es, ar, it, he):
    return {'en': en, 'fr': fr, 'es': es, 'ar': ar, 'it': it, 'he': he}


def Q(q, opts, ok, why, sec=None):
    d = {'type': 'mc', 'q': q, 'opts': opts, 'ok': ok, 'why': why}
    if sec:
        d['sec'] = sec
    return d


def TF(q, ok, why, sec=None):
    d = {'type': 'tf', 'q': q, 'ok': ok, 'why': why}
    if sec:
        d['sec'] = sec
    return d


def C(f, b):
    return {'f': f, 'b': b}


def W(q, steps, a):
    return {'q': q, 'steps': steps, 'a': a}


# words that recur in options and answers
YES = T('Yes', 'Oui', 'Sí', 'نعم', 'Sì', 'כן')
NO = T('No', 'Non', 'No', 'لا', 'No', 'לא')
CONV = T('converges', 'converge', 'converge', 'يتقارب', 'converge', 'מתכנס')
DIV = T('diverges', 'diverge', 'diverge', 'يتباعد', 'diverge', 'מתבדר')


def _fmt(t, x):
    return {k: v.format(x=x) for k, v in t.items()}


_DIFF = T('Differentiate {x}.', 'Dérivez {x}.', 'Deriva {x}.', 'اشتق {x}.', 'Deriva {x}.', 'גזרו את {x}.')
_FIND = T('Find {x}.', 'Calculez {x}.', 'Calcula {x}.', 'أوجد {x}.', 'Calcola {x}.', 'חשבו את {x}.')
_SOLVE = T('Solve {x}.', 'Résolvez {x}.', 'Resuelve {x}.', 'حلّ {x}.', 'Risolvi {x}.', 'פתרו את {x}.')
_SIMP = T('Simplify {x}.', 'Simplifiez {x}.', 'Simplifica {x}.', 'بسّط {x}.', 'Semplifica {x}.', 'פשטו את {x}.')
_FACT = T('Factor {x}.', 'Factorisez {x}.', 'Factoriza {x}.', 'حلّل {x}.', 'Fattorizza {x}.', 'פרקו לגורמים את {x}.')
_CONV = T('Does {x} converge?', '{x} converge-t-elle ?', '¿Converge {x}?', 'هل يتقارب {x}؟', '{x} converge?', 'האם {x} מתכנס?')


def DIFF(x):
    return _fmt(_DIFF, x)


def FIND(x):
    return _fmt(_FIND, x)


def SOLVE(x):
    return _fmt(_SOLVE, x)


def SIMP(x):
    return _fmt(_SIMP, x)


def FACT(x):
    return _fmt(_FACT, x)


def CONVQ(x):
    return _fmt(_CONV, x)
