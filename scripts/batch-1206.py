#!/usr/bin/env python3
"""Dec 6, 2026 (Hawaii): ten approved solutions, shipped in small batches (a, b, c).

Usage: python3 scripts/batch-1206.py a        (builds batch a; later batches include earlier ones for the New strip)
Shell: Cabo_Pulmo.html (generic For Teachers box, refreshed template). For Teachers sits above Related and Next.
Also moves the New solution tag: old New tags are removed everywhere, and only this batch carries it.
Does not run the full weekly sync. Created by the Founder and SI.
"""
import html, importlib.util, json, os, re, sys, urllib.parse
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
sys.path.insert(0, 'scripts')
E = lambda s: html.escape(s, quote=True)

def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m

PG = load('pages1206', 'scripts/batch-1206-pages.py')
TRM = load('tr1206', 'scripts/batch-1206-tr.py')
for _x in ('b', 'c'):
    _p = f'scripts/batch-1206-tr-{_x}.py'
    if os.path.exists(_p):
        TRM.EXTRA.update(load('tr1206' + _x, _p).EXTRA)
BATCH = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith('-') else 'a'
ORDER = ['a', 'b', 'c']
PAGES = list(getattr(PG, BATCH.upper()))
ALL_SO_FAR = [p for b in ORDER[:ORDER.index(BATCH) + 1] for p in getattr(PG, b.upper(), [])]
TODAY = '2026-12-06'
LANGS = ['fr', 'es', 'ar', 'it', 'he']
ALL = ['en'] + LANGS
HUBNAME = {
    'ocean': {'en': 'Ocean', 'fr': 'Océan', 'es': 'Océano', 'ar': 'المحيط', 'it': 'Oceano', 'he': 'אוקיינוס'},
    'forests': {'en': 'Forests', 'fr': 'Forêts', 'es': 'Bosques', 'ar': 'الغابات', 'it': 'Foreste', 'he': 'יערות'},
    'lakes': {'en': 'Lakes', 'fr': 'Lacs', 'es': 'Lagos', 'ar': 'البحيرات', 'it': 'Laghi', 'he': 'אגמים'},
    'rivers': {'en': 'Rivers', 'fr': 'Rivières', 'es': 'Ríos', 'ar': 'الأنهار', 'it': 'Fiumi', 'he': 'נהרות'},
    'polar': {'en': 'Polar', 'fr': 'Pôles', 'es': 'Polar', 'ar': 'المناطق القطبية', 'it': 'Polare', 'he': 'קטבים'},
}
EMOJI = {'ocean': '🌊', 'forests': '🌳', 'lakes': '🏞️', 'rivers': '🏞️', 'polar': '🧊'}
HUB_FILE = {'ocean': 'Oceans.html', 'forests': 'Deforestation.html', 'lakes': 'Lakes.html', 'rivers': 'Rivers.html', 'polar': 'Polar.html'}
UI = {
    'en': dict(active='Active', horizon='Potential solution on the horizon', new='✨ New solution', image='Image:'),
    'fr': dict(active='Actif', horizon='Solution potentielle à l’horizon', new='✨ Nouvelle solution', image='Image :'),
    'es': dict(active='Activo', horizon='Posible solución en el horizonte', new='✨ Nueva solución', image='Imagen:'),
    'ar': dict(active='نشط', horizon='حل محتمل في الأفق', new='✨ حل جديد', image='الصورة:'),
    'it': dict(active='Attiva', horizon='Possibile soluzione all’orizzonte', new='✨ Nuova soluzione', image='Immagine:'),
    'he': dict(active='פעיל', horizon='פתרון אפשרי באופק', new='✨ פתרון חדש', image='תמונה:'),
}
DATE_LONG = {'en': 'December 6, 2026', 'fr': '6 décembre 2026', 'es': '6 de diciembre de 2026', 'ar': '6 ديسمبر 2026', 'it': '6 dicembre 2026', 'he': '6 בדצמבר 2026'}
SHOW = 'Saving Planets is showcasing this work, not partnering with it.'
EVERY = 'Every fact on this page comes from one of these public pages.'
NODON = 'There is no donate button, because this is a public agency or public body.'
REVIEW_TXT = 'December 2026'
TR = {}

def pre(lang):
    return '' if lang == 'en' else lang + '/'

def L(s, lang):
    return s if lang == 'en' else TR.get(s, {}).get(lang, s)

# ---------- names of existing solutions, per language, from each Solutions.html ----------
def names(lang):
    s = open(pre(lang) + 'Solutions.html', encoding='utf8').read()
    out = {}
    for m in re.finditer(r'<article class="card sol-card" data-url="([^"]+)".*?<h3><a href="[^"]+">(.*?)</a></h3>', s, re.S):
        out.setdefault(m.group(1), html.unescape(re.sub(r'<[^>]+>', '', m.group(2))))
    return out

NAMES_EN = names('en')

def src(name, url):
    return f'<p class="fact-source">Source: <a href="{E(url)}" target="_blank" rel="noopener">{E(name)}</a></p>'

SHELL_FILE = 'Instituto_Terra.html'   # batch A page: generic For Teachers block + refreshed template (Cabo_Pulmo.html now carries a full teacher sheet)

def shell_blocks():
    """Read a batch A page and map it back to the Cabo placeholders write_english() expects."""
    s = open(SHELL_FILE, encoding='utf8').read()
    a = PG.A[0]
    desc = re.search(r'<meta name="description" content="([^"]*)"', s).group(1)
    for d in (desc, html.unescape(desc), E(a['blurb']), a['blurb']):
        s = s.replace(d, "After fishing stopped at Mexico&#x27;s Cabo Pulmo, fish biomass grew 463% in ten years (1999–2009).")
    for x in (E(a['alt']), a['alt']):
        s = s.replace(x, 'A king angelfish on the reef at Cabo Pulmo, Baja California Sur')
    s = s.replace('Instituto_Terra_Forest', 'Cabo_Pulmo_Angelfish')
    s = s.replace('Instituto%20Terra', 'Cabo%20Pulmo%20National%20Park')
    s = s.replace('Instituto Terra', 'Cabo Pulmo National Park')
    s = s.replace('Instituto_Terra.html', 'Cabo_Pulmo.html').replace('hp-instituto-terra', 'hp-cabo-pulmo')
    s = s.replace('<meta name="sp:category" content="forests">', '<meta name="sp:category" content="ocean">')
    s = s.replace('"name": "Forests", "item": "https://www.savingplanets.com/Deforestation.html"', '"name": "Ocean", "item": "https://www.savingplanets.com/Oceans.html"')
    t = s[s.find('<!-- TEACHER:START -->'):s.find('<!-- TEACHER:END -->') + len('<!-- TEACHER:END -->')]
    c = s[s.find('<!-- CITE:START -->'):s.find('<!-- CITE:END -->') + len('<!-- CITE:END -->')]
    assert t and c
    assert 'ts-kicker' not in t, 'teacher block must be the generic one'
    return s, t, c

def related_html(p):
    ba = load('bba', 'scripts/build-batch-a.py')
    blk = ba.related_block(p['file'], p['related'])
    blk = blk.replace('<section class="related-solutions"', '<section class="sp-hub related-solutions"', 1)
    return '<!-- RELATED:START -->' + blk + '<!-- RELATED:END -->'

def page_main(p, teacher, cite, related):
    ws = []
    for key, label in [('who', 'Who'), ('what', 'What'), ('when', 'When'), ('where', 'Where'), ('why', 'Why')]:
        bits = ''.join(f'<p>{E(t)}</p>' for t in p[key]['text']) + ''.join(src(n, u) for n, u in p[key]['sources'])
        ws.append(f'<div class="w-card"><h3>{label}</h3>{bits}</div>')
    eli = ''.join(f'<li>{E(t)}</li>' for t in p['eli'])
    sources = ''.join(f'<li><a href="{E(u)}" target="_blank" rel="noopener">{E(n)}</a></li>' for n, u in p['sources'])
    nsrc = f'{len(p["sources"])} sources cited'
    credit = f'<p class="photo-credit">{E(p["credit"])} <a href="{E(p["credit_url"])}" target="_blank" rel="noopener">Source</a>.</p>'
    rv = (f'<span class="rv-label">Last reviewed:</span> <time datetime="2026-12">{REVIEW_TXT}</time><span aria-hidden="true"> · </span><a href="#sources">{nsrc}</a>')
    horizon = ''
    if p.get('horizon'):
        horizon = (f'<section class="sp-hub impact tsunami-caveat" id="note" aria-labelledby="note-h"><h2 id="note-h">{E(UI["en"]["horizon"])}</h2>'
                   f'<div class="impact-box"><p>{E(p["horizon_note"])}</p></div></section>')
    if p.get('donate'):
        reviewed = ('<!-- REVIEWED:START --><div class="review-row"><p class="page-reviewed" aria-label="Page review and sources" data-pagefind-ignore>'
                    + rv + '</p><a class="btn help-btn return-wth" href="Ways_to_Help.html#donate">Return to Ways to Help</a></div><!-- REVIEWED:END -->')
        btns = (f'<a class="btn help-btn" data-sp-donate="1" href="{E(p["donate"])}" target="_blank" rel="noopener">Donate</a>'
                f'<a class="btn help-btn" href="{E(p["volunteer"])}" target="_blank" rel="noopener">{E(p["vol_label"])}</a>'
                f'<a class="btn help-btn" href="Ways_to_Help.html#roll-up-your-sleeves">Roll up your sleeves</a>')
        support = (f'<section class="sp-hub five-ws help-cta" id="support"><h2>Support {E(p["title"])}</h2><div class="help-btns">{btns}</div>'
                   f'<p>{E(p["donate_why"] + " " + SHOW)}</p></section>')
        helpb = (f'<section class="sp-hub help-actions" id="help" aria-label="Ways to help"><h2>Help This Work</h2><p>{E(p["help"] + " " + SHOW)}</p><div class="help-btns">{btns}</div>'
                 f'<p class="help-more"><a href="Ways_to_Help.html">See all ways to help</a></p></section>')
    else:
        reviewed = ('<!-- REVIEWED:START --><p class="page-reviewed" aria-label="Page review and sources" data-pagefind-ignore>' + rv + '</p><!-- REVIEWED:END -->')
        btns = (f'<a class="btn help-btn" href="{E(p["official"])}" target="_blank" rel="noopener">{E(p["button"])}</a>')
        extra = ''.join(f'<a class="btn help-btn" href="{E(u)}" target="_blank" rel="noopener">{E(lbl)}</a>' for lbl, u in p.get('extra_buttons', []))
        support = (f'<section class="sp-hub five-ws help-cta" id="support"><h2>Learn About {E(p["title"])}</h2><div class="help-btns">{btns}{extra}</div>'
                   f'<p>{E(NODON + " " + SHOW)}</p></section>')
        helpb = (f'<section class="sp-hub help-actions" id="help" aria-label="Ways to help"><h2>Help This Work</h2><p>{E(p["help"] + " " + SHOW)}</p><div class="help-btns">{btns}{extra}'
                 f'<a class="btn help-btn" href="Ways_to_Help.html#roll-up-your-sleeves">Roll up your sleeves</a></div>'
                 f'<p class="help-more"><a href="Ways_to_Help.html">See all ways to help</a></p></section>')
    nxt = ''.join(f'<li><a href="{E(h)}">{E(NAMES_EN.get(h, h))}</a></li>' for h in [x[1] if isinstance(x, tuple) else x for x in p['next']])
    return f'''<section class="page-hero space-hero" style="background-image:linear-gradient(rgba(0,20,40,.35),rgba(0,20,40,.62)),url('{p["img"]}');background-size:cover;background-position:center 42%" id="top"><div class="page-hero-content"><h1>{E(p["title"])}</h1><p>{E(p["blurb"])}</p></div></section>
{credit}
<nav aria-label="Breadcrumb" class="breadcrumb" hidden><ol><li><a href="index.html">Home</a></li><li><a href="{HUB_FILE[p["hub"]]}">{E(HUBNAME[p["hub"]]["en"])}</a></li><li><span aria-current="page">{E(p["title"])}</span></li></ol></nav>
{reviewed}
{horizon}<!-- ELI10:START --><section class="sp-hub eli10" id="eli10" aria-labelledby="eli10-h"><h2 id="eli10-h"><span class="eli10-icon" aria-hidden="true">💡</span> Explain Like I'm 10</h2><ul>{eli}</ul></section><!-- ELI10:END -->
<section class="sp-hub five-ws" id="solution"><h2>The Five W's of {E(p["title"])}</h2><div class="ws-grid">{''.join(ws)}</div></section>
<details class="src-fold" id="sources"><summary>Sources</summary><p>{E(EVERY)}</p><ul>{sources}</ul></details>
<section class="sp-hub impact" id="impact"><h2>Impact Statement</h2><div class="impact-box"><p class="hub-label">{E(p["label"])}</p><p>{E(p["impact"])}</p>{''.join(src(n, u) for n, u in p["impact_src"])}</div></section>
<section class="sp-hub impact saves-planets" id="saves"><h2>How This Saves People &amp; the Planet</h2><div class="impact-box"><h3 class="mission-title">For People</h3><p>{E(p["people"])}</p>{src(*p["people_src"])}<h3 class="mission-title">For Nature</h3><p>{E(p["nature"])}</p>{src(*p["nature_src"])}</div></section>
{support}
{teacher}{related}<section class="sp-hub next-solutions" aria-label="Explore another solution"><h2>Next: Explore Another Solution</h2><ul>{nxt}</ul></section>
{helpb}
{cite}
'''

def write_english():
    shell, teacher0, cite0 = shell_blocks()
    a, b = shell.find('<section class="page-hero'), shell.find('</main>')
    assert a > 0 and b > a
    old_title = 'Cabo Pulmo National Park'
    old_desc = 'After fishing stopped at Mexico&#x27;s Cabo Pulmo, fish biomass grew 463% in ten years (1999–2009).'
    for p in PAGES:
        teacher = teacher0.replace(old_title, p['title'])
        cite = cite0.replace(old_title, p['title']).replace('Cabo_Pulmo.html', p['file'])
        page = shell[:a] + page_main(p, teacher, cite, related_html(p)) + shell[b:]
        page = page.replace('Cabo_Pulmo.html', p['file'])
        page = page.replace(old_desc, E(p['blurb']))
        page = page.replace('https://www.savingplanets.com/assets/Cabo_Pulmo_Angelfish.jpg', 'https://www.savingplanets.com/' + p['img'])
        page = page.replace('A king angelfish on the reef at Cabo Pulmo, Baja California Sur', E(p['alt']))
        page = page.replace('<meta name="sp:category" content="ocean">', f'<meta name="sp:category" content="{p["hub"]}">')
        page = re.sub(r'<meta name="sp:added" content="[^"]+">', f'<meta name="sp:added" content="{TODAY}">', page)
        page = re.sub(r'<meta name="sp:classification" content="[^"]+">', f'<meta name="sp:classification" content="{p["klass"]}">', page)
        page = page.replace('hp-cabo-pulmo toc-sub', f'hp-{p["file"][:-5].lower().replace("_", "-")} toc-sub')
        page = re.sub(r'<body data-glass="[^"]*" class="([^"]*)" data-glass-tint="[^"]*" data-stick="[^"]*">',
                      lambda m: f'<body data-glass="{p["glass"]}" class="{m.group(1)}" data-glass-tint="{p["tint"]}" data-stick="{p["stick"]}">', page, count=1)
        page = page.replace('"name": "Ocean", "item": "https://www.savingplanets.com/Oceans.html"',
                            f'"name": "{HUBNAME[p["hub"]]["en"]}", "item": "https://www.savingplanets.com/{HUB_FILE[p["hub"]]}"')
        page = re.sub(r'"datePublished": "[^"]+"', f'"datePublished": "{TODAY}"', page, count=1)
        page = re.sub(r'"dateModified": "[^"]+"', f'"dateModified": "{TODAY}"', page, count=1)
        page = page.replace(old_title, E(p['title']) if '&' in p['title'] else p['title'])
        page = page.replace('Cabo%20Pulmo%20National%20Park', urllib.parse.quote(p['title'], safe=''))
        cites = ','.join('{"@type": "CreativeWork", "url": "%s"}' % u for n, u in p['sources'])
        page = re.sub(r'"citation": \[.*?\]', '"citation": [' + cites + ']', page, count=1, flags=re.S)
        low = page.lower()
        for bad in ('cabo pulmo', 'cabo_pulmo', 'angelfish', '463%', 'instituto', 'atlantic forest', 'aimor'):
            if bad in low:
                raise SystemExit(f'leftover {bad} in {p["file"]}')
        page = add_hreflang(page, p['file'])
        open(p['file'], 'w', encoding='utf8').write(page)
        print('wrote', p['file'])

def add_hreflang(page, fn):
    """Full reciprocal hreflang set on the English page (en, 5 languages, x-default)."""
    if '<link rel="alternate" hreflang="fr"' in page:
        return page
    xd = f'<link rel="alternate" hreflang="x-default" href="https://www.savingplanets.com/{fn}">'
    if xd not in page:
        raise SystemExit('x-default hreflang missing ' + fn)
    block = ''.join(f'<link rel="alternate" hreflang="{l}" href="https://www.savingplanets.com/{l}/{fn}">\n' for l in ('fr', 'es', 'ar', 'it', 'he'))
    return page.replace(xd, block + xd, 1)

# ---------- translations ----------
def collect_strings(p):
    out = [p['title'], p['blurb'], p['alt'], p['credit'], p['impact'], p['people'], p['nature'], p['help'], p['ways'], p['label'],
           'Support ' + p['title'] if p.get('donate') else 'Learn About ' + p['title'], p['help'] + ' ' + SHOW]
    if p.get('donate'):
        out += [p['donate_why'] + ' ' + SHOW, p['vol_label']]
    else:
        out += [p['button']] + [l for l, u in p.get('extra_buttons', [])]
    if p.get('horizon'):
        out += [p['horizon_note']]
    out += p['eli']
    for key in ('who', 'what', 'when', 'where', 'why'):
        out += p[key]['text']
        out += [n for n, u in p[key]['sources']]
    out += [n for n, u in p['sources']]
    out += [n for n, u in p['impact_src']]
    out += [p['people_src'][0], p['nature_src'][0]]
    return out

def merge_i18n():
    existing = {lang: json.load(open(f'i18n/{lang}.json', encoding='utf8')) for lang in LANGS}
    shared = [SHOW, EVERY, NODON, NODON + ' ' + SHOW, 'Donate', 'Volunteer', 'Contact', 'Last reviewed:', 'Source', 'Roll up your sleeves',
              '2 sources cited', '3 sources cited', '4 sources cited', '5 sources cited', '6 sources cited']
    need = []
    for p in ALL_SO_FAR:
        for s in collect_strings(p):
            if s not in need:
                need.append(s)
    for s in need + shared:
        if s not in TR and all(existing[lang].get(s) for lang in LANGS):
            TR[s] = {lang: existing[lang][s] for lang in LANGS}
    for en, tr in TRM.EXTRA.items():
        TR.setdefault(en, {}).update(tr)
    TR[REVIEW_TXT] = {'fr': 'décembre 2026', 'es': 'diciembre de 2026', 'ar': 'ديسمبر 2026', 'it': 'dicembre 2026', 'he': 'דצמבר 2026'}
    sup = {'fr': 'Soutenir {x}', 'es': 'Apoya a {x}', 'ar': 'ادعم {x}', 'it': 'Sostieni {x}', 'he': 'תמכו ב-{x}'}
    learn = {'fr': 'En savoir plus sur {x}', 'es': 'Más información sobre {x}', 'ar': 'تعرّف على {x}', 'it': 'Scopri {x}', 'he': 'מידע על {x}'}
    for p in ALL_SO_FAR:
        t = TR.get(p['title'], {})
        TR['Support ' + p['title']] = {l: sup[l].replace('{x}', t.get(l, p['title'])) for l in LANGS}
        if re.match(r'[\u05d0-\u05ea]', t.get('he', '')):
            TR['Support ' + p['title']]['he'] = 'תמכו ב' + t['he']
        TR['Learn About ' + p['title']] = {l: learn[l].replace('{x}', t.get(l, p['title'])) for l in LANGS}
        for a in (p['help'], p.get('donate_why')):
            if a and a in TR and SHOW in TR:
                TR[a + ' ' + SHOW] = {l: TR[a][l] + ' ' + TR[SHOW][l] for l in LANGS}
    if NODON in TR and SHOW in TR:
        TR[NODON + ' ' + SHOW] = {l: TR[NODON][l] + ' ' + TR[SHOW][l] for l in LANGS}
    missing = [s for s in need + shared if not all(TR.get(s, {}).get(l) for l in LANGS)]
    if missing:
        print('MISSING', len(missing))
        for s in missing:
            print(' -', s[:160])
        raise SystemExit(1)
    for lang in LANGS:
        path = f'i18n/{lang}.json'
        data = json.load(open(path, encoding='utf8'))
        for en, tr in TR.items():
            if tr.get(lang) and data.get(en) != tr[lang]:
                data[en] = tr[lang]
        for p in ALL_SO_FAR:
            title = TR.get(p['title'], {}).get(lang, p['title'])
            data[f'Saving Planets. (2026). {p["title"]}. https://www.savingplanets.com/{p["file"]}'] = f'Saving Planets. (2026). {title}. https://www.savingplanets.com/{lang}/{p["file"]}'
            q = f'« {title} »' if lang == 'fr' else f'"{title}"'
            data[f'"{p["title"]}." Saving Planets, https://www.savingplanets.com/{p["file"]}.'] = f'{q}. Saving Planets{"،" if lang == "ar" else ","} https://www.savingplanets.com/{lang}/{p["file"]}.'
        open(path, 'w', encoding='utf8').write(json.dumps(data, ensure_ascii=False, indent=0) + '\n')
    print('i18n merged')

def translate():
    ib = load('i18n_build', 'scripts/i18n-build.py')
    ib.PAGES = [l.strip() for l in open('i18n/pages.txt', encoding='utf8') if l.strip() and not l.startswith('#')]
    for lang in LANGS:
        m = json.load(open(f'i18n/{lang}.json', encoding='utf8'))
        ib.CUR_PAGES = ib.L10N.pages_for(lang, ib.PAGES)
        for p in PAGES:
            ib.build(p['file'], lang, m)
        print('built', lang)

def check_translations():
    bad = 0
    for lang in LANGS:
        for p in PAGES:
            s = open(f'{lang}/{p["file"]}', encoding='utf8').read()
            body = s[s.find('<main'):s.find('</main>')]
            for t in collect_strings(p):
                if len(t) > 25 and E(t) in body and TR.get(t, {}).get(lang) != t:
                    print('UNTRANSLATED', lang, p['file'], t[:80]); bad += 1
            if lang in ('ar', 'he') and 'dir="rtl"' not in s[:3000]:
                print('NO RTL', lang, p['file']); bad += 1
    if bad:
        raise SystemExit(f'{bad} translation problems')
    print('translations ok')

# ---------- New tag: remove from old solutions everywhere ----------
NEW_LABEL_SUFFIX = [' · New solution', ' · Nouvelle solution', ' · Nueva solución', ' · حل جديد', ' · Nuova soluzione', ' · פתרון חדש']
def strip_old_new_tags():
    keep = {p['file'] for p in ALL_SO_FAR}
    n = 0
    for root, dirs, files in os.walk('.'):
        dirs[:] = [d for d in dirs if d not in ('.git', 'node_modules', '.cache', 'pagefind', 'dist', 'build')]
        for f in files:
            if not f.endswith('.html'):
                continue
            path = os.path.join(root, f)
            s = open(path, encoding='utf8').read()
            o = s
            if 'status-new' in s:
                def kill_card_badge(m):
                    art = m.group(0)
                    url = re.search(r'data-url="([^"]+)"', art)
                    if url and url.group(1) in keep:
                        return art
                    art = re.sub(r'<p class="sol-badges"><span class="status-badge status-new"[^>]*>[^<]*</span></p>', '', art)
                    art = re.sub(r'<span class="status-badge status-new"[^>]*>[^<]*</span>', '', art)
                    return art
                s = re.sub(r'<article class="card[^"]*"[^>]*>.*?</article>', kill_card_badge, s, flags=re.S)
            if os.path.basename(path) not in keep:
                s = re.sub(r'<p class="sp-new-tag"[^>]*>.*?</p>', '', s, flags=re.S)
                for suf in NEW_LABEL_SUFFIX:
                    s = s.replace(suf + '</p>', '</p>')
            if s != o:
                open(path, 'w', encoding='utf8').write(s)
                n += 1
    left = []
    for root, dirs, files in os.walk('.'):
        dirs[:] = [d for d in dirs if d not in ('.git', 'node_modules', '.cache')]
        for f in files:
            if f.endswith('.html'):
                s = open(os.path.join(root, f), encoding='utf8').read()
                for m in re.finditer(r'status-new|sp-new-tag', s):
                    ctx = s[max(0, s.rfind('<article', 0, m.start())):m.start()]
                    u = re.search(r'data-url="([^"]+)"', ctx)
                    if not (u and u.group(1) in keep):
                        left.append(os.path.join(root, f))
                        break
    print('New tags stripped in', n, 'files; leftovers:', sorted(set(left))[:20])

# ---------- listings ----------
def card_sol(p, lang):
    ui = UI[lang]
    st = 'upcoming' if p.get('horizon') else 'active'
    badge = f'<p class="sol-badges"><span class="status-badge status-new">{ui["new"]}</span></p>'
    hz = f'<p class="sol-badges"><span class="status-badge status-upcoming">{E(ui["horizon"])}</span></p>' if p.get('horizon') else ''
    return (f'<article class="card sol-card" data-url="{p["file"]}" data-status="{st}" data-region="{p["region"]}" data-grades="6-8">'
            f'<div class="image-container"><a class="photo-link" href="{p["file"]}" aria-label="{E(L(p["title"], lang))}"><img width="{p["w"]}" height="{p["h"]}" src="{"../" if lang != "en" else ""}{p["img"]}" alt="{E(L(p["alt"], lang))}" loading="lazy" decoding="async"></a></div>'
            f'<p class="photo-credit sol-credit"><span>{ui["image"]}</span> <bdi>{E(L(p["credit"], lang))}</bdi></p>{badge}{hz}'
            f'<h3><a href="{p["file"]}">{E(L(p["title"], lang))}</a></h3><p class="sol-desc"><span>{E(L(p["blurb"], lang))}</span></p></article>')

def card_hub(p, lang):
    ui = UI[lang]
    status = (f'<span class="status-badge status-upcoming">{E(ui["horizon"])}</span>' if p.get('horizon') else f'<span class="status-badge status-active">{ui["active"]}</span>')
    return (f'<article class="card sol-card" data-url="{p["file"]}"><div class="image-container"><a class="photo-link" href="{p["file"]}" aria-label="{E(L(p["title"], lang))}"><img src="{"../" if lang != "en" else ""}{p["img"]}" alt="{E(L(p["alt"], lang))}" width="{p["w"]}" height="{p["h"]}" loading="lazy" decoding="async"></a></div>'
            f'<p class="sol-badges">{status}<span class="status-badge status-new">{ui["new"]}</span>'
            f'<span class="hub-tag"><span aria-hidden="true">{EMOJI[p["hub"]]}</span> {E(HUBNAME[p["hub"]][lang])}</span></p>'
            f'<h3><a href="{p["file"]}">{E(L(p["title"], lang))}</a></h3><p class="card-blurb sol-desc">{E(L(p["blurb"], lang))}</p></article>')

def card_ways(p, lang):
    btn = p['button'] if not p.get('donate') else p['vol_label']
    url = p['official'] if not p.get('donate') else p['volunteer']
    return (f'<li class="wh-card"><h3>{E(L(p["title"], lang))}</h3><p>{E(L(p["ways"], lang))}</p>'
            f'<a class="wh-s" href="{p["file"]}">{E(L(p["title"], lang))}</a>'
            f'<a class="btn help-btn wh-c" href="{E(url)}" rel="noopener" target="_blank">{E(L(btn, lang))}'
            f'<span class="sr-only"> – {E(L(p["title"], lang))}</span></a></li>')

def card_donate(p, lang):
    nsrc = f'{len(p["sources"])} sources cited'
    return (f'<li class="wh-card"><a class="wh-card-go" href="{p["file"]}"><h3>{E(L(p["title"], lang))}</h3><p>{E(L(p["ways"], lang))}</p><span class="wh-s">{E(L(p["title"], lang))}</span></a>'
            f'<span class="donate-pair"><a class="btn help-btn" data-sp-donate="1" href="{E(p["donate"])}" rel="noopener" target="_blank">{E(L("Donate", lang))}'
            f'<span class="sr-only"> – {E(L(p["title"], lang))}</span></a></span>'
            f'<p class="vet-line"><span class="vet-rev">{E(L("Last reviewed:", lang))} <time datetime="2026-12">{E(L(REVIEW_TXT, lang))}</time></span> '
            f'<span aria-hidden="true">·</span> <a href="{p["file"]}#sources">{E(L(nsrc, lang))}</a></p></li>')

def alpha_anchor(items, title):
    """items: list of (file, title) in page order. Return the file to insert before (first title sorting after), or None."""
    key = lambda t: re.sub(r'^(the|a|an) ', '', t.lower())
    for f, t in items:
        if key(t) > key(title):
            return f
    return None

def insert_card(s, region_start, region_end, anchor, snippet, marker, tag='<article'):
    region = s[region_start:region_end]
    if f'data-url="{marker}"' in region or f'href="{marker}"' in region:
        return s
    if anchor:
        i = region.find(f'data-url="{anchor}"')
        if i < 0:
            i = region.find(f'href="{anchor}"')
        j = region.rfind(tag, 0, i)
        assert j >= 0, anchor
    else:
        j = region.rfind('</article>') + len('</article>') if tag == '<article' else region.rfind('</li>') + len('</li>')
    return s[:region_start] + region[:j] + snippet + region[j:] + s[region_end:]

def hub_section(s, hub):
    i = s.find(f'id="hub-{hub}"')
    i = s.rfind('<section', 0, i)
    j = s.find('</section>', s.find('<div class="grid', i))
    # end of the hub section: next sol-hub section or end
    k = s.find('<section class="card-band sol-hub"', i + 10)
    return i, (k if k > 0 else len(s))

def wire_listings():
    en_sol = open('Solutions.html', encoding='utf8').read()
    plan = []
    for p in PAGES:
        a, b = hub_section(en_sol, p['hub'])
        items = [(m.group(1), html.unescape(re.sub(r'<[^>]+>', '', m.group(2)))) for m in re.finditer(r'<article class="card sol-card" data-url="([^"]+)".*?<h3><a href="[^"]+">(.*?)</a></h3>', en_sol[a:b], re.S)]
        items = [(f, t) for f, t in items if f not in {q['file'] for q in PAGES}]
        sol_anchor = alpha_anchor(items, p['title'])
        hs = open(HUB_FILE[p['hub']], encoding='utf8').read()
        hitems = [(m.group(1), html.unescape(re.sub(r'<[^>]+>', '', m.group(2)))) for m in re.finditer(r'<article class="card sol-card" data-url="([^"]+)".*?<h3><a href="[^"]+">(.*?)</a></h3>', hs, re.S)]
        hitems = [(f, t) for f, t in hitems if f not in {q['file'] for q in PAGES}]
        hub_anchor = alpha_anchor(hitems, p['title'])
        plan.append((p, sol_anchor, hub_anchor))
    for lang in ALL:
        path = pre(lang) + 'Solutions.html'
        s = open(path, encoding='utf8').read()
        for p, sa, ha in plan:
            a, b = hub_section(s, p['hub'])
            s = insert_card(s, a, b, sa, card_sol(p, lang), p['file'])
        open(path, 'w', encoding='utf8').write(s)
        for p, sa, ha in plan:
            path = pre(lang) + HUB_FILE[p['hub']]
            s = open(path, encoding='utf8').read()
            if f'data-url="{p["file"]}"' not in s:
                first = s.find('<article class="card sol-card" data-url=')
                last = s.rfind('</article>')
                s = insert_card(s, first, last + len('</article>'), ha, card_hub(p, lang), p['file'])
            open(path, 'w', encoding='utf8').write(s)
        path = pre(lang) + 'Ways_to_Help.html'
        s = open(path, encoding='utf8').read()
        for p in PAGES:
            for sec, card in ([('vol-hub-' + p['hub'], card_ways(p, lang))] + ([('don-hub-' + p['hub'], card_donate(p, lang))] if p.get('donate') else [])):
                i = s.find(f'id="{sec}"')
                assert i > 0, sec
                j = s.find('</details>', i)
                if f'href="{p["file"]}"' in s[i:j]:
                    continue
                en_w = open('Ways_to_Help.html', encoding='utf8').read()
                ei = en_w.find(f'id="{sec}"'); ej = en_w.find('</details>', ei)
                witems = []
                for m in re.finditer(r'<li class="wh-card">(?:<a class="wh-card-go" href="([^"]+)">)?<h3>(.*?)</h3>.*?(?:class="wh-s" href="([^"]+)"|</li>)', en_w[ei:ej], re.S):
                    witems.append((m.group(1) or m.group(3), html.unescape(m.group(2))))
                witems = [(f, t) for f, t in witems if f and f not in {q['file'] for q in PAGES}]
                anc = alpha_anchor(witems, p['title'])
                chunk = s[i:j]
                chunk = re.sub(r'(<span class="wh-n">)(\d+)', lambda m: m.group(1) + str(int(m.group(2)) + 1), chunk, count=1)
                if anc and f'href="{anc}"' in chunk:
                    k = chunk.find(f'href="{anc}"'); k = chunk.rfind('<li class="wh-card">', 0, k)
                else:
                    k = chunk.rfind('</ul>')
                chunk = chunk[:k] + card + chunk[k:]
                s = s[:i] + chunk + s[j:]
        open(path, 'w', encoding='utf8').write(s)
        print('wired', lang)

def hub_counts():
    s = open('Solutions.html', encoding='utf8').read()
    out = {}
    for m in re.finditer(r'<section class="card-band sol-hub" id="hub-([a-z-]+)"', s):
        a, b = hub_section(s, m.group(1))
        out[m.group(1)] = len(set(re.findall(r'<article class="card sol-card" data-url="([^"]+)"', s[a:b])))
    return out

def wire_counts(old_total, new_total, horizon_n):
    counts = hub_counts()
    print('hub counts', counts)
    for lang in ALL:
        # Solutions jump links
        path = pre(lang) + 'Solutions.html'
        s = open(path, encoding='utf8').read()
        for hub, n in counts.items():
            s = re.sub(r'(href="#hub-' + hub + r'">[^<]*<span class="sol-c">)\d+(</span>)', lambda m: m.group(1) + str(n) + m.group(2), s)
        open(path, 'w', encoding='utf8').write(s)
        # homepage hub chips
        path = pre(lang) + 'index.html'
        s = open(path, encoding='utf8').read()
        for hub, n in counts.items():
            s = re.sub(r'(href="Solutions\.html#hub-' + hub + r'">[^<(]*\()\d+(\))', lambda m: m.group(1) + str(n) + m.group(2), s)
        open(path, 'w', encoding='utf8').write(s)
        for f in ('index.html', 'Solutions.html', 'About.html', 'Top_Ten.html', 'Amazing_Facts.html', 'Search.html', 'World_Map.html'):
            path = pre(lang) + f
            if not os.path.exists(path):
                continue
            s = open(path, encoding='utf8').read()
            s2 = re.sub(r'(?<![\d,.#\w/-])' + str(old_total) + r'(?![\d.,]\d|\d| ?kW|[a-f0-9]{3})', str(new_total), s)
            if s2 != s:
                open(path, 'w', encoding='utf8').write(s2)
    return counts

def strip_lists(total):
    """Homepage New strip, Solutions NEWSOL line and Changelog: this release only."""
    nsum = {'en': '{n} new solutions added on December 6. They are already counted in the {t} total.',
            'fr': '{n} nouvelles solutions ajoutées le 6 décembre. Elles sont déjà comptées dans le total de {t}.',
            'es': '{n} soluciones nuevas añadidas el 6 de diciembre. Ya están incluidas en el total de {t}.',
            'ar': 'أُضيفت {n} حلول جديدة في 6 ديسمبر. وهي محسوبة بالفعل ضمن المجموع البالغ {t}.',
            'it': '{n} nuove soluzioni aggiunte il 6 dicembre. Sono già incluse nel totale di {t}.',
            'he': '{n} פתרונות חדשים נוספו ב-6 בדצמבר. הם כבר נכללים בסך של {t}.'}
    added = {'en': 'Solutions added', 'fr': 'Solutions ajoutées', 'es': 'Soluciones añadidas', 'ar': 'حلول مضافة', 'it': 'Soluzioni aggiunte', 'he': 'פתרונות שנוספו'}
    n = len(ALL_SO_FAR)
    for lang in ALL:
        pf = '' if lang == 'en' else '../'
        t = lambda p: L(p['title'], lang)
        path = pre(lang) + 'index.html'
        s = open(path, encoding='utf8').read()
        i = s.find('<!-- NEW-STRIP:START -->'); j = s.find('<!-- NEW-STRIP:END -->')
        assert i > 0 and j > i, path
        blk = s[i:j]
        blk = re.sub(r'<p class="ns-sum">[^<]*</p>', f'<p class="ns-sum">{E(nsum[lang].replace("{n}", str(n)).replace("{t}", str(total)))}</p>', blk, count=1)
        lis = ''.join(f'<li><time datetime="{TODAY}">{DATE_LONG[lang]}</time> <a href="{pf if lang != "en" and False else ""}{p["file"]}">{E(t(p))}</a></li>' for p in ALL_SO_FAR)
        blk = re.sub(r'<ul class="ns-list">.*?</ul>', f'<ul class="ns-list">{lis}</ul>', blk, count=1, flags=re.S)
        s = s[:i] + blk + s[j:]
        open(path, 'w', encoding='utf8').write(s)
        path = pre(lang) + 'Solutions.html'
        s = open(path, encoding='utf8').read()
        i = s.find('<!-- NEWSOL:START -->'); j = s.find('<!-- NEWSOL:END -->')
        if i > 0 and j > i:
            blk = s[i:j]
            blk = re.sub(r'<time data-cao datetime="[^"]+">[^<]*</time>', f'<time data-cao datetime="{TODAY}">{DATE_LONG[lang]}</time>', blk)
            lis = ''.join(f'<li style="margin:0"><a href="{p["file"]}" style="font-size:.92rem">{E(t(p))}</a></li>' for p in ALL_SO_FAR)
            blk = re.sub(r'(<ul class="solution-list"[^>]*>).*?</ul>', lambda m: m.group(1) + lis + '</ul>', blk, count=1, flags=re.S)
            s = s[:i] + blk + s[j:]
            open(path, 'w', encoding='utf8').write(s)
        path = pre(lang) + 'Changelog.html'
        s = open(path, encoding='utf8').read()
        lis = ''.join(f'<li><a href="{p["file"]}">{E(t(p))}</a></li>' for p in ALL_SO_FAR)
        day = f'<section class="cl-day"><h2><time datetime="{TODAY}">{DATE_LONG[lang]}</time></h2><h3>{added[lang]} ({n})</h3><ul>{lis}</ul></section>'
        if f'<time datetime="{TODAY}">' in s:
            s = re.sub(r'<section class="cl-day"><h2><time datetime="' + TODAY + r'">.*?</section>', lambda m: day, s, count=1, flags=re.S)
        else:
            k = s.find('<section class="cl-day">')
            s = s[:k] + day + s[k:]
        open(path, 'w', encoding='utf8').write(s)
    print('strip, NEWSOL and changelog set to', n)

def wire_data(new_total, counts, horizon_n):
    added = json.load(open('assets/data/solution-added.json', encoding='utf8'))
    added['cao'] = TODAY
    added['newSince'] = TODAY
    for p in ALL_SO_FAR:
        added[p['file']] = TODAY
    json.dump(added, open('assets/data/solution-added.json', 'w', encoding='utf8'), ensure_ascii=False, separators=(',', ':'))
    s = open('assets/data/solutions.json', encoding='utf8').read()
    d = json.loads(s)
    d['site']['solutions'] = new_total
    d['site']['taggedSolutions'] = new_total
    d['site']['horizon'] = horizon_n
    for p in PAGES:
        c = d['categories'][p['hub']]
        c['solutions'] = counts.get(p['hub'], c['solutions'])
        if p.get('horizon'):
            c['horizon'] = c.get('horizon', 0) + 1
        if not any(x['url'] == p['file'] for x in d['pages']):
            c['byClassification'][p['klass']] = c['byClassification'].get(p['klass'], 0) + 1
            d['site']['byClassification'][p['klass']] = d['site']['byClassification'].get(p['klass'], 0) + 1
            d['pages'].append(dict(url=p['file'], title=p['title'], category=p['hub'], type='solution', classification=p['klass'],
                                   status='horizon' if p.get('horizon') else 'active', stats=[], missions=[], added=TODAY))
        for menu in d['solutionsMenu']:
            if menu['href'] == HUB_FILE[p['hub']] and not any(it['href'] == p['file'] for it in menu['items']):
                menu['items'].append({'href': p['file'], 'name': p['title']})
                menu['items'].sort(key=lambda it: re.sub(r'^(the|a|an) ', '', it['name'].lower()))
    open('assets/data/solutions.json', 'w', encoding='utf8').write(json.dumps(d, indent=1, ensure_ascii=False) + '\n')
    for fn in ('i18n/pages.txt', 'i18n/he-pages.txt'):
        lines = open(fn, encoding='utf8').read().splitlines()
        for p in PAGES:
            if p['file'] not in lines:
                lines.append(p['file'])
        open(fn, 'w', encoding='utf8').write('\n'.join(lines) + '\n')
    ml = json.loads(open('assets/data/map-locations.json', encoding='utf8').read())
    for p in PAGES:
        ml['solutions'][p['file']] = {'status': 'upcoming' if p.get('horizon') else 'active', 'pins': p['pins']}
    open('assets/data/map-locations.json', 'w', encoding='utf8').write(json.dumps(ml, indent=1, ensure_ascii=False))
    ro = json.load(open('assets/data/related-overrides.json', encoding='utf8'))
    for p in PAGES:
        ro[p['file']] = p['related']
    open('assets/data/related-overrides.json', 'w', encoding='utf8').write(json.dumps(ro, indent=1, ensure_ascii=False) + '\n')
    sm_en = open('sitemap-en.xml', encoding='utf8').read()
    i = sm_en.find('<url><loc>https://www.savingplanets.com/Cabo_Pulmo.html</loc>')
    sample = sm_en[i:sm_en.find('</url>', i) + len('</url>')]
    assert sample, 'sitemap sample'
    for lang in ALL:
        path = f'sitemap-{lang}.xml'
        sm = open(path, encoding='utf8').read()
        for p in PAGES:
            loc = f'https://www.savingplanets.com/{pre(lang)}{p["file"]}'
            if f'<loc>{loc}</loc>' in sm:
                continue
            entry = sample.replace('Cabo_Pulmo.html', p['file'])
            entry = re.sub(r'<lastmod>[^<]+</lastmod>', f'<lastmod>{TODAY}</lastmod>', entry, count=1)
            entry = entry.replace(f'<loc>https://www.savingplanets.com/{p["file"]}</loc>', f'<loc>{loc}</loc>', 1)
            sm = sm.replace('</urlset>', '  ' + entry + '\n</urlset>')
        open(path, 'w', encoding='utf8').write(sm)
    wh = json.load(open('assets/data/ways-to-help.json', encoding='utf8'))
    print('data wired; ways-to-help.json keys:', list(wh)[:5])

def tooltips():
    bb = load('bb', 'scripts/build-batch-b.py')
    bb.GLOSS_LABEL['he'] = 'מילון'
    g = json.load(open('assets/data/glossary.json', encoding='utf8'))
    for lang in ALL:
        bb.GL = [t for t in g['terms'] if lang in t and 'match' in t[lang]]
        for p in PAGES:
            path = pre(lang) + p['file']
            s = open(path, encoding='utf8').read()
            s2, n = bb.tooltipify(s, lang)
            if s2 != s:
                open(path, 'w', encoding='utf8').write(s2)
    print('tooltips done')

def retranslate():
    merge_i18n(); translate(); check_translations(); tooltips()

def main():
    if 'retranslate' in sys.argv:
        return retranslate()
    step = sys.argv[2] if len(sys.argv) > 2 else 'all'
    old_total = int(sys.argv[3]) if len(sys.argv) > 3 else None
    merge_i18n()
    write_english()
    translate()
    check_translations()
    sol_before = open('Solutions.html', encoding='utf8').read()
    wire_listings()
    strip_old_new_tags()
    counts = hub_counts()
    total = sum(counts.values())
    horizon_n = sum(1 for p in ALL_SO_FAR if p.get('horizon'))
    print('TOTAL by hub sections', total)
    old = json.load(open('assets/data/solutions.json', encoding='utf8'))['site']['solutions']
    new_total = old + sum(1 for p in PAGES if not p.get('horizon'))
    wire_counts(old, new_total, horizon_n)
    strip_lists(new_total)
    wire_data(new_total, counts, horizon_n)
    tooltips()
    print('done', old, '->', new_total, 'horizon', horizon_n)

if __name__ == '__main__':
    main()
