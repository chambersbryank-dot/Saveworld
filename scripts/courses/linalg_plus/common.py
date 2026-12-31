"""Small English bank helpers; this draft uses TPLUS_LANGS=en."""
from calc2_plus.common import Q, C

def T(en, *rest):
    return dict(zip(('en', 'fr', 'es', 'ar', 'it', 'he'), (en,) + rest))

def questions(rows):
    result = []
    for line in rows.strip().splitlines():
        q, good, a, b, c, why = [s.strip() for s in line.split('|')]
        result.append(Q(T(q), [T(v) for v in (good, a, b, c)], 0, T(why)))
    assert len(result) == 16 and len({q['q']['en'] for q in result}) == 16
    return result

def cards(rows):
    result = []
    for line in rows.strip().splitlines():
        concept, definition = [s.strip() for s in line.split('|')]
        result.append(C(T(concept), T(definition)))
    assert len(result) == 14 and len({c['f']['en'].casefold() for c in result}) == 14
    return result

def worked(q, steps, answer):
    return dict(q=T(q), steps=list(map(T, steps)), a=T(answer))

def context(items):
    return [tuple(map(T, row)) for row in items]

def make(n, sec, *, refresh, roadmap, algebra, example, attempt, hints, practice, misconception, quiz, deck):
    from courses.linalg import UNITS
    from .course import SECS, MIT_LESSONS, ILA, OCW, VERIFIED_FILMS, TIPS
    reading, slug = SECS[sec]
    lecture, _, link = MIT_LESSONS[n]
    blocks = [(lecture, link, T(TIPS[n])), ('Georgia Tech Interactive Linear Algebra: ' + reading, ILA + slug, T('Read the definitions and compare the examples with your own reasoning.'))]
    return dict(
        title=T(UNITS[n-1]['title']), sec=sec, refresh=refresh, roadmap=list(map(T, roadmap)), algebra=algebra,
        films=[(VERIFIED_FILMS[n]['id'], 'start', T(TIPS[n]))] if n in VERIFIED_FILMS else [],
        worked_add=[worked(*example)], tryit=dict(q=T(attempt[0]), given=list(map(T, attempt[1])), hint=T(attempt[2]), sol=list(map(T, attempt[3])), a=T(attempt[4])),
        hints=list(map(T, hints)), prac_add=context(practice), misc_add=context([misconception]),
        quiz_add=questions(quiz), cards_add=cards(deck), deeper=blocks,
    )
