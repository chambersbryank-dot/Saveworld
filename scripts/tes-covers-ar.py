#!/usr/bin/env python3
"""Dec 16, 2026: Arabic-titled 800x600 listing covers for the Arabic teacher sheets (Jordan Teachers Library),
in the style of the English Tes covers on R2 (media.savingplanets.com/assets/covers/listings/*-tes-cover-800x600.png):
navy-to-teal background, yellow kicker, white bold title, yellow subtitle, dark footer band with a yellow rule.
The layout is mirrored for right-to-left reading: text on the right, the drawing on the left. No web addresses on covers (rule E21).
Output: docs/tes/ar/covers/<name>-tes-cover-800x600-ar.png, uploaded by .github/r2-jobs/2026-12-16-ar-tes-covers.txt.
Needs Python Playwright, Chrome and Noto Naskh Arabic installed for Chrome (see scripts/teacher-sheet-figs-ar.py).
Usage: python3 scripts/tes-covers-ar.py"""
import asyncio, math, os, random

KICK = '<span class="lat">SAVING PLANETS</span>&nbsp; | &nbsp;ورقة المعلّم'
FOOT1 = 'الصفوف <span class="lat" dir="ltr">6-8</span> (الأعمار <span class="lat" dir="ltr">11-14</span>) &nbsp;|&nbsp; درس مدته 60 دقيقة'
FOOT2 = 'مفتاح الإجابات &nbsp;|&nbsp; ملف <span class="lat">Word</span> قابل للتعديل + <span class="lat">PDF</span> &nbsp;|&nbsp; المعايير مرفقة'

def satellite(x, y, beam_to=None):
    o = ''.join(f'<rect x="{x+i*26}" y="{y}" width="22" height="20" fill="#2f5fa8" stroke="#8fb4e8" stroke-width="1"/>' for i in (0, 1, 2))
    o += f'<rect x="{x+80}" y="{y+2}" width="26" height="18" fill="#e9eef5"/>'
    o += ''.join(f'<rect x="{x+112+i*26}" y="{y}" width="22" height="20" fill="#2f5fa8" stroke="#8fb4e8" stroke-width="1"/>' for i in (0, 1, 2))
    o += f'<rect x="{x+92}" y="{y+20}" width="3" height="12" fill="#e9eef5"/>'
    if beam_to:
        (a, b), (c, d) = beam_to
        o = f'<polygon points="{x+93},{y+32} {a},{b} {c},{d}" fill="#9fd3c7" opacity=".28"/>' + o
    return o

def stripes():
    return ''.join(f'<polygon points="{x},0 {x+70},0 {x-120},500 {x-190},500" fill="#ffffff" opacity=".035"/>' for x in (180, 330, 480, 640, 800))

def sargassum():
    random.seed(4)
    o = stripes() + satellite(60, 80, ((30, 370), (300, 370)))
    for _ in range(140):
        cx = random.uniform(10, 280); cy = 345 + (cx - 10) * -0.25 + random.gauss(0, 22)
        o += f'<ellipse cx="{cx:.0f}" cy="{cy:.0f}" rx="{random.uniform(4,9):.1f}" ry="{random.uniform(3,6):.1f}" fill="{random.choice(["#8a7330","#a68a3c","#6d5a22","#b89b4a"])}"/>'
    cols = ['#9cc9e2', '#9cc9e2', '#9cc9e2', '#7a6a2e', '#7a6a2e', '#7a6a2e', '#9cc9e2', '#9cc9e2', '#7a6a2e', '#9cc9e2']
    o += ''.join(f'<rect x="{20+i*36}" y="396" width="34" height="34" fill="{c}" stroke="#e4f1f8" stroke-width="1"/>' for i, c in enumerate(cols))
    return o

def coral():
    o = stripes() + satellite(60, 80, ((60, 430), (260, 430)))
    def tree(x, base, h, col):
        s = f'<path d="M{x} {base} L{x} {base-h}" stroke="{col}" stroke-width="12"/>'
        for k in range(5):
            yy = base - h * (0.35 + 0.13 * k); dx = (24 + 8 * k) * (1 if k % 2 else -1)
            s += f'<path d="M{x} {yy} Q{x+dx*.5} {yy-20} {x+dx} {yy-44}" stroke="{col}" stroke-width="7" fill="none" stroke-linecap="round"/>'
            s += f'<circle cx="{x+dx}" cy="{yy-46}" r="7" fill="{col}"/>'
        return s
    for x, h, c in ((60, 150, '#e8714b'), (140, 175, '#f0a07c'), (215, 140, '#f4c7a8'), (290, 165, '#f6e6d4'), (345, 120, '#f3d7c0')):
        o += tree(x, 470, h, c)
    o += '<path d="M0 468 Q200 452 400 466 L400 500 L0 500Z" fill="#0b1f33"/>'
    return o

def webb():
    random.seed(7)
    o = ''.join(f'<circle cx="{random.uniform(0,800):.0f}" cy="{random.uniform(0,500):.0f}" r="{random.choice([.7,1,1.3,1.8])}" fill="#fff" opacity="{random.uniform(.35,1):.2f}"/>' for _ in range(140))
    o += '<circle cx="190" cy="240" r="190" fill="url(#glow)"/>'
    s = 30
    for q in range(-2, 3):
        for r in range(-2, 3):
            if abs(q + r) > 2 or (q, r) == (0, 0): continue
            x = 190 + s * math.sqrt(3) * (q + r / 2); y = 240 + s * 1.5 * r
            pts = ' '.join(f'{x+(s-2)*math.cos(math.radians(60*k+30)):.1f},{y+(s-2)*math.sin(math.radians(60*k+30)):.1f}' for k in range(6))
            ipts = ' '.join(f'{x+12*math.cos(math.radians(60*k+30)):.1f},{y+12*math.sin(math.radians(60*k+30)):.1f}' for k in range(6))
            o += f'<polygon points="{pts}" fill="#d6a83c" stroke="#8a6a20" stroke-width="2"/><polygon points="{ipts}" fill="#ecc976" opacity=".8"/>'
    o += '<circle cx="62" cy="70" r="40" fill="url(#ast)"/><ellipse cx="62" cy="72" rx="11" ry="8" fill="#7d6a5d"/>'
    return o

def copernicus():
    o = stripes() + satellite(40, 80, ((10, 330), (250, 330)))
    o += ''.join(f'<line x1="20" y1="{352+k*26}" x2="380" y2="{352+k*26}" stroke="#a7c6d6" stroke-width="1"/>' for k in range(6))
    o += ''.join(f'<line x1="{20+k*36}" y1="352" x2="{20+k*36}" y2="482" stroke="#a7c6d6" stroke-width="1"/>' for k in range(11))
    for cx, cy in ((56, 352), (92, 378), (92, 404), (56, 404), (128, 404), (92, 430)):
        o += f'<rect x="{cx}" y="{cy}" width="36" height="26" fill="#a38a4c" opacity=".7"/>'
    o += '<rect x="322" y="322" width="24" height="12" fill="#e9eef5"/><line x1="334" y1="334" x2="334" y2="470" stroke="#e9eef5" stroke-width="2"/>'
    o += ''.join(f'<circle cx="334" cy="{y}" r="6" fill="#6fd6b3" stroke="#e9eef5"/>' for y in (342, 368, 394, 420, 452))
    return o

COVERS = [
    ('sargassum-watch', sargassum, '#0a2a4a', '#0d5c70', ['السرجس:', 'حزام من الأعشاب البحرية', 'نتتبّعه من الفضاء'],
     'اكتشف السرجس في بيانات الأقمار الصناعية', 'واختبر ادعاءً عن النمو', 'حقيقة، أم حكم، أم ما زال قيد الاختبار؟', None),
    ('coral-reef-watch', coral, '#0a2a4a', '#0b5168', ['ابيضاض المرجان', 'وإنذارات الحرارة', 'من الأقمار الصناعية'],
     'اجمع الإجهاد الحراري في المحيط', 'وقرّر متى تحتاج الشعاب إلى إنذار', 'الإجهاد الحراري يتراكم أسبوعًا بعد أسبوع', 'bar'),
    ('webb', webb, '#0a1230', '#132a55', ['تلسكوب جيمس ويب', 'الفضائي'],
     'الأشعة تحت الحمراء والكويكبات', 'والنظر إلى الماضي', 'كيف قاس <span class="lat">Webb</span> الكويكب <span class="lat" dir="ltr">2024 YR4</span><br>ويرى مليارات السنين في الماضي', None),
    ('copernicus-marine', copernicus, '#0a2a4a', '#0d5c70', ['خدمة كوبرنيكوس البحرية', 'اقرأ توقّعات المحيط'],
     'احسب أحجام الشبكة', 'ومتوسط التنزيلات', 'مَقيس، أم محسوب بنموذج؟', None),
]

def page(name, art, c1, c2, title, sub1, sub2, small, extra):
    big = ''.join(f'<div class="t{1 if i < 2 or len(title) < 3 else 2}">{x}</div>' for i, x in enumerate(title))
    bar = '<div class="bar"></div>' if extra == 'bar' else ''
    return f'''<html dir="rtl" lang="ar"><head><meta charset="utf-8"><style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:800px;height:600px;overflow:hidden;font-family:'Noto Naskh Arabic',serif;background:linear-gradient(160deg,{c1},{c2});position:relative;color:#fff}}
.lat{{font-family:'Liberation Sans',Arial,sans-serif;unicode-bidi:isolate}}
svg{{position:absolute;left:0;top:0}}
.txt{{position:absolute;right:40px;top:22px;width:470px}}
.k{{color:#f2cf63;font-weight:700;font-size:19px}}
.t1{{font-weight:700;font-size:46px;line-height:1.28;margin-top:2px}}
.t2{{font-weight:700;font-size:37px;line-height:1.3}}
.s1{{color:#f2cf63;font-weight:700;font-size:23px;margin-top:16px;line-height:1.35}}
.s2{{color:#dce8f0;font-size:21px;line-height:1.4}}
.sm{{color:#dce8f0;font-size:16px;margin-top:18px;line-height:1.45}}
.bar{{width:330px;height:16px;margin-top:6px;border:1px solid #dce8f0;background:linear-gradient(to right,#2c55c9,#2bb3a5,#f1d23b,#e5552f,#b11d2a)}}
.foot{{position:absolute;left:0;right:0;bottom:0;height:100px;background:#07131f;border-top:4px solid #f2cf63;padding:12px 40px 0}}
.f1{{font-weight:700;font-size:22px}} .f2{{color:#cfdbe4;font-size:17px;margin-top:2px}}
</style></head><body>
<svg width="800" height="500" viewBox="0 0 800 500"><defs>
<radialGradient id="glow"><stop offset="0" stop-color="#a0524a" stop-opacity=".55"/><stop offset="1" stop-color="#a0524a" stop-opacity="0"/></radialGradient>
<radialGradient id="ast"><stop offset="0" stop-color="#c46a2c"/><stop offset=".8" stop-color="#8a3a12"/><stop offset="1" stop-color="#5a240a"/></radialGradient>
</defs>{art()}</svg>
<div class="txt"><div class="k">{KICK}</div>{big}<div class="s1">{sub1}</div><div class="s2">{sub2}</div><div class="sm">{small}</div>{bar}</div>
<div class="foot"><div class="f1">{FOOT1}</div><div class="f2">{FOOT2}</div></div></body></html>'''

async def main():
    from playwright.async_api import async_playwright
    os.makedirs('docs/tes/ar/covers', exist_ok=True)
    async with async_playwright() as p:
        exe = '/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None
        b = await p.chromium.launch(executable_path=exe, args=['--no-sandbox'])
        pg = await b.new_page(viewport={'width': 800, 'height': 600})
        for c in COVERS:
            await pg.set_content(page(*c)); await pg.wait_for_timeout(200)
            out = f'docs/tes/ar/covers/{c[0]}-tes-cover-800x600-ar.png'
            await pg.screenshot(path=out); print('cover', out)
        await b.close()

if __name__ == '__main__':
    asyncio.run(main())
