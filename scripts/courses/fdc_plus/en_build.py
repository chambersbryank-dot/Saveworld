#!/usr/bin/env python3
"""Flight Dynamics & Controls (AERO 420), English: verification and correction pass (dispatch board #871, item 7, Dec 28 2026).

    python3 scripts/courses/fdc_plus/en_build.py

The course already has its Template+ content, made by scripts/tplus.py from fdc.py and fdc_plus/. This script corrects the English page and its ten
banks; it does not rebuild them. Input = the page and banks at BASE, read from git, so a rerun gives the same result.
SWAP holds every text correction (the English strings in fdc.py and fdc_plus/ carry the same ones), EQ the plain-text lines under the formulas,
and en_bank.py the replaced questions and cards. The other five languages follow in the translation pass.
Then run: python3 scripts/build-critical.py --only Flight_Dynamics_Controls.html, and scripts/courses/fdc_plus/checks.py
"""
import html
import json
import random
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path[:0] = [str(ROOT / 'scripts'), str(ROOT / 'scripts' / 'courses')]
from fdc_plus.en_bank import CARDS, QUIZ  # noqa: E402

PAGE, CID, BASE = 'Flight_Dynamics_Controls.html', 'fdc', '4ac7a9ed6d703c7a1b725febf26a523e3d7526a5'   # origin/main, Dec 28 2026 (after #927)
git = lambda p: subprocess.run(['git', 'show', f'{BASE}:{p}'], cwd=ROOT, capture_output=True, text=True, check=True).stdout  # noqa: E731

# (old, new); each old piece is found exactly once on the page
SWAP = [
    ('Check: the cg must lie between the lightest and heaviest positions, and the moment’s units are N·m.', 'Check: the cg must lie between the most forward and the most aft mass, and the moment’s units are N·m.'),
    ('The cg of several masses is x_cg = Σm_ix_i/Σm_i;', 'The cg of several masses is x_cg = Σmᵢxᵢ/Σmᵢ;'),
    ('<strong>Answer:</strong> Stable for K &lt; 60.', '<strong>Answer:</strong> Stable for −6 &lt; K &lt; 60, so 60 is the limit for a positive gain.'),
    ('<li>Routh: 6 × 11 &gt; 6 + K.</li>', '<li>Routh: 6 × 11 &gt; 6 + K, and 6 + K &gt; 0.</li>'),
    ('<strong>Answer:</strong> K &lt; 6.', '<strong>Answer:</strong> 0 &lt; K &lt; 6, so K must stay below 6.'),
    ('<p>Max K for s³ + 3s² + 2s + K?</p>', '<p>For which gains K is s³ + 3s² + 2s + K = 0 stable?</p>'),
    ('<li>3 × 2 &gt; K.</li>', '<li>3 × 2 &gt; K, and K &gt; 0.</li>'),
    ('<p>Step response of 4/(s + 4) at t = 0.25 s?</p>', '<p>Unit-step response of 4/(s + 4) at t = 0.25 s?</p>'),
    # toolkit panels borrowed from the calculus courses named units of those courses (Chief of Staff note, Dec 28 2026)
    ('The cross product in Unit 1, the second-derivative test in Unit 4 and the Jacobian in Unit 6 are all computed as determinants.', 'This course uses one in Unit 5, where det(sI − A) = 0 gives the modes, and in Unit 9, for the Routh array.'),
    ('which is how you solve every growth and decay equation in Unit 4.', 'which is how you find the time to half amplitude in Unit 5 and a damping ratio from an overshoot in Unit 7.'),
    ('Oscillations in Unit 8 need this.', 'The oscillating modes in Units 5 and 7 need this.'),
]
LINKS = {'https://archive.nptel.ac.in/courses/101/106/101106042/': 'https://nptel.ac.in/courses/101106042'}   # the old address is a 404 (Dec 28 2026)
# plain-text line under each formula: unit (or lab) -> its lines in order. The old ones lost letters, bars and brackets.
EQ = {
    'u1': ['x_cg = Σmᵢxᵢ/Σmᵢ', 'M = Fd', 'L, M, N', 'ψ → θ → φ'],
    'u2': ['C_mα = ∂C_m/∂α < 0', 'SM = (x_np − x_cg)/c̄', 'C_mα = −C_Lα SM', 'M = ½ρV²S c̄ C_m'],
    'u3': ['C_m = C_m0 + C_mα α + C_mδe δ_e = 0', 'δ_e = −(C_m0 + C_mα α)/C_mδe', 'C_L = C_Lα α', 'L = ½ρV²S C_L'],
    'u4': ['C_nβ > 0, C_lβ < 0', 'p_ss = −(L_δa/L_p) δ_a', 'tan φ = V²/(gR)', 'n = 1/cos φ'],
    'u5': ['ẋ = Ax + Bu', 'det(sI − A) = 0', 's² + 2ζω_n s + ω_n² = 0', 'ω_ph ≈ √2 g/V'],
    'u6': ['G(s) = Y(s)/U(s)', 'y(t) = K(1 − e^(−t/τ))', 'y(∞) = lim s→0 of sY(s)', 'T = G/(1 + GH)'],
    'u7': ['M_p = e^(−ζπ/√(1 − ζ²))', 't_p = π/(ω_n√(1 − ζ²))', 't_s ≈ 4/(ζω_n)', 's = −ζω_n ± jω_n√(1 − ζ²)'],
    'u8': ['u = K_p e + K_i ∫e dt + K_d ė', '1 + KG(s) = 0', 's² + (2 + K_d)s + K_p = 0', 'ramp error = 2/K'],
    'u9': ['s³ + 6s² + 11s + (6 + K) = 0', '66 > 6 + K', 'PM = 180° + ∠G(jω_c)', 'ζ ≈ PM/100'],
    'u10': ['τ = Iα', 't = 2√(θ/α)', 'H = Iω', 'ω_max = αt/2'],
    'labA': ['x_cg = Σmᵢxᵢ/Σmᵢ'], 'labB': ['α_trim = C_m0/(C_Lα SM)'], 'labC': ['ω_n = √(k/m), ζ = c/(2√(km))'], 'labD': ['x_(k+1) = x_k + Δt ẋ_k'], 'labE': ['s² + (2 + K_d)s + K_p = 0'], 'labF': ['t = 2√(θ/α)'],
}
# the "Go Deeper" button: the styles of the other courses, which this page did not have (its words broke over three lines on a phone)
DEEPER = '<style id="fdc-deeper">.crs-deeper{margin:.85rem 0 .15rem;border:1px solid rgba(255,255,255,.24);border-radius:14px;background:rgba(255,255,255,.05)}.crs-deeper>summary{cursor:pointer;min-height:44px;display:flex;align-items:center;gap:.5rem;padding:.15rem .85rem;list-style:none}.crs-deeper>summary::-webkit-details-marker{display:none}.crs-deeper>summary::after{content:"";width:.45rem;height:.45rem;margin-inline-start:auto;flex:none;border-inline-end:2px solid currentColor;border-block-end:2px solid currentColor;transform:translateY(-.08rem) rotate(45deg)}.crs-deeper[open]>summary::after{transform:translateY(.08rem) rotate(225deg)}.crs-deeper>summary h3{margin:0;flex:1;font-size:.92rem;font-weight:750;line-height:1.25}.crs-deeper-i{width:1.15rem;height:1.15rem;flex:none;color:#d7ecff}.crs-deeper .crs-res{margin:.05rem .95rem .8rem;font-size:.92rem}.crs-deeper>summary h3{min-width:0;overflow-wrap:anywhere}</style>'
CARD_TEXT = {'L_wing = W + L_tail,down': 'L_wing = W + tail download'}
SUBRX = re.compile(r'(?<=[A-Za-zΑ-Ωα-ω\u0307ẋ])_(\([a-z0-9 +]+\)|δ[ae]|(?:[a-z0-9]{1,6}|[A-Z])(?:δ[ae]|[αβ])?)')


def sub(t):
    """C_mα is one subscript, not C with m followed by α"""
    return SUBRX.sub(lambda m: f'<sub>{m[1].strip("()")}</sub>', t)


def sub_page(s):
    b = s.index('<main'); c = s.index('</main>')
    parts = re.split(r'(<(?:script|style|template|annotation|svg)\b.*?</(?:script|style|template|annotation|svg)>|<bdi\b[^>]*>[^<]*</bdi>|https?://[^\s<]+|<[^>]*>)', s[b:c], flags=re.S)
    return s[:b] + ''.join(p if i % 2 and not p.startswith('<bdi') else re.sub(r'>([^<]*)<', lambda m: '>' + sub(m[1]) + '<', p) if i % 2 else sub(p) for i, p in enumerate(parts)) + s[c:]


def deeper(s):
    assert 'id="fdc-deeper"' not in s and s.count('</head>') == 1
    return s.replace('</head>', DEEPER + '</head>')


def bank(n):
    d = json.loads(git(f'assets/courses/{CID}/u{n}.en.json'))
    slots = list(range(4)) * 5
    random.Random(f'Saving Planets FDC u{n}').shuffle(slots)
    quiz = []
    for i, (q, pos) in enumerate(zip(d['quiz'], slots), 1):
        if i in QUIZ[n]:
            text, key, *wrong, why = QUIZ[n][i]
        else:
            assert q['type'] == 'mc'
            text, why, key = q['q'], q['why'], q['opts'][q['ok']]; wrong = [o for j, o in enumerate(q['opts']) if j != q['ok']]
        assert len({x.strip().casefold() for x in (key, *wrong)}) == 4, (n, i)
        random.Random(f'Saving Planets FDC u{n} q{i}').shuffle(wrong)
        wrong.insert(pos, key)
        why = re.sub(r'(?<![.!?])$', '.', why.strip())
        quiz.append(dict(type='mc', topic=q['topic'], q=sub(text), opts=[sub(o) for o in wrong], ok=pos, why=sub(why), src=q['src'], srcName=q['srcName']))
    cards = []
    for i, c in enumerate(d['cards'], 1):
        f, b = CARDS.get(n, {}).get(i, (c['f'], c['b']))
        cards.append({**c, 'f': sub(f), 'b': sub(CARD_TEXT.get(b, b))})
    assert len(quiz) == len(cards) == 20
    return {**d, 'quiz': quiz, 'cards': cards}


def build():
    s = git(PAGE)
    for a, b in SWAP:
        if a == b:
            continue
        assert s.count(a) == 1, (s.count(a), a)
        s = s.replace(a, b)
    for a, b in LINKS.items():
        assert a in s
        s = s.replace(a, b)
    for key, lines in EQ.items():
        a = s.index(f'<section class="crs-unit" id="{key}"' if key[0] == 'u' else f'id="{key}"')
        b = s.index('</section></details>', a) if key[0] == 'u' or key == 'labF' else s.index('id="lab' + chr(ord(key[3]) + 1) + '"', a)
        it = iter(lines)
        x, k = re.subn(r'(<p class="crs-eqtext" dir="ltr">).*?(</p>)', lambda m: m[1] + html.escape(next(it), quote=False) + m[2], s[a:b], flags=re.S)
        assert k == len(lines), (key, k)
        s = s[:a] + x + s[b:]
    s = deeper(sub_page(s))
    ver = re.search(r'/check\.js\?v=([\w.-]+)', (ROOT / 'Calculus_I.html').read_text(encoding='utf-8'))[1]   # the quiz script has moved on since BASE
    s = re.sub(r'(/check\.js\?v=)[\w.-]+', lambda m: m[1] + ver, s)
    (ROOT / PAGE).write_text(s, encoding='utf-8')
    banks = {n: bank(n) for n in range(1, 11)}
    for n, d in banks.items():
        (ROOT / f'assets/courses/{CID}/u{n}.en.json').write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    fronts = Counter(re.sub(r'\W+', ' ', re.sub('<[^>]+>', '', c['f']).lower()).strip() for d in banks.values() for c in d['cards'])
    qs = Counter(re.sub('<[^>]+>', '', q['q']).lower() for d in banks.values() for q in d['quiz'])
    assert max(fronts.values()) == max(qs.values()) == 1, [k for k, v in (fronts + qs).items() if v > 1]
    print(sum(a != b for a, b in SWAP), 'text corrections ·', sum(map(len, EQ.values())), 'formula lines ·', sum(map(len, QUIZ.values())), 'questions and', sum(map(len, CARDS.values())), 'cards replaced')


if __name__ == '__main__':
    build()
