"""Propulsion (AERO 410): one step before the Calculus I design (scripts/course_ux.py), Senior design pass, Dec 28 2026.
The banner formulas are shown with real subscripts (I_sp becomes I with a small sp). Nothing else on the page is changed."""
import re


def pre(s, lang, root):
    return re.sub(r'(<a class="sp-stick-link"[^>]*><span aria-hidden="true">)(.*?)(</span></a>)',
                  lambda m: m[1] + re.sub(r'_([A-Za-z0-9]+)', r'<sub>\1</sub>', m[2]) + m[3], s, flags=re.S)
