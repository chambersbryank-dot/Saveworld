"""Make the verified MIT OpenCourseWare link visible even before embeds are cleared."""
import html
import re
from .course import MIT_LESSONS, VERIFIED_FILMS

def pre(s, lang, root, sources=False):
    return s

def post(s, lang, root):
    if lang != 'en':
        return s
    for n, (label, _, url) in MIT_LESSONS.items():
        if n in VERIFIED_FILMS:
            continue
        start = s.index(f'<section class="crs-unit" id="u{n}"')
        end = s.index('</section></details>', start)
        unit = s[start:end]
        match = re.search(r'<p class="crs-refresh">.*?</p>', unit)
        if not match:
            raise RuntimeError(f'Missing refresher insertion point in Unit {n}')
        link = (f'<div class="crs-lec"><h3>Watch the lecture</h3><p>Open on MIT OpenCourseWare: '
                f'<a href="{html.escape(url, quote=True)}" rel="noopener" lang="en">{html.escape(label)}</a>.</p></div>')
        # The existing course navigation handler opens closed toolkit panels
        # and their ancestors when a reader follows a refresher link.
        refresh = match.group().replace('<a href="#la-', '<a class="cux-go" href="#la-')
        new = unit[:match.start()] + refresh + link + unit[match.end():]
        s = s[:start] + new + s[end:]
    return s
