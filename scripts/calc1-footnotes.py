#!/usr/bin/env python3
"""Calculus I: replace inline attribution with numbered footnote citations + an APA 7 / TASL Sources list.

Patches the six Calculus_I.html pages surgically (string/regex, no re-serialising). Idempotent.
Numbers follow order of first citation on the page; each page has one always-visible
<section id="sources" role="doc-endnotes"> before the Related courses block.
Videos are captioned "Video U.N", animations "Figure U.N" (U = unit number, N = running number in the unit).
"""
import html, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts' / 'courses'))
from calc1_plus.films import FILMS  # noqa: E402

LANGS = ['en', 'fr', 'es', 'ar', 'he', 'it']

T = {
 'en': dict(h='Sources', vid='Video', fig='Figure', src='Source {n}', back='Back to where source {n} is cited', back2='Back to citation {k} of source {n}',
  lead='Numbers in the text point to the sources below, in the order they first appear. Listing a source is not an endorsement. The explanations, problems and solutions on this page are original Saving Planets work. The OpenStax entries are reading references: no OpenStax text, problems or figures are reproduced here.',
  book='Free open textbook. Saving Planets links to it as a reading and does not reproduce its text, problems or figures. If we ever adapt its material, the entry will say so (“adapted and translated by Saving Planets”) and the adapted material will be shared under the same CC BY-NC-SA 4.0 license.',
  osx='Linked as a reading; not reproduced here.', web='Linked reference; not reproduced here.', lic='License', terms='Terms of use',
  series='From', vidnote='Linked for free study only; Saving Planets is not affiliated with or endorsed by MIT.',
  anim='Converted from GIF to MP4 by Saving Planets for faster loading; no other changes.', pd='public domain dedication',
  free='Free open textbook.',
  cap_newton='Newton’s method closing in on the zero of <bdi dir="ltr">f(x) = x² − 9</bdi>, starting at <bdi dir="ltr">x₁ = 8</bdi>.',
  cap_riemann='Rectangles under a wavy curve getting narrower: their total area levels off at the definite integral.'),
 'fr': dict(h='Sources', vid='Vidéo', fig='Figure', src='Source {n}', back='Retour à l’endroit où la source {n} est citée', back2='Retour à la citation {k} de la source {n}',
  lead='Les numéros dans le texte renvoient aux sources ci-dessous, dans l’ordre de leur première apparition. Citer une source ne vaut pas approbation. Les explications, problèmes et solutions de cette page sont l’œuvre originale de Saving Planets. Les entrées OpenStax sont des références de lecture : aucun texte, problème ni figure d’OpenStax n’est reproduit ici.',
  book='Manuel libre et gratuit. Saving Planets le propose en lecture et n’en reproduit ni le texte, ni les problèmes, ni les figures. Si nous adaptons un jour son contenu, cette entrée l’indiquera (« adapté et traduit par Saving Planets ») et le contenu adapté sera partagé sous la même licence CC BY-NC-SA 4.0.',
  osx='Proposé en lecture ; rien n’est reproduit ici.', web='Référence en lien ; rien n’est reproduit ici.', lic='Licence', terms='Conditions d’utilisation',
  series='Extrait de', vidnote='Lien proposé pour l’étude gratuite uniquement ; Saving Planets n’est ni affilié au MIT ni approuvé par lui.',
  anim='Converti du GIF en MP4 par Saving Planets pour un chargement plus rapide ; aucune autre modification.', pd='dédicace au domaine public',
  free='Manuel libre et gratuit.',
  cap_newton='La méthode de Newton se rapproche du zéro de <bdi dir="ltr">f(x) = x² − 9</bdi>, en partant de <bdi dir="ltr">x₁ = 8</bdi>.',
  cap_riemann='Des rectangles sous une courbe ondulée qui rétrécissent : leur aire totale se stabilise sur l’intégrale définie.'),
 'es': dict(h='Fuentes', vid='Vídeo', fig='Figura', src='Fuente {n}', back='Volver a donde se cita la fuente {n}', back2='Volver a la cita {k} de la fuente {n}',
  lead='Los números del texto remiten a las fuentes de abajo, en el orden en que aparecen por primera vez. Citar una fuente no implica respaldo. Las explicaciones, los problemas y las soluciones de esta página son obra original de Saving Planets. Las entradas de OpenStax son referencias de lectura: aquí no se reproduce ningún texto, problema ni figura de OpenStax.',
  book='Libro de texto abierto y gratuito. Saving Planets lo enlaza como lectura y no reproduce su texto, problemas ni figuras. Si algún día adaptamos su material, esta entrada lo indicará («adaptado y traducido por Saving Planets») y el material adaptado se compartirá con la misma licencia CC BY-NC-SA 4.0.',
  osx='Enlazado como lectura; no se reproduce aquí.', web='Referencia enlazada; no se reproduce aquí.', lic='Licencia', terms='Términos de uso',
  series='De', vidnote='Enlazado solo para estudio gratuito; Saving Planets no está afiliado al MIT ni cuenta con su respaldo.',
  anim='Convertido de GIF a MP4 por Saving Planets para cargar más rápido; sin otros cambios.', pd='dedicación al dominio público',
  free='Libro de texto abierto y gratuito.',
  cap_newton='El método de Newton acercándose al cero de <bdi dir="ltr">f(x) = x² − 9</bdi>, desde <bdi dir="ltr">x₁ = 8</bdi>.',
  cap_riemann='Rectángulos bajo una curva ondulada que se estrechan: su área total se estabiliza en la integral definida.'),
 'ar': dict(h='المصادر', vid='فيديو', fig='الشكل', src='المصدر {n}', back='العودة إلى موضع الاستشهاد بالمصدر {n}', back2='العودة إلى الاستشهاد {k} بالمصدر {n}',
  lead='تشير الأرقام في النص إلى المصادر أدناه بحسب ترتيب ظهورها الأول. ذكر المصدر لا يعني تزكيته. شروح هذه الصفحة ومسائلها وحلولها عمل أصلي من Saving Planets. مدخلات OpenStax مراجع للقراءة: لا يُعاد هنا نشر أي نص أو مسألة أو شكل من OpenStax.',
  book='كتاب دراسي مفتوح ومجاني. تربط Saving Planets به للقراءة ولا تعيد نشر نصه أو مسائله أو أشكاله. وإذا اقتبسنا من مادته يومًا فسيُذكر ذلك هنا («اقتباس وترجمة Saving Planets») وتُشارك المادة المقتبسة بالترخيص نفسه CC BY-NC-SA 4.0.',
  osx='مرتبط للقراءة؛ لا يُعاد نشره هنا.', web='مرجع مرتبط؛ لا يُعاد نشره هنا.', lic='الترخيص', terms='شروط الاستخدام',
  series='من', vidnote='الرابط للدراسة المجانية فقط؛ Saving Planets غير تابعة لـ MIT ولا تحظى بتزكيتها.',
  anim='حوّلته Saving Planets من GIF إلى MP4 لتسريع التحميل دون أي تغيير آخر.', pd='تخصيص للملك العام',
  free='كتاب دراسي مفتوح ومجاني.',
  cap_newton='طريقة نيوتن تقترب من صفر الدالة <bdi dir="ltr">f(x) = x² − 9</bdi> بدءًا من <bdi dir="ltr">x₁ = 8</bdi>.',
  cap_riemann='مستطيلات تحت منحنى متموج تضيق تدريجيًا: تستقر مساحتها الكلية عند قيمة التكامل المحدد.'),
 'he': dict(h='מקורות', vid='סרטון', fig='איור', src='מקור {n}', back='חזרה למקום שבו מצוטט מקור {n}', back2='חזרה לציטוט {k} של מקור {n}',
  lead='המספרים בטקסט מפנים למקורות שלהלן, לפי סדר הופעתם הראשונה. הצגת מקור אינה המלצה עליו. ההסברים, התרגילים והפתרונות בעמוד הם יצירה מקורית של Saving Planets. פריטי OpenStax הם הפניות לקריאה: לא משוכפלים כאן טקסט, תרגילים או איורים של OpenStax.',
  book='ספר לימוד פתוח וחינמי. Saving Planets מקשרת אליו לקריאה ואינה משכפלת את הטקסט, התרגילים או האיורים שלו. אם נעבד בעתיד חומר ממנו, הפריט יציין זאת («עובד ותורגם על ידי Saving Planets») והחומר המעובד ישותף ברישיון CC BY-NC-SA 4.0 עצמו.',
  osx='מקושר לקריאה; לא משוכפל כאן.', web='הפניה מקושרת; לא משוכפלת כאן.', lic='רישיון', terms='תנאי שימוש',
  series='מתוך', vidnote='מקושר ללימוד חינמי בלבד; Saving Planets אינה קשורה ל-MIT ואינה מאושרת על ידה.',
  anim='הומר מ-GIF ל-MP4 על ידי Saving Planets לטעינה מהירה יותר; ללא שינויים נוספים.', pd='הקדשה לנחלת הכלל',
  free='ספר לימוד פתוח וחינמי.',
  cap_newton='שיטת ניוטון מתקרבת לאפס של <bdi dir="ltr">f(x) = x² − 9</bdi>, החל מ-<bdi dir="ltr">x₁ = 8</bdi>.',
  cap_riemann='מלבנים מתחת לעקומה גלית הולכים וצרים: השטח הכולל שלהם מתייצב על האינטגרל המסוים.'),
 'it': dict(h='Fonti', vid='Video', fig='Figura', src='Fonte {n}', back='Torna al punto in cui è citata la fonte {n}', back2='Torna alla citazione {k} della fonte {n}',
  lead='I numeri nel testo rimandano alle fonti qui sotto, nell’ordine della prima comparsa. Citare una fonte non significa approvarla. Le spiegazioni, i problemi e le soluzioni di questa pagina sono opera originale di Saving Planets. Le voci OpenStax sono riferimenti di lettura: qui non si riproduce alcun testo, problema o figura di OpenStax.',
  book='Libro di testo aperto e gratuito. Saving Planets lo collega come lettura e non ne riproduce testo, problemi o figure. Se un giorno adatteremo il suo materiale, questa voce lo indicherà (« adattato e tradotto da Saving Planets ») e il materiale adattato sarà condiviso con la stessa licenza CC BY-NC-SA 4.0.',
  osx='Collegato come lettura; non riprodotto qui.', web='Riferimento collegato; non riprodotto qui.', lic='Licenza', terms='Condizioni d’uso',
  series='Da', vidnote='Collegato solo per lo studio gratuito; Saving Planets non è affiliata al MIT né da esso approvata.',
  anim='Convertito da GIF a MP4 da Saving Planets per un caricamento più rapido; nessun’altra modifica.', pd='dedica al pubblico dominio',
  free='Libro di testo aperto e gratuito.',
  cap_newton='Il metodo di Newton si avvicina allo zero di <bdi dir="ltr">f(x) = x² − 9</bdi>, partendo da <bdi dir="ltr">x₁ = 8</bdi>.',
  cap_riemann='Rettangoli sotto una curva ondulata che si restringono: la loro area totale si stabilizza sull’integrale definito.'),
}

CC = 'https://creativecommons.org/licenses/by-nc-sa/4.0/'
CC0 = 'https://creativecommons.org/publicdomain/zero/1.0/'
TERMS = 'https://ocw.mit.edu/pages/privacy-and-terms-of-use/'
BOOK_URL = 'https://openstax.org/details/books/calculus-volume-1'
OSX_CALC = 'Strang, G., Herman, E., et al.'
OSX_PHYS = 'Ling, S. J., Sanny, J., Moebs, W., et al.'

# external (non-OpenStax) references: url -> (author, year or n.d., title, descriptor, license-note)
WEB = {
 'https://gml.noaa.gov/ccgg/trends/': ('NOAA Global Monitoring Laboratory', 'n.d.', 'Trends in atmospheric carbon dioxide'),
 'https://gml.noaa.gov/ccgg/trends/gr.html': ('NOAA Global Monitoring Laboratory', 'n.d.', 'Carbon dioxide growth rates'),
 'https://www.ipcc.ch/report/ar6/wg1/': ('Intergovernmental Panel on Climate Change', '2021', 'Climate change 2021: The physical science basis. Working Group I contribution to the Sixth Assessment Report'),
 'https://gracefo.jpl.nasa.gov/': ('NASA Jet Propulsion Laboratory', 'n.d.', 'GRACE-FO'),
 'https://www.grc.nasa.gov/www/k-12/airplane/atmosmet.html': ('NASA Glenn Research Center', 'n.d.', 'Earth atmosphere model'),
 'https://science.nasa.gov/earth/explore/earth-indicators/carbon-dioxide/': ('NASA', 'n.d.', 'Carbon dioxide: Earth indicator'),
 'https://nsidc.org/sea-ice-today': ('National Snow and Ice Data Center', 'n.d.', 'Sea Ice Today'),
 'https://www.energy.gov/cmei/systems/how-do-wind-turbines-work': ('U.S. Department of Energy', 'n.d.', 'How do wind turbines work?'),
 'https://physics.nist.gov/cuu/Constants/': ('National Institute of Standards and Technology', 'n.d.', 'Fundamental physical constants'),
 'https://www.nist.gov/pml/special-publication-811/nist-guide-si-chapter-4-two-classes-si-units-and-si-prefixes': ('National Institute of Standards and Technology', 'n.d.', 'NIST SP 811, chapter 4: SI units and prefixes'),
 'https://www.epa.gov/soakuptherain/soak-rain-rain-barrels': ('U.S. Environmental Protection Agency', 'n.d.', 'Soak up the rain: Rain barrels'),
 'https://www.desmos.com/calculator': ('Desmos Studio', 'n.d.', 'Desmos graphing calculator'),
 'https://phet.colorado.edu/en/simulations/calculus-grapher': ('PhET Interactive Simulations, University of Colorado Boulder', 'n.d.', 'Calculus Grapher'),
 'https://ocw.mit.edu/courses/18-01sc-single-variable-calculus-fall-2010/': ('MIT OpenCourseWare', '2010', '18.01SC Single variable calculus (Fall 2010)'),
}
WEB_DESC = {'https://phet.colorado.edu/en/simulations/calculus-grapher': '[Interactive simulation]',
            'https://www.desmos.com/calculator': '[Web application]',
            'https://ocw.mit.edu/courses/18-01sc-single-variable-calculus-fall-2010/': '[Course materials]'}
# OCW course materials carry CC BY-NC-SA 4.0 (verified on the course page and in the video descriptions)
WEB_CCNCSA = {'https://ocw.mit.edu/courses/18-01sc-single-variable-calculus-fall-2010/'}

KEEP = {'Newton’s', 'L’Hôpital’s', 'Kepler’s', 'Riemann',
        # Physics II (Dec 16 2026, Chief of Staff review): names in OpenStax section titles stay capitalized
        'Coulomb’s', 'Gauss’s', 'Ohm’s', 'Kirchhoff’s', 'Ampère’s', 'Faraday’s', 'Lenz’s', 'Maxwell’s', 'Biot–Savart', 'Hall'}


def sentence_case(t):
    words = t.split(' ')
    out = []
    for i, w in enumerate(words):
        if i == 0 or w in KEEP or re.match(r'^[\d.]+$', w) or w.isupper():
            out.append(w)
        elif i == 1 and re.match(r'^[\d.]+$', words[0]):
            out.append(w)  # first word after the section number stays capitalised
        else:
            out.append(w.lower())
    return ' '.join(out)


def parse_osx_title(txt):
    # "OpenStax Calculus 1, 1.5 Exponential and Logarithmic Functions" -> section title
    m = re.match(r'OpenStax (?:Calculus 1|University Physics 1), (.*)$', html.unescape(txt))
    return sentence_case(m.group(1)) if m else None


def short_date(iso):
    y, mth, d = iso.split('-')
    names = 'January February March April May June July August September October November December'.split()
    return f'{y}, {names[int(mth) - 1]} {int(d)}'


def A(href, text=None, extra=''):
    return f'<a href="{href}" rel="noopener"{extra}>{text or html.escape(href)}</a>'


def ltr(inner):
    return f'<bdi lang="en" dir="ltr">{inner}</bdi>'


class Reg:
    """Ordered registry of sources; key -> number; builds <li> entries."""
    def __init__(self, tr):
        self.tr, self.order, self.num, self.cites, self.entries = tr, [], {}, {}, {}

    def cite(self, key, entry_fn):
        if key not in self.num:
            self.num[key] = len(self.order) + 1
            self.order.append(key)
            self.entries[key] = entry_fn
            self.cites[key] = 0
        self.cites[key] += 1
        n, k = self.num[key], self.cites[key]
        rid = f'ref-{n}' if k == 1 else f'ref-{n}-{k}'
        lab = self.tr['src'].format(n=n)
        return (f'<sup class="crs-cite"><a href="#src-{n}" id="{rid}" role="doc-noteref" '
                f'aria-label="{lab}">{n}</a></sup>')

    def backlinks(self, key):
        n = self.num[key]
        t = self.tr
        # Dec 10 (Bryan): an entry cited more than once labels every back-link (↩¹ ↩² ...), each with its own aria-label.

        out = [f'<a class="crs-back" href="#ref-{n}" role="doc-backlink" aria-label="{t["back2"].format(k=1, n=n)}"><span aria-hidden="true">↩<sup>1</sup></span></a>'] if self.cites[key] > 1 else [f'<a class="crs-back" href="#ref-{n}" role="doc-backlink" aria-label="{t["back"].format(n=n)}"><span aria-hidden="true">↩</span></a>']
        for k in range(2, self.cites[key] + 1):
            out.append(f'<a class="crs-back" href="#ref-{n}-{k}" role="doc-backlink" aria-label="{t["back2"].format(k=k, n=n)}"><span aria-hidden="true">↩<sup>{k}</sup></span></a>')
        return '<span class="crs-backs">' + ' '.join(out) + '</span>'

    def render(self):
        lis = []
        for key in self.order:
            n = self.num[key]
            ent = self.entries[key]()
            assert ent.endswith('</span>')
            lis.append(f'<li id="src-{n}" class="crs-srcitem">{ent[:-7]} {self.backlinks(key)}</span></li>')
        return '\n'.join(lis)


def osx_entry(tr, url, title, authors, book, yr='2016'):
    return (f'<span class="crs-bib">{ltr(f"{authors} ({yr}). <i>{html.escape(title)}</i>. In <i>{book}</i>. OpenStax. {A(url)}")}</span> '
            f'<span class="crs-srcnote">{tr["lic"]}: <a href="{CC}" rel="noopener license"><bdi dir="ltr">CC BY-NC-SA 4.0</bdi></a>. '
            f'<span lang="en" dir="ltr">Access for free at openstax.org.</span> {tr["osx"]}</span>')


def book_entry(tr):
    return (f'<span class="crs-bib">{ltr(f"{OSX_CALC} (2016). <i>Calculus Volume 1</i>. OpenStax. {A(BOOK_URL)}")}</span> '
            f'<span class="crs-srcnote">{tr["lic"]}: <a href="{CC}" rel="noopener license"><bdi dir="ltr">CC BY-NC-SA 4.0</bdi></a>. '
            f'<span lang="en" dir="ltr">Access for free at openstax.org.</span> {tr["book"]}</span>')


def video_entry(tr, vid):
    title, source, secs, date = FILMS[vid]
    url = f'https://www.youtube.com/watch?v={vid}'
    series = re.sub(r', MIT OpenCourseWare$', '', source)
    if 'RES.18-005' in source:
        who, plat = 'Strang, G.', 'MIT OpenCourseWare'
    elif 'Fall 2006' in source:
        who, plat = 'Jerison, D.', 'MIT OpenCourseWare'
    else:
        who, plat = 'MIT OpenCourseWare', 'YouTube'
    bib = f'{who} ({short_date(date)}). <i>{html.escape(title)}</i> [Video]. {plat}. {A(url)}'
    return (f'<span class="crs-bib">{ltr(bib)}</span> '
            f'<span class="crs-srcnote">{tr["series"]} {ltr(html.escape(series))}. {tr["lic"]}: <a href="{CC}" rel="noopener license"><bdi dir="ltr">CC BY-NC-SA 4.0</bdi></a> · '
            f'<a href="{TERMS}" rel="noopener">{tr["terms"]}</a>. {tr["vidnote"]}</span>')


ANIM = {
 'riemann': dict(who='Bertolotti, J.', yr='2022', title='Riemann Sum', url='https://commons.wikimedia.org/wiki/File:Riemann_Sum.gif'),
 'newton': dict(who='Giraffe Gregor', yr='2026', title='NewtonMethod x2-9', url='https://commons.wikimedia.org/wiki/File:NewtonMethod_x2-9.gif'),
}


def anim_entry(tr, a):
    d = ANIM[a]
    who = d["who"] if d["who"].endswith('.') else d["who"] + '.'
    bib = f'{who} ({d["yr"]}). <i>{d["title"]}</i> [Animated image]. Wikimedia Commons. {A(d["url"])}'
    return (f'<span class="crs-bib">{ltr(bib)}</span> '
            f'<span class="crs-srcnote">{tr["lic"]}: <a href="{CC0}" rel="noopener license"><bdi dir="ltr">CC0 1.0</bdi></a> ({tr["pd"]}). {tr["anim"]}</span>')


def web_entry(tr, url):
    who, yr, title = WEB[url]
    desc = WEB_DESC.get(url, '')
    bib = f'{who}. ({yr}). <i>{html.escape(title)}</i>{" " + desc if desc else ""}. {A(url)}'
    lic = ''
    if url in WEB_CCNCSA:
        lic = f' {tr["lic"]}: <a href="{CC}" rel="noopener license"><bdi dir="ltr">CC BY-NC-SA 4.0</bdi></a>.'
    return f'<span class="crs-bib">{ltr(bib)}</span> <span class="crs-srcnote">{tr["web"]}{lic}</span>'


def transform(lang, titles):
    p = ROOT / ('Calculus_I.html' if lang == 'en' else f'{lang}/Calculus_I.html')
    s = p.read_text(encoding='utf8')
    if 'id="sources"' in s:
        print(lang, 'already done'); return titles
    tr = T[lang]
    reg = Reg(tr)
    ev = []  # (start, end, fn(match)->replacement)

    # 1. course textbook box
    m = re.search(r'<div class="crs-book"><h3>([^<]*)</h3><p><a href="' + re.escape(BOOK_URL) + r'"[^>]*>.*?</p></div>', s)
    assert m
    def f_book(m):
        c = reg.cite(('book',), lambda: book_entry(tr))
        return (f'<div class="crs-book"><h3>{m.group(1)}</h3><p><a href="{BOOK_URL}" rel="noopener" lang="en"><bdi dir="ltr">Calculus Volume 1</bdi></a>, '
                f'<bdi dir="ltr">OpenStax</bdi>. {tr["free"]}{c}</p></div>')
    ev.append((m.start(), m.end(), f_book, m))

    # 2. films: captions + credit paragraphs
    unit_pos = [(x.start(), int(x.group(1))) for x in re.finditer(r'<section class="crs-unit" id="u(\d+)"', s)]
    def unit_at(pos):
        u = None
        for sp, n in unit_pos:
            if sp < pos: u = n
        return u
    vid_pos = [(x.start(), x.group(1)) for x in re.finditer(r'<figure class="crs-film[^"]*"[^>]*data-id="([^"]+)"', s)]
    counters = {}
    nfilm = 0
    for m in re.finditer(r'<figcaption><span class="crs-film-title">(.*?)</span><span class="crs-film-credit">.*?</span></figcaption>', s):
        vid = [v for sp, v in vid_pos if sp < m.start()][-1]
        u = unit_at(m.start())
        counters[u] = counters.get(u, 0) + 1
        label = f'{u}.{counters[u]}'
        def f_cap(m, vid=vid, label=label):
            c = reg.cite(('vid', vid), lambda: video_entry(tr, vid))
            return (f'<figcaption><span class="crs-film-title"><span class="crs-cap-n">{tr["vid"]} <bdi dir="ltr">{label}</bdi>.</span> '
                    f'{m.group(1)}{c}</span></figcaption>')
        ev.append((m.start(), m.end(), f_cap, m)); nfilm += 1
    assert nfilm == 21, nfilm
    cnt = 0
    for m in re.finditer(r'<p class="crs-src"><bdi dir="ltr">[^<]*</bdi> · .*?</p>', s):
        ev.append((m.start(), m.end(), lambda m: '', m)); cnt += 1
    assert cnt == 21, cnt

    # 3. credit list items (OpenStax + other resources)
    nli = 0
    for m in re.finditer(r'<li>(<a href="([^"]+)"[^>]*>((?:(?!</li>).)*?)</a>(?:(?!</li>).)*?) [^<>:.]{2,16}\s?: <bdi dir="ltr">([^<]*)</bdi>\.</li>', s):
        url, text = m.group(2), html.unescape(re.sub(r'<[^>]+>', '', m.group(3)))
        def f_li(m, url=url, text=text):
            if 'openstax.org/books/' in url:
                t = titles.get(url) or parse_osx_title(text)
                titles[url] = t
                book = 'University Physics Volume 1' if 'university-physics' in url else 'Calculus Volume 1'
                au = OSX_PHYS if 'university-physics' in url else OSX_CALC
                key, fn = ('osx', url), (lambda: osx_entry(tr, url, titles[url], au, book))
            else:
                key, fn = ('web', url), (lambda: web_entry(tr, url))
            return f'<li>{m.group(1)}{reg.cite(key, fn)}</li>'
        ev.append((m.start(), m.end(), f_li, m)); nli += 1

    # 3b. the OCW course link has no credit line in some languages: still cite it
    OCW = 'https://ocw.mit.edu/courses/18-01sc-single-variable-calculus-fall-2010/'
    starts = {e[0] for e in ev}
    for m in re.finditer(r'<li><a href="' + re.escape(OCW) + r'"(?:(?!</li>).)*</li>', s):
        if m.start() in starts: continue
        ev.append((m.start(), m.end(), lambda m: m.group(0)[:-5] + reg.cite(('web', OCW), lambda: web_entry(tr, OCW)) + '</li>', m))

    # 4. external "Sources:" paragraphs: sup numbers appended to the last prose paragraph before them
    nsrc = 0
    for m in re.finditer(r'<p class="crs-src">[^<]*<a href="https?://.*?</p>', s):
        links = re.findall(r'<a href="(https?://[^"]+)"[^>]*>(.*?)</a>', m.group(0))
        if any('MIT' in t for _, t in links) and 'openstax' not in m.group(0): pass
        # find the preceding closing </p> of a non-crs-src paragraph
        k = s.rfind('</p>', 0, m.start())
        while k != -1 and s[s.rfind('<p', 0, k):k].startswith('<p class="crs-src"'):
            k = s.rfind('</p>', 0, s.rfind('<p', 0, k))
        assert k != -1
        def f_sup(m, links=links, k=k):
            sups = []
            for url, t in links:
                tt = html.unescape(re.sub(r'<[^>]+>', '', t))
                if 'openstax.org/books/' in url:
                    ti = titles.get(url) or parse_osx_title(tt); titles[url] = ti
                    book = 'University Physics Volume 1' if 'university-physics' in url else 'Calculus Volume 1'
                    au = OSX_PHYS if 'university-physics' in url else OSX_CALC
                    sups.append(reg.cite(('osx', url), lambda url=url, au=au, book=book: osx_entry(tr, url, titles[url], au, book)))
                else:
                    assert url in WEB, url
                    sups.append(reg.cite(('web', url), lambda url=url: web_entry(tr, url)))
            return ''.join(sups)
        # two events: insert at k (before </p>) and delete the paragraph. They must be applied in doc order.
        ev.append((k, k, f_sup, m)); ev.append((m.start(), m.end(), lambda m: '', m)); nsrc += 1
    assert nsrc == 12, nsrc

    # 4b. 'Sources:' lines inside problems (crs-srcline): keep the translated label, replace the links by numbers
    nline = 0
    for m in re.finditer(r'<p class="crs-srcline">([^<]*)<a href="https?://.*?</p>', s):
        links = re.findall(r'<a href="(https?://[^"]+)"[^>]*>(.*?)</a>', m.group(0))
        def f_line(m, links=links):
            sups = []
            for url, t in links:
                tt = html.unescape(re.sub(r'<[^>]+>', '', t))
                if 'openstax.org/books/' in url:
                    ti = titles.get(url) or parse_osx_title(tt); titles[url] = ti
                    sups.append(reg.cite(('osx', url), lambda url=url: osx_entry(tr, url, titles[url], OSX_CALC, 'Calculus Volume 1')))
                else:
                    assert url in WEB, url
                    sups.append(reg.cite(('web', url), lambda url=url: web_entry(tr, url)))
            return f'<p class="crs-srcline">{m.group(1).rstrip()}{"".join(sups)}</p>'
        ev.append((m.start(), m.end(), f_line, m)); nline += 1
    assert nline == 2, nline

    # 5. animations
    for m in re.finditer(r'<figure class="crs-anim" data-anim="(\w+)">(.*?)<figcaption><strong>[^<]*</strong> (.*?) <span class="crs-src">.*?</span></figcaption></figure>', s):
        a = m.group(1); u = unit_at(m.start())
        def f_an(m, a=a, u=u):
            body = m.group(3)
            if a == 'newton':
                body = body.split('. ', 1)[1]
            c = reg.cite(('anim', a), lambda: anim_entry(tr, a))
            return (f'<figure class="crs-anim" data-anim="{a}">{m.group(2)}<figcaption><span class="crs-cap-n">{tr["fig"]} <bdi dir="ltr">{u}.1</bdi>.</span> '
                    f'{tr["cap_" + a]}{c} <span class="crs-anim-note">{body}</span></figcaption></figure>')
        ev.append((m.start(), m.end(), f_an, m))

    # apply in document order
    ev.sort(key=lambda e: (e[0], e[1]))
    out, pos = [], 0
    for st, en, fn, m in ev:
        assert st >= pos, (st, pos)
        out.append(s[pos:st]); out.append(fn(m)); pos = en
    out.append(s[pos:])
    s2 = ''.join(out)

    sec = (f'<section class="sp-hub sp-stick crs-sources" id="sources" role="doc-endnotes" aria-labelledby="sources-h" data-pagefind-ignore>'
           f'<h2 id="sources-h">{tr["h"]}</h2><p class="crs-sources-lead">{tr["lead"]}</p>\n<ol class="crs-sources-list">\n{reg.render()}\n</ol>'
           f'<p class="sol-top"><a class="sol-top-a" href="#top">{"Back to top"}</a></p></section>')
    # reuse the page's own translated "Back to top" label
    bt = re.search(r'<p class="sol-top"><a class="sol-top-a" href="#top">([^<]*)</a></p></aside><!-- CRSREL:END -->', s2)
    sec = sec.replace('>Back to top</a>', f'>{bt.group(1)}</a>')
    assert s2.count('<!-- CRSREL:START -->') == 1
    s2 = s2.replace('<!-- CRSREL:START -->', sec + '<!-- CRSREL:START -->')
    p.write_text(s2, encoding='utf8')
    print(lang, 'sources:', len(reg.order), 'citations:', sum(reg.cites.values()))
    return titles


if __name__ == '__main__':
    titles = {}
    for lg in LANGS:
        titles = transform(lg, titles)
