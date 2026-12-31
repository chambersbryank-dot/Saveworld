#!/usr/bin/env python3
"""Template+ builder (Dec 13 2026). Brings a course page that is already on the AERO 101 shell up to the Calculus I
Template+ standard in all six languages. It is the reusable form of scripts/calc1-template-plus.py, calc1-footnotes.py,
calc1-precalc-toolkit*.py and calc1-lazy-katex.py.

    python3 scripts/tplus.py <cid>            rebuild the six pages from CFG['base'] (idempotent)
    python3 scripts/tplus.py <cid> --check    rebuild into memory only and print the element counts

Course data lives in scripts/courses/<cid>_plus/: course.py (CFG), u1.py … uN.py (U) and toolkit.py (PANELS).
Every string is T(en, fr, es, ar, it, he); plain str = math that reads the same in every language. Original Saving Planets
content: no OpenStax text, problems or figures. Per unit the builder adds, to what the page already has: embedded MIT
OpenCourseWare films (numbered Video captions), extra objectives, a problem-solving roadmap, "Algebra you need", extra worked
examples, a Try it with hint and full solution, a hint on every practice problem, extra practice and misconceptions, the
quiz (20 questions) and flashcards (20 cards) as JSON banks, Go Deeper, and a "Need a refresher?" link into the toolkit.
Course level: Additional Studies toolkit, How to solve it, the Solving Guide card, and the numbered APA 7 Sources list with
in-body superscripts (in-body textbook references are plain text; the link lives only in Sources).
"""
import collections
import html
import importlib
import importlib.util
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
for p in ('scripts/courses', 'scripts'):
    sys.path.insert(0, os.path.join(ROOT, p))
from courses import aero101_watch as AW  # noqa: E402
from courses import aero101_bank as AB  # noqa: E402

_spec = importlib.util.spec_from_file_location('fn', os.path.join(ROOT, 'scripts', 'calc1-footnotes.py'))
FN = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(FN)

LANGS = ['en', 'fr', 'es', 'ar', 'it', 'he']
RTL = {'ar', 'he'}
NODE_PATH = os.environ.get('NODE_PATH', '/workspace/.sp-tools/node_modules')
CC = FN.CC
TERMS = FN.TERMS


CAPTIONS_LINE = {'calc2', 'calc3', 'phys1', 'chem1', 'prog101'}  # courses whose film note is the captions line (Calculus I has its own builder)
CAPTIONS = {
    'en': 'Captions for this lecture are available on YouTube.',
    'fr': 'Les sous-titres de ce cours sont disponibles sur YouTube.',
    'es': 'Los subtítulos de esta clase están disponibles en YouTube.',
    'ar': 'تتوفر الترجمة النصية لهذا الدرس على YouTube.',
    'it': 'I sottotitoli di questa lezione sono disponibili su YouTube.',
    'he': 'הכתוביות להרצאה זו זמינות ב-YouTube.',
}


# Code and output boxes are styled by assets/courses.css (Dec 15 2026: no inline styles, Calc I card look)


TICK = re.compile(r'`([^`]+)`')  # inline code in unit text: `x = 1`


def code_html(code, cls='crs-code'):
    """A code listing or its output, in the markup the course pages already use (ENGR 130, Dec 15 2026)."""
    return f'<pre class="{cls}" dir="ltr"><code>{html.escape(code)}</code></pre>'


def T(en, fr, es, ar, it, he):
    return {'en': en, 'fr': fr, 'es': es, 'ar': ar, 'it': it, 'he': he}


def L(x, lang):
    return x[lang] if isinstance(x, dict) else x


def E(s):
    return html.escape(s, quote=False)


def EA(s):
    return html.escape(s, quote=True)


# ---------- shared labels (same wording as Calculus I) ----------
LAB = {
    'roadmap': T('Problem-solving roadmap', 'Feuille de route pour résoudre', 'Hoja de ruta para resolver', 'خريطة طريق للحل', 'Percorso di risoluzione', 'מפת דרכים לפתרון'),
    'roadmap_lead': T('Use these steps in order on every problem in this unit.', 'Suivez ces étapes dans l’ordre pour chaque problème de cette unité.', 'Sigue estos pasos en orden en cada problema de esta unidad.', 'اتبع هذه الخطوات بالترتيب في كل مسألة من هذه الوحدة.', 'Segui questi passi in ordine in ogni problema di questa unità.', 'פעלו לפי השלבים האלה לפי הסדר בכל בעיה ביחידה הזאת.'),
    'algebra': T('Algebra you need', 'L’algèbre dont vous avez besoin', 'El álgebra que necesitas', 'الجبر الذي تحتاجه', 'L’algebra che ti serve', 'האלגברה שתצטרכו'),
    'tryit': T('Try it: finish the steps', 'À vous : terminez les étapes', 'Tu turno: termina los pasos', 'جرّب بنفسك: أكمل الخطوات', 'Prova tu: completa i passi', 'נסו בעצמכם: השלימו את השלבים'),
    'tryit_lead': T('The first steps are done for you. Finish the rest on paper, open the hint only if you are stuck, then check the full solution.', 'Les premières étapes sont faites. Terminez sur papier, ouvrez l’indice seulement si vous bloquez, puis vérifiez la solution complète.', 'Los primeros pasos ya están hechos. Termina el resto en papel, abre la pista solo si te atascas y luego revisa la solución completa.', 'الخطوات الأولى محلولة لك. أكمل الباقي على الورق، وافتح التلميح فقط إذا تعثّرت، ثم راجع الحل الكامل.', 'I primi passi sono già fatti. Completa il resto su carta, apri il suggerimento solo se sei bloccato, poi controlla la soluzione completa.', 'השלבים הראשונים כבר פתורים. השלימו את השאר על דף, פתחו את הרמז רק אם נתקעתם, ואז בדקו את הפתרון המלא.'),
    'your_turn': T('Your turn:', 'À vous :', 'Tu turno:', 'دورك:', 'Tocca a te:', 'תורכם:'),
    'hint': T('Show a hint', 'Afficher un indice', 'Mostrar una pista', 'اعرض تلميحًا', 'Mostra un suggerimento', 'הצג רמז'),
    'full': T('Show the full solution', 'Afficher la solution complète', 'Mostrar la solución completa', 'اعرض الحل الكامل', 'Mostra la soluzione completa', 'הצג את הפתרון המלא'),
    'key': T('Key idea', 'Idée clé', 'Idea clave', 'فكرة أساسية', 'Idea chiave', 'רעיון מרכזי'),
    'ex': T('Example', 'Exemple', 'Ejemplo', 'مثال', 'Esempio', 'דוגמה'),
    'mis': T('Common mistake:', 'Erreur fréquente :', 'Error común:', 'خطأ شائع:', 'Errore comune:', 'טעות נפוצה:'),
    'fix': T('Instead:', 'À retenir :', 'Lo correcto:', 'الصواب:', 'Invece:', 'הדרך הנכונה:'),
    'deeper_tb': T('Go deeper in the textbook', 'Pour approfondir dans le manuel', 'Profundiza en el libro de texto', 'تعمّق في الكتاب المقرر', 'Approfondisci nel libro di testo', 'להעמקה בספר הלימוד'),
    'eng': T('', ' (en anglais)', ' (en inglés)', ' (باللغة الإنجليزية)', ' (in inglese)', ' (באנגלית)'),
    'deeper': T('Go Deeper', 'Pour approfondir', 'Para profundizar', 'للتعمّق', 'Per approfondire', 'להעמקה'),
    'guide_h': T('Companion solving guide', 'Guide de résolution compagnon', 'Guía de resolución complementaria', 'دليل الحل المرافق', 'Guida alla risoluzione di accompagnamento', 'מדריך פתרון נלווה'),
    'how_t': T('How to solve it', 'Comment résoudre', 'Cómo resolverlo', 'كيف تحلّها', 'Come risolverlo', 'איך פותרים'),
}
DEEPER_SVG = ('<svg class="crs-deeper-i" viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
              '<path fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round" '
              'd="M12 6.2C10.6 4.8 8.4 4 6 4H4.5v14H6c2.2 0 4.2.7 6 2 1.8-1.3 3.8-2 6-2h1.5V4H18c-2.4 0-4.6.8-6 2.2z"/>'
              '<path fill="none" stroke="currentColor" stroke-width="1.6" d="M12 6.2v13.8"/></svg>')
MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']
MON3 = ['Jan.', 'Feb.', 'Mar.', 'Apr.', 'May', 'June', 'July', 'Aug.', 'Sept.', 'Oct.', 'Nov.', 'Dec.']

# ---------- RTL: the same math-run finder build-courses.py uses ----------
_src = open('scripts/build-courses.py', encoding='utf8').read()
BIDI = {'re': re}
exec(_src[_src.index('_FTOK = r"'):_src.index('def bidi(h):')], BIDI)
RTL_CH = re.compile('[\u0590-\u06ff]')


def bidi_html(h):
    keep = []

    def hold(m):
        keep.append(m.group(0))
        return f'\x00{len(keep) - 1}\x00'
    h = re.sub(r'<div class="crs-math">.*?</div>|<(script|style|pre|code|template)\b.*?</\1>|<bdi\b.*?</bdi>|<svg\b.*?</svg>|<figure class="crs-film.*?</figure>', hold, h, flags=re.S)
    h = re.sub(r'>([^<\x00]+)<', lambda m: '>' + BIDI['_FRUN'].sub(BIDI['_wrap_run'], m.group(1)) + '<', h)
    return re.sub(r'\x00(\d+)\x00', lambda m: keep[int(m.group(1))], h)


def iso(t, lang):
    """Plain text for the JSON banks (check.js uses textContent): LTR isolates around math in ar/he."""
    if lang not in RTL or not t:
        return t
    if not RTL_CH.search(t):
        return '\u2066' + t + '\u2069'
    w = BIDI['_FRUN'].sub(BIDI['_wrap_run'], html.escape(t, quote=False))
    return html.unescape(w.replace('<bdi dir="ltr">', '\u2066').replace('</bdi>', '\u2069'))


def h2t(h, lang):
    if lang in RTL:
        h = re.sub(r'<bdi[^>]*>(.*?)</bdi>', '\u2066\\1\u2069', h, flags=re.S)
    return html.unescape(re.sub(r'<[^>]+>', '', h)).strip()


# ---------- HTML helpers ----------
def elem(s, start):
    tag = re.match(r'<(\w+)', s[start:]).group(1)
    depth = 0
    for m in re.finditer(rf'<(/?){tag}\b[^>]*>', s[start:]):
        depth += -1 if m.group(1) else 1
        if depth == 0:
            return s[start:start + m.end()]
    raise ValueError('unclosed ' + tag)


def lis(block):
    out, depth, st = [], 0, None
    for m in re.finditer(r'<(/?)li\b[^>]*>', block):
        if not m.group(1):
            if depth == 0:
                st = m.end()
            depth += 1
        else:
            depth -= 1
            if depth == 0:
                out.append(block[st:m.start()])
    return out


TEX = []


def tex_slot(tex):
    TEX.append(tex)
    return f'\x01EQ{len(TEX) - 1}\x01'



# Dec 16 2026 (Chief of Staff review of Physics II): raw "X_L" subscripts in visible text become X<sub>L</sub>.
# Only text nodes in <body> outside script/style/title/template/annotation/svg are touched, and never a word holding a URL.
# a subscript is one capital with its lower-case/digit tail (v_A1, a_Gx) or a lower-case/digit run that stops at a capital (A_yB_y, nqv_dA)
SUB_RE = re.compile(r'(?<=[A-Za-zΑ-Ωα-ωϕεθΦΔμ₀₁₂])_([A-Z]/[A-Z](?![A-Za-z])|[A-Z][a-z0-9]*|[a-z0-9]+)')  # r_B/A: B relative to A


def sub_text(t):
    return re.sub(r'\S+', lambda w: w.group(0) if re.search(r'https?:|www\.|[?&]v=|youtu|\.json|\.webp', w.group(0)) else SUB_RE.sub(r'<sub>\1</sub>', w.group(0)), t)


def sub_html(s):
    b = s.find('<body')
    out, i, skip = [s[:b]], b, []
    for m in re.finditer(r'<(/?)(script|style|title|template|annotation|svg|textarea)\b[^>]*>|<[^>]*>', s[b:]):
        j = b + m.start()
        if not skip:
            out.append(sub_text(s[i:j]))
        else:
            out.append(s[i:j])
        out.append(m.group(0))
        i = b + m.end()
        if m.group(2):
            if m.group(1):
                if skip and skip[-1] == m.group(2):
                    skip.pop()
            elif not m.group(0).endswith('/>'):
                skip.append(m.group(2))
    out.append(sub_text(s[i:]) if not skip else s[i:])
    return ''.join(out)


def sub_banks(banks):
    for n, (quiz, cards) in banks.items():
        for q in quiz:
            for k in ('q', 'why'):
                q[k] = sub_text(q[k])
            if 'opts' in q:
                q['opts'] = [sub_text(o) for o in q['opts']]
        for c in cards:
            c['f'], c['b'] = sub_text(c['f']), sub_text(c['b'])
    return banks

def render_tex(pages):
    if not TEX:
        return pages
    env = dict(os.environ, NODE_PATH=NODE_PATH)
    out = subprocess.run(['node', 'scripts/katex-render.cjs'], input=json.dumps(TEX), capture_output=True, text=True, env=env, check=True).stdout
    rendered = json.loads(out)
    return {k: re.sub(r'\x01EQ(\d+)\x01', lambda m: rendered[int(m.group(1))], v) for k, v in pages.items()}


def lazy_katex(s):
    """Same as calc1-lazy-katex.py: every pre-rendered formula waits in <template class="crs-kx">."""
    OPEN = '<div class="crs-math">'
    out, i = [], 0
    while True:
        j = s.find(OPEN, i)
        if j < 0:
            out.append(s[i:])
            break
        k = j + len(OPEN)
        e = s.find('</div>', k)
        inner = s[k:e]
        assert '<div' not in inner
        out.append(s[i:k])
        out.append(inner if inner.startswith('<template') else '<template class="crs-kx">' + inner + '</template>')
        out.append('</div>')
        i = e + 6
    return ''.join(out)


CLOSED_SKIP = ('<style id="crs-closed-skip">.crs details:not([open])>:not(summary){display:none}'
               '@media print{html body.toc-sub.crs-page main#main>.crs[class]{display:block!important}}</style>')


def course_scripts(s, lang):
    """The film player (nasa-film.js) and the quiz/flashcard app (check.js), as on Calculus I. Without them the
    posters, Start buttons and decks render but do nothing."""
    if 'assets/courses/check.js' in s:
        return s
    pre = '' if lang == 'en' else '../'
    m = re.search(r'assets/courses\.js\?v=[^"]+" defer></script>', s)
    add = (f'<script src="{pre}assets/courses/nasa-film.js?v=20261209a" defer></script>'
           f'<script src="{pre}assets/courses/check.js?v=20261228a" defer></script>')
    return s[:m.end()] + add + s[m.end():]


class Course:
    def __init__(self, cid):
        self.cid = cid
        pkg = f'{cid}_plus'
        self.mod = importlib.import_module(f'{pkg}.course')
        self.CFG = self.mod.CFG
        self.UNITS = []
        for i in range(1, self.CFG['units'] + 1):
            try:
                self.UNITS.append(importlib.import_module(f'{pkg}.u{i}').U)
            except ModuleNotFoundError:
                if '--check' not in sys.argv and '--draft' not in sys.argv:
                    raise
                self.UNITS.append(None)  # draft run: unit data not written yet
        self.PANELS = importlib.import_module(f'{pkg}.toolkit').PANELS
        self.page = self.CFG['page']

    # ---------- base page ----------
    def base(self, lang):
        p = self.page if lang == 'en' else f'{lang}/{self.page}'
        s = subprocess.run(['git', 'show', f'{self.CFG["base"]}:{p}'], capture_output=True, text=True, check=True).stdout
        for x, y in self.CFG.get('base_fix', []):  # fixes to the old page's own text (for example a source that does not say what it is cited for)
            s = s.replace(x, y)
        for old, new in self.CFG.get('tex_fix', []):  # a corrected display equation: re-rendered with KaTeX (Dec 16 2026)
            ann = '<annotation encoding="application/x-tex">' + html.escape(old, quote=False) + '</annotation>'
            while ann in s:
                i = s.index(ann)
                a0 = s.rindex('<span class="katex-display">', 0, i)
                b0 = s.index('</div>', i)
                r = subprocess.run(['node', 'scripts/katex-render.cjs'], input=json.dumps([new]), capture_output=True, text=True, check=True, cwd=ROOT)
                s = s[:a0] + json.loads(r.stdout)[0] + s[b0:]
        return s

    def labels(self, s):
        i = s.index('<section class="crs-unit" id="u1"')
        u = s[i:s.index('</section></details>', i)]
        H = {}
        H['worked'] = re.search(r'<h3>([^<]*)</h3><div class="crs-card crs-worked">', u).group(1)
        w = elem(u, u.index('<div class="crs-card crs-worked">'))
        H['ex'] = re.search(r'<strong>(.*?)\d+\.\d+</strong>', w).group(1)
        H['steps'] = re.search(r'<summary class="btn">(.*?)</summary>', w).group(1)
        H['ans'] = re.search(r'<p class="crs-ans"><strong>(.*?)</strong>', w).group(1)
        pr = u[u.index('<ol class="crs-prac">'):]
        H['show'] = re.search(r'<summary class="btn">(.*?)</summary>', pr).group(1)
        H['prac'] = re.search(r'<h3>([^<]*)</h3><p>[^<]*</p><ol class="crs-prac">', u).group(1)
        H['work'] = re.search(r'<h3>[^<]*</h3><p>([^<]*)</p><ol class="crs-prac">', u).group(1)
        mi = u[u.index('<ul class="crs-mis">'):]
        H['myth'] = re.search(r'<span class="crs-x">(.*?)</span>', mi).group(1)
        H['act'] = re.search(r'<span class="crs-ok">(.*?)</span>', mi).group(1)
        H['fc'] = re.search(r'<h3>([^<]*)</h3><div class="crs-fc"', u).group(1)
        H['quiz'] = re.search(r'<h3>([^<]*)</h3><form class="crs-quiz"', u).group(1)
        H['back'] = re.search(r'<a class="sol-top-a" href="#top">(.*?)</a>', s).group(1)
        m = re.search(r'<p(?: class="crs-out-lab")?><strong>([^<:]*):?</strong></p><pre class="crs-out"', s)
        H['out'] = m.group(1) if m else ''  # "Output", on courses with code (ENGR 130)
        return H

    # ---------- films ----------
    def vid(self, fid, tier, why):
        if fid not in self.CFG['films']:  # never guess a film's length or date (ENGR 130 reads them from film_meta.json)
            raise SystemExit(f'film {fid}: no title/length/upload date yet; run .github/workflows/film-posters.yml '
                             f'(needs the YOUTUBE_API_KEY secret) or fill scripts/courses/film_meta.json')
        title, source, secs, date = self.CFG['films'][fid]
        return {'tier': tier, 'id': fid, 'length': f'{secs // 60}:{secs % 60:02d}' if secs < 3600 else f'{secs // 3600}:{secs % 3600 // 60:02d}:{secs % 60:02d}',
                'kind': 'mit', 'title': title, 'page': 'https://www.youtube.com/watch?v=' + fid, 'source': source, 'why': why, 'date': date}

    def player(self, lang, v):
        p = AW._player(lang, v)
        y, mo, d = (int(x) for x in v['date'].split('-'))
        p = p.replace('(n.d.)', f'({y}, {MONTHS[mo - 1]} {d})').replace(', n.d., ', f', {d} {MON3[mo - 1]} {y}, ')
        p = p.replace(f'<p class="crs-film-note">{E(AW.CITE_ND[lang])}</p>', '', 1)
        if self.cid in CAPTIONS_LINE:  # Dec 13 2026 (Bryan): one plain captions line, as on Calculus I (#638)
            p = p.replace(f'<p class="crs-film-note">{E(AW.MISSING[lang])}</p>', f'<p class="crs-film-note">{E(CAPTIONS[lang])}</p>')
        p = p.replace('<figure class="crs-film crs-film-deep" data-id=', '<figure class="crs-film crs-film-deep" data-cc="1" data-id=', 1)
        fm = next((m for k, m in self.CFG.get('film_meta', {}).items() if k in v['source']), None)
        if fm:  # series with its own license and terms (Open Yale Courses): swap the MIT license and terms links in the credit line
            assert f'href="{AW.CC}" rel="noopener license">CC BY-NC-SA 4.0</a>' in p and f'href="{AW.OCW_TERMS}"' in p
            p = p.replace(f'href="{AW.CC}" rel="noopener license">CC BY-NC-SA 4.0</a>', f'href="{fm["lic_url"]}" rel="noopener license">{fm["lic"]}</a>')
            p = p.replace(f'href="{AW.OCW_TERMS}"', f'href="{fm["terms_url"]}"')
        poster = self.CFG.get('posters', {}).get(v['id'])
        if poster:  # Dec 13 rule: no new media in the repo; posters are served from R2
            p = re.sub(r'src="(?:\.\./)?assets/courses/posters/' + re.escape(v['id']) + r'\.webp"', f'src="{poster}"', p)
        assert 'n.d.' not in p, v['id']
        return p

    def films_html(self, lang, n, vids):
        Lb = AW.LABELS[lang]
        if not vids:
            return ''
        v = vids[0]
        out = [f'<div class="crs-film-feature" id="u{n}-watch">{self.player(lang, v)}<h4>{E(Lb[v["tier"]])}</h4>'
               f'<p><a href="{EA(v["page"])}" rel="noopener" lang="en">{E(v["title"])}</a> ({E(AW._shared(lang, "in English"))})</p>'
               f'<p>{E(v["why"][lang])}</p></div>']
        more = vids[1:]
        if more:
            label, count = E(Lb['box']), E(Lb['count'].format(n=len(more)))
            out.append(f'<section class="crs-watch" aria-label="{label}, {count}"><h3>{label} <span class="crs-watch-n"><bdi dir="ltr">{len(more)}</bdi></span></h3>')
            for v in more:
                out.append(f'<div class="crs-watch-tier">{self.player(lang, v)}<h4>{E(Lb[v["tier"]])}</h4>'
                           f'<p><a href="{EA(v["page"])}" rel="noopener" lang="en">{E(v["title"])}</a> ({E(AW._shared(lang, "in English"))})</p>'
                           f'<p>{E(v["why"][lang])}</p></div>')
            out.append('</section>')
        return ''.join(out)

    # ---------- one unit ----------
    def unit(self, lang, n, u, s, H):
        t = lambda x: TICK.sub(r'<bdi dir="ltr">\1</bdi>', E(L(x, lang)))  # noqa: E731  `code` stays left to right, untouched by French spacing
        a = s.index(f'<section class="crs-unit" id="u{n}"')
        b = s.index('</section></details>', a)
        x = s[a:b]
        # 1. lecture links become embedded films
        x = re.sub(r'<div class="crs-lec">.*?</div>', '', x, flags=re.S)
        k = x.index('</p>', x.index('<p class="crs-kicker">')) + 4
        ref = ''
        if u.get('refresh'):
            links = [f'<a href="#{pid}">{t(self.panel(pid)["short"])}</a>' for pid in u['refresh']]
            joined = links[0] if len(links) == 1 else (', '.join(links[:-1]) + L(self.CFG['and'], lang) + links[-1])
            ref = f'<p class="crs-refresh">{L(self.CFG["refresh"], lang).format(links=joined)}</p>'
        # Dec 16 2026 (owner: keep building): a film whose length and date are not in yet is left out until they arrive, never guessed
        vids = [self.vid(f, tier, why) for f, tier, why in u['films'] if f not in self.CFG.get('films_pending', ())]
        x = x[:k] + ref + self.films_html(lang, n, vids) + x[k:]
        # 2. objectives
        i = x.index('<ul class="crs-obj">')
        j = i + len(elem(x, i)) - len('</ul>')
        x = x[:j] + ''.join(f'<li>{t(o)}</li>' for o in u.get('obj_add', [])) + x[j:]
        # 3. roadmap + algebra before the worked examples
        def alg(a):  # a code line, a multi-line listing, or a tuple mixing code (str, kept left to right) with words (L dict)
            if isinstance(a, tuple):
                return ' '.join(f'<bdi dir="ltr">{E(p)}</bdi>' if isinstance(p, str) else t(p) for p in a)
            return code_html(a) if '\n' in a else f'<bdi dir="ltr">{E(a)}</bdi>'
        i = x.index(f'<h3>{H["worked"]}</h3>')
        road = (f'<h3>{t(LAB["roadmap"])}</h3><p>{t(LAB["roadmap_lead"])}</p><ol class="crs-how">' + ''.join(f'<li>{t(r)}</li>' for r in u['roadmap']) +
                f'</ol><h3>{t(self.lab("algebra"))}</h3><ul class="crs-how">' + ''.join(f'<li>{alg(a)}</li>' for a in u['algebra']) + '</ul>')
        x = x[:i] + road + x[i:]
        # 4. extra worked examples + Try it, after the last worked card
        cards = [m.start() for m in re.finditer(r'<div class="crs-card crs-worked">', x)]
        last = cards[-1] + len(elem(x, cards[-1]))
        k0 = len(cards)
        add = []
        for kk, w in enumerate(u.get('worked_add', []), k0 + 1):
            add.append(f'<div class="crs-card crs-worked"><p class="crs-q"><strong>{H["ex"]}{n}.{kk}</strong> {t(w["q"])}</p>'
                       + (code_html(w['code']) if w.get('code') else '') +
                       f'<details><summary class="btn">{H["steps"]}</summary><ol>' + ''.join(f'<li>{t(st)}</li>' for st in w['steps']) + '</ol>'
                       + (f'<div class="crs-ans crs-outbox"><p class="crs-out-lab"><strong>{H["out"]}:</strong></p>' + code_html(w['out'], 'crs-out') + '</div>' if w.get('out') else '') +
                       f'<p class="crs-ans"><strong>{H["ans"]}</strong> {t(w["a"])}</p></details></div>')
        ti = u['tryit']
        add.append(f'<h3>{t(LAB["tryit"])}</h3><div class="crs-card crs-worked crs-tryit"><p class="crs-q">{t(ti["q"])}</p>'
                   + (code_html(ti['code']) if ti.get('code') else '') +
                   f'<p>{t(LAB["tryit_lead"])}</p><ol>' + ''.join(f'<li>{t(st)}</li>' for st in ti['given']) +
                   f'<li>{t(LAB["your_turn"])} …</li></ol>'
                   f'<details><summary class="btn">{t(LAB["hint"])}</summary><p>{t(ti["hint"])}</p></details>'
                   f'<details><summary class="btn">{t(LAB["full"])}</summary><ol>' + ''.join(f'<li>{t(st)}</li>' for st in ti['sol']) + '</ol>'
                   + (code_html(ti['sol_code']) if ti.get('sol_code') else '')
                   + (f'<div class="crs-ans crs-outbox"><p class="crs-out-lab"><strong>{H["out"]}:</strong></p>' + code_html(ti['out'], 'crs-out') + '</div>' if ti.get('out') else '') +
                   f'<p class="crs-ans"><strong>{H["ans"]}</strong> {t(ti["a"])}</p></details></div>')
        x = x[:last] + ''.join(add) + x[last:]
        # 5. practice: a hint on every existing problem, then the new problems
        i = x.index('<ol class="crs-prac">')
        blk = elem(x, i)
        items = lis(blk[blk.index('>') + 1:-5])
        hints = u['hints']
        assert len(hints) == len(items), (n, len(hints), len(items))
        new = []
        for it, hnt in zip(items, hints):
            d = it.index('<details>')
            new.append(f'<li>{it[:d]}<details><summary class="btn">{t(LAB["hint"])}</summary><p>{t(hnt)}</p></details>{it[d:]}</li>')
        for q, hnt, ans in u.get('prac_add', []):
            new.append(f'<li><p>{t(q)}</p><details><summary class="btn">{t(LAB["hint"])}</summary><p>{t(hnt)}</p></details>'
                       f'<details><summary class="btn">{H["show"]}</summary><p>{t(ans)}</p></details></li>')
        x = x[:i] + '<ol class="crs-prac">' + ''.join(new) + '</ol>' + x[i + len(blk):]
        # 6. misconceptions
        i = x.index('<ul class="crs-mis">')
        j = i + len(elem(x, i)) - len('</ul>')
        x = x[:j] + ''.join(f'<li><p><span class="crs-x">{H["myth"]}</span> {t(m1)}</p><p><span class="crs-ok">{H["act"]}</span> {t(m2)}</p></li>'
                            for m1, m2 in u.get('misc_add', [])) + x[j:]
        # 7. flashcards and quiz become the JSON-bank apps (Calculus I style)
        i = x.index('<div class="crs-fc"')
        fc = elem(x, i)
        old_cards = re.findall(r'<p class="crs-fc-f">(.*?)</p><p class="crs-fc-b">(.*?)</p>', fc, re.S)
        cards = [{'f': h2t(f, lang), 'b': h2t(bk, lang)} for f, bk in old_cards]
        cards += [{'f': iso(L(c['f'], lang), lang), 'b': iso(L(c['b'], lang), lang)} for c in u['cards_add']]
        i2 = x.index('<form class="crs-quiz"')
        form = elem(x, i2)
        sec = u['sec']
        src, srcname = self.sec_src(sec)
        quiz = []
        for f in re.finditer(r'<fieldset data-ok="(\d+)">(.*?)</fieldset>', form, re.S):
            body = f.group(2)
            q = re.sub(r'^\s*(?:<bdi[^>]*>)?\d+(?:</bdi>)?[.)]\s*', '', re.search(r'<legend>(.*?)</legend>', body, re.S).group(1))
            opts = re.findall(r'<label><input[^>]*>\s*(.*?)</label>', body, re.S)
            why = re.search(r'<p class="crs-why"[^>]*>(.*?)</p>', body, re.S).group(1)
            k1 = len(quiz) + 1
            s1 = u.get('quiz_sec', {}).get(k1)  # Dec 16 2026: an original question can cite its own section
            q_src, q_name = (self.sec_src(s1) if s1 else (src, srcname))
            why_t = L(u['quiz_why'][k1], lang) if k1 in u.get('quiz_why', {}) else h2t(why, lang)
            quiz.append({'type': 'mc', 'topic': L(u['title'], lang), 'q': h2t(q, lang), 'opts': [h2t(o, lang) for o in opts],
                         'ok': int(f.group(1)), 'why': why_t, 'src': q_src, 'srcName': q_name})
        for j, qq in enumerate(u['quiz_add']):
            s2 = qq.get('sec') or sec
            q_src, q_name = self.sec_src(s2)
            item = {'type': qq['type'], 'topic': L(u['title'], lang), 'q': iso(L(qq['q'], lang), lang), 'ok': qq['ok'],
                    'why': iso(L(qq['why'], lang), lang), 'src': q_src, 'srcName': q_name}
            if qq['type'] == 'mc':
                item['opts'] = [iso(L(o, lang), lang) for o in qq['opts']]
                if self.CFG.get('spread_ok'):
                    # Dec 16 2026 (Chief of Staff review): the unit files list the right answer first; spread it over
                    # the positions so a printed quiz does not give it away. Same rotation in every language.
                    k = len(item['opts'])
                    pos = (j + n) % k
                    if self.CFG['spread_ok'] == 'balance':
                        # Dec 17 2026 (pre-review checklist): count the unit's original questions too and give each new one
                        # the least-used position (ties in the rotation order above), so the unit as a whole is spread.
                        used = collections.Counter(q['ok'] for q in quiz if q['type'] == 'mc' and len(q['opts']) == k)
                        pos = min(((pos + t) % k for t in range(k)), key=lambda x: used[x])
                    sh = (pos - item['ok']) % k
                    item['opts'] = item['opts'][-sh:] + item['opts'][:-sh] if sh else item['opts']
                    item['ok'] = (item['ok'] + sh) % k
            quiz.append(item)
        for q in quiz:
            if q['type'] == 'mc':
                assert 0 <= q['ok'] < len(q['opts']) and len(set(q['opts'])) == len(q['opts']), (n, q['q'], q['opts'])
            else:
                assert isinstance(q['ok'], bool), (n, q['q'])
        pre = '' if lang == 'en' else '../'
        srcp = f'{pre}assets/courses/{self.cid}/u{n}.{lang}.json'
        deck = (f'<div class="crs-deck" data-unit="u{n}" data-src="{srcp}" data-kind="cards"><p class="crs-start-lead">{AB.lead(lang, "cards", len(cards), 8)}</p>'
                f'<button type="button" class="btn crs-btn crs-go">{AB.START[lang]}</button></div>')
        app = (f'<div class="crs-quizapp" data-unit="u{n}" data-src="{srcp}"><p class="crs-start-lead">{AB.lead(lang, "quiz", len(quiz), 15)}</p>'
               f'<button type="button" class="btn crs-btn crs-go">{AB.START[lang]}</button></div>')
        x = x.replace(fc, deck, 1).replace(form, app, 1)
        # 8. Go Deeper before the Classroom slot; extra free texts
        ine = '' if lang == 'en' else f' ({E(AW._shared(lang, "in English"))})'
        items = ''.join(f'<li><a href="{EA(url)}" rel="noopener" lang="en">{self.wrapname(nm, lang)}</a>{ine}: {t(desc)}</li>' for nm, url, desc in u['deeper'])
        gd = f'<details class="crs-deeper"><summary class="btn">{DEEPER_SVG}<h3>{t(LAB["deeper"])}</h3></summary><ul class="crs-res">{items}</ul></details>'
        i = x.index('<div class="gc-slot"')
        x = x[:i] + gd + x[i:]
        if u.get('free_add'):
            j = x.rindex('</ul>')
            x = x[:j] + ''.join(f'<li><a href="{EA(self.osx(sc)[1])}" rel="noopener">{self.wrapname(self.osx(sc)[0], lang)}</a>: {t(desc)}</li>' for sc, desc in u['free_add']) + x[j:]
        if lang in RTL:
            x = bidi_html(x)
        return s[:a] + x + s[b:], quiz, cards

    def wrapname(self, nm, lang):
        return f'<bdi dir="ltr">{E(nm)}</bdi>' if lang in RTL else E(nm)

    def osx(self, sec):
        BK = self.CFG['book']
        if BK.get('kind') == 'notes':  # no OpenStax text: open lecture notes, one URL per section, cited from CFG['web']
            title, url = BK['secs'][sec]
            return (f'{BK["short"]}, {title}', url)
        title = self.CFG['book']['secs'][sec]
        slug = self.CFG['book'].get('slug', {}).get(sec) or (sec.replace('.', '-') + '-' + re.sub(r'[^a-z0-9]+', '-', title.lower()).strip('-'))
        return (f'{self.CFG["book"]["short"]}, {sec} {title}', self.CFG['book']['pages'] + slug)

    def sec_src(self, sec):
        """a quiz item's source: a section of the course book, or ('book key', section) in another book -> (url, name)"""
        if isinstance(sec, tuple):
            B = self.CFG['other_books'][sec[0]]
            return self.osx_any(sec)[1], f'{B.get("name", B["short"])}, {sec[1]}'
        if sec.startswith('https://'):  # Dec 16 2026 (Circuits): a topic the course book does not cover cites a free lecture in CFG['web']
            W = self.CFG['web'][sec]
            return sec, f'{W[3].split("]. ", 1)[-1]}, {W[2]}'
        return self.osx(sec)[1], f'{self.CFG["book"]["name"]}, {sec}'

    def lab(self, k):
        """a fixed label, or the course's own (ENGR 130: "Python you need" for "Algebra you need")"""
        return self.CFG.get('lab', {}).get(k, LAB[k])

    def panel(self, pid):
        return [p for p in self.PANELS if p['id'] == pid][0]

    # ---------- course level ----------
    def toolkit(self, lang, H):
        t = lambda x: TICK.sub(r'<bdi dir="ltr">\1</bdi>', E(L(x, lang)))  # noqa: E731  `code` stays left to right, untouched by French spacing
        C = self.CFG['toolkit']
        tid = C['id']
        out = [f'<div class="sp-fold sp-hub sp-stick" data-stick="calc"><details class="crs-fold" id="{tid}"><summary class="btn">'
               f'<h2 id="{tid}-h">{t(C["title"])}</h2></summary><section class="crs-toolkit" aria-labelledby="{tid}-h"><p>{t(C["intro"])}</p>']
        for p in self.PANELS:
            b = [f'<details class="crs-deeper crs-tk" id="{p["id"]}"><summary class="btn"><h3>{t(p["title"])}</h3></summary><div class="crs-tk-body">']
            b += [f'<p>{t(e)}</p>' for e in p['explain']]
            if p.get('tex'):  # a panel about code (ENGR 130) has no key formula
                b.append(f'<h4>{t(LAB["key"])}</h4><figure class="crs-eq"><div class="crs-math">{tex_slot(p["tex"])}</div><p class="crs-eqtext" dir="ltr">{E(p["textx"])}</p></figure>')
            b.append(f'<h4>{H["worked"]}</h4>')
            for k, e in enumerate(p['examples'], 1):
                b.append(f'<div class="crs-card crs-worked"><p class="crs-q"><strong>{t(LAB["ex"])} <bdi dir="ltr">{k}</bdi></strong> {t(e["q"])}</p>'
                         + (code_html(e['code']) if e.get('code') else '') +
                         f'<details><summary class="btn">{H["steps"]}</summary><ol>' + ''.join(f'<li>{t(st)}</li>' for st in e['steps']) + '</ol>'
                         + (f'<div class="crs-ans crs-outbox"><p class="crs-out-lab"><strong>{H["out"]}:</strong></p>' + code_html(e['out'], 'crs-out') + '</div>' if e.get('out') else '') +
                         f'<p class="crs-ans"><strong>{H["ans"]}</strong> {t(e["a"])}</p></details></div>')
            b.append(f'<h4>{H["prac"]}</h4><p>{H["work"]}</p><ol class="crs-prac">')
            for q, hnt, ans in p['practice']:
                b.append(f'<li><p>{t(q)}</p><details><summary class="btn">{t(LAB["hint"])}</summary><p>{t(hnt)}</p></details>'
                         f'<details><summary class="btn">{H["show"]}</summary><p>{t(ans)}</p></details></li>')
            b.append('</ol>')
            m1, m2 = p['mistake']
            b.append(f'<ul class="crs-mis"><li><p><span class="crs-x">{t(LAB["mis"])}</span> {t(m1)}</p><p><span class="crs-ok">{t(LAB["fix"])}</span> {t(m2)}</p></li></ul>')
            nm, url = self.osx_any(p['read'])
            b.append(f'<p class="crs-tk-deeper"><strong>{t(self.lab("deeper_tb"))}:</strong> <a href="{EA(url)}" rel="noopener">{E(nm)}</a>{t(LAB["eng"])}.</p>')
            b.append('</div></details>')
            out.append(''.join(b))
        out.append(f'</section></details><p class="sol-top"><a class="sol-top-a" href="#top">{H["back"]}</a></p></div>')
        h = ''.join(out)
        return bidi_html(h) if lang in RTL else h

    def osx_any(self, ref):
        """('book key', section) or a plain section of the course book -> (name, url)."""
        if isinstance(ref, tuple):
            bk, sec = ref
            B = self.CFG['other_books'][bk]
            title = B['secs'][sec]
            slug = B.get('slug', {}).get(sec) or (sec.replace('.', '-') + '-' + re.sub(r'[^a-z0-9]+', '-', title.lower()).strip('-'))
            return (f'{B["short"]}, {sec} {title}', B['pages'] + slug)
        return self.osx(ref)

    def how(self, lang, H):
        t = lambda x: TICK.sub(r'<bdi dir="ltr">\1</bdi>', E(L(x, lang)))  # noqa: E731  `code` stays left to right, untouched by French spacing
        C = self.CFG['how']
        body = f'<p>{t(C["lead"])}</p><ol class="crs-how">' + ''.join(f'<li>{t(x)}</li>' for x in C['steps']) + '</ol>'
        body += f'<p>{t(C["after"])}</p>'
        h = (f'<div class="sp-fold sp-hub sp-stick" data-stick="calc"><details class="crs-fold"><summary class="btn"><h2>{t(LAB["how_t"])}</h2></summary>'
             f'<section id="how-to-solve">{body}</section></details><p class="sol-top"><a class="sol-top-a" href="#top">{H["back"]}</a></p></div>')
        return bidi_html(h) if lang in RTL else h

    def guide_card(self, lang):
        G = self.CFG.get('guide')
        if not G or lang not in G.get('urls', {}):
            return ''
        url, pages = G['urls'][lang]
        txt = L(G['card'], lang).format(pages=pages)
        h = (f'<div class="crs-book" id="solving-guide"><h3>{E(L(LAB["guide_h"], lang))}</h3><p><a href="{EA(url)}" type="application/pdf">'
             f'{E(L(G["title"], lang))}</a> {E(txt)}</p></div>')
        return bidi_html(h) if lang in RTL else h

    # ---------- footnotes: superscripts + numbered APA 7 Sources ----------
    def footnotes(self, lang, s):
        tr = FN.T[lang]
        reg = FN.Reg(tr)
        BK = self.CFG['book']
        books = {B['pages']: B for B in [BK, *self.CFG.get('other_books', {}).values()] if B.get('kind') != 'notes'}
        WEB = self.CFG['web']

        def book_of(url):
            for pre, B in books.items():
                if url.startswith(pre):
                    return B
            raise KeyError(url)

        def osx_cite(url, text):
            B = book_of(url)
            m = re.match(r'.*?,\s*([\d.]+)\s+(.*)$', html.unescape(text))
            if not m:  # a link to the book as a whole (for example its introduction page) cites the book
                return book_cite(B)
            sec = m.group(1)
            title = FN.sentence_case(f'{sec} {B["secs"].get(sec, m.group(2))}')
            return reg.cite(('osx', url), lambda: FN.osx_entry(tr, url, title, B['authors'], B['title'], B.get('yr', '2016')))

        def book_cite(B):
            def ent():
                bib = f'{B["authors"]} ({B.get("yr", "2016")}). <i>{B["title"]}</i>. OpenStax. {FN.A(B["details"])}'
                return (f'<span class="crs-bib">{FN.ltr(bib)}</span> '
                        f'<span class="crs-srcnote">{tr["lic"]}: <a href="{CC}" rel="noopener license"><bdi dir="ltr">CC BY-NC-SA 4.0</bdi></a>. '
                        f'<span lang="en" dir="ltr">Access for free at openstax.org.</span> {tr["book"]}</span>')
            return reg.cite(('book', B['details']), ent)

        def web_cite(url):
            assert url in WEB, 'no Sources entry for ' + url
            who, yr, title, desc, lic = WEB[url]
            def ent():
                bib = f'{who.rstrip(".")}. ({yr}). <i>{html.escape(title)}</i>{" " + desc if desc else ""}. {FN.A(url)}'
                ln = f' {tr["lic"]}: <a href="{CC}" rel="noopener license"><bdi dir="ltr">CC BY-NC-SA 4.0</bdi></a>.' if lic == 'ccncsa' else ''
                if lic == 'ccncsa3':
                    ln = f' {tr["lic"]}: <a href="https://creativecommons.org/licenses/by-nc-sa/3.0/us/" rel="noopener license"><bdi dir="ltr">CC BY-NC-SA 3.0</bdi></a>.'
                return f'<span class="crs-bib">{FN.ltr(bib)}</span> <span class="crs-srcnote">{tr["web"]}{ln}</span>'
            return reg.cite(('web', url), ent)

        def vid_cite(vid):
            title, source, secs, date = self.CFG['films'][vid]
            def ent():
                url = f'https://www.youtube.com/watch?v={vid}'
                series = re.sub(r', MIT OpenCourseWare$', '', source)
                who, plat = self.CFG['film_who'](source)
                bib = f'{who.rstrip(".")}. ({FN.short_date(date)}). <i>{html.escape(title)}</i> [Video]. {plat}. {FN.A(url)}'
                fm = next((m for k, m in self.CFG.get('film_meta', {}).items() if k in source), None)
                if fm:  # a series with its own license and terms (for example Open Yale Courses)
                    return (f'<span class="crs-bib">{FN.ltr(bib)}</span> '
                            f'<span class="crs-srcnote">{tr["series"]} {FN.ltr(html.escape(source))}. {tr["lic"]}: <a href="{fm["lic_url"]}" rel="noopener license"><bdi dir="ltr">{fm["lic"]}</bdi></a> · '
                            f'<a href="{fm["terms_url"]}" rel="noopener">{L(fm["terms"], lang)}</a>. {L(fm["vidnote"], lang)}</span>')
                return (f'<span class="crs-bib">{FN.ltr(bib)}</span> '
                        f'<span class="crs-srcnote">{tr["series"]} {FN.ltr(html.escape(series))}. {tr["lic"]}: <a href="{CC}" rel="noopener license"><bdi dir="ltr">CC BY-NC-SA 4.0</bdi></a> · '
                        f'<a href="{TERMS}" rel="noopener">{tr["terms"]}</a>. {tr["vidnote"]}</span>')
            return reg.cite(('vid', vid), ent)

        a = s.index('<div class="crs"')
        b = s.index('<!-- CRSREL:START -->')
        body = s[a:b]
        # protect blocks that never get superscripts
        keep = []

        def hold(m):
            keep.append(m.group(0))
            return f'\x03{len(keep) - 1}\x03'
        unit_pos = [(x.start(), int(x.group(1))) for x in re.finditer(r'<section class="crs-unit" id="u(\d+)"', body)]
        ev = []
        # 1. film captions: "Video U.N." + superscript; the film's own credit line stays in the player only
        counters = {}
        for m in re.finditer(r'<figure class="crs-film[^"]*"[^>]*data-id="([^"]+)".*?<figcaption><span class="crs-film-title">(.*?)</span><span class="crs-film-credit">.*?</span></figcaption>', body, re.S):
            u = max([n for sp, n in unit_pos if sp < m.start()] or [0])
            counters[u] = counters.get(u, 0) + 1
            fs, fe = m.start(), m.end()
            cs = body.index('<figcaption>', fs)
            ev.append((cs, fe, ('cap', m.group(1), m.group(2), f'{u}.{counters[u]}')))
        ev.sort()
        out, pos = [], 0
        for st, en, (kind, vid, ttl, label) in ev:
            out.append(body[pos:st])
            out.append(f'<figcaption><span class="crs-film-title"><span class="crs-cap-n">{tr["vid"]} <bdi dir="ltr">{label}</bdi>.</span> {ttl}{vid_cite(vid)}</span></figcaption>')
            pos = en
        out.append(body[pos:])
        body = ''.join(out)
        # films, nav and the Classroom slots are held so their links stay as they are
        body = re.sub(r'<figure class="crs-film.*?</figure>|<nav\b.*?</nav>|<template\b.*?</template>', hold, body, flags=re.S)
        # 2. "Sources:" paragraphs (crs-src with external links, not "On Saving Planets"): numbers go on the prose paragraph before
        def src_par(m):
            return m.group(0)
        pieces = []
        pos = 0
        for m in re.finditer(r'<p class="crs-src">([^<]*)(<a href="https?://.*?)</p>', body):
            links = re.findall(r'<a href="(https?://[^"]+)"[^>]*>(.*?)</a>', m.group(2))
            if not links:
                continue
            k = body.rfind('</p>', pos, m.start())
            while k != -1 and body[body.rfind('<p', 0, k):k].startswith('<p class="crs-src"'):
                k = body.rfind('</p>', 0, body.rfind('<p', 0, k))
            assert k >= pos, 'no prose paragraph before a Sources line'
            sups = ''.join(osx_cite(url, re.sub(r'<[^>]+>', '', tx)) if url.startswith(tuple(books)) else web_cite(url) for url, tx in links)
            if re.search(r'<(section|details)\b', body[k:m.start()]):
                # the prose paragraph is in an earlier block (e.g. a table's Source line): number the nearest heading instead
                k = body.rfind('</h3>', pos, m.start())
                assert k != -1 and not re.search(r'<(section|details)\b', body[k:m.start()]), 'no heading for a Sources line'
            pieces.append(body[pos:k]); pieces.append(sups); pieces.append(body[k:m.start()])
            pos = m.end()
        pieces.append(body[pos:])
        body = ''.join(pieces)
        # 3. every other external link, in document order
        def link(m):
            url, attrs, text = m.group(1), m.group(2), m.group(3)
            if 'license' in attrs or url in (CC, TERMS) or url in [m['terms_url'] for m in self.CFG.get('film_meta', {}).values()] or url.startswith('https://media.savingplanets.com/') or re.match(r'https?://(?:[\w-]+\.)*savingplanets\.com(?:[/?#]|$)', url):
                return m.group(0)
            if url in [B['details'] for B in books.values()]:
                B = [B for B in books.values() if B['details'] == url][0]
                return f'<bdi dir="ltr">{re.sub(r"<[^>]+>", "", text)}</bdi>{book_cite(B)}'
            if url.startswith(tuple(books)):
                plain = re.sub(r'<[^>]+>', '', text)
                return f'<bdi dir="ltr">{plain}</bdi>' + '\x04' + osx_cite(url, plain)
            if 'youtube.com/watch' in url:
                return m.group(0)
            return m.group(0) + '\x04' + web_cite(url)
        body = re.sub(r'<a href="(https?://[^"]+)"([^>]*)>(.*?)</a>', link, body)
        # inside a resource list item the number goes at the end of the item; the old credit tail goes
        def li_fix(m):
            li = m.group(0)
            sups = re.findall(r'\x04(<sup class="crs-cite">.*?</sup>)', li)
            if not sups:
                return li
            li = re.sub(r'\x04<sup class="crs-cite">.*?</sup>', '', li)
            li = re.sub(r'\s*[^<>:.]{2,20}\s?: <bdi dir="ltr">[^<]*</bdi>\.(?=</li>)', '', li)
            return li[:-5] + ''.join(sups) + '</li>'
        body = re.sub(r'<li>(?:(?!</?li\b).)*\x04(?:(?!</?li\b).)*</li>', li_fix, body, flags=re.S)
        body = body.replace('\x04', '')
        body = re.sub(r'\x03(\d+)\x03', lambda m: keep[int(m.group(1))], body)
        s = s[:a] + body + s[b:]
        # Sources section before Related courses
        bt = re.search(r'<a class="sol-top-a" href="#top">([^<]*)</a>', s).group(1)
        sec = (f'<section class="sp-hub sp-stick crs-sources" id="sources" role="doc-endnotes" aria-labelledby="sources-h" data-pagefind-ignore>'
               f'<h2 id="sources-h">{tr["h"]}</h2><p class="crs-sources-lead">{tr["lead"]}</p>\n<ol class="crs-sources-list">\n{reg.render()}\n</ol>'
               f'<p class="sol-top"><a class="sol-top-a" href="#top">{bt}</a></p></section>')
        assert s.count('<!-- CRSREL:START -->') == 1 and 'id="sources"' not in s
        s = s.replace('<!-- CRSREL:START -->', sec + '<!-- CRSREL:START -->')
        return s, len(reg.order), sum(reg.cites.values())

    # ---------- glossary: add terms, group by first letter (Calc I style) ----------
    def glossary(self, s, lang):
        import unicodedata
        def key(t):
            t = re.sub(r'<[^>]+>', '', t)
            return ''.join(c for c in unicodedata.normalize('NFD', t) if not unicodedata.combining(c)).casefold()
        a = s.index('<dl class="crs-gl">')
        b = s.index('</dl>', a) + 5
        pairs = re.findall(r'<dt>(.*?)</dt><dd>(.*?)</dd>', s[a:b], re.S)
        have = {key(d) for d, _ in pairs}
        for t, d in self.CFG.get('gloss_add', []):
            if key(E(L(t, lang))) not in have:
                pairs.append((E(L(t, lang)), E(L(d, lang))))
        from glossary_dl import glossary_dl  # the shared AERO 101 form (Dec 14 2026)
        return s[:a] + glossary_dl(pairs) + s[b:]

    # ---------- whole page ----------
    def build(self, lang):
        s = self.base(lang)
        # Speed (as Calculus I, Dec 7): closed sections get display:none, so they cost no style/layout work at load
        if 'id="crs-closed-skip"' not in s:
            s = s.replace('</head>', CLOSED_SKIP + '</head>', 1)
        hook = __import__('courses.' + self.CFG['hook'], fromlist=['pre']) if self.CFG.get('hook') else None
        if hook:  # course-specific steps on the old page (ENGR 130: scripts/courses/prog101_ux.py), without its empty Sources list
            s = hook.pre(s, lang, ROOT, sources=False)
        s = course_scripts(s, lang)
        H = self.labels(s)
        banks = {}
        for n, u in enumerate(self.UNITS, 1):
            if u is None and self.CFG.get('partial'):  # built in batches (ENGR 130): a unit not written yet stays as it is
                continue
            if u is None:  # draft run only
                a = s.index(f'<section class="crs-unit" id="u{n}"')
                b = s.index('</section></details>', a)
                s = s[:a] + re.sub(r'<div class="crs-lec">.*?</div>', '', s[a:b], flags=re.S) + s[b:]
                continue
            s, quiz, cards = self.unit(lang, n, u, s, H)
            # Dec 17 2026: exact fixes to flashcards that come from the base page (a front repeated in another card or unit):
            # CFG['fix_cards'] = {(unit, lang): {card index: (new front, new back or None)}}
            for k_, (f_, b_) in self.CFG.get('fix_cards', {}).get((n, lang), {}).items():
                cards[k_] = {'f': f_, 'b': b_ if b_ is not None else cards[k_]['b']}
            banks[n] = (quiz, cards)
        # toolkit before the course tools bar, How to solve it after Readings, guide card in Readings
        tk = self.toolkit(lang, H)
        s = s.replace('<!-- OCW:START -->', tk + '<!-- OCW:START -->', 1)
        i = s.index('<section id="readings">')
        j = s.index('</div>', s.index('<p class="sol-top">', i)) + 6
        s = s[:j] + self.how(lang, H) + s[j:]
        cb = s.find('<div class="crs-book">', i)
        if 0 <= cb < s.index('</section>', i):
            k = s.index('</div>', cb) + 6
        else:  # Readings without a textbook card (FDC, CAD): the guide card goes after the opening paragraph
            k = s.index('</p>', i) + 4
        s = s[:k] + self.guide_card(lang) + s[k:]
        s = self.glossary(s, lang)
        s, nsrc, ncit = self.footnotes(lang, s)
        if self.CFG.get('ux'):  # the Calculus I master design (scripts/course_ux.py), when the course has it switched on
            import course_ux
            s, st = course_ux.apply(s, lang, self.CFG['ux'])
            nsrc, ncit = st['sources'], st['citations']
        if hook and hasattr(hook, 'post'):
            s = hook.post(s, lang, ROOT)
        for a_, b_ in self.CFG.get('fix_text', []):  # Dec 16 2026: exact fixes to text that comes from the base page (e.g. banner formulas)
            s = s.replace(a_, b_)
        if self.CFG.get('subs'):
            s, banks = sub_html(s), sub_banks(banks)
        return s, banks, nsrc, ncit

    def run(self, write=True):
        pages, allbanks = {}, {}
        # English first (owner, Dec 16 2026): TPLUS_LANGS=en builds only the English page; the other pages are left as they are
        langs = [x for x in os.environ.get('TPLUS_LANGS', ' '.join(LANGS)).split() if x in LANGS]
        for lang in langs:
            s, banks, nsrc, ncit = self.build(lang)
            pages[lang] = s
            allbanks[lang] = banks
            print(lang, 'sources', nsrc, 'citations', ncit, 'quiz', sum(len(q) for q, c in banks.values()), 'cards', sum(len(c) for q, c in banks.values()))
        pages = render_tex(pages)
        pages = {k: lazy_katex(v) for k, v in pages.items()}
        if not write:
            return pages
        from kx_external import externalize
        pages = externalize(pages, self.page)
        os.makedirs(f'assets/courses/{self.cid}', exist_ok=True)
        for lang, s in pages.items():
            p = self.page if lang == 'en' else f'{lang}/{self.page}'
            if self.CFG.get('css_v'):
                # Dec 16 2026: a course added to the shared course-id lists needs the new stylesheet versions;
                # css_v is one version for both stylesheets, or a dict {file: version} to match Calc I exactly
                cv = self.CFG['css_v'] if isinstance(self.CFG['css_v'], dict) else {'courses.css': self.CFG['css_v'], 'mobile-fix.css': self.CFG['css_v']}
                for f_, v_ in cv.items():
                    s = re.sub(r'(assets/' + re.escape(f_) + r'\?v=)\w+', r'\g<1>' + v_, s)
            open(p, 'w', encoding='utf8').write(s)
            # Dec 31 2026: Template+ rebuilds must keep this course's own keywords (MoM lost them on the English rebuild).
            stem = self.page[:-5] if self.page.endswith('.html') else self.page
            _ckw_spec = importlib.util.spec_from_file_location('ckw', os.path.join(ROOT, 'scripts', 'course-keywords.py'))
            _ckw = importlib.util.module_from_spec(_ckw_spec); _ckw_spec.loader.exec_module(_ckw)
            if stem in _ckw.PAGES:
                _ckw.write_page(stem, lang)
            for n, (quiz, cards) in allbanks[lang].items():
                with open(f'assets/courses/{self.cid}/u{n}.{lang}.json', 'w', encoding='utf8') as f:
                    json.dump({'quiz': quiz, 'cards': cards}, f, ensure_ascii=False, separators=(',', ':'))
        for fid, (title, source, secs, date) in self.CFG['films'].items():
            with open(f'assets/courses/watch-meta/{fid}.json', 'w', encoding='utf8') as f:
                json.dump({'title': title, 'author_name': 'MIT OpenCourseWare', 'width': 480, 'height': 360}, f, ensure_ascii=False, indent=2)
                f.write('\n')
        return pages


if __name__ == '__main__':
    c = Course(sys.argv[1])
    c.run(write='--check' not in sys.argv)
