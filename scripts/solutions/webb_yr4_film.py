# -*- coding: utf-8 -*-
"""Webb_2024_YR4: NASA film player, infrared-size section and people/nature section, six languages.

Film: "Webb’s Biggest Discoveries: Four Years of Science", James Webb Space Telescope (JWST)
YouTube channel (@NASAWebbTelescope), uploaded July 31, 2026, 5:24.
https://www.youtube.com/watch?v=O7VqM_Adn0A
English lines are NASA's own captions for that film (en-US track). The YouTube film has no
chapter markers; chapter titles are written by Saving Planets. Other languages are SI translations.

Run from the repo root:  python3 scripts/solutions/webb_yr4_film.py
Writes: assets/courses/webb-discoveries-cues.json, assets/courses/webb-discoveries-meta.json,
assets/courses/transcripts/webb-discoveries-{lang}.txt|.html (PDF made by Chrome, see --pdf),
and the marked blocks in {lang/}Webb_2024_YR4.html.
"""
import html, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
sys.path.insert(0, os.path.join(ROOT, 'scripts', 'courses'))
from webb_discoveries_cues import CUES, CHAPTERS  # noqa: E402
from webb_yr4_text import P, S01, S03, S17, S22, CCBY  # noqa: E402
from study_aero_text import T  # noqa: E402
from courses import nasa_film as NF  # noqa: E402

FILM_ID = 'O7VqM_Adn0A'
TITLE = 'Webb’s Biggest Discoveries: Four Years of Science'
CHANNEL = 'James Webb Space Telescope (JWST)'
WATCH = 'https://www.youtube.com/watch?v=' + FILM_ID
LEN = '5:24'
POSTER = f'assets/courses/posters/{FILM_ID}.webp'
CUES_URL = 'assets/courses/webb-discoveries-cues.json'
META_URL = 'assets/courses/webb-discoveries-meta.json'
JS = 'assets/courses/nasa-film.js?v=20261130f'
FILM_CSS = 'assets/orbits-film.css?v=20261204e'
PAGE_CSS = 'assets/webb-yr4.css?v=20261206a'
LANGS = NF.LANGS
APA = (f'{CHANNEL}. (2026, July 31). {TITLE} [Video]. YouTube. {WATCH}')
MLA = (f'"{TITLE}." YouTube, uploaded by {CHANNEL}, 31 July 2026, {WATCH}.')

NOTE_EN = {
 'en': 'These lines are NASA’s own English captions for this film. Line breaks are joined, and the closing logo card is written as [Webb and NASA logos].',
 'fr': 'Ces répliques sont les sous-titres anglais de la NASA pour ce film. Les retours à la ligne sont fusionnés et la carte finale des logos est notée [Webb and NASA logos].',
 'es': 'Estas líneas son los subtítulos en inglés de la propia NASA para esta película. Se unieron los saltos de línea y la tarjeta final de logotipos se escribe [Webb and NASA logos].',
 'ar': 'هذه السطور هي الترجمة الإنجليزية التي وضعتها ناسا لهذا الفيلم. دُمجت فواصل الأسطر، وكُتبت بطاقة الشعارات الختامية هكذا: [Webb and NASA logos].',
 'it': 'Queste righe sono i sottotitoli inglesi della NASA per questo film. Gli a capo sono uniti e la scheda finale dei loghi è scritta [Webb and NASA logos].',
 'he': 'השורות האלה הן הכתוביות באנגלית של נאס״א לסרט הזה. שבירות השורה אוחדו, וכרטיס הסמלים בסיום נכתב [Webb and NASA logos].',
}
CH_NOTE = {
 'en': 'The YouTube film has no chapter markers. Saving Planets wrote these chapter titles from NASA’s narration; other languages are SI translations.',
 'fr': 'Le film sur YouTube n’a pas de chapitres. Saving Planets a rédigé ces titres à partir de la narration de la NASA ; les autres langues sont des traductions SI.',
 'es': 'La película de YouTube no tiene capítulos. Saving Planets escribió estos títulos a partir de la narración de la NASA; los demás idiomas son traducciones SI.',
 'ar': 'لا يحتوي الفيلم على يوتيوب على فصول. كتبت Saving Planets عناوين هذه الفصول من سرد ناسا، واللغات الأخرى ترجمة SI.',
 'it': 'Il film su YouTube non ha capitoli. Saving Planets ha scritto questi titoli dalla narrazione della NASA; le altre lingue sono traduzioni SI.',
 'he': 'לסרט ביוטיוב אין סימוני פרקים. Saving Planets כתבה את כותרות הפרקים מתוך הקריינות של נאס״א; שאר השפות הן תרגום SI.',
}
CC_EN = {'en': 'English (NASA captions)', 'fr': 'Anglais (sous-titres NASA)', 'es': 'Inglés (subtítulos de la NASA)',
         'ar': 'الإنجليزية (ترجمة ناسا)', 'it': 'Inglese (sottotitoli NASA)', 'he': 'אנגלית (כתוביות נאס״א)'}
CITE_LEAD = {'en': 'Cite the English film.'}


def E(t):
    return html.escape(t, quote=True)


def pre(lang):
    return '' if lang == 'en' else '../'


def clock(sec):
    sec = int(float(sec))
    return f'{sec // 60}:{sec % 60:02d}'


def cues_json():
    out = []
    for t, d in CUES:
        row = {'t': t}
        row.update({k: d[k] for k in LANGS})
        out.append(row)
    return out


def ui(lang):
    U = dict(NF.UI[lang])
    U['note_en'] = NOTE_EN[lang]
    U['ch_note'] = CH_NOTE[lang]
    U['cc'] = dict(U['cc'])
    U['cc']['en'] = CC_EN[lang]
    return U


def figure(lang):
    S, U, p = T[lang], ui(lang), pre(lang)
    ol = ''.join(
        f'<li><button type="button" data-t="{t}"><bdi class="crs-film-timeb" dir="ltr">{clock(t)}</bdi> '
        f'<span class="crs-film-line">{E(d[lang])}</span></button></li>' for t, d in CUES)
    chapters = ''.join(
        f'<li><button type="button" data-t="{t}"><bdi class="crs-film-timeb" dir="ltr">{clock(t)}</bdi> '
        f'<span>{E(n[lang])}</span></button></li>' for t, n in CHAPTERS)
    cc = ''.join(f'<option value="{c}"' + (' selected' if c == lang else '') + f'>{E(U["cc"][c])}</option>' for c in LANGS)
    speeds = ''.join(f'<option value="{v}"' + (' selected' if v == '1' else '') + f'>{v}×</option>' for v in NF.SPEEDS)
    before, after = S['film_credit'].split('{name}')
    i18n = E(json.dumps(U['plyr'], ensure_ascii=False, separators=(',', ':')))
    note = U['note_en'] if lang == 'en' else U['note_tr']
    title = E(TITLE)
    return (
        f'<figure class="crs-film" data-id="{FILM_ID}" data-lang="{lang}" '
        f'data-cues="{p}{CUES_URL}" data-meta="{p}{META_URL}" '
        f'data-plyr="{p}assets/vendor/plyr/plyr.min.js" data-plyr-css="{p}assets/vendor/plyr/plyr.css" data-i18n="{i18n}">'
        f'<div class="crs-film-stage"><div class="crs-film-frame">'
        f'<a class="crs-film-poster" href="{WATCH}">'
        f'<img src="{p}{POSTER}" alt="" width="768" height="432" loading="lazy" decoding="async">'
        f'<span class="btn crs-film-play" aria-hidden="true"><svg viewBox="0 0 24 24" width="28" height="28"><path fill="#fff" d="M8 5v14l11-7z"/></svg></span>'
        f'<span class="crs-film-poster-label">{E(S["play"])}: <bdi lang="en" dir="ltr">{title}</bdi></span></a></div>'
        f'<button type="button" class="btn crs-film-unmute" hidden>{E(U["unmute"])}</button></div>'
        f'<p class="crs-film-cc" aria-live="polite"></p>'
        f'<figcaption><span class="crs-film-title"><bdi lang="en" dir="ltr">{title}</bdi></span>'
        f'<span class="crs-film-meta"><bdi lang="en" dir="ltr">{CHANNEL}</bdi> · <bdi dir="ltr">{LEN}</bdi> · {E(S["film_caps"])}</span>'
        f'<span class="crs-film-credit">{E(before)}<a href="{NF.NASA_MEDIA}" rel="noopener license">{E(S["film_name"])}</a>{E(after)}</span>'
        f'<span class="crs-film-endorse">{E(U["endorse"])}</span></figcaption>'
        f'<div class="crs-film-tools">'
        f'<label>{E(U["speed"])} <select class="crs-film-speed" dir="ltr">{speeds}</select></label>'
        f'<label>{E(U["captions"])} <select class="crs-film-cc-lang">{cc}</select></label>'
        f'<details class="crs-film-chapters"><summary>{E(U["chapters"])}</summary>'
        f'<p class="crs-film-note">{E(U["ch_note"])}</p><ol>{chapters}</ol></details>'
        f'<details class="crs-film-cite"><summary>{E(U["cite"])}</summary>'
        f'<p class="crs-film-note">{E(U["cite_lead"])}</p>'
        f'<p class="crs-film-cite-k">APA</p><p class="crs-film-cite-t" id="webb-cite-apa" lang="en" dir="ltr">{E(APA)}</p>'
        f'<button type="button" class="btn" data-copy="webb-cite-apa" data-copied="{E(U["copied"])}">{E(U["copy"])}</button>'
        f'<p class="crs-film-cite-k">MLA</p><p class="crs-film-cite-t" id="webb-cite-mla" lang="en" dir="ltr">{E(MLA)}</p>'
        f'<button type="button" class="btn" data-copy="webb-cite-mla" data-copied="{E(U["copied"])}">{E(U["copy"])}</button>'
        f'</details></div>'
        f'<details class="crs-film-script"><summary>{E(U["transcript"])}</summary>'
        f'<p class="crs-film-note" data-note-en="{E(U["note_en"])}" data-note-tr="{E(U["note_tr"])}">{E(note)}</p>'
        f'<p class="crs-film-dl">{E(U["dl"])} '
        f'<a href="{p}assets/courses/transcripts/webb-discoveries-{lang}.txt" download>{E(U["txt"])}</a> '
        f'<a href="{p}assets/courses/transcripts/webb-discoveries-{lang}.pdf" download>{E(U["pdf"])}</a></p>'
        f'<ol class="crs-film-lines" lang="{lang}">{ol}</ol></details></figure>'
    )


def src(lang, href, name):
    return f'<p class="fact-source">{P[lang]["src"]} <a href="{href}" target="_blank" rel="noreferrer">{name}</a></p>'


def top(lang):
    return f'<p class="sol-top"><a class="sol-top-a" href="#top">{P[lang]["top"]}</a></p>'


def watch_block(lang):
    t = P[lang]
    return ('<!-- WEBBFILM:START --><section class="sp-hub impact sp-watch" id="watch" aria-labelledby="watch-h">'
            f'<h2 id="watch-h">{E(t["watch_h"])}</h2>{top(lang)}<div class="impact-box"><p class="watch-lead">{E(t["watch_p"])}</p>'
            f'{figure(lang)}</div></section><!-- WEBBFILM:END -->')


def ir_block(lang):
    t, p = P[lang], pre(lang)
    return ('<!-- WEBBIR:START --><section class="sp-hub impact sp-ir" id="infrared" aria-labelledby="ir-h">'
            f'<h2 id="ir-h">{E(t["ir_h"])}</h2>{top(lang)}<div class="impact-box">'
            f'<p>{E(t["ir_p1"])}</p><p>{E(t["ir_p2"])}</p>'
            f'<figure class="ir-fig"><img src="{p}assets/webb-2024yr4-nircam-miri.webp" '
            f'srcset="{p}assets/webb-2024yr4-nircam-miri-640.webp 640w, {p}assets/webb-2024yr4-nircam-miri.webp 1280w" '
            f'sizes="(max-width: 760px) 100vw, 720px" width="1280" height="853" loading="lazy" decoding="async" alt="{E(t["img_alt"])}">'
            f'<figcaption>{E(t["img_cap"])} <span class="ir-credit">{E(t["img_credit"])} '
            f'<a href="{CCBY}" rel="noopener license">CC BY 4.0</a>. <a href="{S17}" target="_blank" rel="noreferrer">ESA/Webb</a></span></figcaption></figure>'
            f'{src(lang, S01, t["ir_s1"])}'
            f'<p>{E(t["ir_p3"])}</p>{src(lang, S03, t["ir_s2"])}'
            '</div></section><!-- WEBBIR:END -->')


def saves_block(lang):
    t = P[lang]
    return ('<!-- WEBBSAVES:START --><section class="sp-hub impact saves-planets" id="saves">'
            f'<h2>{t["saves_h"]}</h2>{top(lang)}<div class="impact-box">'
            f'<h3 class="mission-title">{E(t["people"])}</h3><p>{E(t["people_p"])}</p>{src(lang, S03, "NASA Webb blog (2026)")}'
            f'<h3 class="mission-title">{E(t["nature"])}</h3><p>{E(t["nature_p"])}</p>{src(lang, S01, "NASA Webb blog (2025)")}'
            '</div></section><!-- WEBBSAVES:END -->')


def fix_where(s, lang):
    """Rewrite the Where card text (the one that gives the magnitude), using plain string search."""
    t = P[lang]
    pos = 0
    while True:
        i = s.find('<div class="w-card"><h3>', pos)
        if i < 0:
            break
        j = s.find('</div>', i)
        card = s[i:j]
        k = card.find('</h3><p>')
        e = card.find('</p>', k + 8)
        text = card[k + 8:e]
        if '31' in text or text == E(t['where']):
            rest = card[e + 4:]
            if S03 not in rest:
                rest += src(lang, S03, t['where_s2'])
            card = card[:k + 8] + E(t['where']) + '</p>' + rest
            return s[:i] + card + s[j:]
        pos = j
    raise SystemExit(f'{lang}: Where card not found')


ACCORDING = [(', according to NASA.', ' (NASA).'), (', selon la NASA.', ' (NASA).'), (', según la NASA.', ' (NASA).'),
             (' وفق NASA.', ' (NASA).'), (', secondo la NASA.', ' (NASA).'), (', לפי NASA.', ' (NASA).')]


def strip_block(s, name):
    return re.sub(rf'<!-- {name}:START -->.*?<!-- {name}:END -->', '', s, flags=re.S)


def apply(lang):
    path = os.path.join(ROOT, pre(lang).replace('../', lang + '/') if lang != 'en' else '', 'Webb_2024_YR4.html')
    s = open(path, encoding='utf-8').read()
    t, p = P[lang], pre(lang)
    for name in ('WEBBFILM', 'WEBBIR', 'WEBBSAVES'):
        s = strip_block(s, name)
    # Watch section right after Explain Like I'm 10.
    s = s.replace('<!-- ELI10:END -->', '<!-- ELI10:END -->' + watch_block(lang), 1)
    # Impact Statement: one box, label, no "according to NASA".
    m = re.search(r'<section class="sp-hub impact"( id="impact")?>(.*?)</section>', s, re.S)
    if not m:
        raise SystemExit(f'{lang}: impact section not found')
    body = m.group(2)
    for a, b in ACCORDING:
        body = body.replace(a, b)
    body = re.sub(r'</div><div class="impact-detail">', '', body)
    if '<p class="hub-label">' not in body:
        body = body.replace('<div class="impact-box">', f'<div class="impact-box"><p class="hub-label">{E(t["label"])}</p>', 1)
    s = s[:m.start()] + f'<section class="sp-hub impact" id="impact">{body}</section>' + ir_block(lang) + saves_block(lang) + s[m.end():]
    # Where card: correct magnitude and add NASA's comparison.
    s = fix_where(s, lang)
    # Last reviewed.
    s = re.sub(r'(<span class="rv-label">[^<]*</span> )<time datetime="[^"]*">[^<]*</time>(<span aria-hidden="true"> · </span><a href="#solution">)[^<]*(</a>)',
               lambda mm: mm.group(1) + f'<time datetime="2026-12">{t["month"]}</time>' + mm.group(2) + t['nsrc'] + mm.group(3), s, count=1)
    # Stylesheets and player script.
    if 'orbits-film.css' not in s:
        s = s.replace('</head>', f'<link rel="stylesheet" href="{p}{FILM_CSS}"><link rel="stylesheet" href="{p}{PAGE_CSS}"></head>', 1)
    if 'nasa-film.js' not in s:
        s = s.replace('</body>', f'<script src="{p}{JS}" defer></script></body>', 1)
    open(path, 'w', encoding='utf-8').write(s)
    print('updated', path)


def transcript_html(lang):
    U = ui(lang)
    note = U['note_en'] if lang == 'en' else U['note_tr']
    rtl = ' dir="rtl"' if lang in ('ar', 'he') else ''
    rows = ''.join(f'<p><b dir="ltr">{clock(t)}</b> {E(d[lang])}</p>' for t, d in CUES)
    return (f'<!doctype html><html lang="{lang}"{rtl}><head><meta charset="utf-8"><title>{E(TITLE)}</title>'
            '<style>body{font:12pt/1.5 "Noto Sans","Noto Sans Arabic","Noto Sans Hebrew",Arial,sans-serif;margin:18mm}'
            'h1{font-size:16pt;margin:0 0 4pt}p{margin:0 0 6pt}.m{color:#333}</style></head><body>'
            f'<h1 lang="en" dir="ltr">{E(TITLE)}</h1><p class="m" lang="en" dir="ltr">{CHANNEL}. July 31, 2026. {LEN}.</p>'
            f'<p class="m" lang="en" dir="ltr">{WATCH}</p><p class="m">{E(note)}</p>'
            f'<p class="m">{E(U["endorse"])}</p>{rows}</body></html>')


def transcript_txt(lang):
    U = ui(lang)
    note = U['note_en'] if lang == 'en' else U['note_tr']
    rows = '\n'.join(f'{clock(t)}  {d[lang]}' for t, d in CUES)
    return f'{TITLE}\n{CHANNEL}. July 31, 2026. {LEN}.\n{WATCH}\n\n{note}\n{U["endorse"]}\n\n{rows}\n'


def main():
    a = os.path.join(ROOT, 'assets', 'courses')
    json.dump(cues_json(), open(os.path.join(a, 'webb-discoveries-cues.json'), 'w', encoding='utf-8'),
              ensure_ascii=False, separators=(',', ':'))
    json.dump({'title': TITLE, 'author_name': CHANNEL, 'width': 1280, 'height': 720},
              open(os.path.join(a, 'webb-discoveries-meta.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    tdir = os.path.join(a, 'transcripts')
    for lang in LANGS:
        open(os.path.join(tdir, f'webb-discoveries-{lang}.txt'), 'w', encoding='utf-8').write(transcript_txt(lang))
        if '--pdf' in sys.argv:
            tmp = f'/tmp/webb-discoveries-{lang}.html'
            open(tmp, 'w', encoding='utf-8').write(transcript_html(lang))
            subprocess.run(['google-chrome', '--headless=new', '--no-sandbox', '--disable-gpu', '--no-pdf-header-footer',
                            '--generate-pdf-document-outline', f'--print-to-pdf={os.path.join(tdir, f"webb-discoveries-{lang}.pdf")}',
                            'file://' + tmp], check=True, capture_output=True)
    for lang in LANGS:
        apply(lang)


if __name__ == '__main__':
    main()
