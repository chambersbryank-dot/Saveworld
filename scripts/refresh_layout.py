#!/usr/bin/env python3
"""Dec 13 2026: the AERO 101 / homepage ("pranjay") layout for the Learn, calculator, Kids and About page groups, as a
post-pass the page generators call on their own output (build-learn.py, build-calcs.py, build-top-ten.py), or run by hand:
    python3 scripts/refresh_layout.py [Page.html ...]      (no arguments = every page in PLAN, all six languages)
Style and layout only: body class pranjay, assets/pranjay.css + assets/learn-refresh.css, the light hero (no photo slides or
hero credit), heading rows with Back to top, floating formula links, no floating Donate/Help. Content and scripts are kept.
Idempotent: a page that already has the pranjay body class only gets its learn-refresh.css version updated.
Formula ids/labels: scripts/refresh_sticks.json (from the course pages). Not for course pages."""
import re, sys, json, os, hashlib
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LANGS = ['', 'fr/', 'es/', 'ar/', 'it/', 'he/']
STICKS = json.load(open(os.path.join(ROOT, 'scripts', 'refresh_sticks.json'), encoding='utf-8'))
def _h(p): return hashlib.sha256(open(os.path.join(ROOT, p), 'rb').read()).hexdigest()[:10]
LR = _h('assets/learn-refresh.css'); PJ = _h('assets/pranjay.css')
TOP = {"en": "Back to top", "fr": "Haut de page", "es": "Volver arriba", "ar": "العودة إلى الأعلى", "it": "Torna su", "he": "חזרה למעלה"}
# page -> [formula set, is a lab/calculator page]
PLAN = {
  'Learn_Aero.html': ['aero', False],
  'Learn_Chemistry.html': ['chem', False],
  'Learn_Engineering.html': ['eng', False],
  'Learn_Jet_Propulsion.html': ['aero', False],
  'Learn_Math.html': ['math', False],
  'Learn_Orbits.html': ['space', False],
  'Learn_Physics.html': ['physics', False],
  'Learn_Rocket_Propulsion.html': ['space', False],
  'Aero_Guide.html': ['aero', False],
  'Aero_Math.html': ['aero', False],
  'Aero_Lab.html': ['aero', True],
  'Orbits_Guide.html': ['space', False],
  'Orbit_Math.html': ['space', False],
  'Physics_Guide.html': ['physics', False],
  'Physics_Math.html': ['physics', False],
  'Physics_Lab.html': ['physics', True],
  'Calculators.html': ['general', True],
  'Delta_V_Calculator.html': ['space', True],
  'Hohmann_Transfer_Calculator.html': ['space', True],
  'Lift_Equation_Calculator.html': ['aero', True],
  'Mach_Number_Calculator.html': ['aero', True],
  'Orbital_Period_Calculator.html': ['space', True],
  'Orbital_Velocity_Calculator.html': ['space', True],
  'Pendulum_Period_Calculator.html': ['physics', True],
  'Projectile_Motion_Drag_Calculator.html': ['physics', True],
  'Rotor_Hover_Power_Calculator.html': ['aero', True],
  'Stall_Speed_Calculator.html': ['aero', True],
  'Thrust_to_Weight_Calculator.html': ['aero', True],
  'Homeschool.html': ['general', False],
  'AP_IB_Physics.html': ['physics', False],
  'Student_Questions.html': ['general', False],
  'Match.html': ['general', False],
  'Boarding_Pass.html': ['space', False],
  'Kids_World.html': ['general', False],
  'Myth_or_Fact_Arcade.html': ['general', False],
  'Satellite_Explorer.html': ['space', False],
  'Space_Passport.html': ['space', False],
  'Top_Ten.html': ['general', False],
  'Sitemap.html': ['general', False],
  'Spread_the_Word.html': ['general', False],
  'Corrections.html': ['general', False],
  'Changelog.html': [None, False],
  'How_We_Evaluate.html': ['general', False],
  'Media_Provenance.html': [None, False],
  'Vetted_Badge.html': ['general', False],
  'Adopt_a_Solution.html': ['general', False],
  'Rawanes_Mission_Log.html': ['space', False],
}

SLOTS = [(2,14,-12),(3,38,10),(88,22,12),(2,62,-14),(89,46,-10),(3,84,12),(88,70,14),(89,90,-12)]
SETS = {
 'aero': ['bernoulli','lift','drag','breguet','reynolds','vorbit','period','visviva'],
 'space': ['vorbit','period','visviva','phys-rocket','phys-kepler3','phys-newton2','phys-work-energy','drag'],
 'physics': ['phys-newton2','phys-work-energy','phys-rocket','phys-kepler3','bernoulli','drag','vorbit','calc-derivative'],
 'math': ['calc-derivative','calc-chain','calc-ftc','calc-power','calc2-parts','calc2-geometric','calc3-dot','calc3-gradient'],
 'chem': ['chem-ideal-gas','chem-dilution','chem-heat','chem-gibbs','phys-work-energy','calc-derivative'],
 'eng': ['cad-fit','cad-position','phys-newton2','phys-work-energy','bernoulli','reynolds','calc-derivative','chem-heat'],
 'general': ['lift','drag','vorbit','period','phys-newton2','phys-rocket','chem-ideal-gas','calc-derivative'],
}
STICKATTR = {'aero':'aero','space':'space','physics':'general','math':'general','chem':'chem','eng':'general','general':'general'}

def sticks(page, lang, setname):
    out = []
    for (x,y,a), fid in zip(SLOTS, SETS[setname]):
        lab, eq = STICKS[fid][lang if lang == 'en' else lang + '/']
        out.append('<a class="sp-stick-link" href="Formula_Help.html?return=%s%%23top#%s" aria-label="%s" style="--x:%d%%;--y:%d%%;--a:%ddeg"><span aria-hidden="true" data-eq="%s"></span></a>' % (page, fid, lab, x, y, a, eq))
    return '<div class="sp-sticks" aria-label="" role="presentation" style="position:absolute;inset:0;pointer-events:none">' + ''.join(out) + '</div>' if False else ''.join(out)

def hero(s):
    m = re.search(r'<section class="page-hero[^"]*"[^>]*>', s)
    if not m: return s, 'nohero'
    start = m.start(); depth = 0; i = start
    for t in re.finditer(r'<(/?)section\b', s[start:]):
        depth += -1 if t.group(1) else 1
        if depth == 0: end = start + t.end() + s[start + t.end():].find('>') + 1; break
    h = s[start:end]
    o = h
    h = re.sub(r'<div class="spx-slide[^"]*" aria-hidden="true">.*?</picture></div>', '', h, flags=re.S)
    h = re.sub(r'<div class="spx-slide[^>]*>.*?</template></div>', '', h, flags=re.S)
    h = re.sub(r'<span class="spb-sweep" aria-hidden="true"></span>', '', h)
    h = re.sub(r'<span class="hero-credit[^"]*">.*?</span>', '', h, flags=re.S)
    h = re.sub(r'<button type="button" class="spb-pause"[^>]*>.*?</button>', '', h, flags=re.S)
    h = h.replace('<!-- ANIMBAN:START --><!-- ANIMBAN:END -->', '')
    credit = ''
    cm = re.search(r'<p class="hero-video-credit">.*?</p>', h, re.S)
    if cm:
        credit = cm.group(0).replace('class="hero-video-credit"', 'class="pg-credit photo-credit"')
        h = h.replace(cm.group(0), '')
    if 'hero-credit' in h: return s, 'credit-left'
    op = re.match(r'<section ([^>]*)>', h)
    attrs = op.group(1)
    if ' id="' not in ' ' + attrs: attrs += ' id="top"'
    newop = '<section ' + attrs + '>'
    if 'hero-mark' not in h: newop += '<div class="hero-mark" aria-hidden="true"></div>'
    h = newop + h[op.end():]
    s = s[:start] + h + s[end:]
    if credit:
        k = s.rfind('</main>')
        s = s[:k] + credit + s[k:]
    return s, 'ok' + ('+credit' if credit else '')

def wrap_h2(s, lang, stick):
    i = s.find('<main id="main">'); j = s.rfind('</main>')
    body = s[i:j]
    # protected regions
    prot = []
    for pat in [r'<aside class="nl-call".*?</aside>', r'<section class="dt-bar.*?</section>', r'<section class="page-hero.*?</section>', r'<summary.*?</summary>', r'<style.*?</style>', r'<script.*?<\/script>', r'<template.*?</template>', r'<button.*?</button>', r'<a [^>]*>.*?</a>']:
        for m in re.finditer(pat, body, re.S): prot.append((m.start(), m.end()))
    n = 0; out = []; last = 0
    for m in re.finditer(r'<h2\b[^>]*>.*?</h2>', body, re.S):
        if any(a <= m.start() < b for a, b in prot): continue
        before = body[max(0, m.start()-60):m.start()]
        if 'sp-hub' in before: continue
        out.append(body[last:m.start()])
        out.append('<div class="sp-hub sp-stick" data-stick="%s">%s<p class="sol-top"><a class="sol-top-a" href="#top">%s</a></p></div>' % (stick, m.group(0), TOP[lang]))
        last = m.end(); n += 1
    out.append(body[last:])
    return s[:i] + ''.join(out) + s[j:], n

def refresh(path, page, setname, lab, full=False):
    """Bring one page to the refreshed layout. A page that is already 'pranjay' only gets the stylesheet version bumped, unless full=True:
    then the parts a generator may have re-emitted in the old layout (light hero, heading rows with Back to top, formula stickers) are
    checked one by one and only the missing ones are added (every step is a no-op when it is already in place)."""
    s = open(os.path.join(ROOT, path), encoding='utf-8').read()
    pran = bool(re.search(r'<body\b[^>]*\bclass="[^"]*\bpranjay\b', s))
    lang = path.split('/')[0] if '/' in path else 'en'
    if pran and not full:
        s2 = re.sub(r'(assets/learn-refresh\.css\?v=)[0-9a-f]+', r'\g<1>' + LR, s)
        if s2 != s: open(os.path.join(ROOT, path), 'w', encoding='utf-8').write(s2); return 'version'
        return 'already'
    o = s
    n_css = 0
    if not pran:
        # 1 body class
        bm = re.search(r'(<body\b[^>]*?\bclass=")([^"]*)"', s)
        cls = bm.group(2).split()
        add = ['pranjay', 'edu-page'] + (['lab-page'] if lab else [])
        cls = add + [c for c in cls if c not in add]
        s = s[:bm.start()] + bm.group(1) + ' '.join(cls) + '"' + s[bm.end():]
    # 2 stylesheets: learn-open.css -> pranjay.css, then learn-refresh.css right after it (a generator may already have copied the new links)
    n_css = len(re.findall(r'assets/learn-open\.css\?v=[\w.-]+', s))
    s = re.sub(r'assets/learn-open\.css\?v=[\w.-]+', 'assets/pranjay.css?v=' + PJ, s)
    if 'pranjay.css' not in s:
        return 'NO-CSS-LINK'
    if 'learn-refresh.css' in s:
        s = re.sub(r'(assets/learn-refresh\.css\?v=)[0-9a-f]+', r'\g<1>' + LR, s)
    else:
        pj = None
        for m in re.finditer(r'<link\b[^>]*href="((?:\.\./)?)assets/pranjay\.css\?v=[0-9a-f]+"[^>]*>\n?', s):
            if 'preload' not in m.group(0): pj = m; break
        if not pj: return 'NO-CSS-LINK'
        s = s[:pj.end()] + '<link rel="stylesheet" href="%sassets/learn-refresh.css?v=%s">\n' % (pj.group(1), LR) + s[pj.end():]
    # 3 hero
    if page == 'Match.html' and not pran:
        hm = re.search(r'<section class="page-hero hero-learn match-hero hero has-video">.*?</section>', s, re.S)
        sec = hm.group(0)
        h1 = re.search(r'<h1[^>]*>(.*?)</h1>', sec, re.S).group(1)
        pp = re.search(r'<p class="hero-email">(.*?)</p>', sec, re.S).group(1)
        s = s.replace(sec, '<section class="page-hero hero-learn match-hero" id="top"><div class="hero-mark" aria-hidden="true"></div><div class="page-hero-content"><h1>%s</h1><p>%s</p></div></section>' % (h1, pp))
        hs = 'match'
    else:
        s, hs = hero(s)
        if hs == 'nohero':
            m = re.search(r'<div class="(cl-wrap|prov-wrap)">(<h1[^>]*>.*?</h1>)<p class="edu-lead">(.*?)</p>', s, re.S)
            if m:
                s = s[:m.start()] + '<section class="page-hero hero-learn" id="top"><div class="hero-mark" aria-hidden="true"></div><div class="page-hero-content">%s<p>%s</p></div></section><div class="%s">' % (m.group(2), m.group(3), m.group(1)) + s[m.end():]
                hs = 'synth'
    # 4 floating Donate/Help (hidden by pranjay on edu pages; drop the markup like Learn.html)
    s, nh = re.subn(r'<a class="sticky-help" href="[^"]*">[^<]*</a>', '', s)
    # 5 heading rows with Back to top + formula stickers
    s, nw = wrap_h2(s, lang, STICKATTR[setname or 'general'])
    if page != 'Match.html' and setname and 'sp-stick-link' not in s:
        s = s.replace('<main id="main">', '<main id="main">' + sticks(page, lang, setname), 1)
    if s == o: return 'already'
    open(os.path.join(ROOT, path), 'w', encoding='utf-8').write(s)
    return ('full ' if pran else '') + 'css%d hero:%s help%d h2:%d' % (n_css, hs, nh, nw)


def apply(pages, langs=LANGS, log=True, full=True):
    """Refresh each listed page (names like 'Learn_Aero.html') in the given languages; returns the number changed."""
    n = 0
    for page in pages:
        if page not in PLAN: continue
        sset, lab = PLAN[page]
        for l in langs:
            p = l + page
            if not os.path.exists(os.path.join(ROOT, p)): continue
            r = refresh(p, page, sset, lab, full)
            if r not in ('already',): n += 1
            if log and r not in ('already', 'version'): print('refresh_layout', p, r)
    return n

if __name__ == '__main__':
    apply(sys.argv[1:] or list(PLAN))
