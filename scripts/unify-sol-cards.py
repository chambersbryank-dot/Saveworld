"""Point every solution card at the shared sol-card markup.

Hub cards gain the sol-card class (their photo, credit and blurb stay).
Homepage domain cards, the solution of the week, and related cards are
rebuilt with scripts/sol_card.py so the markup matches Solutions.html.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from sol_card import sol_card

ROOT = Path(__file__).resolve().parents[1]
ART = re.compile(r"<article class=\"card\"(?![^>]*\bsol-card\b)[^>]*>.*?</article>", re.S)
REL = re.compile(
    r'<li class="rel-card"><a href="([^"]+)">(<img[^>]*>)'
    r'(?:<span class="si-credit[^"]*">([^<]*)</span>)?'
    r'<span class="rel-hub">([^<]*)</span><span class="rel-name">([^<]*)</span></a>'
    r'(?:<span class="si-credit[^"]*">([^<]*)</span>)?</li>'
)
DOM = re.compile(
    r'<article class="dom-card"><a class="dom-img" href="([^"]+)">(<img[^>]*>)'
    r'(?:<span class="si-credit">([^<]*)</span>)?</a>'
    r'<h3><a href="[^"]*">([^<]*)</a></h3><p>(.*?)</p></article>',
    re.S,
)
SOTW = re.compile(
    r'(<section\b(?=[^>]*\bclass="sotw")(?=[^>]*\bid="solution-of-the-week")[^>]*>)'
    r'<div class="sotw-card">'
    r'<a class="sotw-img" href="([^"]+)">(<img[^>]*>)</a>'
    r'<div class="sotw-body"><p class="sotw-kicker">([^<]*)</p>'
    r'<h2 id="sotw-title"><a href="[^"]*">([^<]*)</a></h2>'
    r'<p class="sotw-blurb">([^<]*)</p>'
    r'(<p class="sotw-actions">.*?</p>)'
    r'(?:<p class="photo-credit">([^<]*)</p>)?'
    r'</div></div></section>',
    re.S,
)
STYLE_NEW = re.compile(
    r'(<span class="status-badge status-new"\s*)style="[^"]*"\s*'
)


def file_name(href):
    return href.split("?")[0].split("#")[0].rstrip("/").split("/")[-1]


def fix_hub(art):
    if "card-blurb" not in art or "solution-list" in art or "sol-card" in art:
        return art
    href = re.search(r'class="photo-link" href="([^"]+)"', art)
    url = file_name(href.group(1)) if href else ""
    extra = f' data-url="{url}"' if url and "data-url=" not in art else ""
    art = re.sub(
        r"<article class=\"card\"",
        f'<article class="card sol-card"{extra}',
        art,
        count=1,
    )
    art = art.replace('class="card-blurb"', 'class="card-blurb sol-desc"', 1)
    art = STYLE_NEW.sub(r"\1", art)
    fix_hub.n += 1
    return art


fix_hub.n = 0


def fix_rel(m):
    url, img, credit_in, hub, name, credit_out = m.groups()
    credit = credit_in or credit_out or ""
    card = sol_card(url, img, name, blurb=hub, credit=credit)
    return f'<li class="rel-card">{card}</li>'


def fix_dom(m):
    url, img, credit, title, blurb = m.groups()
    return sol_card(url, img, title, blurb=blurb, credit=credit or "").replace(
        'class="card sol-card"', 'class="card sol-card dom-card"', 1
    )


def fix_sotw(m):
    open_tag, url, img, kicker, title, blurb, actions, credit = m.groups()
    # Translated homepages pointed this card at an Artemis still while the
    # credit stayed "Photo: Chris Spain, CC0." The English card uses the
    # hawksbill photo that credit belongs to.
    if credit and "Chris Spain" in credit and "artemis-ii-farthest" in img:
        prefix = "../" if url.startswith("../") else ""
        img = re.sub(
            r'src="[^"]+"',
            f'src="{prefix}assets/Hawksbill_Chris_Spain.jpg"',
            img,
            count=1,
        )
    card = sol_card(url, img, title, blurb=blurb, credit=credit or "", extra=actions)
    return (
        f'{open_tag}<h2 id="sotw-title" class="sotw-kicker">{kicker}</h2>'
        f"{card}</section>"
    )


def main():
    counts = {"hub": 0, "rel": 0, "dom": 0, "sotw": 0, "files": 0}
    missed = {"rel": 0, "dom": 0, "sotw": 0}
    for path in ROOT.rglob("*.html"):
        if any(part in {"node_modules", ".git"} for part in path.parts):
            continue
        text = path.read_text(encoding="utf-8", errors="surrogateescape")
        orig = text
        text = ART.sub(lambda m: fix_hub(m.group(0)), text)
        text, n = REL.subn(fix_rel, text)
        counts["rel"] += n
        text, n = DOM.subn(fix_dom, text)
        counts["dom"] += n
        text, n = SOTW.subn(fix_sotw, text)
        counts["sotw"] += n
        if 'class="rel-card"><a ' in text:
            missed["rel"] += text.count('class="rel-card"><a ')
        if '<article class="dom-card">' in text:
            missed["dom"] += text.count('<article class="dom-card">')
        if 'class="sotw-card"' in text:
            missed["sotw"] += text.count('class="sotw-card"')
        if text != orig:
            path.write_text(text, encoding="utf-8", errors="surrogateescape")
            counts["files"] += 1
    # hub count was approximate inside the loop. Recompute from a fresh scan is unnecessary;
    # print the delta we tracked. The first assignment used a buggy expression. Fix below.
    counts["hub"] = fix_hub.n
    print(counts)
    print("missed", missed)


if __name__ == "__main__":
    main()
