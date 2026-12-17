#!/usr/bin/env python3
"""Build the downloadable teacher PDF for each v2 teacher sheet (Dec 6, 2026), from the same data file as the
website block: data/teacher-sheets/en/<Page>.json -> assets/teacher-sheets/<Page>-teacher-sheet.pdf.
Run this first, then scripts/teacher-sheet-v2.py (which links the PDF only if it exists).
Needs Python Playwright and Chrome (or Playwright's Chromium); for --ar, also Noto Naskh Arabic installed for Chrome (the page footer uses system fonts: copy assets/fonts/noto-naskh-arabic/*.ttf to ~/.local/share/fonts, then fc-cache). Usage: python3 scripts/teacher-sheet-v2-pdf.py [--tes|--ar] [Page.html ...]  (--tes: Tes version into docs/tes/; --ar: Arabic edition from data/teacher-sheets/ar/ into docs/tes/ar/)"""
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
# Dec 16, 2026: Arabic editions. Noto Naskh Arabic (SIL OFL, assets/fonts/noto-naskh-arabic/) for Arabic letters;
# Montserrat stays the font for Latin letters and numbers.
CSS_AR = """
@font-face{font-family:SPNaskh;font-style:normal;font-weight:400;src:url("@F@NotoNaskhArabic-Regular.ttf") format("truetype");unicode-range:U+0600-06FF,U+0750-077F,U+0870-08FF,U+FB50-FDFF,U+FE70-FEFF,U+200C-200F}
@font-face{font-family:SPNaskh;font-style:normal;font-weight:500 800;src:url("@F@NotoNaskhArabic-Bold.ttf") format("truetype");unicode-range:U+0600-06FF,U+0750-077F,U+0870-08FF,U+FB50-FDFF,U+FE70-FEFF,U+200C-200F}
html body.pranjay.soln-page .teacher-box,html body.pranjay.soln-page .teacher-box *{font-family:SPMont,SPNaskh,serif !important}
html body.pranjay.soln-page .teacher-box{line-height:1.65 !important}
html body.pranjay.soln-page .teacher-box :is(h1,h3,h4){line-height:1.45 !important}
bdi[dir=ltr]{unicode-bidi:isolate}
""".replace('@F@', FONT + 'noto-naskh-arabic/')
# Fixed text around the sheet body (kicker, licence, footer, PDF title), per language. English is unchanged.
DOC_LBL = {'en': {'kicker': 'Saving Planets &middot; Teacher sheet', 'title_suffix': ' | Saving Planets teacher sheet',
                  'imgs_yes': ' The photographs on the Image cards keep their own licenses, credited on each card.', 'imgs_no': ' No third-party images are used.',
                  'tes_lic': 'Original text: &copy; Saving Planets, licensed CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/). Facts belong to their sources and are credited above.{imgs}',
                  'footer': 'Saving Planets teacher sheet &middot; {title} &middot; page <span class="pageNumber"></span> of <span class="totalPages"></span>',
                  'pdf_title': '{title}: teacher sheet (grades 6-8, 60-minute lesson)', 'pdf_lang': 'en-US', 'dir': ''},
           'ar': {'kicker': 'Saving Planets &middot; ورقة المعلّم', 'title_suffix': ' | ورقة المعلّم من Saving Planets',
                  'imgs_yes': ' تحتفظ الصور في بطاقات الصور بتراخيصها الخاصة، وهي منسوبة إلى أصحابها على كل بطاقة.', 'imgs_no': ' لا تُستخدم صور من جهات أخرى.',
                  'tes_lic': 'النص الأصلي: &copy; Saving Planets، مرخّص بموجب <bdi dir="ltr">CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/)</bdi>. المعلومات ملك لمصادرها، وهي منسوبة إليها أعلاه.{imgs}',
                  'footer': '<span dir="rtl">ورقة المعلّم من Saving Planets &middot; {title} &middot; صفحة <span class="pageNumber"></span> من <span class="totalPages"></span></span>',
                  'pdf_title': '{title}: ورقة المعلّم (الصفوف 6-8، درس مدته 60 دقيقة)', 'pdf_lang': 'ar', 'dir': ' dir="rtl"'}}
def lang_of(d): return 'ar' if d.get('lang') == 'ar' else 'en'
def doc(page, d, variant='web'):
    L = DOC_LBL[lang_of(d)]
    body = T.render(d, f'<p class="ts-kicker">{L["kicker"]}</p><h1>{T.E(d["title"])}</h1>', '', '', None, 'https://www.savingplanets.com/', page=page, img_base=IMG_BASE, pdf_mode=True, variant=variant)
    url = 'https://www.savingplanets.com/' + page
    imgs = (L['imgs_yes'] if d.get('image_cards') else L['imgs_no'])
    if variant == 'tes':
        lic = '<p class="lic">' + L['tes_lic'].format(imgs=imgs) + '</p>'
    else:
        lic = ('<p class="lic">Original text: &copy; Saving Planets, licensed CC BY-NC-SA 4.0 (https://creativecommons.org/licenses/by-nc-sa/4.0/), '
               f'the same license as the savingplanets.com website. Facts belong to their sources and are credited above.{imgs} '
               f'Online version: {T.E(url)}?sheet=1</p>')
    lg = lang_of(d)
    breaks = [sp['title'] for sp in d.get('student_pages', [])] + ([d['image_cards']['title']] if d.get('image_cards') else []) + [T.answer_key_label(page, d)]
    return (f'<!doctype html><html lang="{lg}"{L["dir"]}><head><meta charset="utf-8"><title>{T.E(d["title"])}{L["title_suffix"]}</title>'
            + (f'<meta name="ts-breaks" content="{T.E("|".join(breaks))}">' if lg != 'en' else '')
            + f'<meta name="author" content="Saving Planets"><style>{T.sheet_css()}{CSS}{CSS_AR if lg == "ar" else ""}</style></head>'
            f'<body class="pranjay soln-page"><section class="sp-hub teacher-box">{body}{lic}</section></body></html>')

# Dec 13, 2026: Tes version. Tes allows only CC BY, CC BY-SA or CC BY-ND for free resources, and no links that send
# users to our own site (no Teach it page, no Contact link). data/teacher-sheets/tes/<Page>.json holds the Tes text:
# {"slug": file name, "replace": [[old, new], ...]} applied to the English data, plus "drop": [keys to remove].
# Output goes to docs/tes/ (kept in the repo, not published on the website).
def tes_data(page, d):
    o = json.load(open(f'data/teacher-sheets/tes/{page.replace(".html", "")}.json', encoding='utf8'))
    s = json.dumps(d, ensure_ascii=False)
    for a, b in o['replace']:
        ea, eb = json.dumps(a, ensure_ascii=False)[1:-1], json.dumps(b, ensure_ascii=False)[1:-1]
        if ea not in s:
            # Dec 16, 2026: the English data has since taken this Tes wording itself; skip it, but fail on a real mismatch.
            if (eb and eb in s) or (not eb): continue
            raise SystemExit(f'Tes override not found in {page}: {a[:60]}')
        s = s.replace(ea, eb)
    t = json.loads(s)
    for k in o.get('drop', []): t.pop(k, None)
    t.update(o.get('set', {}))  # e.g. the review log, copied from the signed rows of the sign-off log
    return t, o['slug']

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
    L = DOC_LBL[lang_of(d)]
    w.add_metadata({'/Title': L['pdf_title'].format(title=d['title']), '/Author': 'Saving Planets',
                    '/Subject': T._plain(d['lead']), '/Keywords': ', '.join(keywords(d)), '/Creator': 'Saving Planets'})
    root = w._root_object
    root[NameObject('/Lang')] = TextStringObject(L['pdf_lang'])
    vp = root.get('/ViewerPreferences')
    vp = vp.get_object() if vp is not None else DictionaryObject()
    vp[NameObject('/DisplayDocTitle')] = BooleanObject(True)
    root[NameObject('/ViewerPreferences')] = vp
    tmp = path + '.tmp'
    with open(tmp, 'wb') as f: w.write(f)
    os.replace(tmp, path)
# Dec 16, 2026: automatic checks for every Tes and Arabic edition, run on the finished HTML before the PDF is made.
# One-link rule: exactly one savingplanets.com address, the sheet's own solution page (/ar/<Page>.html for Arabic).
# Rule E21 (AGENTS.md): the optional hands-on extension link sits only in the teacher notes and on its own described
# line in Sources; never in the title, description, keywords or PDF properties; no login, non-commercial, and not from
# Russia, China, North Korea or Iran. It does not count toward the one-link limit.
BLOCKED_TLDS = ('.ru', '.su', '.cn', '.kp', '.ir')
def check(page, d, src, required_ext):
    import re
    from urllib.parse import urlparse
    probs = []
    lg = lang_of(d); want = 'savingplanets.com/' + ('ar/' if lg == 'ar' else '') + page
    found = {re.sub(r'^(https?://)?(www\.)?', '', m.rstrip('.,')) for m in re.findall(r'(?:https?://)?(?:www\.)?savingplanets\.com/[^\s"<>)]*', src)}
    if found != {want}: probs.append(f'one-link rule: expected only {want}, found {sorted(found)}')
    x = d.get('extension')
    if not x:
        if required_ext: probs.append('E21: no hands-on extension (data key "extension")')
    else:
        u = x['url']; host = urlparse(u).hostname or ''
        if not u.startswith('https://'): probs.append('E21: extension link must be https')
        if host == 'savingplanets.com' or host.endswith('.savingplanets.com'): probs.append('E21: extension link must not be savingplanets.com')
        if host.endswith(BLOCKED_TLDS): probs.append(f'E21: extension host {host} is from a blocked country')
        meta = ' '.join([d['title'], d['lead'], ' '.join(keywords(d))])
        if u in meta or host in meta: probs.append('E21: extension link in the title, description or keywords')
        head = src.split('<body', 1)[0]; h1 = re.search(r'<h1>.*?</h1>', src, re.S).group(0)
        if u in head or u in h1: probs.append('E21: extension link in the document title')
        notes = re.findall(r'<p class="ts-ext">(.*?)</p>', src, re.S); line = re.findall(r'<p class="ts-ext-line">(.*?)</p>', src, re.S)
        if len(notes) != 1 or u not in notes[0]: probs.append('E21: extension missing from the teacher notes')
        if len(line) != 1 or u not in line[0]: probs.append('E21: extension missing its own line in Sources')
    if probs: raise SystemExit(f'{page} ({lg}): ' + '; '.join(probs))
    print('check ok', page, lg, '(E21 extension: ' + (x['url'] if x else 'none, older English Tes edition') + ')')

async def build(pages, variant='web'):
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        exe = '/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None
        b = await p.chromium.launch(executable_path=exe, args=['--no-sandbox'])
        pg = await b.new_page()
        os.makedirs('assets/teacher-sheets', exist_ok=True); os.makedirs('docs/tes', exist_ok=True)
        for page in pages:
            if variant == 'ar':
                d = json.load(open(f'data/teacher-sheets/ar/{page.replace(".html", "")}.json', encoding='utf8'))
                slug = d['slug']; out = f'docs/tes/ar/{slug}.pdf'; os.makedirs('docs/tes/ar', exist_ok=True)
            else:
                d = json.load(open(f'data/teacher-sheets/en/{page.replace(".html", "")}.json', encoding='utf8'))
            if variant == 'tes':
                d, slug = tes_data(page, d); out = f'docs/tes/{slug}.pdf'
            elif variant == 'web':
                out = T.pdf_path(page)
            src = doc(page, d, 'tes' if variant == 'ar' else variant)
            if variant in ('tes', 'ar'):
                check(page, d, src, required_ext=(variant == 'ar' or bool(d.get('extension_required'))))
                open(out[:-4] + '.html', 'w', encoding='utf8').write(src)  # source for the Word version
            with tempfile.NamedTemporaryFile('w', suffix='.html', delete=False, encoding='utf8') as f:
                f.write(src); tmp = f.name
            await pg.goto('file://' + tmp); await pg.wait_for_timeout(200)
            kw = dict(path=out, format='Letter', print_background=True, display_header_footer=True,
                      header_template='<span></span>',
                      footer_template='<div style="font-size:8px;width:100%;text-align:center;color:#555' + (';font-family:\'Noto Naskh Arabic\',serif' if lang_of(d) == 'ar' else '') + '">' + DOC_LBL[lang_of(d)]['footer'].format(title=html.escape(d["title"])) + '</div>',
                      margin=dict(top='16mm', bottom='18mm', left='15mm', right='15mm'))
            try: await pg.pdf(tagged=True, outline=True, **kw)
            except TypeError: await pg.pdf(**kw)
            os.unlink(tmp); stamp(out, d); print('pdf', out)
        await b.close()
if __name__ == '__main__':
    args = sys.argv[1:]
    variant = 'ar' if '--ar' in args else 'tes' if '--tes' in args else 'web'   # --ar: Arabic editions into docs/tes/ar/
    args = [a for a in args if a not in ('--tes', '--ar')]
    pages = args or [os.path.basename(p).replace('.json', '.html') for p in sorted(glob.glob('data/teacher-sheets/en/*.json'))]
    asyncio.run(build(pages, variant))
