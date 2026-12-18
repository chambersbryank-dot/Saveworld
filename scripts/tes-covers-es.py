#!/usr/bin/env python3
"""Dec 18, 2026: Spanish 800x600 listing covers for the Spanish teacher sheets (eduki Spain), in the house cover style.
Same drawings as scripts/tes-covers-ar.py (own artwork drawn in code), mirrored so the text sits on the left and the
drawing on the right, for left-to-right reading. No web addresses or QR codes on covers (rule E21).
Output: docs/tes/es/covers/<name>-tes-cover-800x600-es.png. Needs Python Playwright and Chrome.
Usage: python3 scripts/tes-covers-es.py"""
import asyncio, importlib.util, os
spec = importlib.util.spec_from_file_location('ar', os.path.join(os.path.dirname(__file__), 'tes-covers-ar.py'))
A = importlib.util.module_from_spec(spec); spec.loader.exec_module(A)

KICK = 'SAVING PLANETS&nbsp; | &nbsp;FICHA DOCENTE'
FOOT1 = '11-14 años (de 6.º de Primaria a 2.º de ESO) &nbsp;|&nbsp; clase de 60 minutos'
FOOT2 = 'Clave de respuestas &nbsp;|&nbsp; Word editable + PDF &nbsp;|&nbsp; Estándares incluidos'
COVERS = [
    ('sargassum-watch', A.sargassum, '#0a2a4a', '#0d5c70', ['Sargazo:', 'un cinturón de algas', 'seguido desde el espacio'],
     'Encuentra el sargazo en datos de satélite', 'y pon a prueba una afirmación', '¿Dato, juicio o aún por comprobar?', None),
    ('coral-reef-watch', A.coral, '#0a2a4a', '#0b5168', ['Blanqueamiento del coral', 'y alertas de calor', 'desde el satélite'],
     'Suma el estrés térmico del océano', 'y decide cuándo dar la alerta', 'El calor se acumula semana a semana', 'bar'),
    ('webb', A.webb, '#0a1230', '#132a55', ['Telescopio espacial', 'James Webb'],
     'Infrarrojo, asteroides', 'y luz del pasado', 'Cómo midió Webb el asteroide 2024 YR4<br>y ve miles de millones de años atrás', None),
    ('copernicus-marine', A.copernicus, '#0a2a4a', '#0d5c70', ['Copernicus Marine:', 'leer un pronóstico', 'del océano'],
     'Calcula tamaños de cuadrícula', 'y descargas medias', '¿Medido o calculado por un modelo?', None),
]
def page(name, art, c1, c2, title, sub1, sub2, small, extra):
    big = ''.join(f'<div class="t{1 if len(title) < 3 else 2}">{x}</div>' for x in title)
    bar = '<div class="bar"></div>' if extra == 'bar' else ''
    return f'''<html lang="es"><head><meta charset="utf-8"><style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:800px;height:600px;overflow:hidden;font-family:'Liberation Sans',Arial,sans-serif;background:linear-gradient(160deg,{c1},{c2});position:relative;color:#fff}}
svg{{position:absolute;left:0;top:0}}
.txt{{position:absolute;left:40px;top:28px;width:440px}}
.k{{color:#f2cf63;font-weight:700;font-size:16px;letter-spacing:.03em}}
.t1{{font-weight:700;font-size:40px;line-height:1.16;margin-top:6px}}
.t2{{font-weight:700;font-size:34px;line-height:1.18;margin-top:4px}}
.s1{{color:#f2cf63;font-weight:700;font-size:21px;margin-top:20px;line-height:1.3}}
.s2{{color:#dce8f0;font-size:19px;line-height:1.35}}
.sm{{color:#dce8f0;font-style:italic;font-size:15px;margin-top:16px;line-height:1.4}}
.bar{{width:330px;height:16px;margin-top:8px;border:1px solid #dce8f0;background:linear-gradient(to right,#2c55c9,#2bb3a5,#f1d23b,#e5552f,#b11d2a)}}
.foot{{position:absolute;left:0;right:0;bottom:0;height:100px;background:#07131f;border-top:4px solid #f2cf63;padding:16px 40px 0}}
.f1{{font-weight:700;font-size:19px}} .f2{{color:#cfdbe4;font-size:15px;margin-top:6px}}
</style></head><body>
<svg width="800" height="500" viewBox="0 0 800 500"><defs>
<radialGradient id="glow"><stop offset="0" stop-color="#a0524a" stop-opacity=".55"/><stop offset="1" stop-color="#a0524a" stop-opacity="0"/></radialGradient>
<radialGradient id="ast"><stop offset="0" stop-color="#c46a2c"/><stop offset=".8" stop-color="#8a3a12"/><stop offset="1" stop-color="#5a240a"/></radialGradient>
</defs><g transform="translate(800,0) scale(-1,1)">{art()}</g></svg>
<div class="txt"><div class="k">{KICK}</div>{big}<div class="s1">{sub1}</div><div class="s2">{sub2}</div><div class="sm">{small}</div>{bar}</div>
<div class="foot"><div class="f1">{FOOT1}</div><div class="f2">{FOOT2}</div></div></body></html>'''
async def main():
    from playwright.async_api import async_playwright
    os.makedirs('docs/tes/es/covers', exist_ok=True)
    async with async_playwright() as p:
        exe = '/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None
        b = await p.chromium.launch(executable_path=exe, args=['--no-sandbox'])
        pg = await b.new_page(viewport={'width': 800, 'height': 600})
        for c in COVERS:
            await pg.set_content(page(*c)); await pg.wait_for_timeout(200)
            out = f'docs/tes/es/covers/{c[0]}-tes-cover-800x600-es.png'
            await pg.screenshot(path=out); print('cover', out)
        await b.close()
if __name__ == '__main__':
    asyncio.run(main())
