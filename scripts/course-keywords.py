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
if __name__ == "__main__":  # preview
    for pg,l in [('Circuits','en'),('Circuits','fr'),('Propulsion','ar'),('Linear_Algebra','he'),('Physics_I','es')]:
        k,u=kw(pg,l); print(l,pg,len(u),'|',k[:400]); print()
