"""Course glossary in the AERO 101 form (Dec 14 2026): <dl class="crs-gl"> with a letter header before each group and each
term in a row, sorted without regard to case or accents ("f-string" under F, "أ" with "ا").
  glossary_dl(pairs)  pairs of (term html, definition html), any order -> the <dl> markup
  regroup(page)       the page with its #glossary <dl class="crs-gl"> rebuilt from the terms it holds (flat or grouped); idempotent
Used by scripts/build-courses.py, scripts/tplus.py and scripts/courses/prog101_ux.py.
"""
import re
import unicodedata


def key(term):
    t = re.sub(r'<[^>]+>', '', term).strip()
    return ''.join(c for c in unicodedata.normalize('NFD', t) if not unicodedata.combining(c)).casefold()


def glossary_dl(pairs):
    out, cur = ['<dl class="crs-gl">'], None
    for dt, dd in sorted(pairs, key=lambda p: key(p[0])):
        ch = key(dt)[:1].upper()
        if ch != cur:
            out.append(f'<div class="crs-gl-ltr">{ch}</div>')
            cur = ch
        out.append(f'<div class="crs-gl-row"><dt>{dt}</dt><dd>{dd}</dd></div>')
    return ''.join(out) + '</dl>'


def regroup(s):
    # the course glossary, not the first list on the page: units can have their own small glossary above it (Dec 24 2026)
    a = s.index('<dl class="crs-gl">', max(s.find('<section id="glossary"'), 0))
    b = s.index('</dl>', a) + len('</dl>')
    pairs = re.findall(r'<dt>(.*?)</dt>\s*<dd>(.*?)</dd>', s[a:b], re.S)
    assert pairs
    return s[:a] + glossary_dl(pairs) + s[b:]
