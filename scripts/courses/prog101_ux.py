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


def pre(s, lang, root, sources=True):  # sources=False: scripts/tplus.py builds the Sources list itself
    t = TITLE[lang]
    s, k = re.subn(r'<h1><span class="crs-t-line crs-t-line1">[^<]*</span>\s*<span class="crs-t-line crs-t-line2">.*?</span></h1>',
                   f'<h1><span class="crs-t-line crs-t-line1">{re.sub("<[^>]+>", "", t)}</span><span class="crs-t-line crs-t-line2">{t}</span></h1>', s, count=1, flags=re.S)
    assert k == 1, lang
    n = [0]

    def eq(m):
        tex = html.unescape(m.group(1))
        n[0] += 1
        return m.group(0)[:m.start(3) - m.start(0)] + EQ[tex] + m.group(0)[m.end(3) - m.start(0):]
    s = re.sub(r'<annotation encoding="application/x-tex">(.*?)</annotation>(.*?)<p class="crs-eqtext" dir="ltr">(.*?)</p>', eq, s, flags=re.S)
    assert n[0] == 22, n[0]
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
    # assets/courses.css and mobile-fix.css list prog101 from Dec 14 2026 (PR "ENGR 130 Earth"): fetch the new copies
    for css in ('courses.css', 'mobile-fix.css'):
        s, k = re.subn(rf'(assets/{re.escape(css)})\?v=\w+', r'\1?v=20261214p', s)
        assert k >= 2, (css, k)
    return s
