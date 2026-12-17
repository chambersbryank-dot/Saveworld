"""Mechanics of Materials Template+ data helpers. English first (owner, Dec 17 2026): T(en) holds only the English text until the
translation pass fills the other five languages, then T(en, fr, es, ar, it, he) as in every other course."""
from calc2_plus.common import Q, TF, C, W  # noqa: F401

LANGS = ['en', 'fr', 'es', 'ar', 'it', 'he']


def T(en, *rest):
    return dict(zip(LANGS, (en,) + rest))
