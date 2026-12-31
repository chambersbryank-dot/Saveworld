#!/usr/bin/env python3
"""Capstone Design (AERO 490): builds the SAMPLE Unit 1 for Bryan's approval. Only Unit 1 changes; Units 2-10 stay as they are.

    NODE_PATH=<folder with katex> python3 scripts/courses/capstone_plus/build_unit1.py
Then: python3 scripts/build-critical.py --only Capstone_Design.html, and scripts/courses/capstone_plus/checks_unit1.py
Input = Capstone_Design.html at BASE, read from git, so a rerun gives the same result."""
import html
import json
import random
import re
import sys
from collections import Counter
from pathlib import Path
from urllib.parse import urlparse

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path[:0] = [str(ROOT / 'scripts'), str(ROOT / 'scripts/courses')]
import avionics_plus.build as A  # noqa: E402  the approved Template+ pieces: film player, quiz bank rules, formulas, sources
from capstone_plus import unit1 as V, unit1_text as X, units_more as M  # noqa: E402

W, E, tplus, one = A.W, A.E, A.tplus, A.one
BASE = '94022229cbf3'   # origin/main, Dec 29 2026 (review dates, ongoing-review line and standards box included)
A.PAGE, A.CID = 'Capstone_Design.html', 'capstone'
FILM = 'J_y2I09rj_I'
A.WEB.update(V.WEB)
A.WEB['https://www.nasa.gov/kennedy/launch-services-program/cubesat-launch-initiative/'] = ('National Aeronautics and Space Administration', 'n.d.', 'CubeSat Launch Initiative')
A.WEB[A.SEH] = A.WEB.get(A.SEH) or ('National Aeronautics and Space Administration', '2016', 'NASA systems engineering handbook (NASA/SP-2016-6105 Rev 2)')
D, S = V.D, V.S
c = lambda url: f'\x04web:{url}\x04'  # noqa: E731


def fold(label, inner):
    return f'<details><summary class="btn">{E(label)}</summary>{inner}</details>'


def table(head, rows):
    return ('<div class="crs-tw"><table class="crs-tbl"><thead><tr>' + ''.join(f'<th scope="col">{E(h)}</th>' for h in head) + '</tr></thead><tbody>'
            + ''.join('<tr>' + ''.join(f'<td>{x}</td>' for x in r) + '</tr>' for r in rows) + '</tbody></table></div>')


def both(f):
    return ''.join(fold(f'See the {p["name"].lower()} example', f(p)) for p in V.PROJECTS)


CITE = {'D-6': V.P107, 'D-7': V.AIM, 'D-8': V.P107, 'S-1': V.MTBS, 'S-3': V.BAER, 'S-6': V.CDS, 'S-7': V.CDS, 'S-8': V.CDS, 'S-9': V.CDS, 'S-10': V.FCC}


def step(n, title, body):
    return f'<h4>Step {n}. {E(title)}</h4>' + body


def first_numbers(p):
    if p is V.DRONE:
        rows = [('Ground covered by one pixel', f'{D["gsd"]:.1f} cm', '3.0 cm or less', V.pct(V.margin(D['need_gsd'], D['gsd'])), 'D-2'),
                ('Survey lines', f'{D["lines"]}', '', '', 'D-1'), ('Path with turns', f'{D["path"] / 1000:.1f} km', '', '', 'D-1'),
                ('Battery time with reserve', f'{D["time"]:.1f} min', '40 min or more', V.pct(V.margin(D['need_time'], D['time'])), 'D-4')]
        note = 'Worked out in Examples 1.1 to 1.3.'
    else:
        rows = [('Ground covered by one pixel', f'{S["gsd"]:.1f} m', '60 m or less', V.pct(V.margin(S['need_gsd'], S['gsd'])), 'S-2'),
                ('Pixels on a 200 ha scar', f'{S["pixels"]:.0f}', '', '', 'S-1'), ('Best time between two chances', f'{S["visit"]:.1f} days', '10 days or less', V.pct(V.margin(S['need_visit'], S['visit'])), 'S-4'),
                ('Data for 20 pictures a day', f'{S["day"]:.0f} Mbit', '', '', 'S-5')]
        note = 'Worked out in Examples 1.4 and 1.5. One picture is 640 × 640 pixels, 2 bands and 12 bits: 9.83 Mbit.'
    return table(('Number', 'First value', 'Requirement and margin'), [(a, b, f'{no}: {q}, {m} margin' if q else f'Used in {no}') for a, b, q, m, no in rows]) + f'<p>{E(note)} All inputs are sample values.</p>'


def lesson():
    o = ['<h3>Design walk-through</h3><p>Do these eight steps for your project. Read the step, open the example you want, and then write your own version in the workbook. '
         'You can follow an example closely the first time, or change the mission and keep the method.</p>']
    o.append('<h4>Choose your project</h4>' + table(('', 'Drone', 'Small satellite'), [
        ('<strong>Mission</strong>', 'Survey a shoreline after storms', 'Map wildfire scars from orbit'),
        ('<strong>Vehicle</strong>', 'Electric fixed-wing drone, 5 kg or less', '3U CubeSat, 5 kg or less'),
        ('<strong>Hardest trade-off</strong>', 'Battery mass against flight time', 'Power against data sent home'),
        ('<strong>Builds on</strong>', 'Aircraft Performance', 'Spacecraft Design')])
        + '<p>This is a paper design. You do not build, fly, launch or charge anything.</p>')
    o.append(step(1, 'Say what is needed, and why', f'<p>NASA’s handbook starts a project with the people who need it: their needs, goals and objectives.{c(V.SEH1)} Write the problem first, in plain words. Then turn it into one sentence with this pattern: '
             '<strong>who</strong> needs <strong>what</strong>, <strong>so that</strong> they can do something.</p>'
             + both(lambda p: f'<p><strong>The problem.</strong> {E(p["need"])}</p><p><strong>Mission statement.</strong> {E(p["mission"])}</p><p><strong>Goals</strong></p><ol>' + ''.join(f'<li>{E(g)}</li>' for g in p['goals']) + '</ol>')))
    o.append(step(2, 'List the people', '<p>Ask three questions. Who uses the result? Who makes the rules? Who is affected but was never asked? The third group is the easiest to forget and often brings the hardest requirement.</p>'
             + both(lambda p: table(('Who', 'What they need'), [(E(a), E(b)) for a, b in p['people']]))))
    o.append(step(3, 'Tell the story of the mission', f'<p>A concept of operations is the mission told step by step, from the start to the disposal at the end.{c(V.SEH1)} Then tell one bad day. Something breaks, and the system has to cope.</p>'
             + both(lambda p: '<ol>' + ''.join(f'<li>{E(x)}</li>' for x in p['conops']) + f'</ol><p><strong>A bad day.</strong> {E(p["bad"])}</p>')))
    o.append(step(4, 'Decide what success looks like', '<p>Pick three to five measures that the users would care about. Do not describe the vehicle yet.</p>'
             + both(lambda p: table(('Measure', 'Value that counts as success'), [(E(a), E(b)) for a, b in p['moe']])
                    + (f'<p>For comparison, the maps of a USGS drone team have a vertical precision within 8 cm.{c(V.USGS)}</p>' if p is V.DRONE else
                       f'<p>For comparison, a U.S. program maps fires of 500 acres (202 ha) or more in the east, at 30 m resolution.{c(V.MTBS)}</p>'))))
    o.append(step(5, 'Work out the first numbers', '<p>A requirement needs a number, and the number needs a reason. A few lines of arithmetic are enough now. Units 3 to 6 do it properly.</p>' + both(first_numbers)))
    o.append(step(6, 'Write the requirements', '<p>Turn needs, story and numbers into 10 to 15 requirements. Give each one:</p><ul>'
             '<li><strong>one thought</strong>, with the word “shall”</li><li><strong>a number and a unit</strong>, or a named standard</li><li><strong>a source</strong>: a goal, a person, a rule or a higher requirement</li>'
             '<li><strong>a reason</strong>, so that a later reader knows why it is there</li><li><strong>a way to check it</strong>: test, analysis, inspection or demonstration</li></ul>'
             f'<p>Avoid words that nobody can check, such as easy, fast, robust or sufficient. Say what the system does, not what it does not do.{c(V.SEHC)}</p>'
             + both(lambda p: table(('No.', 'Requirement', 'Source, reason and check'),
                                    [(E(a).replace('-', '&#8209;'), E(b), f'<strong>{E(s)}.</strong> {E(r)}.{c(CITE[a]) if a in CITE else ""}<br><strong>Check:</strong> {E(v.lower())}') for a, b, s, r, v in p['reqs']]) + f'<p><strong>A conflict to watch.</strong> {E(p["conflict"])}</p>')
             + f'<p>Rules here are those of the United States, read on December 29, 2026. Check the rules of your own country. A drone flown for work under these U.S. rules must also be registered, and its pilot needs a certificate.{c(V.AIM)}</p>'))
    o.append(step(7, 'Set a mass budget', f'<p>List every main part with an estimate. Compare the sum with your limit, and write down the margin. The parts change in every later unit, and this list changes with them.</p>'
             + both(lambda p: (lambda M: table(('Part', 'Estimate'), [(E(a), f'{m:.2f} kg') for a, m in M['mass']] + [('<strong>Total</strong>', f'<strong>{M["est"]:.2f} kg</strong>'), ('Limit we set', f'{M["alloc"]:.2f} kg'),
                    ('<strong>Margin</strong>', f'<strong>{V.pct(V.margin(M["alloc"], M["est"]))}</strong>')]))(D if p is V.DRONE else S)
                    + ('<p>Sample values. The battery is most likely to grow, because every other part that grows needs more energy to carry.</p>' if p is V.DRONE else
                       '<p>Sample values. The power system is most likely to grow, because each new load needs more panel area and battery.</p>'))))
    o.append(step(8, 'Agree on how you will work', '<p>Engineers design in teams. A team of two to four is ideal. If you work alone, find one person who will read your work at each checkpoint. Write half a page that answers:</p><ul>'
             + ''.join(f'<li>{E(x)}</li>' for x in X.CHARTER) + '</ul>'))
    o.append('<h3>Your workbook</h3><p>One spreadsheet carries your design through all ten units. It opens with the example filled in. Replace the yellow cells with your own values; the numbers that depend on them follow by themselves. '
             'It opens in Excel, LibreOffice and Google Sheets.</p><p>' + ' '.join(f'<a class="btn" href="assets/courses/capstone/{p["file"]}" download>Download the {p["name"].lower()} workbook (.xlsx)</a>' for p in V.PROJECTS) + '</p>')
    o.append('<h3>Check your own work</h3><p>Unit 2 ends with the first checkpoint, the requirements review. Use this guide before you go on. Aim for “acceptable” everywhere, then improve two rows to “excellent”.</p>'
             + table(('Part', 'Acceptable', 'Excellent'), [(f'<strong>{E(a)}</strong>', E(b), E(d)) for a, b, d in X.RUBRIC])
             + '<p>The same mission statement at both levels:</p>' + ''.join(fold(f'{a} answer', f'<p>{E(t)}</p>') for a, t in X.SAMPLE))
    return ''.join(o)


def bank(label):
    slots = list(range(4)) * 5
    random.Random('Saving Planets Capstone u1').shuffle(slots)
    f, quiz = (lambda t: A.sub(tplus.sub_text(A.pre(t)))), []
    for j, ((q, key, a, b, d, why), pos) in enumerate(zip(X.QUIZ, slots, strict=True)):
        opts = [a, b, d]
        random.Random(f'Saving Planets Capstone u1 q{j}').shuffle(opts)
        opts.insert(pos, key)
        assert len({o.casefold() for o in opts}) == 4, q
        quiz.append(dict(type='mc', topic=label, q=f(q), opts=[f(o) for o in opts], ok=pos, why=f(why), src=V.SEH2, srcName='NASA Systems Engineering Handbook, 4.2'))
    cards = [dict(f=f(a), b=f(b)) for a, b in X.CARDS]
    assert len(quiz) == len(cards) == 20 and Counter(q['ok'] for q in quiz) == {i: 5 for i in range(4)}
    return dict(quiz=quiz, cards=cards)


def unit(x, extra):
    head = x[:x.index('<h3>Learning objectives</h3>')]
    tail = x[x.index('<div class="gc-slot"'):]
    A.FILMS.update(M.FILMS)
    A.UNIT_FILMS = {1: [('FIrgjCNcDBI', 'Drone. In this TED talk, ecologist Lian Pin Koh tells how he and a colleague built cheap drones to watch over forests and orangutans. They started with a need, not with a machine.'),
                        ('7RrWZJHkREI', 'Satellite. “Honey, I shrunk the satellites!” NASA’s Jet Propulsion Laboratory on what a spacecraft the size of a cereal box can do.')]}
    W.FILMS.update({k: v[:3] for k, v in A.FILMS.items()})
    W.UNIT_FILMS = {1: [(f, A.SAME(t)) for f, t in A.UNIT_FILMS[1]]}
    film = W.films('en', 1).replace('<span class="crs-film-time"><bdi dir="ltr">None</bdi></span>', '')
    for fid, _ in A.UNIT_FILMS[1]:
        film = one(r'(id="cite-apa-' + re.escape(fid) + r'"[^>]*>)[^<]*?\. (?=\(\d{4})', lambda m: m[1] + A.who(fid) + ' ', film)
    li = lambda xs: ''.join(f'<li>{E(t)}</li>' for t in xs)  # noqa: E731
    eq = lambda t, cap: f'<figure class="crs-eq"><div class="crs-math">{tplus.tex_slot(t)}</div><p class="crs-eqtext" dir="ltr">{E(plain[t])}</p><figcaption>{E(cap)}</figcaption></figure>'  # noqa: E731
    plain = dict(zip([t for t, _ in X.EQS], ['Margin = (A − E)/E', 'GSD = H p/f', 'N = ⌈W/(s(1 − o))⌉ + 1', 't_total = t_flight/(1 − r)'], strict=True))
    work = ''.join(f'<div class="crs-card crs-worked"><p class="crs-q"><strong>Example 1.{i}</strong> {E(q)}</p><details><summary class="btn">Show the steps</summary><ol>{li(st)}</ol><p class="crs-ans"><strong>Answer:</strong> {E(a)}</p></details></div>'
                   for i, (q, st, a) in enumerate(X.WORKED, 1))
    A.UNITS, A.MORE = {1: dict(tryit=X.TRYIT, gloss=X.GLOSS)}, {1: ('Session 2: Requirements Definition', 'de Weck, O.', '2015', A.FS[0], A.FS[2] + 'resources/session-2-requirements-definition/', 'MIT OpenCourseWare')}
    src = 'assets/courses/capstone/u1.en.json'
    return (head + '<p class="crs-refresh">Need a refresher? Go back to <a href="Avionics_Systems_Engineering.html#u1">Avionics &amp; Systems Engineering, Unit 1</a>, <a href="Spacecraft_Design.html#u1">Spacecraft Design, Unit 1</a> or '
            '<a href="Aircraft_Performance.html#u1">Aircraft Performance, Unit 1</a>.</p>' + film
            + f'<h3>Learning objectives</h3><p>By the end of this unit you can:</p><ul class="crs-obj">{li(X.OBJECTIVES)}</ul><h3>Key concepts</h3><ul class="crs-key">{li(X.CONCEPTS)}</ul>' + lesson()
            + '<h3>Key equations</h3>' + ''.join(eq(*e) for e in X.EQS) + '<h3>Worked examples, step by step</h3>' + work + A.content(1, extra)
            + '<h3>Practice problems</h3><p>Work each on paper first, then check.</p><ol class="crs-prac">' + ''.join(f'<li><p>{E(q)}</p><details><summary class="btn">Show answer</summary><p>{E(a)}</p></details></li>' for q, a in X.PRACTICE) + '</ol>'
            + '<h3>Common misconceptions</h3><ul class="crs-mis">' + ''.join(f'<li><p><span class="crs-x">Myth:</span> {E(m)}</p><p><span class="crs-ok">Actually:</span> {E(t)}</p></li>' for m, t in X.MISC) + '</ul>'
            + f'<h3>Flashcards</h3><div class="crs-deck" data-unit="u1" data-src="{src}"><p class="crs-start-lead">20 flashcards</p><button type="button" class="btn crs-btn crs-go">Start</button></div>'
            + f'<h3>Self-check quiz</h3><div class="crs-quizapp" data-unit="u1" data-src="{src}"><p class="crs-start-lead">20 questions</p><button type="button" class="btn crs-btn crs-go">Start</button></div>'
            + '<div class="crs-planet"><h3>How this helps save the planet</h3>' + ''.join(f'<p>{t.format(USGS=V.USGS, MTBS=V.MTBS, CSLI=V.CSLI)}</p>' for t in X.PLANET)
            + '<p class="crs-src">On Saving Planets: <a href="Spacecraft_Design.html">Spacecraft Design</a> · <a href="Aircraft_Performance.html">Aircraft Performance</a></p></div>' + tail)


def build():
    A.FILMS = {FILM: A.FILMS[FILM]}
    m = json.loads((ROOT / 'scripts/courses/film_meta.json').read_text(encoding='utf-8'))
    W.META = {k: dict(v, length=v.get('length') or 'None') for k, v in m.items()}
    s, extra, calc = show(A.PAGE), {}, W.rd('Calculus_I.html')
    s = one(r'<link rel="preload" as="style" href="[^"]*video-text\.css[^"]*"[^>]*><noscript class="crit-ns"><link rel="stylesheet" href="[^"]*video-text\.css[^"]*"></noscript>', '', s) if 'video-text.css' in s else s
    s = one(r'(assets/courses\.js\?v=[^"]+" defer></script>)', r'\1<script src="assets/courses/nasa-film.js?v=20261209a" defer></script>', s)
    ver = re.search(r'/check\.js\?v=([\w.-]+)', calc)[1]
    s = s.replace('<!-- SPFB-JS:START -->', f'<script src="assets/courses/check.js?v={ver}" defer></script><!-- SPFB-JS:START -->', 1)
    import aero101_bank
    s = s.replace('<!-- SPFB:START -->', f'<style id="capstone-check-style">{aero101_bank.CHECK_CSS}</style><!-- SPFB:START -->', 1)
    assert 'capstone-check-style' in s and 'check.js?v=' in s

    a = s.index('<section class="crs-unit" id="u1"'); b = s.index('</section></details>', a)
    x = unit(s[a:b], extra)

    def off(m):   # an off-site link in the text becomes its words plus a source number; the film keeps its own Play link
        url = html.unescape(m[1])
        if 'crs-film-poster' in m[0] or urlparse(url).hostname == 'www.savingplanets.com' or urlparse(url).hostname in ('www.youtube.com', 'youtu.be') and 'crs-film' in m[0]:
            return m[0]
        if urlparse(url).hostname in ('creativecommons.org', 'www.creativecommons.org', 'www.usa.gov'):
            return m[2]
        return f'<span lang="en">{m[2]}</span>{c(url)}'
    s = s[:a] + x + s[b:]
    # the outcomes table names the new objectives of Unit 1
    t = re.search(r'<tbody>(.*?)</tbody>', s[s.index('<section id="outcomes">'):], re.S)[1]
    rows = re.findall(r'<tr>.*?</tr>', t, re.S)
    keep = [r for r in rows if '<td>Unit 1</td>' not in r]
    assert len(rows) - len(keep) == 4
    s = s.replace(t, ''.join(f'<tr><td>{E(o)}</td><td>Unit 1</td></tr>' for o in X.OBJECTIVES) + ''.join(keep), 1)
    s, terms = M.apply(s, extra)
    # every off-site link in the text becomes its words plus a source number; license links become plain words
    a = s.index('<main'); b = s.index('<div class="cux-ribbon cux-ribbon-bottom"')
    x = re.sub(r'<a\b(?=[^>]*\bhref="(https?://[^"]+)")[^>]*>(.*?)</a>', off, s[a:b], flags=re.S)
    for url in set(re.findall('\x04web:([^\x04]+)\x04', x)):
        extra.setdefault('web:' + url, lambda lang, u=url: A.web_entry(u))
    s = s[:a] + x + s[b:]
    box = ('<section class="sp-hub sp-stick crs-sources" id="sources" role="doc-endnotes" aria-labelledby="sources-h" data-pagefind-ignore><h2 id="sources-h">Sources</h2>'
           '<p>References for this course, in the order they first appear. Linked lectures and readings remain under their own terms.</p><ol class="crs-sources-list"></ol></section>')
    k = s.index('<div class="cux-ribbon cux-ribbon-bottom"')
    s = s[:k] + box + s[k:]
    s = one(r'(<li><a class="cux-go" href="#rubric">[^<]*</a></li>)', r'\1<li><a href="#sources">Sources</a></li>', s) if 'href="#rubric">' in s else s
    s, order, gone = W.renumber(s, 'en', extra)
    s = A.render(s)
    a = s.index('<section class="crs-unit" id="u1"'); b = s.index('</section></details>', s.index('<section class="crs-unit" id="u10"'))
    s = s[:a] + A.sub(re.sub(r'<p class="crs-eqtext" dir="ltr">.*?</p>', lambda m: tplus.sub_text(m[0]), s[a:b])) + s[b:]
    b = s.index('</section></details>', s.index('<section class="crs-unit" id="u10"'))
    s = s[:a] + ''.join(p if k % 2 else M.tidy(p) for k, p in enumerate(re.split(r'(<(?:svg|math)\b.*?</(?:svg|math)>)', s[a:b], flags=re.S))) + s[b:]
    s = re.sub(r'(<!-- CRSREL:END -->)</div>(<section class="sp-hub sp-stick crs-sources".*?</section>)', r'\1\2</div>', s, flags=re.S)
    assert '\x04' not in s and '\x01' not in s and not gone
    (ROOT / A.PAGE).write_text(M.plain_subs(s), encoding='utf-8')
    out = ROOT / 'assets/courses/capstone'
    out.mkdir(exist_ok=True)
    label = 'Mission, Stakeholders and Requirements'
    (out / 'u1.en.json').write_text(json.dumps(bank(label), ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    M.save(out)
    print(len(order), 'sources ·', terms, 'glossary terms')


def show(path):
    import subprocess
    return subprocess.run(['git', 'show', f'{BASE}:{path}'], cwd=ROOT, check=True, capture_output=True, text=True).stdout


if __name__ == '__main__':
    build()
    import subprocess
    subprocess.run([sys.executable, str(HERE / 'workbooks.py')], check=True)
