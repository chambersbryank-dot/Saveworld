#!/usr/bin/env python3
"""Run once, Dec 29 2026 (TOOLKIT-001): takes the sentences that belong to one course only out of the published panels (origin/main 6a2f7e08)
and writes them to extras.json, in the languages each page exists in. The general sentences around them came from course-local overrides and are
dropped: the shared panel says them now."""
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
BASE = '6a2f7e08a3f640efa253aa0073826e46252bd797'
PROP = '5f5b3fc28754abc10d20b932790afc22846e5288'   # the Propulsion translations of PR #948, so that they inherit the shared text when they arrive
LANGS = ['en', 'fr', 'es', 'ar', 'it', 'he']
C = {'Aerodynamics_I': 'e', 'Aerospace_Structures': 'epa', 'Aircraft_Performance': 'epa', 'Avionics_Systems_Engineering': 'ep', 'Fluid_Mechanics': 'e', 'Heat_Transfer': 'ep',
     'Numerical_Methods': 'epa', 'Orbital_Mechanics': 'ep', 'Probability_Statistics': 'epa', 'Propulsion': 'ep', 'Spacecraft_Design': 'ep', 'Sustainable_Aviation': 'ep',
     'Thermodynamics': 'e', 'Flight_Dynamics_Control': 'f'}
FDC = {'en': 'This is how you find the time to half amplitude in Unit 5 and a damping ratio from an overshoot in Unit 7.',
       'fr': 'C’est ainsi que l’on trouve le temps de demi-amplitude dans l’unité 5 et un taux d’amortissement à partir d’un dépassement dans l’unité 7.',
       'es': 'Así se halla el tiempo hasta media amplitud en la Unidad 5 y una razón de amortiguamiento a partir de un sobreimpulso en la Unidad 7.',
       'ar': 'وبهذا تجد زمن نصف المطال في الوحدة 5 ونسبة التخميد من التجاوز في الوحدة 7.',
       'it': 'Così si trova il tempo di dimezzamento nell’Unità 5 e un rapporto di smorzamento da una sovraelongazione nell’Unità 7.',
       'he': 'כך מוצאים את הזמן עד חצי משרעת ביחידה 5 ואת יחס הריסון מתוך חריגת יתר ביחידה 7.'}
WING = {'en': 'Integrating the shear along a wing gives its bending moment.', 'fr': 'En intégrant l’effort tranchant le long d’une aile, on obtient son moment fléchissant.', 'es': 'Al integrar el cortante a lo largo de un ala se obtiene su momento flector.',
        'ar': 'ويعطي تكامل قوة القص على امتداد الجناح عزم الانحناء.', 'it': 'Integrando il taglio lungo un’ala si ottiene il suo momento flettente.', 'he': 'אינטגרציה של כוח הגזירה לאורך כנף נותנת את מומנט הכפיפה שלה.'}
BREGUET = {'en': 'The logarithm in the Breguet range equation comes from ∫dt/t.', 'fr': 'Le logarithme de l’équation de Breguet vient de ∫dt/t.', 'es': 'El logaritmo de la ecuación de Breguet viene de ∫dt/t.',
           'ar': 'يأتي اللوغاريتم في معادلة بريغيه من <bdi dir="ltr">∫dt/t</bdi>.', 'it': 'Il logaritmo nell’equazione di Breguet viene da ∫dt/t.', 'he': 'הלוגריתם במשוואת ברגה מגיע מ־<bdi dir="ltr">∫dt/t</bdi>.'}
DECAY = {'en': 'The logarithm in exponential decay comes from ∫dt/t.', 'fr': 'Le logarithme de la décroissance exponentielle vient de ∫dt/t.', 'es': 'El logaritmo del decaimiento exponencial viene de ∫dt/t.',
         'ar': 'يأتي اللوغاريتم في الاضمحلال الأسي من <bdi dir="ltr">∫dt/t</bdi>.', 'it': 'Il logaritmo nel decadimento esponenziale viene da ∫dt/t.', 'he': 'הלוגריתם בדעיכה מעריכית מגיע מ־<bdi dir="ltr">∫dt/t</bdi>.'}
RATE = {'en': 'A rate like 1/t leads to a logarithm.', 'fr': 'Un taux comme 1/t mène à un logarithme.', 'es': 'Una tasa como 1/t lleva a un logaritmo.',
        'ar': 'ويؤدي معدل مثل <bdi dir="ltr">1/t</bdi> إلى لوغاريتم.', 'it': 'Un tasso come 1/t porta a un logaritmo.', 'he': 'קצב כמו <bdi dir="ltr">1/t</bdi> מוביל ללוגריתם.'}


def old(page, lang):
    p = f'{page}.html' if lang == 'en' else f'{lang}/{page}.html'
    rev = PROP if page == 'Propulsion' and lang != 'en' else BASE
    r = subprocess.run(['git', 'show', f'{rev}:{p}'], cwd=ROOT, capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else None


def explain(s, pid):
    a = s.find(f'id="{pid}"')
    if a < 0:
        return None
    b = s.index('crs-tk-body', a)
    return re.findall(r'<p>(.*?)</p>', s[b:s.index('<h4>', b)], re.S)


def sentences(x):
    return re.split(r'(?<=\.)\s+(?=\S)', x)


if __name__ == '__main__':
    out = {}
    for page, kinds in C.items():
        files = [f for f in ROOT.glob(f'{page}*.html')]
        assert len(files) == 1, (page, files)
        name = files[0].stem; o = out[name] = {}
        for lang in LANGS:
            s = old(name, lang)
            if s is None or 'id="tk-explog"' not in s:
                continue
            e = explain(s, 'tk-explog')
            if 'f' in kinds:
                o.setdefault('tk-explog', {})[lang] = FDC[lang]
            else:
                o.setdefault('tk-explog', {})[lang] = sentences(e[0])[-1] + ' ' + e[1]
            if 'p' in kinds:
                o.setdefault('tk-prop', {})[lang] = sentences(explain(s, 'tk-prop')[1])[-1]
            if 'a' in kinds:
                w = sentences(explain(s, 'tk-antideriv')[1])
                own = {'Numerical_Methods': DECAY, 'Probability_Statistics': RATE}.get(name, BREGUET)[lang]
                o.setdefault('tk-antideriv', {})[lang] = {'Aerospace_Structures': WING[lang] + ' ', 'Aircraft_Performance': ''}.get(name, w[1] + ' ') + own
    (Path(__file__).parent / 'extras.json').write_text(json.dumps(out, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
