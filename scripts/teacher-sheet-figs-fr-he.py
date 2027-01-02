#!/usr/bin/env python3
"""Jan 1, 2027: French and Hebrew versions of the labelled teacher-sheet figures, for the French and
Hebrew Tes editions (scripts/teacher-sheet-v2-pdf.py --fr / --he). Same drawings, sizes and numbers as
the English PNGs in assets/teacher-sheets/img/<Page>/ and as scripts/teacher-sheet-figs-ar.py, with the
labels translated; output in assets/teacher-sheets/img/<Page>/fr/ and .../he/.
Chart axes keep 0 on the left in Hebrew too, as in the Arabic figures.
Needs Python Playwright, Chrome and the Noto Sans Hebrew font installed for Chrome
(copy assets/fonts/noto-sans-hebrew/*.ttf to ~/.local/share/fonts and run fc-cache).
Usage: python3 scripts/teacher-sheet-figs-fr-he.py [Page ...]"""
import asyncio, math, os, sys
IMG = 'assets/teacher-sheets/img/'
LATIN = "font-family:'DejaVu Sans',sans-serif"
HEB = "font-family:'Noto Sans Hebrew','DejaVu Sans',sans-serif"

def t(x, y, s, size=16, anchor='middle', weight=400, fill='#111', rtl=False):
    st = (HEB if rtl else LATIN) + f';font-size:{size}px;font-weight:{weight}'
    d = ' direction="rtl"' if rtl else ''
    if rtl: anchor = {'start': 'end', 'end': 'start'}.get(anchor, anchor)   # in right-to-left text, SVG start/end swap sides
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}"{d} fill="{fill}" style="{st}">{s}</text>'

TXT = {
 'hotspot': {
  'fr': {'title': 'Récif d’exercice : HotSpot hebdomadaire (valeurs inventées)', 'line': 'Seuil de 1 °C', 'x': 'Semaine', 'y': 'HotSpot (°C)', 'dec': ','},
  'he': {'title': 'שונית לתרגול: HotSpot שבועי (ערכים מומצאים)', 'line': 'קו \u20661 °C\u2069', 'x': 'שבוע', 'y': 'HotSpot (°C)', 'dec': '.'},
 },
}

def hotspot(lang):  # 1600 x 720, same geometry as the English and Arabic figure
    L = TXT['hotspot'][lang]; rtl = lang == 'he'
    num = lambda s: s.replace('.', L['dec'])
    W, H = 800, 360
    v = [0, .5, 1, 1.5, 2, 2, 1.5, .8, 1, 0, 0, 0]
    x0, x1, y0, y1 = 70, 785, 300, 40            # plot box; y 0..2.5
    sy = lambda val: y0 - (y0 - y1) * val / 2.5
    bw = (x1 - x0) / 12
    # Hebrew text sits at the right edge; t() swaps start and end for right-to-left text, so 'end' here means "starts at x1"
    o = [t(x1, 24, L['title'], 16, 'end', 700, rtl=True) if rtl else t(70, 24, L['title'], 16, 'start', 700)]
    o.append(f'<line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y0}" stroke="#222"/><line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y1}" stroke="#222"/>')
    for k in range(6):
        val = k * .5; y = sy(val)
        o.append(f'<line x1="{x0-5}" y1="{y}" x2="{x0}" y2="{y}" stroke="#222"/>' + t(x0 - 9, y + 4, num(f'{val:.1f}'), 12, 'end'))
    for i, val in enumerate(v):
        cx = x0 + bw * (i + .5)
        if val: o.append(f'<rect x="{cx-bw*.35}" y="{sy(val)}" width="{bw*.7}" height="{y0-sy(val)}" fill="#a0c3dd" stroke="#0b2d4a" stroke-width="1.3"/>')
        o.append(t(cx, sy(val) - 6, num(f'{val:g}'), 11))
        o.append(f'<line x1="{cx}" y1="{y0}" x2="{cx}" y2="{y0+5}" stroke="#222"/>' + t(cx, y0 + 19, str(i + 1), 12))
    o.append(f'<line x1="{x0}" y1="{sy(1)}" x2="{x1}" y2="{sy(1)}" stroke="#c0282d" stroke-width="2" stroke-dasharray="8 5"/>')
    o.append(t(x1, sy(1) - 7, L['line'], 13, 'end', 700, '#c0282d', rtl=rtl))
    o.append(t((x0 + x1) / 2, y0 + 44, L['x'], 14, rtl=rtl))
    o.append(f'<g transform="translate(22,{(y0+y1)/2}) rotate(-90)">' + t(0, 0, L['y'], 14) + '</g>')
    return W, H, ''.join(o)

FIGS = [('Coral_Reef_Watch', 'fig-hotspot-weeks.png', hotspot)]

async def main(pages):
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        exe = '/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None
        b = await p.chromium.launch(executable_path=exe, args=['--no-sandbox'])
        pg = await b.new_page(device_scale_factor=2)
        for page, name, fn in FIGS:
            if pages and page not in pages: continue
            for lang in ('fr', 'he'):
                W, H, body = fn(lang)
                await pg.set_viewport_size({'width': math.ceil(W), 'height': math.ceil(H)})
                await pg.set_content(f'<html><body style="margin:0;background:#fff"><svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{body}</svg></body></html>')
                await pg.wait_for_timeout(150)
                out = f'{IMG}{page}/{lang}/{name}'; os.makedirs(os.path.dirname(out), exist_ok=True)
                await pg.screenshot(path=out, clip={'x': 0, 'y': 0, 'width': W, 'height': H})
                print('fig', out)
        await b.close()

if __name__ == '__main__':
    asyncio.run(main(sys.argv[1:]))
