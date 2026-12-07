#!/usr/bin/env python3
"""Build the downloadable teacher PDF for each v2 teacher sheet (Dec 6, 2026), from the same data file as the
website block: data/teacher-sheets/en/<Page>.json -> assets/teacher-sheets/<Page>-teacher-sheet.pdf.
Run this first, then scripts/teacher-sheet-v2.py (which links the PDF only if it exists).
Needs Python Playwright and Chrome (or Playwright's Chromium). Usage: python3 scripts/teacher-sheet-v2-pdf.py [Page.html ...]"""
import importlib.util, json, os, sys, glob, asyncio, html, tempfile
spec = importlib.util.spec_from_file_location('tsv2', os.path.join(os.path.dirname(__file__), 'teacher-sheet-v2.py'))
T = importlib.util.module_from_spec(spec); spec.loader.exec_module(T)
IMG_BASE = 'file://' + os.getcwd() + '/'
FONT = 'file://' + os.getcwd() + '/assets/fonts/'
CSS = """
@font-face{font-family:SPMont;font-style:normal;font-weight:500 800;src:url("@F@latin-ext.woff2") format("woff2");unicode-range:U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C4,U+2113,U+2C60-2C7F,U+A720-A7FF}
@font-face{font-family:SPMont;font-style:normal;font-weight:500 800;src:url("@F@latin.woff2") format("woff2");unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}
@page{size:Letter;margin:16mm 15mm 18mm}
html,body{margin:0;background:#fff}
html body.pranjay.soln-page .teacher-box{background:#fff !important;border:0 !important;border-radius:0;padding:0 !important}
.ts-key,.ts-student,.ts-cards{break-before:page;page-break-before:always}
.ts-student>h3,.ts-cards>h3,.ts-key>h3{margin-top:0 !important;font-size:1.3em !important;break-after:avoid}
h3,h4{break-after:avoid} tr{break-inside:avoid}
.ts-fig img,.ts-card img{max-width:100%;height:auto}.ts-card img{max-width:70%}.ts-fig,.ts-card{break-inside:avoid}
.ts-qr{width:24mm;height:24mm}.ts-qrcell{width:30mm;text-align:center}
.ts-write td{height:16mm}.ts-teachit td{break-inside:avoid}
.lic{font-size:8.5pt;margin-top:1.2em;border-top:1px solid #8a9aa6;padding-top:4px}
""".replace('@F@', FONT + 'montserrat-')
def doc(page, d):
    body = T.render(d, f'<p class="ts-kicker">Saving Planets &middot; Teacher sheet</p><h1>{T.E(d["title"])}</h1>', '', '', None, 'https://www.savingplanets.com/', page=page, img_base=IMG_BASE, pdf_mode=True)
    url = 'https://www.savingplanets.com/' + page
    lic = ('<p class="lic">Original text: &copy; Saving Planets, licensed CC BY-NC-SA 4.0 (https://creativecommons.org/licenses/by-nc-sa/4.0/), '
           'the same license as the savingplanets.com website. Facts belong to their sources and are credited above. No third-party images are used. '
           f'Online version: {T.E(url)}?sheet=1</p>')
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{T.E(d["title"])} | Saving Planets teacher sheet</title>'
            f'<meta name="author" content="Saving Planets"><style>{T.sheet_css()}{CSS}</style></head><body class="pranjay soln-page"><section class="sp-hub teacher-box">{body}{lic}</section></body></html>')

def keywords(d):
    """Document keywords for search: lesson type, grade band, the topic and the subject terms."""
    if d.get('keywords'): return list(d['keywords'])
    topic = d['title'].split(':')[0].strip()
    subj = [(x.strip()[5:] if x.strip().startswith('with ') else x.strip()) for x in __import__('re').split(r'[,()]', dict((k, v) for k, v in d['glance']).get('Subject', '')) if len(x.strip()) > 2]
    return ['teacher sheet', 'lesson plan', 'grades 6-8', 'ages 11-14', '60-minute lesson', 'NGSS', 'Common Core', topic] + subj
def stamp(path, d):
    """Proper document properties (Title, Author, Subject, Keywords, language) for search engines and screen readers."""
    from pypdf import PdfWriter, PdfReader
    from pypdf.generic import NameObject, TextStringObject, BooleanObject, DictionaryObject
    w = PdfWriter(clone_from=PdfReader(path))
    w.add_metadata({'/Title': d['title'] + ': teacher sheet (grades 6-8, 60-minute lesson)', '/Author': 'Saving Planets',
                    '/Subject': T._plain(d['lead']), '/Keywords': ', '.join(keywords(d)), '/Creator': 'Saving Planets teacher sheet generator'})
    root = w._root_object
    root[NameObject('/Lang')] = TextStringObject('en-US')
    vp = root.get('/ViewerPreferences')
    vp = vp.get_object() if vp is not None else DictionaryObject()
    vp[NameObject('/DisplayDocTitle')] = BooleanObject(True)
    root[NameObject('/ViewerPreferences')] = vp
    tmp = path + '.tmp'
    with open(tmp, 'wb') as f: w.write(f)
    os.replace(tmp, path)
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
            os.unlink(tmp); stamp(out, d); print('pdf', out)
        await b.close()
if __name__ == '__main__':
    pages = sys.argv[1:] or [os.path.basename(p).replace('.json', '.html') for p in sorted(glob.glob('data/teacher-sheets/en/*.json'))]
    asyncio.run(build(pages))
