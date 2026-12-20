"""Keep direct MIT lecture links while verified player metadata is incomplete."""
import re
from html import escape
from diffeq_plus.course import FILMS, FILM_UNITS, FILM_URLS

UNITS = ("linear", "autonomous", "second", "resonance", "laplace", "eigen", "nonlinear", "euler", "fourier")


def pre(s, lang, root, sources=False):
    return s


def post(s, lang, root):
    # The course-wide UX pass intentionally keeps numbered citations in Go Deeper instead of
    # duplicating bibliography links there. A direct watch link is the fall-back player.
    if lang != "en":
        return s
    for n, alias in enumerate(UNITS, 1):
        title, _, vid = FILM_UNITS[alias]
        if vid in FILMS:
            continue
        a = s.index(f'<section class="crs-unit" id="u{n}"')
        b = s.index('</section></details>', a)
        unit = s[a:b]
        p = re.search(r'<p class="crs-kicker">.*?</p>', unit, re.S)
        assert p is not None, (n, alias)
        h = (f'<div class="crs-lec"><p><strong>Watch on MIT OpenCourseWare:</strong> '
             f'<a href="{escape(FILM_URLS[alias], quote=True)}" rel="noopener">{escape(title)}</a>. '
             f'The MIT page includes the lecture and transcript.</p></div>')
        j = a + p.end()
        s = s[:j] + h + s[j:]
    return s
