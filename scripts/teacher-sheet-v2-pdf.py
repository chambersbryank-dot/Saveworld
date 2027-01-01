#!/usr/bin/env python3
"""Build the downloadable teacher PDF for each v2 teacher sheet (Dec 6, 2026), from the same data file as the
website block: data/teacher-sheets/en/<Page>.json -> assets/teacher-sheets/<Page>-teacher-sheet.pdf.
Run this first, then scripts/teacher-sheet-v2.py (which links the PDF only if it exists).
Needs Python Playwright and Chrome (or Playwright's Chromium); --ar also needs pdffonts and pdftotext (poppler-utils) for the font and footer check. Usage: python3 scripts/teacher-sheet-v2-pdf.py [--tes|--ar|--es|--it|--fr|--he] [Page.html ...]  (--tes: Tes version into docs/tes/; --ar/--es/--it/--fr/--he: language edition from data/teacher-sheets/<lang>/ into docs/tes/<lang>/)"""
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
@font-face{font-family:SPHebrew;font-style:normal;font-weight:400;src:url("@H@NotoSansHebrew-Regular.ttf") format("truetype");unicode-range:U+0590-05FF,U+FB1D-FB4F}
@font-face{font-family:SPHebrew;font-style:normal;font-weight:500 800;src:url("@H@NotoSansHebrew-Bold.ttf") format("truetype");unicode-range:U+0590-05FF,U+FB1D-FB4F}
@font-face{font-family:SPMath;src:url("@K@KaTeX_Main-Regular.woff2") format("woff2");unicode-range:U+2200-22FF}
html body.pranjay.soln-page .teacher-box,html body.pranjay.soln-page .teacher-box *{font-family:SPMont,SPNaskh,SPHebrew,SPMath,serif !important}
html body.pranjay.soln-page .teacher-box{line-height:1.65 !important}
html body.pranjay.soln-page .teacher-box :is(h1,h3,h4){line-height:1.45 !important}
bdi[dir=ltr]{unicode-bidi:isolate}
.ts-url{display:inline-block;max-width:100%;direction:ltr;unicode-bidi:isolate;text-align:left;overflow-wrap:normal;word-break:normal}
.ts-u{display:inline-block;white-space:nowrap}
""".replace('@F@', FONT + 'noto-naskh-arabic/').replace('@H@', FONT + 'noto-sans-hebrew/').replace('@K@', 'file://' + os.getcwd() + '/assets/vendor/katex/fonts/')
# Fixed text around the sheet body (kicker, licence, footer, PDF title), per language. English is unchanged.
DOC_LBL = {'en': {'kicker': 'Saving Planets &middot; Teacher sheet', 'title_suffix': ' | Saving Planets teacher sheet',
                  'imgs_yes': ' The photographs on the Image cards keep their own licenses, credited on each card.', 'imgs_no': ' No third-party images are used.',
                  'tes_lic': 'Original text: &copy; Saving Planets, licensed CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/). Facts belong to their sources and are credited above.{imgs}',
                  'footer': 'Saving Planets teacher sheet &middot; {title} &middot; page <span class="pageNumber"></span> of <span class="totalPages"></span>',
                  'pdf_title': '{title}: teacher sheet (grades 6-8, 60-minute lesson)', 'pdf_lang': 'en-US', 'dir': ''},
           'ar': {'kicker': 'Saving Planets &middot; ورقة المعلّم', 'title_suffix': ' | ورقة المعلّم من Saving Planets',
                  'imgs_yes': ' تحتفظ الصور في بطاقات الصور بتراخيصها الخاصة، وهي منسوبة إلى أصحابها على كل بطاقة.', 'imgs_no': ' لا تُستخدم صور من جهات أخرى.',
                  'tes_lic': 'النص الأصلي: &copy; Saving Planets، مرخّص بموجب <bdi dir="ltr">CC BY-SA 4.0</bdi>. المعلومات ملك لمصادرها، وهي منسوبة إليها أعلاه.{imgs}'
                             '<br><span class="ts-url" dir="ltr">https://creativecommons.org/<wbr>licenses/<wbr>by-<wbr>sa/<wbr>4.0/</span>',
                  'footer': '<span dir="rtl">ورقة المعلّم من Saving Planets &middot; {title} &middot; صفحة <span class="pageNumber"></span> من <span class="totalPages"></span></span>',
                  'pdf_title': '{title}: ورقة المعلّم (الصفوف 6-8، درس مدته 60 دقيقة)', 'pdf_lang': 'ar', 'dir': ' dir="rtl"'}}
DOC_LBL['it'] = {'kicker': 'Saving Planets &middot; Scheda per l’insegnante', 'title_suffix': ' | Scheda per l’insegnante di Saving Planets',
                 'imgs_yes': ' Le fotografie delle schede immagine mantengono le proprie licenze, indicate su ogni scheda.', 'imgs_no': ' Non sono usate immagini di terzi.',
                 'tes_lic': 'Testo originale: &copy; Saving Planets, con licenza CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.it). I fatti appartengono alle loro fonti e sono citati sopra.{imgs}',
                 'footer': 'Scheda per l’insegnante di Saving Planets &middot; {title} &middot; pagina <span class="pageNumber"></span> di <span class="totalPages"></span>',
                 'pdf_title': '{title}: scheda per l’insegnante (11-14 anni, lezione di 60 minuti)', 'pdf_lang': 'it-IT', 'dir': ''}
DOC_LBL['es'] = {'kicker': 'Saving Planets &middot; Ficha docente', 'title_suffix': ' | Ficha docente de Saving Planets',
                 'imgs_yes': ' Las fotografías de las tarjetas de imagen conservan sus propias licencias, indicadas en cada tarjeta.', 'imgs_no': ' No se usan imágenes de terceros.',
                 'tes_lic': 'Texto original: &copy; Saving Planets, con licencia CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.es). Los datos pertenecen a sus fuentes y se citan arriba.{imgs}',
                 'footer': 'Ficha docente de Saving Planets &middot; {title} &middot; página <span class="pageNumber"></span> de <span class="totalPages"></span>',
                 'pdf_title': '{title}: ficha docente (11-14 años, clase de 60 minutos)', 'pdf_lang': 'es-ES', 'dir': ''}
DOC_LBL['fr'] = {'kicker': 'Saving Planets &middot; Fiche enseignant', 'title_suffix': ' | Fiche enseignant de Saving Planets',
                 'imgs_yes': ' Les photographies des cartes image conservent leurs propres licences, indiquées sur chaque carte.', 'imgs_no': ' Aucune image tierce n’est utilisée.',
                 'tes_lic': 'Texte original : &copy; Saving Planets, sous licence CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/deed.fr). Les faits appartiennent à leurs sources et sont cités ci-dessus.{imgs}',
                 'footer': 'Fiche enseignant de Saving Planets &middot; {title} &middot; page <span class="pageNumber"></span> sur <span class="totalPages"></span>',
                 'pdf_title': '{title}: fiche enseignant (11-14 ans, leçon de 60 minutes)', 'pdf_lang': 'fr-FR', 'dir': ''}
DOC_LBL['he'] = {'kicker': 'Saving Planets &middot; דף למורה', 'title_suffix': ' | דף למורה של Saving Planets',
                 'imgs_yes': ' התצלומים בכרטיסי התמונה שומרים על הרישיונות שלהם, והם מזוכים בכל כרטיס.', 'imgs_no': ' לא נעשה שימוש בתמונות של צד שלישי.',
                 'tes_lic': 'הטקסט המקורי: &copy; Saving Planets, ברישיון <bdi dir="ltr">CC BY-SA 4.0</bdi>. העובדות שייכות למקורותיהן ומזוכות למעלה.{imgs}'
                            '<br><span class="ts-url" dir="ltr">https://creativecommons.org/<wbr>licenses/<wbr>by-<wbr>sa/<wbr>4.0/</span>',
                 'footer': '<span dir="rtl">דף למורה של Saving Planets &middot; {title} &middot; עמוד <span class="pageNumber"></span> מתוך <span class="totalPages"></span></span>',
                 'pdf_title': '{title}: דף למורה (כיתות ו–ח, שיעור של 60 דקות)', 'pdf_lang': 'he', 'dir': ' dir="rtl"'}
# Dec 18, 2026: Spanish editions (eduki Spain), from data/teacher-sheets/es/<Page>.json into docs/tes/es/, on A4 like the Italian ones.
# Dec 18, 2026: Italian editions (eduki), from data/teacher-sheets/it/<Page>.json into docs/tes/it/. Left to right; Montserrat covers the accents.
# Jan 1, 2027: --fr and --he variants. French uses Montserrat and A4. Hebrew is right to left and uses Noto Sans Hebrew.
def lang_of(d): return d.get('lang') if d.get('lang') in ('ar', 'it', 'es', 'fr', 'he') and T.localized(d) else 'en'
# Italian, Spanish, French and Hebrew editions print on A4; English stays on US Letter.
def paper(d): return ('A4', 210, 297, 595, 842) if lang_of(d) in ('it', 'es', 'fr', 'he') else ('Letter', 215.9, 279.4, 612, 792)
# Dec 16, 2026 (owner, 23:25 HST): English Tes editions use only the sheet's own fonts too, so rebuilds match on any machine.
CSS_TES_EN = ("""
@font-face{font-family:SPMath;src:url("@K@KaTeX_Main-Regular.woff2") format("woff2");unicode-range:U+2190-21FF,U+2200-22FF,U+2300-23FF,U+25A0-25FF}
html body.pranjay.soln-page .teacher-box,html body.pranjay.soln-page .teacher-box *{font-family:SPMont,SPMath,serif !important}
/* Dec 18, 2026 (owner review): slightly tighter Sources list and review-log table, and the review log is never split across pages */
html body.pranjay.soln-page .teacher-box .ts-sources{line-height:1.28;margin:.2rem 0 .35rem}
html body.pranjay.soln-page .teacher-box .ts-sources li{margin:.08rem 0;padding:0 .3rem}
html body.pranjay.soln-page .teacher-box .ts-review{break-inside:avoid}
html body.pranjay.soln-page .teacher-box .ts-review td,html body.pranjay.soln-page .teacher-box .ts-review th{padding-top:.18rem;padding-bottom:.18rem;line-height:1.3}
""").replace('@K@', 'file://' + os.getcwd() + '/assets/vendor/katex/fonts/')
FOOT_OK = {'ar': r'\+(NotoNaskhArabic|Montserrat|KaTeX_Main)', 'en': r'\+(Montserrat|KaTeX_Main)', 'it': r'\+(Montserrat|KaTeX_Main)', 'es': r'\+(Montserrat|KaTeX_Main)', 'fr': r'\+(Montserrat|KaTeX_Main)', 'he': r'\+(NotoSansHebrew|Montserrat|KaTeX_Main)'}
def check_pdf(out, d, variant='tes'):
    """Dec 16, 2026: Arabic and English Tes PDFs use only the sheet's own fonts (Noto Naskh Arabic for Arabic, Montserrat,
    and KaTeX Main for math signs such as ≈): any fallback font fails the build. Every footer must read "… من …" and
    "صفحة N من M" (Arabic) or "Saving Planets teacher sheet · … · page N of M" (English)."""
    import re, subprocess
    lg = lang_of(d)
    if lg == 'en' and variant != 'tes': return   # the website PDFs keep Chrome's footer for now
    fonts = subprocess.run(['pdffonts', out], capture_output=True, text=True, check=True).stdout.splitlines()[2:]
    bad = [f.split()[0] for f in fonts if f.strip() and not re.search(FOOT_OK[lg], f.split()[0])]
    if bad: raise SystemExit(f'{out}: fallback fonts in the PDF: {sorted(set(bad))}')
    from pypdf import PdfReader
    n = len(PdfReader(out).pages)
    for k in range(1, n + 1):
        _, _, _, pw, ph = paper(d)
        t = subprocess.run(['pdftotext', '-f', str(k), '-l', str(k), '-y', str(ph - 47), '-H', '47', '-x', '0', '-W', str(pw), out, '-'],
                           capture_output=True, text=True, check=True).stdout
        t = re.sub(r'[\s\u0651\u200e\u200f\u202a-\u202e\u2066-\u2069]', '', t)   # pdftotext splits words and moves the shadda
        t = re.sub(r"['’]", '', t)
        ok = (('ورقةالمعلممن' in t and f'صفحة{k}من{n}' in t) if lg == 'ar' else
              ('SchedaperlinsegnantediSavingPlanets' in t and f'pagina{k}di{n}' in t) if lg == 'it' else
              ('FichadocentedeSavingPlanets' in t and f'página{k}de{n}' in t) if lg == 'es' else
              ('FicheenseignantdeSavingPlanets' in t and f'page{k}sur{n}' in t) if lg == 'fr' else
              ('דףלמורהשל' in t and 'SavingPlanets' in t and (f'עמוד{k}מתוך{n}' in t or f'{n}מתוך{k}' in t and 'עמוד' in t)) if lg == 'he' else
              ('SavingPlanetsteachersheet' in t and f'page{k}of{n}' in t))
        if not ok:
            raise SystemExit(f'{out}: footer of page {k} does not read as it should (page {k} of {n}): {t!r}')
    # and every page above the footer must still show its content (the footer layer is laid over the page)
    import tempfile as _tf, glob as _g
    with _tf.TemporaryDirectory() as td:
        subprocess.run(['pdftoppm', '-r', '20', '-gray', '-y', '0', '-H', '190', '-W', '170', out, td + '/p'], check=True)
        from PIL import Image
        for f in sorted(_g.glob(td + '/p*')):
            im = Image.open(f); dark = sum(1 for v in im.tobytes() if v < 160)
            if dark < 40: raise SystemExit(f'{out}: {os.path.basename(f)} looks blank above the footer')
    print('pdf check ok', out, f'({n} pages; every footer reads page N of {n}; no fallback fonts)')
def doc(page, d, variant='web'):
    L = DOC_LBL[lang_of(d)]
    body = T.render(d, f'<p class="ts-kicker">{L["kicker"]}</p><h1>{T.E(d["title"])}</h1>', '', '', None, 'https://www.savingplanets.com/', page=page, img_base=IMG_BASE, pdf_mode=True, variant=variant)
    # Printing must load every figure, including answer keys below the initial viewport.
    # The site renderer still uses lazy loading for its interactive web page.
    if lang_of(d) in ('es', 'it'): body = body.replace(' loading="lazy"', ' loading="eager"')
    url = 'https://www.savingplanets.com/' + page
    imgs = (L['imgs_yes'] if d.get('image_cards') else L['imgs_no'])
    if variant == 'tes':
        lic = '<p class="lic">' + L['tes_lic'].format(imgs=imgs) + '</p>'
    else:
        lic = ('<p class="lic">Original text: &copy; Saving Planets, licensed CC BY-SA 4.0 (https://creativecommons.org/licenses/by-sa/4.0/). '
               f'Facts belong to their sources and are credited above.{imgs} '
               f'Online version: {T.E(url)}?sheet=1</p>')
    lg = lang_of(d)
    breaks = [sp['title'] for sp in d.get('student_pages', [])] + ([d['image_cards']['title']] if d.get('image_cards') else []) + [T.answer_key_label(page, d)]
    return (f'<!doctype html><html lang="{lg}"{L["dir"]}><head><meta charset="utf-8"><title>{T.E(d["title"])}{L["title_suffix"]}</title>'
            + (f'<meta name="ts-breaks" content="{T.E("|".join(breaks))}">' if lg != 'en' else '')
            + f'<meta name="author" content="Saving Planets"><style>{T.sheet_css()}{CSS}{CSS_AR if lg in ("ar", "he") else (CSS_TES_EN if variant == "tes" or lg in ("it", "es", "fr") else "")}</style></head>'
            + ('<style>@page{size:A4}.teacher-box p:has(+ ul),.teacher-box p:has(+ ol){break-after:avoid}</style>' if lg in ('it', 'es', 'fr', 'he') else '') + f'<body class="pranjay soln-page"><section class="sp-hub teacher-box">{body}{lic}</section></body></html>')

# Dec 13, 2026: Tes version. Tes allows only CC BY, CC BY-SA or CC BY-ND for free resources, and no links that send
# users to our own site (no Teach it page, no Contact link). data/teacher-sheets/tes/<Page>.json holds the Tes text:
# {"slug": file name, "replace": [[old, new], ...]} applied to the English data, plus "drop": [keys to remove].
# Output goes to docs/tes/ (kept in the repo, not published on the website).
def tes_data(page, d):
    # Dec 29, 2026 (Bryan-approved efficiency amendment): data/teacher-sheets/en/<Page>.json is the one
    # authoritative source. The Tes overlay may add keys the source lacks and set edition keys, but it can no
    # longer replace content the source already has (on PR #966 the overlay put old Coral Reef Watch and
    # Sargassum answers back into the Tes PDFs). See scripts/teacher_sheet_source.py.
    o = json.load(open(f'data/teacher-sheets/tes/{page.replace(".html", "")}.json', encoding='utf8'))
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from teacher_sheet_source import apply_tes_overlay
    t, notes = apply_tes_overlay(d, o)
    if notes['ignored_overlay_keys']:
        print('overlay: source wins over tes set for', page, ', '.join(notes['ignored_overlay_keys']))
    for a in notes['stale_replacements']:
        print('overlay: stale Tes replacement skipped for', page, ':', a[:70])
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
    src = src.replace('<wbr>', '')   # line-break hints inside right-to-left URLs
    lg = lang_of(d); want = 'savingplanets.com/' + ('' if lg == 'en' else lg + '/') + page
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

async def stamp_footer(pg, out, d):  # Arabic and English Tes editions
    """Dec 16, 2026 (review of #772): Chrome's own footer cannot use the page's fonts, so in an Arabic PDF the footer
    ("ورقة المعلّم من Saving Planets · title · صفحة N من M") is printed as a page of its own, in Noto Naskh Arabic and
    Montserrat, and laid over each page with pypdf. check_pdf() then fails the build if any other font appears."""
    from pypdf import PdfReader, PdfWriter
    n = len(PdfReader(out).pages)
    lg = lang_of(d); L = DOC_LBL[lg]['footer']
    t = html.escape(d['title'])
    pages = ''.join(f'<div class="pg"><div class="ft">{L.replace("<span class=\"pageNumber\"></span>", str(k)).replace("<span class=\"totalPages\"></span>", str(n)).format(title=t)}</div></div>'
                    for k in range(1, n + 1))
    src = (f'<!doctype html><html lang="{lg}"{DOC_LBL[lg]["dir"]}><head><meta charset="utf-8"><style>{CSS}{CSS_AR if lg in ("ar", "he") else CSS_TES_EN}@page{{size:{paper(d)[0]};margin:0}}html,body{{margin:0;background:transparent !important}}'
           f'.pg{{position:relative;width:{paper(d)[1]}mm;height:{paper(d)[2]}mm;break-after:page;overflow:hidden}}'
           '.ft{position:absolute;left:15mm;right:15mm;bottom:7mm;text-align:center;font-family:SPMont,SPNaskh,SPHebrew,SPMath;font-size:8px;color:#555}</style></head>'
           f'<body>{pages}</body></html>')
    with tempfile.NamedTemporaryFile('w', suffix='.html', delete=False, encoding='utf8') as f:
        f.write(src); tmp = f.name
    await pg.goto('file://' + tmp); await pg.wait_for_timeout(200)
    fpdf = tmp[:-5] + '.pdf'
    await pg.pdf(path=fpdf, format=paper(d)[0], print_background=False, margin=dict(top='0', bottom='0', left='0', right='0'))
    body, foot = PdfReader(out), PdfReader(fpdf)
    assert len(foot.pages) == n, (len(foot.pages), n)
    w = PdfWriter(clone_from=body)
    for k in range(n):
        w.pages[k].merge_page(foot.pages[k])
    # the footer layer must not hide the page: it may hold only the footer line
    if any(len((foot.pages[k].extract_text() or '').strip()) > 400 for k in range(n)): raise SystemExit('footer layer holds more than the footer')
    with open(out, 'wb') as f2: w.write(f2)
    os.unlink(tmp); os.unlink(fpdf)

async def build(pages, variant='web'):
    if variant in ('ar', 'it', 'es', 'fr', 'he'):
        for page in pages:
            src_json = f'data/teacher-sheets/{variant}/{page.replace(".html", "")}.json'
            if not os.path.exists(src_json):
                raise SystemExit(f'{src_json}: no {variant} teacher-sheet JSON yet')
    from playwright.async_api import async_playwright
    async with async_playwright() as p:
        exe = '/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None
        b = await p.chromium.launch(executable_path=exe, args=['--no-sandbox'])
        pg = await b.new_page()
        os.makedirs('assets/teacher-sheets', exist_ok=True); os.makedirs('docs/tes', exist_ok=True)
        for page in pages:
            if variant in ('ar', 'it', 'es', 'fr', 'he'):
                src_json = f'data/teacher-sheets/{variant}/{page.replace(".html", "")}.json'
                if not os.path.exists(src_json):
                    raise SystemExit(f'{src_json}: no {variant} teacher-sheet JSON yet')
                d = json.load(open(src_json, encoding='utf8'))
                if d.get('lang') != variant:
                    raise SystemExit(f'{src_json}: lang is {d.get("lang")!r}, not {variant}')
                if not T.localized(d): raise SystemExit(f'{variant}/{page}: not converted yet. Add "localized_edition": true to its JSON, rebuild it and check the layout.')
                slug = d['slug']; out = f'docs/tes/{variant}/{slug}.pdf'; os.makedirs(f'docs/tes/{variant}', exist_ok=True)
            else:
                d = json.load(open(f'data/teacher-sheets/en/{page.replace(".html", "")}.json', encoding='utf8'))
            if variant == 'tes':
                d, slug = tes_data(page, d); out = f'docs/tes/{slug}.pdf'
            elif variant == 'web':
                out = T.pdf_path(page)
            src = doc(page, d, 'tes' if variant in ('ar', 'it', 'es', 'fr', 'he') else variant)
            if variant in ('tes', 'ar', 'it', 'es', 'fr', 'he'):
                check(page, d, src, required_ext=(variant in ('ar', 'it', 'es', 'fr', 'he') or bool(d.get('extension_required'))))
                open(out[:-4] + '.html', 'w', encoding='utf8').write(src)  # source for the Word version
            with tempfile.NamedTemporaryFile('w', suffix='.html', delete=False, encoding='utf8') as f:
                f.write(src); tmp = f.name
            await pg.goto('file://' + tmp); await pg.wait_for_timeout(200)
            layer = lang_of(d) in ('ar', 'it', 'es', 'fr', 'he') or variant == 'tes'   # footer printed in the sheet's own fonts and laid over each page
            kw = dict(path=out, format=paper(d)[0], print_background=True, display_header_footer=not layer,
                      header_template='<span></span>',
                      footer_template='<div style="font-size:8px;width:100%;text-align:center;color:#555">' + DOC_LBL[lang_of(d)]['footer'].format(title=html.escape(d["title"])) + '</div>',
                      margin=dict(top='16mm', bottom='18mm', left='15mm', right='15mm'))
            try: await pg.pdf(tagged=True, outline=True, **kw)
            except TypeError: await pg.pdf(**kw)
            if layer:
                await stamp_footer(pg, out, d)
            os.unlink(tmp); stamp(out, d); check_pdf(out, d, 'tes' if variant in ('tes', 'ar', 'it', 'es', 'fr', 'he') else variant); print('pdf', out)
        await b.close()
if __name__ == '__main__':
    args = sys.argv[1:]
    variant = ('ar' if '--ar' in args else 'it' if '--it' in args else 'es' if '--es' in args else
               'fr' if '--fr' in args else 'he' if '--he' in args else 'tes' if '--tes' in args else 'web')
    args = [a for a in args if a not in ('--tes', '--ar', '--it', '--es', '--fr', '--he')]
    pages = args or [os.path.basename(p).replace('.json', '.html') for p in sorted(glob.glob('data/teacher-sheets/en/*.json'))]
    asyncio.run(build(pages, variant))

