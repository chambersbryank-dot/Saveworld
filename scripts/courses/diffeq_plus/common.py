"""Differential Equations Template+ content helpers. English draft only."""
from calc2_plus.common import Q, C, W

def T(en):
    return {"en": en}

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
