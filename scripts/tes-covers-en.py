#!/usr/bin/env python3
"""Dec 18, 2026: English 800x600 Tes listing covers for new Tes editions (Phytoplankton, Argo), in the house cover style
(see scripts/tes-covers-ar.py): navy-to-teal background, yellow kicker, white bold title, yellow subtitle, dark footer band
with a yellow rule. Text on the left, the drawing on the right. Own artwork drawn in code; no photos, no web addresses, no QR codes.
Covers: Phytoplankton, Argo, Global Fishing Watch, GLOBE Program, ISS Water Recovery (Dec 18).
Jan 1, 2027: nine further English Tes editions (Coral Restoration Foundation, Mangroves, Mote Marine Laboratory,
Phoenix Islands Protected Area, Posidonia Meadows, Rare Fish Forever, Salt Marshes, Seagrass, Tubbataha Reefs).
Output: docs/tes/covers/<name>-tes-cover-800x600.png. Needs Python Playwright and Chrome.
Usage: python3 scripts/tes-covers-en.py"""
import asyncio, math, os, random

KICK = 'SAVING PLANETS&nbsp; | &nbsp;TEACHER SHEET'
FOOT1 = 'Grades 6-8 (ages 11-14) &nbsp;|&nbsp; 60-minute lesson'
FOOT2 = 'Answer Key &nbsp;|&nbsp; Editable Word + PDF &nbsp;|&nbsp; Standards included'

def stripes():
    return ''.join(f'<polygon points="{x},0 {x+70},0 {x-120},500 {x-190},500" fill="#ffffff" opacity=".035"/>' for x in (180, 330, 480, 640, 800, 960))

def satellite(x, y):
    o = ''.join(f'<rect x="{x+i*22}" y="{y}" width="19" height="17" fill="#2f5fa8" stroke="#8fb4e8" stroke-width="1"/>' for i in (0, 1, 2))
    o += f'<rect x="{x+68}" y="{y+1}" width="24" height="16" fill="#e9eef5"/>'
    o += ''.join(f'<rect x="{x+98+i*22}" y="{y}" width="19" height="17" fill="#2f5fa8" stroke="#8fb4e8" stroke-width="1"/>' for i in (0, 1, 2))
    return o

def phyto():
    random.seed(11)
    o = stripes()
    o += '<circle cx="740" cy="70" r="34" fill="#f2cf63" opacity=".9"/>'
    o += ''.join(f'<line x1="740" y1="70" x2="{740+70*math.cos(math.radians(a)):.0f}" y2="{70+70*math.sin(math.radians(a)):.0f}" stroke="#f2cf63" stroke-width="3" opacity=".7"/>' for a in range(0, 360, 30))
    o += satellite(470, 40)
    o += '<polygon points="550,57 480,250 640,250" fill="#9fd3c7" opacity=".22"/>'
    o += '<path d="M380 250 Q440 238 500 250 T620 250 T740 250 T860 250 L860 500 L380 500Z" fill="#0f6b7d" opacity=".55"/>'
    o += '<path d="M380 262 Q440 250 500 262 T620 262 T740 262 T860 262" stroke="#bfe6ea" stroke-width="2" fill="none" opacity=".7"/>'
    for _ in range(26):   # round cells
        cx, cy, r = random.uniform(460, 790), random.uniform(285, 470), random.uniform(7, 15)
        o += f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{r:.1f}" fill="#6fd6b3" opacity=".85" stroke="#d9fff2" stroke-width="1.5"/>'
        o += f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{r*.45:.1f}" fill="#2bb3a5"/>'
    for k in range(4):   # chain cells
        x0, y0 = 470 + k * 80, 300 + (k % 2) * 110
        o += ''.join(f'<rect x="{x0+i*17}" y="{y0}" width="15" height="24" rx="6" fill="#9be38f" stroke="#e9ffe3" stroke-width="1.2"/>' for i in range(4))
    for _ in range(18):  # oxygen bubbles
        cx, cy = random.uniform(470, 790), random.uniform(190, 255)
        o += f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{random.uniform(3,6):.1f}" fill="none" stroke="#e4f1f8" stroke-width="1.5" opacity=".8"/>'
    return o

def argo():
    o = stripes()
    o += '<path d="M370 120 Q440 110 510 120 T650 120 T790 120 T930 120 L930 500 L370 500Z" fill="#0f6b7d" opacity=".45"/>'
    o += '<path d="M370 120 Q440 110 510 120 T650 120 T790 120 T930 120" stroke="#bfe6ea" stroke-width="2" fill="none"/>'
    # depth ticks
    o += '<line x1="470" y1="140" x2="470" y2="470" stroke="#a7c6d6" stroke-width="1.5"/>'
    o += ''.join(f'<line x1="462" y1="{y}" x2="470" y2="{y}" stroke="#a7c6d6" stroke-width="1.5"/>' for y in range(140, 471, 55))
    # temperature profile (warm at top, cold below), drawn as a curve
    pts = [(760, 140), (745, 175), (690, 215), (575, 270), (535, 330), (520, 380), (505, 470)]
    o += '<polyline points="' + ' '.join(f'{x},{y}' for x, y in pts) + '" fill="none" stroke="#f2cf63" stroke-width="4" stroke-linejoin="round"/>'
    o += ''.join(f'<circle cx="{x}" cy="{y}" r="5" fill="#f2cf63"/>' for x, y in pts)
    # the float: rising path, body and antenna
    o += '<path d="M640 470 C600 420 660 360 620 300 S650 210 640 150" stroke="#e9eef5" stroke-width="2" stroke-dasharray="6 7" fill="none" opacity=".8"/>'
    o += '<rect x="626" y="62" width="28" height="70" rx="12" fill="#e9eef5" stroke="#7fa3bd" stroke-width="2"/>'
    o += '<rect x="626" y="104" width="28" height="9" fill="#f2cf63"/><line x1="640" y1="62" x2="640" y2="28" stroke="#e9eef5" stroke-width="3"/>'
    o += '<circle cx="640" cy="26" r="4" fill="#e9eef5"/>'
    o += ''.join(f'<path d="M{640-r} {22-r*.4} Q640 {22-r*1.1} {640+r} {22-r*.4}" stroke="#9fd3c7" stroke-width="2" fill="none"/>' for r in (12, 22))
    o += '<ellipse cx="640" cy="140" rx="20" ry="6" fill="#c58a3a" opacity=".85"/>'
    return o

def gfw():
    random.seed(5)
    o = stripes() + satellite(560, 36)
    o += '<polygon points="640,53 500,300 790,300" fill="#9fd3c7" opacity=".18"/>'
    o += '<path d="M380 300 Q440 290 500 300 T620 300 T740 300 T860 300 L860 500 L380 500Z" fill="#0f6b7d" opacity=".55"/>'
    o += '<path d="M380 300 Q440 290 500 300 T620 300 T740 300 T860 300" stroke="#bfe6ea" stroke-width="2" fill="none"/>'
    def boat(x, y, lit):
        b = f'<path d="M{x-26} {y} L{x+26} {y} L{x+18} {y+14} L{x-18} {y+14}Z" fill="{"#e9eef5" if lit else "#3d5566"}"/>'
        b += f'<rect x="{x-8}" y="{y-14}" width="16" height="14" fill="{"#e9eef5" if lit else "#3d5566"}"/><line x1="{x+12}" y1="{y-28}" x2="{x+12}" y2="{y}" stroke="{"#e9eef5" if lit else "#3d5566"}" stroke-width="2"/>'
        if lit: b += ''.join(f'<path d="M{x+12-r} {y-30-r*.3} Q{x+12} {y-30-r} {x+12+r} {y-30-r*.3}" stroke="#f2cf63" stroke-width="2" fill="none"/>' for r in (8, 15))
        else: b += f'<circle cx="{x}" cy="{y+4}" r="34" fill="none" stroke="#f2cf63" stroke-width="2" stroke-dasharray="5 5"/>'
        return b
    for x, y, lit in ((520, 300, True), (610, 340, False), (720, 310, False), (560, 410, False), (690, 420, True), (775, 380, False)):
        o += boat(x, y, lit)
    return o

def globe():
    o = stripes() + satellite(560, 36)
    o += '<polygon points="640,53 470,330 800,330" fill="#9fd3c7" opacity=".16"/>'
    o += ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#e9eef5" opacity="{op}"/>' for x, y, rx, ry, op in
                 ((520, 190, 55, 20, .85), (560, 175, 40, 22, .85), (700, 210, 60, 18, .7), (740, 195, 34, 18, .7)))
    o += ''.join(f'<path d="M{x} {y} q30 -8 60 0" stroke="#e9eef5" stroke-width="2" fill="none" opacity=".7"/>' for x, y in ((600, 120), (650, 140), (720, 110)))
    o += '<path d="M380 400 Q500 380 620 395 T860 390 L860 500 L380 500Z" fill="#2f6b4f"/>'
    # a student with a phone pointed at the sky
    o += '<circle cx="600" cy="330" r="14" fill="#f0c9a0"/><rect x="588" y="346" width="24" height="44" rx="8" fill="#f2cf63"/>'
    o += '<line x1="592" y1="390" x2="588" y2="420" stroke="#0b2d4a" stroke-width="7"/><line x1="608" y1="390" x2="612" y2="420" stroke="#0b2d4a" stroke-width="7"/>'
    o += '<line x1="610" y1="352" x2="636" y2="318" stroke="#f0c9a0" stroke-width="6"/><rect x="630" y="300" width="14" height="22" rx="3" fill="#0b2d4a" stroke="#e9eef5"/>'
    o += '<path d="M640 300 L700 220" stroke="#f2cf63" stroke-width="2" stroke-dasharray="5 5"/>'
    return o

def iss():
    o = stripes() + '<g transform="translate(150,0) scale(.8)">'
    o += ''.join(f'<rect x="{x}" y="70" width="44" height="90" fill="#2f5fa8" stroke="#8fb4e8"/>' for x in (470, 520, 700, 750))
    o += '<rect x="566" y="104" width="132" height="22" rx="8" fill="#e9eef5"/><rect x="616" y="92" width="32" height="46" rx="6" fill="#cfd8e0"/></g>'
    # water loop: four nodes around a circle with arrows
    cx, cy, r = 632, 330, 105
    o += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#6fd6b3" stroke-width="5" stroke-dasharray="14 10"/>'
    for a in (0, 90, 180, 270):
        x = cx + r * math.cos(math.radians(a)); y = cy + r * math.sin(math.radians(a))
        o += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="22" fill="#0b3d5c" stroke="#6fd6b3" stroke-width="3"/>'
        o += f'<path d="M{x:.0f} {y-11:.0f} C{x+9:.0f} {y+2:.0f} {x+8:.0f} {y+11:.0f} {x:.0f} {y+11:.0f} C{x-8:.0f} {y+11:.0f} {x-9:.0f} {y+2:.0f} {x:.0f} {y-11:.0f}Z" fill="#9fd3f0"/>'
    o += f'<text x="{cx}" y="{cy+14}" text-anchor="middle" font-family="Liberation Sans,Arial" font-weight="700" font-size="46" fill="#f2cf63">98%</text>'
    return o

def water():
    o = stripes()
    o += '<path d="M370 250 Q440 238 500 250 T620 250 T740 250 T860 250 L860 500 L370 500Z" fill="#0f6b7d" opacity=".55"/>'
    o += '<path d="M370 262 Q440 250 500 262 T620 262 T740 262 T860 262" stroke="#bfe6ea" stroke-width="2" fill="none" opacity=".7"/>'
    return o

def coral_branch(x, y, s=1.0):
    return (f'<path d="M{x} {y} v{-40*s} m0 {18*s} l{-16*s} {-18*s} m{16*s} {8*s} l{16*s} {-20*s} m{-16*s} {28*s} l{-10*s} {-8*s}" '
            f'stroke="#f2a36b" stroke-width="{7*s:.1f}" fill="none" stroke-linecap="round"/>'
            f'<circle cx="{x}" cy="{y-40*s:.0f}" r="{5*s:.1f}" fill="#f2cf63"/>')

def crf():
    o = water()
    o += '<ellipse cx="640" cy="430" rx="150" ry="28" fill="#c9a36a" opacity=".7"/>'
    for x, y, s in ((560, 430, 1.1), (620, 438, 1.3), (690, 428, 1.0), (740, 440, 0.9)):
        o += coral_branch(x, y, s)
    o += '<rect x="500" y="300" width="280" height="10" rx="3" fill="#8fb4e8" opacity=".8"/>'
    o += ''.join(f'<line x1="{x}" y1="310" x2="{x}" y2="360" stroke="#8fb4e8" stroke-width="2"/>' for x in range(520, 770, 28))
    o += ''.join(f'<circle cx="{x}" cy="368" r="7" fill="#f2a36b"/>' for x in range(520, 770, 28))
    return o

def mangroves():
    o = water()
    def tree(x, h):
        t = f'<rect x="{x-6}" y="{250-h}" width="12" height="{h+40}" fill="#6b4a2a"/>'
        t += f'<ellipse cx="{x}" cy="{250-h}" rx="38" ry="22" fill="#2f8a4e"/>'
        t += ''.join(f'<path d="M{x} {270} Q{x+dx} {310} {x+dx*1.4:.0f} {360}" stroke="#8a6238" stroke-width="3" fill="none"/>' for dx in (-28, -12, 12, 28))
        return t
    o += tree(540, 90) + tree(640, 120) + tree(740, 80)
    return o

def mote():
    o = water()
    o += coral_branch(560, 430, 1.2) + coral_branch(680, 440, 1.4)
    random.seed(3)
    for _ in range(18):
        cx, cy, r = random.uniform(500, 780), random.uniform(180, 280), random.uniform(4, 8)
        o += f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{r:.1f}" fill="#f2cf63" opacity=".85"/>'
    o += '<text x="640" y="160" text-anchor="middle" font-family="Liberation Sans,Arial" font-weight="700" font-size="22" fill="#f2cf63">spawn</text>'
    return o

def pipa():
    o = water()
    o += '<ellipse cx="640" cy="340" rx="120" ry="48" fill="#d8c48a"/>'
    o += '<ellipse cx="640" cy="340" rx="70" ry="26" fill="#2f8a4e"/>'
    o += '<path d="M500 300 Q640 250 780 300" stroke="#f2cf63" stroke-width="3" fill="none" stroke-dasharray="8 6"/>'
    o += '<path d="M470 390 L500 390 L492 404 L478 404Z" fill="#3d5566"/>'
    o += '<rect x="478" y="376" width="14" height="14" fill="#3d5566"/>'
    return o

def posidonia():
    o = water()
    o += '<ellipse cx="640" cy="455" rx="170" ry="22" fill="#c9a36a" opacity=".65"/>'
    for x in range(500, 790, 16):
        h = 70 + (x % 48)
        o += f'<path d="M{x} 450 Q{x+8} {450-h/2:.0f} {x-4} {450-h}" stroke="#3cb371" stroke-width="4" fill="none"/>'
    return o

def rare():
    o = water()
    o += '<rect x="500" y="280" width="280" height="160" rx="12" fill="none" stroke="#f2cf63" stroke-width="3" stroke-dasharray="10 8"/>'
    def fish(x, y, c):
        return (f'<ellipse cx="{x}" cy="{y}" rx="22" ry="10" fill="{c}"/>'
                f'<polygon points="{x-22},{y} {x-36},{y-10} {x-36},{y+10}" fill="{c}"/>'
                f'<circle cx="{x+10}" cy="{y-2}" r="2" fill="#0b2d4a"/>')
    o += fish(560, 340, "#9fd3f0") + fish(640, 370, "#f2cf63") + fish(710, 330, "#6fd6b3")
    o += fish(600, 400, "#e9eef5") + fish(680, 300, "#9be38f")
    return o

def saltmarsh():
    o = stripes()
    o += '<path d="M370 300 Q500 280 640 300 T860 290 L860 500 L370 500Z" fill="#3d6b4f" opacity=".7"/>'
    o += '<path d="M370 340 Q520 320 680 345 T860 330 L860 500 L370 500Z" fill="#2a4f3a"/>'
    for x in range(420, 820, 18):
        o += f'<path d="M{x} 420 Q{x+6} 360 {x-2} 310" stroke="#9be38f" stroke-width="3" fill="none"/>'
    o += '<ellipse cx="700" cy="390" rx="50" ry="12" fill="#4a7ea8" opacity=".7"/>'
    return o

def seagrass():
    o = water()
    o += '<ellipse cx="640" cy="455" rx="170" ry="22" fill="#c9a36a" opacity=".65"/>'
    for x in range(490, 800, 14):
        h = 55 + (x % 40)
        o += f'<path d="M{x} 448 Q{x-10} {448-h/2:.0f} {x+6} {448-h}" stroke="#2bb38a" stroke-width="3.5" fill="none"/>'
    o += '<text x="640" y="180" text-anchor="middle" font-family="Liberation Sans,Arial" font-weight="700" font-size="42" fill="#f2cf63">0.1%</text>'
    return o

def tubbataha():
    o = water()
    o += '<ellipse cx="600" cy="360" rx="90" ry="36" fill="#d8c48a"/>'
    o += '<ellipse cx="600" cy="360" rx="50" ry="18" fill="#1f7a8c"/>'
    o += '<ellipse cx="730" cy="400" rx="70" ry="28" fill="#d8c48a"/>'
    o += '<ellipse cx="730" cy="400" rx="38" ry="14" fill="#1f7a8c"/>'
    o += coral_branch(560, 430, 0.8) + coral_branch(760, 440, 0.7)
    return o

COVERS = [
    ('phytoplankton', phyto, '#0a2a4a', '#0d5c70', ['Phytoplankton:', 'Who Makes the Oxygen?'],
     'Fact-check ocean oxygen claims', 'with NOAA and NASA numbers', 'Made, or left over? Estimate, or fact?'),
    ('argo', argo, '#0a2a4a', '#0b5168', ['Argo Floats:', 'Reading the Ocean', 'With Robots'],
     'Read a temperature profile', 'and work out rates', 'How much should we trust the numbers?'),
    ('global-fishing-watch', gfw, '#0a2a4a', '#0d5c70', ['Global Fishing Watch:', 'What Does "75 Percent', 'Hidden" Mean?'],
     'Percents, ranges and ratios', 'from a real Nature study', 'Rewrite the headline so it says only what was found'),
    ('globe-program', globe, '#0a2a4a', '#0d5c70', ['The GLOBE Program:', 'Why Does NASA Want', 'Your Cloud Photos?'],
     'Percents, averages and pixel area', 'with GLOBE\'s real numbers', 'What can the ground see that a satellite misses?'),
    ('iss-water-recovery', iss, '#0a1f3a', '#0b4a66', ['ISS Water Recovery:', 'How Does the Station', 'Reach 98 Percent?'],
     'Percents and water budgets', 'with NASA\'s real numbers', 'Measured fact, or an expert\'s judgment?'),
    ('coral-restoration-foundation', crf, '#0a2a4a', '#0d5c70', ['Coral Restoration', 'Foundation: How Many', 'Planted Corals Survive?'],
     'Counts, percents and survival', 'with CRF and review numbers', 'Why can two survival rates both be true?'),
    ('mangroves', mangroves, '#0a2a4a', '#0d5c70', ['Mangroves: What Does', '"$65 Billion of Flood', 'Protection" Really Mean?'],
     'Percents, ratios and ranks', 'with NOAA and study numbers', 'What does a headline number measure?'),
    ('mote-marine-laboratory', mote, '#0a2a4a', '#0d5c70', ['Mote Marine Laboratory:', 'Clones, Spawning and', 'Reef Restoration'],
     'Clones, spawning and variety', 'with a classroom card model', 'Why restore with both methods?'),
    ('phoenix-islands', pipa, '#0a2a4a', '#0d5c70', ['Phoenix Islands:', 'Did Closing the Ocean', 'to Fishing Work?'],
     'Percents, areas and rates', 'from UNESCO, IUCN and tracking', 'Is the area still closed today?'),
    ('posidonia-meadows', posidonia, '#0a2a4a', '#0d5c70', ['Posidonia Meadows:', 'How Old Is a Seagrass,', 'and How Do We Know?'],
     'Rates, ratios and percents', 'from field and genetics papers', 'Fact, estimate, or prediction?'),
    ('rare-fish-forever', rare, '#0a2a4a', '#0d5c70', ['Rare Fish Forever:', 'Sharing the Sea', 'With a Reserve'],
     'Ratios and percents', 'from Rare program results', 'What can the numbers prove?'),
    ('salt-marshes', saltmarsh, '#0a2a4a', '#0d5c70', ['Salt Marshes: How Much', 'Can a Muddy Wetland', 'Really Protect?'],
     'Rates, ratios and percents', 'from NOAA and a flood study', 'Measurement, or model estimate?'),
    ('seagrass', seagrass, '#0a2a4a', '#0d5c70', ['Seagrass Meadows:', 'How Can 0.1 Percent', 'Matter So Much?'],
     'Ratios and repeated percents', 'with NOAA and study numbers', 'What does 7 percent a year add up to?'),
    ('tubbataha-reefs', tubbataha, '#0a2a4a', '#0d5c70', ['Tubbataha Reefs: Why Do', 'Two Trusted Sources Give', 'Two Different Sizes?'],
     'Units, ratios and percents', 'from UNESCO and IUCN figures', 'What if two sources disagree?'),
]

def page(name, art, c1, c2, title, sub1, sub2, small):
    big = ''.join(f'<div class="t{1 if len(title) < 3 else 2}">{x}</div>' for x in title)
    return f'''<html lang="en"><head><meta charset="utf-8"><style>
@font-face{{font-family:SPMont;font-weight:100 900;src:url("file://{os.getcwd()}/assets/fonts/og/Montserrat.ttf")}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:800px;height:600px;overflow:hidden;font-family:SPMont,sans-serif;background:linear-gradient(160deg,{c1},{c2});position:relative;color:#fff}}
svg{{position:absolute;left:0;top:0}}
.txt{{position:absolute;left:40px;top:30px;width:420px}}
.k{{color:#f2cf63;font-weight:800;font-size:17px;letter-spacing:.04em}}
.t1{{font-weight:800;font-size:42px;line-height:1.16;margin-top:6px}}
.t2{{font-weight:800;font-size:38px;line-height:1.16;margin-top:4px}}
.s1{{color:#f2cf63;font-weight:700;font-size:22px;margin-top:22px;line-height:1.3}}
.s2{{color:#dce8f0;font-weight:500;font-size:20px;line-height:1.35}}
.sm{{color:#dce8f0;font-weight:500;font-style:italic;font-size:16px;margin-top:18px}}
.foot{{position:absolute;left:0;right:0;bottom:0;height:100px;background:#07131f;border-top:4px solid #f2cf63;padding:16px 40px 0}}
.f1{{font-weight:800;font-size:21px}} .f2{{color:#cfdbe4;font-weight:500;font-size:16px;margin-top:6px}}
</style></head><body>
<svg width="800" height="500" viewBox="0 0 800 500"><defs><linearGradient id="fg" x1="0" x2="1"><stop offset=".53" stop-color="#fff" stop-opacity="0"/><stop offset=".68" stop-color="#fff"/></linearGradient><mask id="fade"><rect width="800" height="500" fill="url(#fg)"/></mask></defs><g mask="url(#fade)">{art()}</g></svg>
<div class="txt"><div class="k">{KICK}</div>{big}<div class="s1">{sub1}</div><div class="s2">{sub2}</div><div class="sm">{small}</div></div>
<div class="foot"><div class="f1">{FOOT1}</div><div class="f2">{FOOT2}</div></div></body></html>'''

async def main():
    from playwright.async_api import async_playwright
    os.makedirs('docs/tes/covers', exist_ok=True)
    async with async_playwright() as p:
        exe = '/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None
        b = await p.chromium.launch(executable_path=exe, args=['--no-sandbox'])
        pg = await b.new_page(viewport={'width': 800, 'height': 600})
        for c in COVERS:
            await pg.set_content(page(*c)); await pg.wait_for_timeout(300)
            out = f'docs/tes/covers/{c[0]}-tes-cover-800x600.png'
            await pg.screenshot(path=out); print('cover', out)
        await b.close()

if __name__ == '__main__':
    asyncio.run(main())
