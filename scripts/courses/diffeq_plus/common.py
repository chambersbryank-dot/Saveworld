"""Differential Equations Template+ content helpers.

English is the source. Arabic and Hebrew (Dec 19 2026) come from i18n.json: {English string: {"ar": ..., "he": ...}}.
A string with no prose (pure math, units, numbers) reads the same in every language. French, Spanish and Italian are
not built from this data (their pages come from a separate translation pack), so they are left out here.
Build the RTL pages with TPLUS_LANGS="ar he"; a prose string missing from i18n.json stops the build.
"""
import json
import os
import re
from pathlib import Path
from calc2_plus.common import Q, C, W

I18N = json.loads((Path(__file__).resolve().parent / "i18n.json").read_text(encoding="utf8"))
_MATH = {"sin", "cos", "tan", "exp", "ln", "det", "tr", "log", "sinh", "cosh", "max", "min", "Re", "Im", "sgn",
         "min", "Hz", "cm", "kg", "rad"}
_SMALL = re.compile(r"\b(at|so|if|or|is|to|of|as|on|in|by|be|no|we|it|an)\b")


def _prose(s):
    if any(w not in _MATH for w in re.findall(r"[A-Za-z]{3,}", s)):
        return True
    return bool(_SMALL.search(s))


def T(en):
    d = {"en": en}
    tr = I18N.get(en)
    if tr:
        d.update(tr)
    elif not _prose(en) or os.environ.get("DIFFEQ_I18N_DRAFT"):  # draft: untranslated prose falls back to English
        d.update(ar=en, he=en)
    return d

def make(title, sec, refresh, film, roadmap, algebra, tryit, hints, questions, cards, *,
         worked, practice, misconception, objective, quiz_sec=None):
    from .course import CATALOG, FILM_UNITS, FILM_URLS, BOOK, FILMS
    questions = [Q(T(q), [T(v) for v in options.split("|")], 0, T(why), source)
                 for source, q, options, why in questions]
    assert len(questions) == 16
    assert len(cards) == 14
    assert len({q["q"]["en"] for q in questions}) == len(questions)
    assert len({f.casefold() for f, _ in cards}) == len(cards)
    q, given, hint, sol, answer = tryit
    question, steps, wanswer = worked
    deeper = [(f"Notes on Diffy Qs: {CATALOG[sec][0]}", BOOK + CATALOG[sec][1],
               T("Read the definitions, derivations and additional examples."))]
    for fid, _, note in film:
        deeper.append((FILM_UNITS[fid][0], FILM_URLS[fid], T(note)))
    return dict(title=T(title), sec=sec, refresh=refresh,
                films=[(FILM_UNITS[fid][2], tier, T(note)) for fid, tier, note in film if FILM_UNITS[fid][2] in FILMS],
                roadmap=[T(s) for s in roadmap], algebra=[(T(s),) for s in algebra],
                obj_add=[T(objective)], tryit=dict(q=T(q),given=list(map(T,given)),hint=T(hint),sol=list(map(T,sol)),a=T(answer)),
                hints=list(map(T,hints)), quiz_add=questions, cards_add=[C(T(f),T(b)) for f,b in cards],
                worked_add=[W(T(question),list(map(T,steps)),T(wanswer))],
                prac_add=[tuple(map(T,practice))], misc_add=[tuple(map(T,misconception))], deeper=deeper,
                quiz_sec=quiz_sec or {})
