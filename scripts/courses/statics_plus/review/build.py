#!/usr/bin/env python3
"""Build the English Statics review additions on the current Statics Phase 2 output.

Run from Saveworld: python3 scripts/courses/statics_plus/review/build.py
Safe to rerun. Companion lectures are linked only from the Sources list, through the superscript number (owner, Dec 20 2026). Leaves shared tooling, formula asset and other languages alone.
"""
from collections import Counter
import hashlib
from html import escape, unescape
import importlib.util
import json
from pathlib import Path
import random
import re

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
BANK = ROOT / "assets/courses/statics"
PAGE = ROOT / "Statics.html"
HEAD = re.compile(r'<section class="crs-unit" id="u([1-9]|10)"')
BLOCK = re.compile(r'<!-- SP-STATICS-REVIEW:([A-Z]+):START -->.*?<!-- SP-STATICS-REVIEW:\1:END -->', re.S)
SOL = '<ol class="crs-prac">'
LECTURE_CAPTION = '<span class="crs-cap-n">Video '

def json_read(path):
    return json.loads(path.read_text(encoding="utf-8"))

def text(s):
    return unescape(re.sub(r"<[^>]+>", "", s))

def mark(label, content):
    return f'<!-- SP-STATICS-REVIEW:{label}:START -->{content}<!-- SP-STATICS-REVIEW:{label}:END -->'

def put_before(page, marker, additional):
    if page.count(marker) != 1:
        raise ValueError(f"Expected one template marker: {marker}")
    return page.replace(marker, additional + marker, 1)

def feedback(page):
    # Reuse exact version and mount protocol; do not add this page to the shared injector list.
    spec = importlib.util.spec_from_file_location("spfb", ROOT / "scripts/inject-sp-feedback.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    if ('data-sp-feedback="course"' in page and 'assets/sp-feedback.css' in page
            and 'assets/sp-feedback.js' in page):
        return page
    return mod.upsert_assets(page, "", True)

def practices(unit, data):
    tries = []
    for j, (prompt, hint, answer) in enumerate(data["tryits"], 2):
        uid = f"u{unit}-try{j}"
        tries.append(
            f'<div id="{uid}" class="crs-card crs-worked crs-tryit">'
            f'<p class="crs-q"><strong>Try it {unit}.{j}.</strong> {escape(prompt)}</p>'
            f'<details><summary class="btn">Show a hint</summary><p>{escape(hint)}</p></details>'
            f'<details><summary class="btn">Show the full solution</summary><p class="crs-ans">{escape(answer)}</p></details></div>'
        )
    rows = "".join(f'<div class="crs-gl-row"><dt>{escape(term)}</dt><dd>{escape(desc)}</dd></div>'
                   for term, desc in data["glossary"])
    return mark("PRACTICE", '<h3>More Try-it problems</h3>'
                + ''.join(tries)
                + f'<h3 id="u{unit}-refresher-glossary">Unit refresher glossary</h3><dl class="crs-gl">{rows}</dl>')

def unit_page(matches, page, idx, course, videos, srcrows, next_src):
    n = int(matches[idx].group(1))
    stop = matches[idx + 1].start() if idx + 1 < len(matches) else page.index('id="sources"')
    start = matches[idx].start()
    section_close = page.index('</section></details>', start, stop)
    left, right = page[start:section_close], page[section_close:stop]
    first_video = left.count(LECTURE_CAPTION) + 1
    lines = []
    for j, (title, publisher, url) in enumerate(videos[str(n)], first_video):
        label = f"{n}.{j}"
        sid = next_src + len(srcrows)
        t,p,u = map(escape, (title, publisher, url))
        lines.append(f'<li><strong>Video {label}.</strong> {t} ({p})'
                     f'<sup class="crs-cite"><a href="#src-{sid}" id="ref-{sid}" role="doc-noteref" '
                     f'aria-label="Source {sid}">{sid}</a></sup></li>')
        srcrows.append(
            f'<li id="src-{sid}" class="crs-srcitem"><span class="crs-bib"><bdi lang="en" dir="ltr">'
            f'{p}. (n.d.). <i>{t}</i> [Video]. <a href="{u}" rel="noopener">{u}</a></bdi></span> '
            f'<span class="crs-srcnote">Linked on the publisher’s site; third-party terms apply. '
            f'<span class="crs-backs"><a class="crs-back" href="#ref-{sid}" role="doc-backlink" '
            f'aria-label="Back to where source {sid} is cited"><span aria-hidden="true">↩</span></a></span></span></li>\n')
    assert 2 <= first_video - 1 + len(lines) <= 3, n
    # place the new practice before the existing "Practice problems" heading, not after it
    i = left.rfind("<h3", 0, left.index(SOL))
    assert i >= 0 and first_video > 0
    left = left[:i] + practices(n, course[str(n)]) + left[i:]
    lead = re.search(r'<h3>Problem-solving roadmap</h3>|<h3>How to solve it</h3>|<h3>Roadmap</h3>', left)
    if not lead:
        lead = re.search(r'<h3>[^<]+</h3><p>[^<]+</p><ol class="crs-how">', left)
    assert lead, n
    left = left[:lead.start()] + mark("LECTURES", '<h3>Companion video lectures</h3>'
           '<p>These free lectures are on their publishers’ sites. Follow the source number to the Sources list, where the link is. No Saving Planets login is needed.</p>'
           '<ul class="crs-how">' + "".join(lines) + '</ul>') + left[lead.start():]
    assert left.count('class="crs-card crs-worked crs-tryit"') == 4, n
    if n == 9:
        left = left.replace(
            "Check: V and M are zero at free ends and at pins and rollers (unless a couple is applied there), and the area under the V diagram between two points equals the change in M.",
            "Check: V and M are zero at an unloaded free end. At a pin or roller at the end of a simple span, M is zero if no end couple is applied; V need not be zero. Between concentrated couples, the signed area under the V diagram equals the change in M."
        ).replace(
            "The maximum moment occurs where V = 0 (or at a jump in V); it is the value that sizes the beam.",
            "For peak bending demand, compare |M| at span boundaries, at locations where shear changes sign, and on both sides of any moment jump."
        ).replace(
            "and M peaks where V crosses zero.",
            "and a smooth local maximum of M occurs where V changes from positive to negative."
        ).replace(
            "The maximum moment occurs where V = 0 (or at a jump in V); it is the value that sizes the beam.",
            "For peak bending demand, compare the absolute value of M at span boundaries, where V changes sign, and on either side of moment jumps."
        )
    return left + right

def build_banks(questions, cards, precision):
    results, all_cards = {}, []
    for n in range(1, 11):
        path = BANK / f"u{n}.en.json"
        bank = json_read(path)
        rng = random.Random(f"Saving Planets Statics English Review 1 / {n}")
        positions = list(range(4)) * 5
        rng.shuffle(positions)
        assert len(bank["quiz"]) == len(bank["cards"]) == 20, n
        for idx, (q, pos) in enumerate(zip(bank["quiz"], positions)):
            fix = questions[str(n)].get(str(idx))
            tweak = precision.get(str(n), {}).get(str(idx))
            assert not (fix and tweak)
            if fix:
                stem, key, *rest, why = fix
                assert len(rest) == 3
                q.update(type="mc", q=stem, why=why)
            else:
                assert type(q["ok"]) is int and q["type"] == "mc", (n, idx)
                key, rest = q["opts"][q["ok"]], [x for k, x in enumerate(q["opts"]) if k != q["ok"]]
                if tweak:
                    q.update(tweak)
            assert len(set(map(text, [key] + rest))) == 4, (n, idx, key, rest)
            # Normalizing the order before seeded shuffle makes consecutive builds identical.
            rest.sort()
            random.Random(f"Statics option order {n}.{idx}").shuffle(rest)
            rest.insert(pos, key)
            q.update(opts=rest, ok=pos)
        assert Counter(q["ok"] for q in bank["quiz"]) == Counter({i: 5 for i in range(4)})
        for idx, replacement in cards[str(n)].items():
            bank["cards"][int(idx)] = dict(zip(("f","b"), replacement))
        for card in bank["cards"]:
            for k, v in card.items():
                card[k] = re.sub(r'(?<=[a-zA-Z\u0304])_([a-zA-Z0-9]+)', r'<sub>\1</sub>', v)
            all_cards.append(re.sub(r'[^\w]+', ' ', text(card["f"]).lower()).strip())
        results[path] = json.dumps(bank, ensure_ascii=False, indent=2) + '\n'
    assert len(set(all_cards)) == 200, [x for x,c in Counter(all_cards).items() if c>1]
    return results

def main():
    course = json_read(HERE / "practice_1_5.json") | json_read(HERE / "practice_6_10.json")
    videos = json_read(HERE / "lectures.json")
    questions = json_read(HERE / "quiz.json")
    cards = json_read(HERE / "cards.json")
    precision = json_read(HERE / "precision.json")
    for n, vals in course.items():
        assert len(vals["tryits"]) == 3 and 8 <= len(vals["glossary"]) <= 12, n
    s = BLOCK.sub("", PAGE.read_text(encoding="utf-8"))
    assert 'data-course="statics"' in s
    units = list(HEAD.finditer(s))
    assert [m.group(1) for m in units] == list(map(str, range(1, 11)))
    next_src = 1 + max(map(int, re.findall(r'id="src-(\d+)"', s)))
    srcrows = []
    out = s[:units[0].start()] + "".join(
        unit_page(units, s, i, course, videos, srcrows, next_src) for i in range(10)
    ) + s[s.index('id="sources"'):]
    anchor = '</ol><p class="sol-top"><a class="sol-top-a" href="#top">Back to top</a></p></section><!-- CRSREL:START -->'
    out = put_before(out, anchor, mark("SOURCES", "\n" + "".join(srcrows)))
    out = feedback(out.replace("the sources below, in the order they first appear", "the numbered sources below"))
    assert not re.search(r'downloadable study guide|(?:study|solving) guide PDF', out, re.I)
    results = build_banks(questions, cards, precision)
    for path, value in results.items():
        path.write_text(value, encoding="utf-8")
    PAGE.write_text(out, encoding="utf-8")
    print(f"10 units · 40 Try-its · 200 four-choice questions · 200 cards · {len(srcrows)} companion video links")
    print("English page SHA-256:", hashlib.sha256(PAGE.read_bytes()).hexdigest())

if __name__ == "__main__":
    main()
