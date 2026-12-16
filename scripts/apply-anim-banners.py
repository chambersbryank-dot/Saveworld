#!/usr/bin/env python3
"""Oct 18: site-wide animated page banners at the Lesson_Builder standard, built from scripts/sp_banner.py.
Every <section class="page-hero ..."> whose page is listed in assets/data/anim-banners.json ("pages": EN file -> the image it
rendered before, measured from the live computed style) and whose image has an R2 original ("images": asset -> R2 manifest key +
exact credit) gets: picture.spb-media (R2 WebP/AVIF srcset from the untouched master) with the slow sp_banner drift + light sweep,
a pause button (WCAG 2.2.2), prefers-reduced-motion = still image, and the accurate credit. The section keeps its page-hero
classes, so size and the vertically centred title stay the Lesson_Builder standard (styles.css 'min-height:max(34vh,260px)').
All languages (en fr es ar it + hidden he); pause label and SI credit come from the i18n memories. Injected markup sits in
ANIMBAN markers (ignored by the i18n hash), so the pass is idempotent. Skips: index (homepage hero locked), Artemis_II (own
worker), Project-Rawane (page-scoped), Solutions / Top_Ten (already sp_banner), Amazing_Facts (af-hero already animated).
Run late in weekly-sync.sh (after apply-heroes and build-lcp, before build-tight-cards / build-critical)."""
import os, re, glob, json, sys, html, zlib
os.chdir(os.path.join(os.path.dirname(__file__), '..'))
sys.path.insert(0, 'scripts')
import sp_banner as SPB
import sp_slides as SPX

SKIP = {'index.html', 'Artemis_II.html', 'Project-Rawane.html', 'Solutions.html', 'Top_Ten.html', 'Amazing_Facts.html'}
CFG = json.load(open('assets/data/anim-banners.json', encoding='utf8'))
MF = json.load(open('assets/data/media-manifest.json', encoding='utf8'))
TM = {l: json.load(open(f'i18n/{l}.json', encoding='utf8')) for l in ('fr', 'es', 'ar', 'it', 'he') if os.path.exists(f'i18n/{l}.json')}
PAUSE_LABEL = 'Pause banner animation'
MK = lambda x: f'<!-- ANIMBAN:START -->{x}<!-- ANIMBAN:END -->'
ADD = ['sp-anim-banner', 'has-pause', 'pg-anim']
STRIPC = ADD + ['org-hero', 'pg-long', 'pg-xlong'] + [f'spx-n{i}' for i in range(2, SPX.NMAX + 1)]
# Same wording as the Global Fishing Watch hero credit. Only the word Photo is translated.
PHOTO = {'en': 'Photo: ', 'fr': 'Photo : ', 'es': 'Foto: ', 'ar': 'صورة: ', 'it': 'Foto: ', 'he': 'תמונה: '}

CSS = (# one size everywhere (the Lesson_Builder standard), also over the compact Oct 17 hero-about / hero-help first-screen rule
       'html body.toc-sub[class] .page-hero[class].pg-anim{height:auto!important;min-height:max(34vh,260px)!important;padding:calc(var(--nav-height,88px) + 1.5rem) 1.25rem 3.4rem!important;box-sizing:border-box}'  # bottom room for pause + credit
       '@media (min-width:761px){html body.toc-sub[class] .page-hero[class].pg-anim{padding-bottom:2rem!important}}'  # same title centring as Lesson_Builder (pause/credit sit in the corners)
       'html body.toc-sub[class] .page-hero[class].pg-anim h1{font-size:clamp(2rem,5vw,3.2rem);margin:0 0 .5rem}'
       'html body.toc-sub[class] .page-hero[class].pg-anim.pg-long h1{font-size:clamp(1.5rem,2.9vw,2.4rem)}'
       'html body.toc-sub[class] .page-hero[class].pg-anim.pg-xlong h1{font-size:clamp(1.25rem,2vw,1.8rem)}'
       'html body.toc-sub[class] .page-hero[class].pg-anim h1{text-wrap:balance}'
       'html body.toc-sub[class] .page-hero[class].pg-anim .page-hero-content p{max-width:56rem;margin-left:auto;margin-right:auto;text-wrap:balance}'
       'html body.toc-sub .page-hero.pg-anim[class]{background:#02060c!important;position:relative;overflow:hidden;isolation:isolate;contain:paint}'
       'html body.toc-sub .page-hero.pg-anim::after{background:linear-gradient(180deg,rgba(0,20,40,.38),rgba(0,20,40,.58))}'
       'html body.toc-sub .page-hero.pg-anim .page-hero-content{position:relative;z-index:1}'
       'html body.toc-sub .page-hero.pg-anim .page-hero-content p{animation:spb-in 1.1s .25s cubic-bezier(.2,.7,.2,1) both}'
       'html body.toc-sub .page-hero.pg-anim .hero-credit{z-index:2}'
       '@media (prefers-reduced-motion:reduce){html body.toc-sub .page-hero.pg-anim .page-hero-content p{animation:none!important}}')

# Oct 24 2026 (owner standard): several topic-matched photos per title banner. anim-banners.json "slides":
#   "pools": topic -> [R2 manifest keys]; "pages": EN file -> topic. Credits come from the "images" entries with the same R2 key
#   (every photo is already licensed + credited there; no ESA non-commercial, no JAXA, no RU/CN/KP/IR-led sources).
SL = CFG.get('slides', {})
CREDIT = {}
for _a, _i in CFG['images'].items():
    if _i.get('r2'): CREDIT.setdefault(_i['r2'], _i)
CUR = {'page': None}
#   "curated": EN file -> exact photo list (wins); otherwise the page's topic pool is rotated by a stable per-page offset so
#   neighbouring pages in a hub do not all show the same photos. "per_page": photos per banner (incl. the page's own photo).
def extra_slides(img):
    # An organization hero is one photo with one credit. Do not rotate other pictures over it.
    if img.get('org'):
        return []
    pg = CUR['page'] or ''
    curated = SL.get('curated', {})
    # An explicit curated list (even empty) wins. Empty means this page shows only its own photo,
    # so a forest or orbit pool cannot put a shuttle or the ISS on ALOS-4, Eden, Astroscale or GEDI.
    if pg in curated:
        pool = curated[pg]
    else:
        pool = SL.get('pools', {}).get(SL.get('pages', {}).get(pg, ''), [])
    own = img.get('r2') or ''
    pool = [k for k in pool if k != own and k in CREDIT and k in MF]
    picked = pg in curated
    want = len(pool) if picked else SL.get('per_page', 4) - 1
    if not picked and pool:
        o = zlib.crc32(pg.encode()) % len(pool); pool = pool[o:] + pool[:o]
    return [CREDIT[k] for k in pool[:min(want, SPX.NMAX - 1)]]

def t(lang, s): return TM.get(lang, {}).get(s) or s

def strip(s):
    s = re.sub(r'<!-- ANIMBAN:START -->[\s\S]*?<!-- ANIMBAN:END -->', '', s)
    # Oct 24 fix: only sections this pass styled (class pg-anim) lose its classes; before, every <section> on a page that merely
    # mentioned 'pg-anim' lost 'sp-anim-banner' too, which un-centred the Solutions / Top Ten banners (their sp_banner layout).
    return re.sub(r'(<section class=")([^"]*\bpg-anim\b[^"]*)"', lambda m: m.group(1) + ' '.join(c for c in m.group(2).split() if c not in STRIPC) + '"', s, count=0) if 'pg-anim' in s else s

def media_for(sl, lang):
    """R2 manifest entry, or a local file when the right photo is not on R2 (ADRAS-J, ALOS-4 model)."""
    if sl.get('r2') and sl['r2'] in MF:
        return MF[sl['r2']]
    path = sl.get('local')
    if not path or not os.path.exists(path):
        return None
    from PIL import Image
    w, h = Image.open(path).size
    pre = '' if lang == 'en' else '../'
    return {'url': pre + path, 'width': w, 'height': h}

def org_picture(sl, lang):
    """Same picture shape as Global Fishing Watch: a WebP srcset and a JPEG fallback."""
    pre = '' if lang == 'en' else '../'
    w = sl['width']
    return (f'<picture class="spb-media"><source type="image/webp" srcset="{pre}{sl["webp800"]} 800w, {pre}{sl["webp"]} {w}w" sizes="100vw">'
            f'<img style="object-position:{sl.get("pos", "50% 50%")}" src="{pre}{sl["local"]}" alt="{SPB._e(sl.get("alt") or "")}" '
            f'width="{w}" height="{sl["height"]}" fetchpriority="high" decoding="async"></picture>')

def org_credit(sl, lang):
    photo = PHOTO.get(lang, PHOTO['en'])
    org = f'<a href="{html.escape(sl["org_url"], quote=True)}" target="_blank" rel="noopener">{SPB._e(sl["org"])}</a>'
    lic = f'<a href="{html.escape(sl["license_url"], quote=True)}" target="_blank" rel="noopener">{SPB._e(sl["license"])}</a>'
    return photo + org + ', ' + lic

def apply(s, lang, img):
    m = re.search(r'<section class="(page-hero(?: [\w-]+)*)"([^>]*)>', s)
    if not m: return s
    end = s.find('</section>', m.end())
    if end < 0: return s
    org = bool(img.get('org'))
    slides = [img] + extra_slides(img)
    pics, creds = [], []
    for i, sl in enumerate(slides):
        # Oct 26: descriptive alt from credit (was empty; hurts Image Search + a11y). Credit tags stay in .hero-credit.
        alt = sl.get('alt') or sl.get('credit') or ''
        if org:
            p = org_picture(sl, lang)
        else:
            media = media_for(sl, lang)
            if not media:
                continue
            p = SPB.picture(media, alt).replace('<img ', f'<img style="object-position:{sl.get("pos", "50% 50%")}" ', 1)
            if i: p = p.replace('fetchpriority="high"', 'fetchpriority="low" loading="lazy"')
        pics.append(f'<div class="spx-slide spx-{i}" aria-hidden="true">{p}</div>' if (len(slides) > 1 or org) else p)
        if org:
            creds.append(f'<p class="hero-credit org-credit">{org_credit(sl, lang)}</p>')
        else:
            creds.append(f'<span class="hero-credit spx-cred spx-c{i}">{SPB._e(t(lang, sl["credit"]))}</span>' if len(slides) > 1 else
                         f'<span class="hero-credit">{SPB._e(t(lang, sl["credit"]))}</span>')
    pic = ''.join(pics)
    nslide = f' spx-n{len(slides)}' if len(slides) > 1 else ''
    body = re.sub(r'<span class="hero-credit">[\s\S]*?</span>', '', s[m.end():end])
    body = re.sub(r'<p class="hero-credit[^"]*">[\s\S]*?</p>', '', body)
    # Oct 18: long titles step down so the h1 stays on one line and the band keeps the Lesson_Builder height (279/261/306)
    hm = re.search(r'<h1[^>]*>([\s\S]*?)</h1>', body); n = len(html.unescape(re.sub(r'<[^>]+>', '', hm.group(1))).strip()) if hm else 0
    size = ' pg-xlong' if n > 44 else ' pg-long' if n > 26 else ''
    btn = '' if org else SPB.PAUSE_BTN.replace(PAUSE_LABEL, t(lang, PAUSE_LABEL))
    cred = ''.join(creds)
    add = ['sp-anim-banner', 'pg-anim', 'org-hero'] if org else ADD
    sweep = '' if org else '<span class="spb-sweep" aria-hidden="true"></span>'
    return (s[:m.start()] + f'<section class="{m.group(1)} {" ".join(add)}{size}{nslide}"{m.group(2)}>' + MK(pic + sweep)
            + body + MK(cred + btn) + '</section>' + MK(SPB.PAUSE_JS) + s[end + len('</section>'):])

# Optional page names (Astroscale.html …) limit the rewrite. Weekly sync passes no args.
ONLY = {a for a in sys.argv[1:] if a.endswith('.html')}
n = 0
for f in sorted(glob.glob('*.html') + glob.glob('[a-z][a-z]/*.html')):
    base, lang = os.path.basename(f), (f.split('/')[0] if '/' in f else 'en')
    if ONLY and base not in ONLY:
        continue
    s = open(f, encoding='utf8').read()
    # Dec 6: thumbnail-strip pages keep their deferred first-paint treatment; do not turn them back into a slideshow.
    if 'id="hero-strip-lcp"' in s or 'id="hero-strip-defer"' in s:
        continue
    s2 = strip(s) if 'ANIMBAN' in s or 'pg-anim' in s else s
    asset = CFG['pages'].get(base)
    img = CFG['images'].get(asset) if asset else None
    if base not in SKIP and img and media_for(img, lang) and re.search(r'<section class="page-hero', s2):
        s2 = re.sub(r'<!-- LCPPRE:START -->[\s\S]*?<!-- LCPPRE:END -->', '', s2)  # the CSS background is no longer used
        CUR['page'] = base; s2 = apply(s2, lang, img)
        if img.get('org') and img.get('webp'):
            pre = '' if lang == 'en' else '../'
            href = pre + img['webp']
            srcset = f'{pre}{img["webp800"]} 800w, {href} {img["width"]}w'
            tag = f'<link rel="preload" as="image" href="{href}" imagesrcset="{srcset}" imagesizes="100vw" fetchpriority="high">'
            s2 = re.sub(r'<link rel="preload" as="image"[^>]*>', '', s2)
            s2 = s2.replace('</head>', tag + '</head>', 1)
    if s2 != s: open(f, 'w', encoding='utf8').write(s2); n += 1

if not ONLY:
    css = open('styles.css', encoding='utf8').read()
    css2 = re.sub(r'\n?/\* ANIMBAN:START \*/.*?/\* ANIMBAN:END \*/\n?', '\n', css, flags=re.S).rstrip('\n') + '\n/* ANIMBAN:START */\n' + CSS + SPX.css() + '\n/* ANIMBAN:END */\n'
    if css2 != css: open('styles.css', 'w', encoding='utf8').write(css2)
    SPB.write_css('styles.css')
print('apply-anim-banners:', n, 'pages updated,', sum(1 for p, a in CFG['pages'].items() if a in CFG['images']), 'EN pages mapped')
