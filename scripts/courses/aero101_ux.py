"""AERO 101 (Intro to Aerospace Engineering): steps around scripts/course_ux.py's Calc I design (Dec 14 2026).
Design only: the course content stays as aero101-tplus.py left it (that script is not rerun).
post(): keep AERO 101's own two-line title, in normal case like Calculus I ("Single-variable" / "Calculus I (MATH 110)").
"""
import re

TWO = {
    'en': ('Introduction to', 'Aerospace Engineering (AERO 101)'),
    'fr': ('Introduction à', 'l’ingénierie aérospatiale (AERO 101)'),
    'es': ('Introducción a', 'la ingeniería aeroespacial (AERO 101)'),
    'ar': ('مقدمة في', 'هندسة الطيران والفضاء (<bdi dir="ltr">AERO 101</bdi>)'),
    'it': ('Introduzione all’', 'ingegneria aerospaziale (AERO 101)'),
    'he': ('מבוא', 'להנדסת אווירונאוטיקה וחלל (<bdi dir="ltr">AERO 101</bdi>)'),
}
EXTRA = {}


def pre(s, lang, root):
    return s


def post(s, lang, root):
    a, b = TWO[lang]
    s, k = re.subn(r'<h1>.*?</h1>', f'<h1><span class="crs-t-line crs-t-line1">{a}</span> <span class="crs-t-line crs-t-line2">{b}</span></h1>',
                   s, count=1, flags=re.S)
    assert k == 1, lang
    return s
