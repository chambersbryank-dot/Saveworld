"""Propulsion (AERO 410): one step before the Calculus I design (scripts/course_ux.py), Senior design pass, Dec 28 2026.
The banner formulas are shown with real subscripts (I_sp becomes I with a small sp). The long area–Mach formula leaves
the banner, where it broke over two lines on phones and came out scrambled in Arabic and Hebrew; it stays in Unit 3 and the formula sheet."""
import re


def pre(s, lang, root):
    s, n = re.subn(r'<a class="sp-stick-link" href="[^"]*#areamach"[^>]*>.*?</a>', '', s, flags=re.S)
    assert n == 1, n
    return re.sub(r'(<a class="sp-stick-link"[^>]*><span aria-hidden="true">)(.*?)(</span></a>)',
                  lambda m: m[1] + re.sub(r'_([A-Za-z0-9]+)', r'<sub>\1</sub>', m[2]) + m[3], s, flags=re.S)
