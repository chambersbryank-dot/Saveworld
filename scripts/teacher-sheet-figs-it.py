#!/usr/bin/env python3
"""Dec 18, 2026: Italian versions of the labelled teacher-sheet figures, for the Italian editions (eduki;
scripts/teacher-sheet-v2-pdf.py --it). Same drawings, sizes and numbers as scripts/teacher-sheet-figs-ar.py, with the
labels in Italian (decimal comma) and read left to right; output in assets/teacher-sheets/img/<Page>/it/.
Needs Matplotlib, Python Playwright and Chrome. Use --argo-only to rebuild only the Argo pair. Usage: python3 scripts/teacher-sheet-figs-it.py"""
import argparse, asyncio, math, os, subprocess, sys
from pathlib import Path
IMG = 'assets/teacher-sheets/img/'
FONT = "font-family:'DejaVu Sans','Noto Naskh Arabic',sans-serif"
AR = "font-family:'Noto Naskh Arabic','DejaVu Sans',serif"
NAVY = '#0b2d4a'

def t(x, y, s, size=16, anchor='middle', weight=400, fill='#111', ar=True, italic=False):
    ar = False   # Italian: every label reads left to right
    st = (AR if ar else FONT) + f';font-size:{size}px;font-weight:{weight}' + (';font-style:italic' if italic else '')
    d = ' direction="rtl"' if ar else ''
    if ar: anchor = {'start': 'end', 'end': 'start'}.get(anchor, anchor)   # in right-to-left text, SVG start/end swap sides
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}"{d} fill="{fill}" style="{st}">{s}</text>'

def pixels():  # 1600 x 740
    W, H = 800, 370
    vals = list(zip('ABCDEFGHIJ', [2, 3, 2, 9, 12, 11, 3, 2, 8, 2]))
    col = {2: '#a9d2ea', 3: '#8fc1de', 8: '#8e8440', 9: '#7a6a2e', 11: '#5d4d1c', 12: '#4a3c14'}
    o = [t(780, 30, 'Immagine satellitare di esercizio: 10 pixel (valori inventati)', 17, 'end', 700)]
    for i, (L, v) in enumerate(vals):
        x = 22 + (i % 5) * 116; y = 50 + (i // 5) * 96
        fg = '#ffffff' if v >= 8 else '#0b3d5c'
        o.append(f'<rect x="{x}" y="{y}" width="110" height="90" fill="{col[v]}" stroke="#0b3d5c" stroke-width="1.5"/>')
        o.append(t(x + 55, y + 38, L, 22, weight=700, fill=fg, ar=False) + t(x + 55, y + 70, str(v), 17, fill=fg, ar=False))
    o.append('<defs><linearGradient id="g"><stop offset="0" stop-color="#e6f2fa"/><stop offset=".3" stop-color="#8fc1de"/>'
             '<stop offset=".55" stop-color="#b9b06a"/><stop offset=".8" stop-color="#7a6a2e"/><stop offset="1" stop-color="#3f3311"/></linearGradient></defs>')
    o.append(f'<rect x="22" y="262" width="574" height="22" fill="url(#g)" stroke="#0b3d5c"/>')
    o.append(t(22, 302, '0', 12, ar=False) + t(596, 302, '12', 12, ar=False))
    o.append(t(785, 262, 'Riflettanza nel', 13, 'end') + t(785, 280, 'vicino infrarosso', 13, 'end') + t(785, 298, '(unità di esercizio)', 13, 'end'))
    return W, H, ''.join(o)

def hotspot():  # 1600 x 720
    W, H = 800, 360
    v = [0, .5, 1, 1.5, 2, 2, 1.5, .8, 1, 0, 0, 0]
    x0, x1, y0, y1 = 70, 785, 300, 40            # plot box; y 0..2.5
    sy = lambda val: y0 - (y0 - y1) * val / 2.5
    bw = (x1 - x0) / 12
    o = [t(70, 24, 'Barriera di esercizio: HotSpot settimanale (valori inventati)', 16, 'start', 700)]
    o.append(f'<line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y0}" stroke="#222"/><line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y1}" stroke="#222"/>')
    for k in range(6):
        val = k * .5; y = sy(val)
        o.append(f'<line x1="{x0-5}" y1="{y}" x2="{x0}" y2="{y}" stroke="#222"/>' + t(x0 - 9, y + 4, f'{val:.1f}'.replace('.', ','), 12, 'end', ar=False))
    for i, val in enumerate(v):
        cx = x0 + bw * (i + .5)
        if val: o.append(f'<rect x="{cx-bw*.35}" y="{sy(val)}" width="{bw*.7}" height="{y0-sy(val)}" fill="#a0c3dd" stroke="#0b2d4a" stroke-width="1.3"/>')
        o.append(t(cx, sy(val) - 6, (f'{val:.1f}'.replace('.', ',') if val else '0'), 11, ar=False))
        o.append(f'<line x1="{cx}" y1="{y0}" x2="{cx}" y2="{y0+5}" stroke="#222"/>' + t(cx, y0 + 19, str(i + 1), 12, ar=False))
    o.append(f'<line x1="{x0}" y1="{sy(1)}" x2="{x1}" y2="{sy(1)}" stroke="#c0282d" stroke-width="2" stroke-dasharray="8 5"/>')
    o.append(t(x1, sy(1) - 7, 'linea di 1 °C', 13, 'end', 700, '#c0282d'))
    o.append(t((x0 + x1) / 2, y0 + 44, 'Settimana', 14))
    o.append(f'<g transform="translate(22,{(y0+y1)/2}) rotate(-90)">' + t(0, 0, 'HotSpot (°C)', 14) + '</g>')
    return W, H, ''.join(o)

def grid(x, y, n, cell, fill, stroke):
    return ''.join(f'<rect x="{x+c*cell}" y="{y+r*cell}" width="{cell}" height="{cell}" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>' for r in range(n) for c in range(n))

def brightbig():  # 1156 x 502
    W, H = 578, 251
    o = [t(289, 22, 'Solo un modello: numeri inventati. Ogni quadrato riceve 10 unità di luce solare.', 14, italic=False)]
    o.append(t(470, 80, 'Roccia A', 15, weight=700) + grid(442, 90, 2, 28, '#ffffff', '#222'))
    o.append(t(470, 172, 'Chiara: 4 quadrati', 13) + t(470, 189, 'ogni quadrato riflette 4 unità', 13) + t(470, 206, 'ed emette 6 unità di calore', 13))
    o.append(t(180, 60, 'Roccia B', 15, weight=700) + grid(124, 70, 4, 28, '#555555', '#222'))
    o.append(t(180, 202, 'Scura: 16 quadrati', 13) + t(180, 219, 'ogni quadrato riflette 1 unità', 13) + t(180, 236, 'ed emette 9 unità di calore', 13))
    return W, H, ''.join(o)

def mirrors():  # 830 x 502
    W, H = 415, 251
    o = [t(207, 20, 'Stessa scala. Il centro dello specchio di Webb è vuoto.', 13)]
    s = 15.2                                     # hexagon circumradius; Webb about 6.6 m = 10 s across
    cx, cy = 300, 118
    def hexagon(x, y):
        pts = ' '.join(f'{x+s*math.cos(math.radians(60*k+30)):.1f},{y+s*math.sin(math.radians(60*k+30)):.1f}' for k in range(6))
        return f'<polygon points="{pts}" fill="#e8c26a" stroke="#222" stroke-width="1"/>'
    cells = [(q, r) for q in range(-2, 3) for r in range(-2, 3) if abs(q + r) <= 2 and (q, r) != (0, 0)]
    for q, r in cells:
        x = cx + s * math.sqrt(3) * (q + r / 2); y = cy + s * 1.5 * r
        o.append(hexagon(x, y))
    half = s * math.sqrt(3) * 2.5
    o.append(f'<line x1="{cx-half:.1f}" y1="210" x2="{cx+half:.1f}" y2="210" stroke="#222" stroke-width="1.5"/>')
    o.append(t(cx, 232, 'Webb: circa 6,6 m, 18 segmenti', 13))
    r_h = half * 2.4 / 6.6
    o.append(f'<circle cx="90" cy="{cy}" r="{r_h:.1f}" fill="#bbbbbb" stroke="#222" stroke-width="1.5"/>')
    o.append(f'<line x1="{90-r_h:.1f}" y1="210" x2="{90+r_h:.1f}" y2="210" stroke="#222" stroke-width="1.5"/>')
    o.append(t(90, 232, 'Hubble: 2,4 m', 13))
    return W, H, ''.join(o)

def tape(answer):  # 1187 x 410
    W, H = 593.5, 205
    x0, x1, y = 32, 560, 48 if not answer else 68
    sx = lambda m: x0 + (x1 - x0) * m / 13.8
    o = []
    if not answer: o.append(t(296, 18, 'Segna ogni oggetto nel punto in cui la sua luce è partita.', 13))
    o.append(f'<rect x="{x0}" y="{y}" width="{x1-x0}" height="13" fill="#fff" stroke="#111" stroke-width="1.6"/>')
    for m in list(range(14)) + [13.8]:
        o.append(f'<line x1="{sx(m):.1f}" y1="{y}" x2="{sx(m):.1f}" y2="{y+13}" stroke="#111" stroke-width=".8"/>')
        o.append(t(sx(m) + (4 if m == 13.8 else 0), y + 27, f'{m:g}'.replace('.', ','), 9.5, ar=False))
    o.append(t(296, y + 44, 'Metri dall’estremità «oggi» (1 metro = 1 miliardo di anni)', 11.5))
    o.append(t(x0 - 8, y + 64, 'Oggi', 12, 'start', 700) + t(x1 + 12, y + 64, 'Big Bang', 12, 'end', 700))
    if answer:
        for m, lines, lx in ((0.29, ['Quintetto di Stephan', '0,29 m'], 52), (4.6, ['Ammasso SMACS 0723', 'e nascita del Sistema solare', '4,6 m'], 245), (13.5, ['MoM-z14', '13,5 m'], 535)):
            o.append(f'<rect x="{sx(m)-3.5:.1f}" y="{y+3}" width="7" height="7" transform="rotate(45 {sx(m):.1f} {y+6.5})" fill="{NAVY}"/>')
            top = y - 8 - 11 * len(lines)
            for k, ln in enumerate(lines): o.append(t(lx, top + 11 * k - 6 + (8 if len(lines) == 2 else 0), ln, 9.5))
            o.append(f'<line x1="{lx}" y1="{y-12}" x2="{sx(m):.1f}" y2="{y-1}" stroke="{NAVY}" stroke-width="1"/>')
        o.append(t(296, y + 90, 'Southern Ring, Pilastri della Creazione e Cosmic Cliffs sono tutti a meno di 0,01 millimetri da «oggi».', 10.5))
    return W, H, ''.join(o)

FIGS = [('Sargassum_Watch', 'fig-pixels.png', pixels), ('Coral_Reef_Watch', 'fig-hotspot-weeks.png', hotspot),
        ('Webb_2024_YR4', 'fig-brightbig.png', brightbig), ('Webb_2024_YR4', 'fig-mirrors.png', mirrors),
        ('Webb_2024_YR4', 'fig-tape-blank.png', lambda: tape(False)), ('Webb_2024_YR4', 'fig-tape-answer.png', lambda: tape(True))]

async def main():
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        exe = '/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None
        b = await p.chromium.launch(executable_path=exe, args=['--no-sandbox'])
        pg = await b.new_page(device_scale_factor=2)
        for page, name, fn in FIGS:
            W, H, body = fn()
            await pg.set_viewport_size({'width': math.ceil(W), 'height': math.ceil(H)})
            await pg.set_content(f'<html><body style="margin:0;background:#fff"><svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{body}</svg></body></html>')
            await pg.wait_for_timeout(150)
            out = f'{IMG}{page}/it/{name}'; os.makedirs(os.path.dirname(out), exist_ok=True)
            await pg.screenshot(path=out, clip={'x': 0, 'y': 0, 'width': W, 'height': H})
            print('fig', out)
        await b.close()

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--argo-only', action='store_true', help='Rebuild only the two localized Argo graphs.')
    args = parser.parse_args()
    if not args.argo_only:
        asyncio.run(main())
    # Share the original axes and temperature/depth data with the English sheet.
    argo = Path(__file__).with_name('teacher-sheet-figs-argo.py')
    subprocess.run([sys.executable, str(argo), '--lang', 'it'], check=True)

