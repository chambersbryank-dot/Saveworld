"""Canonical solution card. Solutions.html is the reference.

Homepage domain cards, hub cards, related cards, Match and Top Ten all use
this markup. The skin is the SOL-CARD block in assets/pranjay.css. The New
tag is not baked in here: site.js stamps it from assets/data/solution-added.json.
That file's cao date and newSince date decide the tag. A solution stays new
while its added day is on or after newSince, on every page or on none.
"""

import re
import html as htmllib


def _plain(html):
    """Visible text of a trusted HTML fragment, for aria-label."""
    text = re.sub(r'<[^>]+>', '', html or '')
    text = htmllib.unescape(text)
    return ' '.join(text.split())


def sol_card(url, img_html, title, blurb="", credit="", extra=""):
    """Return one article.card.sol-card. Pass trusted, already-escaped HTML."""
    credit_html = (
        f'<p class="photo-credit sol-credit"><bdi>{credit}</bdi></p>' if credit else ""
    )
    blurb_html = f'<p class="sol-desc"><span>{blurb}</span></p>' if blurb else ""
    label = htmllib.escape(_plain(title), quote=True)
    aria = f' aria-label="{label}"' if label else ''
    return (
        f'<article class="card sol-card" data-url="{url}">'
        f'<div class="image-container"><a class="photo-link" href="{url}"{aria}>{img_html}</a></div>'
        f"{credit_html}"
        f"<h3><a href=\"{url}\">{title}</a></h3>"
        f"{blurb_html}"
        f"{extra}"
        f"</article>"
    )
