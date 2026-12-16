"""Intro to Programming (ENGR 130): the steps the page needs before scripts/course_ux.py gives it the Calculus I
master design (Dec 14 2026). Read by course_ux.run through UX['prog101']['pre'].

pre(s, lang, root) -> page with
  * readable plain-text lines under each equation (the old ones were KaTeX text with the fractions and roots lost,
    e.g. "F=95C+32" for F = (9/5)·C + 32)
  * the lecture's credit line moved into the Sources list (licence and terms links go with its entry)
  * an empty Sources section in the same place and markup as the other Template+ courses
"""
import html
import re
import subprocess

# TeX on the page -> the text line under it (Unicode, the same in all six languages, like the formulas themselves)
EQ = {
    r'W=mg': 'W = mg',
    r'\text{change}=\frac{x_{new}-x_{old}}{x_{old}}': 'change = (x_new − x_old) / x_old',
    r'\sum_{n=1}^{100}n=\frac{100\cdot101}{2}=5050': '∑ n (n = 1 … 100) = (100 · 101) / 2 = 5050',
    r'x_{k+1}=x_k+\Delta': 'xₖ₊₁ = xₖ + Δ',
    r'F=\tfrac95C+32': 'F = (9/5) · C + 32',
    r'V_s=\sqrt{\frac{2W}{\rho SC_{L,\max}}}': 'Vₛ = √(2W / (ρ · S · C_L,max))',
    r'\bar x=\frac1n\sum_{i=1}^n x_i': 'x̄ = (1/n) · ∑ xᵢ (i = 1 … n)',
    r'\text{rate}=\frac{x_{last}-x_{first}}{t_{last}-t_{first}}': 'rate = (x_last − x_first) / (t_last − t_first)',
    r'1\ \text{cfs}=0.0283168\ \text{m}^3/\text{s}': '1 cfs = 0.0283168 m³/s',
    r'y\approx mx+b': 'y ≈ mx + b',
    r'V=\sum Q_i\,\Delta t': 'V = ∑ Qᵢ · Δt',
    r'|x_{computed}-x_{expected}|<\varepsilon': '|x_computed − x_expected| &lt; ε',
    r'\text{steps}_{binary}\approx\lceil\log_2 n\rceil': 'steps_binary ≈ ⌈log₂ n⌉',
    r'n=\left\lceil\log_2\frac{b-a}{\text{tol}}\right\rceil': 'n = ⌈log₂((b − a) / tol)⌉',
    r'v_{k+1}=v_k+a_k\,\Delta t,\quad x_{k+1}=x_k+v_{k+1}\,\Delta t': 'vₖ₊₁ = vₖ + aₖ · Δt,   xₖ₊₁ = xₖ + vₖ₊₁ · Δt',
    r'R=\frac{v_0^2\sin2\theta}{g}': 'R = v₀² sin 2θ / g',
    r'\vec a=-\frac{GM}{r^3}\vec r': 'a⃗ = −(GM / r³) · r⃗',
    r'P_{k+1}=P_k+h\,rP_k\left(1-\frac{P_k}K\right)': 'Pₖ₊₁ = Pₖ + h · r · Pₖ · (1 − Pₖ / K)',
    r'\text{rate}=\text{slope of }\text{np.polyfit(year, ppm, 1)}': 'rate = slope of np.polyfit(year, ppm, 1)',
    r'\Delta T\ \text{per decade}=10\times\text{slope}': 'ΔT per decade = 10 × slope',
    r'V=\sum_iQ_i\times86{,}400\ \text{s}': 'V = ∑ Qᵢ × 86,400 s',
    r'\vec a=-g\hat y-k\,|\vec v|\,\vec v': 'a⃗ = −g ŷ − k · |v⃗| · v⃗',
}

OCW16 = ('https://ocw.mit.edu/courses/6-0001-introduction-to-computer-science-and-programming-in-python-fall-2016/'
         'resources/lecture-7-testing-debugging-exceptions-and-assertions/')
PY = 'Python Software Foundation'
NOAA = 'NOAA Global Monitoring Laboratory'
GISS = 'NASA Goddard Institute for Space Studies'
USGS = 'U.S. Geological Survey'
# url -> (author, year, title, description[, 'ocw']) ; 'ocw' adds the licence and terms links the page showed
EXTRA = {
    'https://docs.python.org/3/tutorial/': (PY, 'n.d.', 'The Python tutorial', ''),
    'https://docs.python.org/3/library/csv.html': (PY, 'n.d.', 'csv: CSV file reading and writing', ''),
    'https://ocw.mit.edu/courses/6-100l-introduction-to-cs-and-programming-using-python-fall-2022/':
        ('MIT OpenCourseWare', '2022', '6.100L Introduction to CS and programming using Python (Fall 2022)', '[Course materials]'),
    OCW16: ('MIT OpenCourseWare', '2016', '6.0001 Introduction to computer science and programming in Python (Fall 2016): '
            'Lecture 7, testing, debugging, exceptions and assertions', '[Lecture video and notes]', 'ocw'),
    'https://cs50.harvard.edu/python/': ('Harvard University', 'n.d.', 'CS50’s introduction to programming with Python', '[Online course]'),
    'https://colab.research.google.com/': ('Google', 'n.d.', 'Google Colaboratory', '[Online notebooks]'),
    'https://jupyter.org/try-jupyter/lab/': ('Project Jupyter', 'n.d.', 'Try Jupyter: JupyterLab in the browser', '[Online notebooks]'),
    'https://numpy.org/doc/stable/user/absolute_beginners.html': ('NumPy Developers', 'n.d.', 'NumPy: The absolute basics for beginners', ''),
    'https://matplotlib.org/stable/tutorials/pyplot.html': ('Matplotlib Development Team', 'n.d.', 'Pyplot tutorial', ''),
    'https://docs.pytest.org/': ('pytest developers', 'n.d.', 'pytest documentation', ''),
    'https://gml.noaa.gov/ccgg/trends/data.html': (NOAA, 'n.d.', 'Trends in atmospheric carbon dioxide: Data', ''),
    'https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_annmean_mlo.csv': (NOAA, 'n.d.', 'Mauna Loa CO₂ annual mean data', '[Data set]'),
    'https://data.giss.nasa.gov/gistemp/': (GISS, 'n.d.', 'GISS surface temperature analysis (GISTEMP v4)', ''),
    'https://data.giss.nasa.gov/gistemp/tabledata_v4/GLB.Ts+dSST.csv': (GISS, 'n.d.', 'GISTEMP v4 global mean temperature anomalies', '[Data set]'),
    'https://waterdata.usgs.gov/monitoring-location/USGS-01646500/': (USGS, 'n.d.', 'Potomac River near Washington, DC (Little Falls), site 01646500', '[Monitoring location]'),
    'https://waterservices.usgs.gov/': (USGS, 'n.d.', 'USGS water services', '[Data API]'),
    'https://www.fisheries.noaa.gov/topic/population-assessments': ('NOAA Fisheries', 'n.d.', 'Population assessments', ''),
}


def _sources_section(lang, root):
    """The Sources section of a course that already has one (Engineering Graphics), emptied, with a lead that has no
    OpenStax sentence (this course links no OpenStax book)."""
    page = 'Engineering_Graphics_CAD.html' if lang == 'en' else f'{lang}/Engineering_Graphics_CAD.html'
    c = open(f'{root}/{page}', encoding='utf8').read()
    a = c.index('<section class="sp-hub sp-stick crs-sources" id="sources"')
    b = c.index('</section>', a) + len('</section>')
    sec = c[a:b]
    lo = sec.index('<ol class="crs-sources-list">')
    lc = sec.index('</ol>', lo)
    sec = sec[:lo] + '<ol class="crs-sources-list">\n' + sec[lc:]
    m = re.search(r'<p class="crs-sources-lead">(.*?)</p>', sec, re.S)
    lead = m.group(1)
    cut = lead.index('OpenStax')
    lead = lead[:max(lead.rfind('.', 0, cut), lead.rfind('。', 0, cut)) + 1]
    assert 'OpenStax' not in lead and lead, lang
    return sec[:m.start(1)] + lead + sec[m.end(1):]


# the course's full name, one line (Stage A's two lines ran together as "Introduction to ProgrammingFOR ENGINEERS")
TITLE = {
    'en': 'Introduction to Programming for Engineers (ENGR 130)',
    'fr': 'Initiation à la programmation pour ingénieurs (ENGR 130)',
    'es': 'Introducción a la programación para ingenieros (ENGR 130)',
    'ar': 'مدخل إلى البرمجة للمهندسين (<bdi dir="ltr">ENGR 130</bdi>)',
    'it': 'Programmazione di base per ingegneri (ENGR 130)',
    'he': 'מבוא לתכנות למהנדסים (<bdi dir="ltr">ENGR 130</bdi>)',
}


# Equation labels with words (review item 11, Dec 15 2026); code inside stays left to right
EQ_TR = {
    'rate = slope of np.polyfit(year, ppm, 1)': {
        'fr': 'taux = pente de np.polyfit(year, ppm, 1)', 'es': 'tasa = pendiente de np.polyfit(year, ppm, 1)',
        'ar': 'المعدّل = ميل <bdi dir="ltr">np.polyfit(year, ppm, 1)</bdi>', 'it': 'tasso = pendenza di np.polyfit(year, ppm, 1)',
        'he': 'קצב = השיפוע של <bdi dir="ltr">np.polyfit(year, ppm, 1)</bdi>'},
    'ΔT per decade = 10 × slope': {
        'fr': 'ΔT par décennie = 10 × pente', 'es': 'ΔT por década = 10 × pendiente', 'ar': 'ΔT لكل عقد = 10 × الميل',
        'it': 'ΔT per decennio = 10 × pendenza', 'he': 'ΔT לעשור = 10 × שיפוע'},
}
_B = '<bdi dir="ltr">'
def _T(en, fr, es, ar, it, he): return dict(en=en, fr=fr, es=es, ar=ar, it=it, he=he)
# Fixes to the base page text from Chief of Staff's live review (Dec 15 2026): (regex, replacement or per-language replacement)
FIXES = [
    # U1 quiz: ":=only" was a broken option; ":=" is itself an assignment operator in Python, so the wrong option is "<-" (R style)
    (r'(?<=value="2"> ):(?:<bdi dir="ltr">)?=only(?:</bdi>)?', '<bdi dir="ltr">&lt;-</bdi>'),
    # U2 practice answer: no stray colon after the code
    (r'<p>(?:<bdi dir="ltr">)?count = sum\(1 for n in range\(20\) if n % 2\)(?:</bdi>)?(?:&nbsp;|\s)*:\s*(?:\u200f)?10(?:</bdi>)?\.?</p>',
     '<p><bdi dir="ltr">count = sum(1 for n in range(20) if n % 2)</bdi> → 10.</p>'),
    # U8 Example 8.3: the ceiling of log2 n is only about the step count; the worst case is floor(log2 n) + 1
    (r'<li>(?:<bdi dir="ltr">)?math\.ceil\(math\.log2\(n\)\)(?:</bdi>)?[^<]*</li>', _T(
        '<li>math.ceil(math.log2(n)) is about the number of binary-search steps; the worst case is floor(log2 n) + 1.</li>',
        '<li>math.ceil(math.log2(n)) donne à peu près le nombre d’étapes de la recherche dichotomique ; dans le pire cas, il en faut floor(log2 n) + 1.</li>',
        '<li>math.ceil(math.log2(n)) es aproximadamente el número de pasos de la búsqueda binaria; en el peor caso son floor(log2 n) + 1.</li>',
        '<li><bdi dir="ltr">math.ceil(math.log2(n))</bdi> هو تقريبًا عدد خطوات البحث الثنائي؛ وفي أسوأ حالة يكون <bdi dir="ltr">floor(log2 n) + 1</bdi>.</li>',
        '<li>math.ceil(math.log2(n)) è all’incirca il numero di passi della ricerca binaria; nel caso peggiore sono floor(log2 n) + 1.</li>',
        '<li><bdi dir="ltr">math.ceil(math.log2(n))</bdi> הוא בערך מספר הצעדים של חיפוש בינארי; במקרה הגרוע הם <bdi dir="ltr">floor(log2 n) + 1</bdi>.</li>')),
    # U9 flashcard 2: say which Euler (plain Euler uses the old speed; the Try it uses Euler-Cromer)
    (r'(<p class="crs-fc-f">(?:Euler method|Méthode d’Euler|Método de Euler|طريقة أويلر|Metodo di Eulero|Metodo di Euler|שיטת אוילר)</p><p class="crs-fc-b">)(?:<bdi dir="ltr">)?x \+= v·dt(?:</bdi>)?\.(</p>)',
     _T('\\1Plain Euler: x += v·dt with the old speed, then update v. Euler-Cromer (the Try it) updates v first.\\2',
        '\\1Euler simple : x += v·dt avec l’ancienne vitesse, puis mise à jour de v. Euler-Cromer (l’exercice « À vous ») met d’abord v à jour.\\2',
        '\\1Euler simple: x += v·dt con la velocidad anterior y luego se actualiza v. Euler-Cromer (el «Inténtalo») actualiza v primero.\\2',
        '\\1أويلر البسيط: <bdi dir="ltr">x += v·dt</bdi> بالسرعة القديمة، ثم تحديث v. أما أويلر-كرومر («جرّب بنفسك») فيحدّث v أولًا.\\2',
        '\\1Eulero semplice: x += v·dt con la velocità vecchia, poi si aggiorna v. Eulero-Cromer (il «Prova tu») aggiorna prima v.\\2',
        '\\1אוילר פשוט: <bdi dir="ltr">x += v·dt</bdi> עם המהירות הישנה, ואז מעדכנים את v. אוילר-קרומר („נסו בעצמכם”) מעדכן קודם את v.\\2')),
]


def pre(s, lang, root, sources=True):  # sources=False: scripts/tplus.py builds the Sources list itself
    t = TITLE[lang]
    s, k = re.subn(r'<h1><span class="crs-t-line crs-t-line1">[^<]*</span>\s*<span class="crs-t-line crs-t-line2">.*?</span></h1>',
                   f'<h1><span class="crs-t-line crs-t-line1">{re.sub("<[^>]+>", "", t)}</span><span class="crs-t-line crs-t-line2">{t}</span></h1>', s, count=1, flags=re.S)
    assert k == 1, lang
    n = [0]

    def eq(m):
        tex = html.unescape(m.group(1))
        n[0] += 1
        lab = EQ_TR.get(EQ[tex], {}).get(lang, EQ[tex])
        g = m.group(0)[:m.start(3) - m.start(0)] + lab + m.group(0)[m.end(3) - m.start(0):]
        if lang in ('ar', 'he') and EQ[tex] in EQ_TR:  # words read right to left; the code stays left to right
            g = g.replace('<p class="crs-eqtext" dir="ltr">', '<p class="crs-eqtext">')
        return g
    s = re.sub(r'<annotation encoding="application/x-tex">(.*?)</annotation>(.*?)<p class="crs-eqtext" dir="ltr">(.*?)</p>', eq, s, flags=re.S)
    assert n[0] == 22, n[0]
    for old, new in FIXES:  # Chief of Staff's live review, Dec 15 2026
        s, k = re.subn(old, (lambda m, new=new: m.expand(new[lang] if isinstance(new, dict) else new)), s)
        assert k >= 1, (lang, old)
    # the lecture's credit line: its facts, licence and terms link go to its Sources entry
    s, k = re.subn(r'<p class="crs-src"><span lang="en">(?:<bdi dir="ltr">)?MIT 6\.0001 .*?</p>', '', s, count=1, flags=re.S)
    assert k == 1
    if not sources:
        return s
    k = s.index('<!-- CRSREL:START -->')
    return s[:k] + _sources_section(lang, root) + s[k:]


# the title in Calculus I's style: two short centred lines (36px / 600, 20.25px on phones), Calculus I's own CSS block
TWO = {
    'en': ('Introduction to Programming', 'for Engineers (ENGR 130)'),
    'fr': ('Initiation à la programmation', 'pour ingénieurs (ENGR 130)'),
    'es': ('Introducción a la programación', 'para ingenieros (ENGR 130)'),
    'ar': ('مدخل إلى البرمجة', 'للمهندسين (<bdi dir="ltr">ENGR 130</bdi>)'),
    'it': ('Programmazione di base', 'per ingegneri (ENGR 130)'),
    'he': ('מבוא לתכנות', 'למהנדסים (<bdi dir="ltr">ENGR 130</bdi>)'),
}


def post(s, lang, root):
    # the glossary in the AERO 101 form: letter headers, one row per term, case-insensitive order (Dec 14 2026)
    from glossary_dl import regroup
    s = regroup(s)
    a, b = TWO[lang]
    s, k = re.subn(r'<h1><span class="crs-t-line crs-t-line2">.*?</span></h1>',
                   f'<h1><span class="crs-t-line crs-t-line1">{a}</span> <span class="crs-t-line crs-t-line2">{b}</span></h1>', s, count=1, flags=re.S)
    assert k == 1, lang
    calc = open(f'{root}/Calculus_I.html', encoding='utf8').read()
    blk = re.search(r'<style id="crs-closed-skip">.*?</style>', calc, re.S).group(0)
    rules = blk[blk.index('html body.pranjay.crs-page .page-hero.hero-learn .page-hero-content h1{'):-len('</style>')]
    # the shared CSS keeps Sources unrendered behind a 10,000px placeholder (sized for Calculus I's 96 sources); this list
    # is ~2,000px, so the page shrank by ~8,000px while scrolling. Render it normally (Dec 14 2026, owner via Grok).
    rules += ('html body.pranjay.crs-page:has(.crs[data-course="prog101"]) .crs-sources'
              '{content-visibility:visible!important;contain-intrinsic-size:none!important}')
    s, k = re.subn(r'(<style id="crs-closed-skip">.*?)(</style>)', lambda m: m.group(1) + rules + m.group(2), s, count=1, flags=re.S)
    assert k == 1
    # the critical CSS every Template+ course shares (Earth opacity, buttons, folds); the #575 shell carried an older copy
    crit = re.search(r'<style id="crit"[^>]*>.*?</style>', calc, re.S).group(0)
    s, k = re.subn(r'<style id="crit"[^>]*>.*?</style>', lambda m: crit, s, count=1, flags=re.S)
    assert k == 1
    # this course joins the Template+ course lists in that CSS (Earth at 0.24, unit buttons, actions row), on this page only
    n = s.count(',[data-course="calc1"])')
    s = s.replace(',[data-course="calc1"])', ',[data-course="calc1"],[data-course="prog101"])')
    assert n > 10, n
    # assets/courses.css and mobile-fix.css list prog101 from Dec 14 2026 (PR "ENGR 130 Earth"); courses.css carries the code-box
    # look from Dec 15 2026 (pre.crs-code / pre.crs-out, Calc I card style): fetch the new copies
    for css, ver in (('courses.css', CSS_VER), ('mobile-fix.css', '20261214p')):
        s, k = re.subn(rf'(assets/{re.escape(css)})\?v=\w+', rf'\g<1>?v={ver}', s)
        assert k >= 2, (css, k)
    # code boxes from the original page: drop the old inline style, and give "Output" the Calc I "Answer:" form
    s = re.sub(r'(<pre class="crs-(?:code|out)" dir="ltr") style="[^"]*"', r'\1', s)
    s = re.sub(r'<p><strong>([^<:]+)</strong></p>(<pre class="crs-out" dir="ltr"><code>.*?</code></pre>)',
               r'<div class="crs-ans crs-outbox"><p class="crs-out-lab"><strong>\1:</strong></p>\2</div>', s, flags=re.S)
    assert 'style="direction:ltr;text-align:left;overflow-x:auto' not in s
    # this page is rebuilt from an old snapshot, so later sitewide edits would be lost: keep the footer newsletter line and the
    # shared script/stylesheet versions of Calculus I (same language), whichever version is newer (Dec 15 2026)
    calc = open(f'{root}/' + ('' if lang == 'en' else lang + '/') + 'Calculus_I.html', encoding='utf8').read()
    gu = re.search(r'<!-- GROWNUPS:START -->.*?<!-- GROWNUPS:END -->', calc, re.S)
    if gu:
        s, k = re.subn(r'<!-- GROWNUPS:START -->.*?<!-- GROWNUPS:END -->', lambda m: gu.group(0), s, count=1, flags=re.S)
        assert k == 1, lang
    cv = dict(re.findall(r'(?:src|href)="(?:\.\./)?/?([^"?]+\.(?:js|css))\?v=([^"]+)"', calc))
    def ver(m):
        path, v = m.group(2), m.group(3)
        c = cv.get(path)
        return m.group(0) if not c or c <= v or path in ('assets/courses.css', 'assets/mobile-fix.css') else f'{m.group(1)}{path}?v={c}"'
    s = re.sub(r'((?:src|href)="(?:\.\./)?/?)([^"?]+\.(?:js|css))\?v=([^"]+)"', ver, s)
    return s


CSS_VER = '20261215c'
