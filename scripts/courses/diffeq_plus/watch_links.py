"""Keep direct MIT lecture links while verified player metadata is incomplete."""
import re
from html import escape
from diffeq_plus.course import FILMS, FILM_UNITS, FILM_URLS

UNITS = ("linear", "autonomous", "second", "resonance", "laplace", "eigen", "nonlinear", "euler", "fourier")


def pre(s, lang, root, sources=False):
    return s


# Direct-link wording per language (Arabic and Hebrew added Dec 19 2026; the MIT title stays in English).
WATCH = {
    "en": ("Watch on MIT OpenCourseWare:", "", "The MIT page includes the lecture and transcript."),
    "ar": ("شاهد على MIT OpenCourseWare:", " (باللغة الإنجليزية)", "تضم صفحة MIT المحاضرة ونصها المكتوب."),
    "he": ("צפו ב־MIT OpenCourseWare:", " (באנגלית)", "בעמוד של MIT יש את ההרצאה ואת התמליל."),
}


def post(s, lang, root):
    # The course-wide UX pass intentionally keeps numbered citations in Go Deeper instead of
    # duplicating bibliography links there. A direct watch link is the fall-back player.
    if lang not in WATCH:
        return s
    lead, eng, tail = WATCH[lang]
    for n, alias in enumerate(UNITS, 1):
        title, _, vid = FILM_UNITS[alias]
        if vid in FILMS:
            continue
        a = s.index(f'<section class="crs-unit" id="u{n}"')
        b = s.index('</section></details>', a)
        unit = s[a:b]
        p = re.search(r'<p class="crs-kicker">.*?</p>', unit, re.S)
        assert p is not None, (n, alias)
        name = escape(title) if lang == "en" else f'<bdi dir="ltr">{escape(title)}</bdi>'
        h = (f'<div class="crs-lec"><p><strong>{lead}</strong> '
             f'<a href="{escape(FILM_URLS[alias], quote=True)}" rel="noopener">{name}</a>{eng}. '
             f'{tail}</p></div>')
        j = a + p.end()
        s = s[:j] + h + s[j:]
    return s
