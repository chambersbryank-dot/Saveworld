#!/usr/bin/env python3
"""Build the downloadable teacher PDF for each v2 teacher sheet (Dec 6, 2026), from the same data file as the
website block: data/teacher-sheets/en/<Page>.json -> assets/teacher-sheets/<Page>-teacher-sheet.pdf.
Run this first, then scripts/teacher-sheet-v2.py (which links the PDF only if it exists).
Needs Python Playwright and Chrome (or Playwright's Chromium). Usage: python3 scripts/teacher-sheet-v2-pdf.py [Page.html ...]"""
import importlib.util, json, os, sys, glob, asyncio, html, tempfile
spec = importlib.util.spec_from_file_location('tsv2', os.path.join(os.path.dirname(__file__), 'teacher-sheet-v2.py'))
T = importlib.util.module_from_spec(spec); spec.loader.exec_module(T)
IMG_BASE = 'file://' + os.getcwd() + '/'
CSS = """
@page{size:Letter;margin:16mm 15mm 18mm}
body{font-family:"Helvetica Neue",Arial,sans-serif;font-size:10.5pt;line-height:1.42;color:#111}
.brand{font-size:9pt;font-weight:700;letter-spacing:.06em;color:#14532d;text-transform:uppercase;margin:0}
h1{font-size:20pt;margin:.2em 0 .3em;color:#0b2545}
h3{font-size:13pt;color:#0b2545;margin:1.1em 0 .35em;border-bottom:1.5px solid #0b2545;padding-bottom:2px;break-after:avoid}
h4{font-size:11pt;margin:.8em 0 .2em;color:#1f2937;break-after:avoid}
p{margin:.3em 0 .5em} ul,ol{margin:.2em 0 .6em;padding-left:1.4em} li{margin:.15em 0}
table{border-collapse:collapse;width:100%;margin:.4em 0 .8em;font-size:9.5pt;break-inside:auto}
th,td{border:1px solid #6b7280;padding:4px 6px;vertical-align:top;text-align:left}
thead th{background:#e5e7eb} tbody th{font-weight:600;background:#f9fafb} tr{break-inside:avoid}
.ts-kicker,.ts-title{display:none}
.ts-lead{font-size:11.5pt}
.ts-made,.ts-review{border:1.5px solid #14532d;border-radius:6px;padding:4px 10px;margin:.6em 0;break-inside:avoid}
.ts-made h3,.ts-review h3{border:0;margin-top:.3em;color:#14532d}
.ts-key,.ts-student,.ts-cards{break-before:page;page-break-before:always}
.ts-student>h3,.ts-cards>h3{font-size:16pt;margin-top:0}
.ts-fig img,.ts-card img{max-width:100%;height:auto}.ts-card img{max-width:70%}.ts-fig,.ts-card{break-inside:avoid;margin:.4em 0}
.ts-credit{font-size:8.5pt;color:#374151}.ts-qr{width:24mm;height:24mm}.ts-qrcell{width:30mm;text-align:center}
.ts-write td{height:16mm}.ts-namedate{margin:.2em 0 .8em;color:#374151}.ts-lines p{border-bottom:1px solid #9ca3af;margin:.9em 0}
.ts-teachit td{break-inside:avoid}
.ts-key>h3{font-size:16pt;margin-top:0;border-bottom:2px solid #0b2545;padding-bottom:3px;break-after:avoid}
a{color:#0b2545} .ts-ref{text-decoration:none;color:inherit}
.ts-sources li{word-break:break-word}
.lic{font-size:9pt;color:#374151;margin-top:1.2em;border-top:1px solid #9ca3af;padding-top:4px}
"""
def doc(page, d):
    body = T.render(d, f'<p class="brand">Saving Planets &middot; Teacher sheet</p><h1>{T.E(d["title"])}</h1>', '', '', None, 'https://www.savingplanets.com/', page=page, img_base=IMG_BASE, pdf_mode=True)
    url = 'https://www.savingplanets.com/' + page
    lic = ('<p class="lic">Original text: &copy; Saving Planets, licensed CC BY-NC-SA 4.0 (https://creativecommons.org/licenses/by-nc-sa/4.0/), '
           'the same license as the savingplanets.com website. Facts belong to their sources and are credited above. No third-party images are used. '
           f'Online version: {T.E(url)}?sheet=1</p>')
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{T.E(d["title"])} | Saving Planets teacher sheet</title>'
            f'<meta name="author" content="Saving Planets"><style>{CSS}</style></head><body>{body}{lic}</body></html>')
async def build(pages):
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        exe = '/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None
        b = await p.chromium.launch(executable_path=exe, args=['--no-sandbox'])
        pg = await b.new_page()
        os.makedirs('assets/teacher-sheets', exist_ok=True)
        for page in pages:
            d = json.load(open(f'data/teacher-sheets/en/{page.replace(".html", "")}.json', encoding='utf8'))
            with tempfile.NamedTemporaryFile('w', suffix='.html', delete=False, encoding='utf8') as f:
                f.write(doc(page, d)); tmp = f.name
            await pg.goto('file://' + tmp); await pg.wait_for_timeout(200)
            out = T.pdf_path(page)
            kw = dict(path=out, format='Letter', print_background=True, display_header_footer=True,
                      header_template='<span></span>',
                      footer_template=f'<div style="font-size:8px;width:100%;text-align:center;color:#555">Saving Planets teacher sheet &middot; {html.escape(d["title"])} &middot; page <span class="pageNumber"></span> of <span class="totalPages"></span></div>',
                      margin=dict(top='16mm', bottom='18mm', left='15mm', right='15mm'))
            try: await pg.pdf(tagged=True, outline=True, **kw)
            except TypeError: await pg.pdf(**kw)
            os.unlink(tmp); print('pdf', out)
        await b.close()
if __name__ == '__main__':
    pages = sys.argv[1:] or [os.path.basename(p).replace('.json', '.html') for p in sorted(glob.glob('data/teacher-sheets/en/*.json'))]
    asyncio.run(build(pages))
