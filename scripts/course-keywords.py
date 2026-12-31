#!/usr/bin/env python3
"""Course keywords tag (owner, Dec 17 2026): built from each page's own title and unit titles in that language, never invented.
keywords = course name, course code, "free self-study course" (in the language), then each unit's head phrase (text before
its first comma or colon). Used Dec 17 to replace the old localized Kids Planet Map tag on 26 courses (fr, es, ar, it, he)
and add the English tag. kw(page, lang) returns (content, unit phrases).
"""
import re, html, sys
L=['en','fr','es','ar','it','he']
FREE={'en':'free self-study course','fr':'cours gratuit en autonomie','es':'curso gratuito de autoestudio','ar':'مقرر مجاني للتعلم الذاتي','it':'corso gratuito in autoapprendimento','he':'קורס חינמי ללימוד עצמי'}
KIDS=('Carte de la planète pour les enfants','Mapa del planeta para niños','Mappa del pianeta per bambini','خريطة الكوكب للأطفال','מפת כוכב הלכת לילדים')
PAGES='Aerodynamics_I Aerospace_Structures Aircraft_Performance Avionics_Systems_Engineering Capstone_Design Circuits Differential_Equations Dynamics Engineering_Graphics_CAD Flight_Dynamics_Controls Fluid_Mechanics General_Chemistry_I Heat_Transfer Intro_to_Programming Linear_Algebra Mechanics_of_Materials Numerical_Methods Orbital_Mechanics Physics_I Physics_II Probability_Statistics Propulsion Spacecraft_Design Statics Sustainable_Aviation Thermodynamics'.split()
def clean(x): return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>','',x))).strip()
def kw(page,l):
    p=f'{page}.html' if l=='en' else f'{l}/{page}.html'; s=open(p,encoding='utf8').read()
    t=clean(re.search(r'<title>(.*?)</title>',s).group(1)).split(' | ')[0]
    m=re.match(r'(.*?)\s*\(([^)]*)\)\s*$',t); name,code=(m.group(1),m.group(2)) if m else (t,'')
    units=[]
    for h in re.findall(r'<h2 id="u\d+-h">(.*?)</h2>',s,re.S):
        h=re.sub(r'<span class="crs-wk-lab">.*?</span>\s*</span>|<span class="crs-wk-lab">.*?:</span>','',h,flags=re.S)
        h=clean(h).strip(' :')
        h=re.split(r'\s*[,:،;]\s*',h)[0].strip()
        if h and h.lower() not in [u.lower() for u in units]: units.append(h)
    parts=[name]+([code] if code else [])+[FREE[l]]+units
    return ', '.join(x.replace('"','') for x in parts), units

KW_TAG = re.compile(r'<meta\b[^>]*\bname=["\']keywords["\'][^>]*>', re.I)

def apply(raw, keywords):
    """Put one keywords tag on the page. Insert after the description when the tag is missing."""
    tag = '<meta name="keywords" content="%s">' % html.escape(keywords, quote=True)
    if '</head>' not in raw:
        return raw
    head, rest = raw.split('</head>', 1)
    found = list(KW_TAG.finditer(head))
    if found:
        head = KW_TAG.sub('', head)
        # Keep the first tag's place: put the new tag where the first old tag stood.
        at = found[0].start()
        head = head[:at] + tag + head[at:]
    else:
        m = re.search(r'<meta\b[^>]*\bname=["\']description["\'][^>]*>', head, re.I)
        if m:
            head = head[:m.end()] + '\n' + tag + head[m.end():]
        else:
            head = re.sub(r'</title>', '</title>\n' + tag, head, count=1, flags=re.I)
    return head + '</head>' + rest

def write_page(page, lang):
    path = f'{page}.html' if lang == 'en' else f'{lang}/{page}.html'
    raw = open(path, encoding='utf8').read()
    keywords, _units = kw(page, lang)
    nxt = apply(raw, keywords)
    if nxt != raw:
        open(path, 'w', encoding='utf8').write(nxt)
        return True
    return False

if __name__ == "__main__":  # preview, or --write [Page ...] to store the tag
    args = sys.argv[1:]
    write = '--write' in args
    pages = [a[:-5] if a.endswith('.html') else a for a in args if a != '--write'] or (
        ['Mechanics_of_Materials'] if write else ['Circuits', 'Propulsion', 'Linear_Algebra', 'Physics_I'])
    if write:
        n = 0
        for pg in pages:
            for l in L:
                if write_page(pg, l):
                    n += 1
                    print('wrote', l, pg)
        print('course-keywords:', n, 'pages')
    else:
        preview = [('Circuits','en'),('Circuits','fr'),('Propulsion','ar'),('Linear_Algebra','he'),('Physics_I','es')]
        if pages != ['Circuits', 'Propulsion', 'Linear_Algebra', 'Physics_I']:
            preview = [(pg, l) for pg in pages for l in L]
        for pg, l in preview:
            k, u = kw(pg, l); print(l, pg, len(u), '|', k[:400]); print()
