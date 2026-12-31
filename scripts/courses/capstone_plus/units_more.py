"""Capstone Design, Units 2 to 10: turns the units_*.py files into page sections, question banks, labs, the midterm set and the glossary.
Called by build_unit1.build(). English. The other five languages follow after review."""
import html
import json
import random
import re
from collections import Counter

import avionics_plus.build as A
from capstone_plus import unit1 as V
from capstone_plus.units_2_3 import U as UA, table
from capstone_plus.units_4_6 import U as UB
from capstone_plus.units_7_8 import U as UC
from capstone_plus.units_9_10 import U as UD
from glossary_dl import glossary_dl

U = {**UA, **UB, **UC, **UD}
W, E, tplus = A.W, A.E, A.tplus
L9 = 'https://www.usgs.gov/landsat-missions/landsat-9'
KEY = {'SEH43': 'https://www.nasa.gov/reference/4-3-logical-decomposition/', 'SEH68': 'https://www.nasa.gov/reference/6-8-decision-analysis', 'SEH67': 'https://www.nasa.gov/reference/6-7-technical-assessment/',
       'CDS': V.CDS, 'P107': V.P107, 'USGS': V.USGS, 'L9': L9, 'DAS': 'https://www.nasa.gov/odpo/debris-assessment-software/',
       'FS15': 'https://ntrs.nasa.gov/api/citations/20140011147/downloads/20140011147.pdf',
       'AIM': V.AIM, 'FCC': V.FCC, 'CSLI': V.CSLI, 'RID': 'https://www.faa.gov/uas/getting_started/remote_id', 'FCCSS': 'https://www.fcc.gov/space/space-stations', 'P960': 'https://www.ecfr.gov/current/title-15/subtitle-B/chapter-IX/subchapter-D/part-960',
       'CRSRA': 'https://www.space.commerce.gov/?p=6621', 'NTIA': 'https://www.ntia.gov/blog/2016/finding-common-ground-uas', 'AIAA': 'https://aiaa.org/about-aiaa/governance/code-of-ethics/',
       'SEH53': 'https://www.nasa.gov/reference/5-3-product-verification/', 'SEH64': 'https://www.nasa.gov/reference/6-4-technical-risk-management/', 'SEH65': 'https://www.nasa.gov/reference/6-5-configuration-management/',
       'STD5001': 'https://standards.nasa.gov/sites/default/files/standards/NASA/B-w/CHANGE-3/3/2022-10-24-NASA-STD-5001B-w-Change-3-Approved.pdf'}
_N = 'National Aeronautics and Space Administration'
A.WEB.update({
    KEY['RID']: ('Federal Aviation Administration', '2025, March 19', 'Remote identification of drones'), KEY['FCCSS']: ('Federal Communications Commission', 'n.d.', 'FCC space station licensing process'),
    KEY['P960']: ('National Oceanic and Atmospheric Administration', '2026', 'Licensing of private remote sensing space systems, 15 C.F.R. part 960', '. eCFR'), KEY['CRSRA']: ('NOAA Commercial Remote Sensing Regulatory Affairs', 'n.d.', 'About the licensing of private remote sensing space systems'),
    KEY['NTIA']: ('National Telecommunications and Information Administration', '2016', 'Finding common ground on UAS'), KEY['AIAA']: ('American Institute of Aeronautics and Astronautics', '2024, June 15', 'Code of ethics'),
    KEY['SEH53']: (_N, 'n.d.', '5.3 Product verification', '. NASA Systems Engineering Handbook'), KEY['SEH64']: (_N, 'n.d.', '6.4 Technical risk management', '. NASA Systems Engineering Handbook'), KEY['SEH65']: (_N, 'n.d.', '6.5 Configuration management', '. NASA Systems Engineering Handbook'),
    'https://physics.nist.gov/cgi-bin/cuu/Value?c': ('National Institute of Standards and Technology', 'n.d.', 'CODATA value: Speed of light in vacuum'),
    KEY['SEH43']: (_N, 'n.d.', '4.3 Logical decomposition', '. NASA Systems Engineering Handbook'), KEY['SEH68']: (_N, 'n.d.', '6.8 Decision analysis', '. NASA Systems Engineering Handbook'),
    KEY['SEH67']: (_N, 'n.d.', '6.7 Technical assessment', '. NASA Systems Engineering Handbook'), L9: ('U.S. Geological Survey', 'n.d.', 'Landsat 9'), KEY['DAS']: ('NASA Orbital Debris Program Office', '2026', 'Debris assessment software'),
    KEY['FS15']: ('Modlin, C. T., & Zipay, J. J.', '2014, February', 'The 1.5 & 1.4 ultimate factors of safety for aircraft & spacecraft: History, definition and applications', '. NASA'),
    KEY['STD5001']: (_N, '2022, October 24', 'Structural design and test factors of safety for spaceflight hardware (NASA-STD-5001B with Change 3)', ''),
    'https://www.nasa.gov/smallsat-institute/sst-soa/': ('NASA Small Spacecraft Systems Virtual Institute', '2026, May', 'State-of-the-art of small spacecraft technology')})
FTA = ('Introduction to Airplane Performance (2015), IIT Kanpur / NPTEL', 'Ghosh, A. K.', 'https://nptel.ac.in/courses/101104061')
ASI = ('Aircraft Structures - I (2020), IIT Kharagpur / NPTEL', 'Ghosh, A.', 'https://nptel.ac.in/courses/101105084')
A.NPTEL.update({c[0]: c for c in (FTA, ASI)})
MOSER = ('Aircraft Systems Engineering (Fall 2005), MIT OpenCourseWare', 'Moser, T.', 'https://ocw.mit.edu/courses/16-885j-aircraft-systems-engineering-fall-2005/')
A.MIT[MOSER[0]] = MOSER
JPL = 'NASA Jet Propulsion Laboratory'


def note_of(series):
    """the line under a film source: NASA channels, lecture series, and everybody else by name"""
    if series in A.NPTEL:
        return A.nptel_note(series)
    if series in A.MIT:
        return A.mit_note(series)
    if 'NASA' in series:
        return A.nasa_note(series)
    return f'Published by <bdi lang="en" dir="ltr">{E(series)}</bdi>. Linked for free study only; Saving Planets is not affiliated with or endorsed by its publisher.'


A.note_of = note_of
NEW = {'FIrgjCNcDBI': ('Lian Pin Koh: A drone\'s-eye view of conservation', 'TED', '2013', '13:31'), '7RrWZJHkREI': ('Crazy Engineering: CubeSats', JPL, '2015', '2:49'),
       'Ki_Af_o9Q9s': ('7 Minutes of Terror: The Challenges of Getting to Mars', JPL, '2012', '5:08'), 'qMbHE_VXI-8': ('Legacy of NASA’s Ingenuity Mars Helicopter', JPL, '2024', '2:17'), 'tH4F1juB2jM': ('Crazy Engineering: Flying Solar to Jupiter', JPL, '2016', '3:18'),
       '73rUjrow5pI': ("How we're using drones to deliver blood and save lives | Keller Rinaudo", 'TED', '2017', '15:31'), 'ALGI0ex0-ac': ('Crazy Engineering: Starshade/Coronagraph', JPL, '2016', '4:12'), 'P_8ZEAPrrHQ': ('NASA’s First Deep Space CubeSats', 'NASA 360', '2018', '0:54'),
       '-jL-mq1WdGE': ('Students Send Solar Tech into Orbit | Rhodes College', 'Rhodes College', '2025', '1:53'), '4PTrwoEWe-E': ('WSU cubesat launch', 'PBS Kansas', '2026', None)}
FILMS = {**NEW, 'hcsBQMU0a6w': ('Avoiding a Close Call in the Air', 'Federal Aviation Administration', '2018', None), 'IOwv1j-fUbo': ('Space Debris in Motion', 'NASA Video', '2014', '2:19'),
         'k2jN_26m8LM': ('Lec 5 | MIT 16.885J Aircraft Systems Engineering, Fall 2005', MOSER[0], '2005', None), 'naDSycxZqEM': ('Dragonfly in the Desert: Testing for Titan', 'Johns Hopkins Applied Physics Laboratory', '2022', None), '-63JXElqPaY': ('9. Verification and Validation', A.FS[0], '2015', None),
         '9AtMQqCBdhw': ('8. Systems Integration and Interface Management', A.FS[0], '2015', None), 'CkBhPWFM1uk': ('Physics, Engineering Design and the X-57 Maxwell Electric Airplane', 'NASA Video', '2018', None),
         'YDChv27slEE': ('Thrust Required, Power Required: Cruise', FTA[0], '2015', None), '7sa96nLa5QQ': ('Meet Europa Clipper’s Solar Array ‘Wings’', 'NASA Jet Propulsion Laboratory', '2024', '1:28'),
         'ch3xKyjDhy4': ('Future of Energy: Inside NASA’s SABERS Battery Tech | Rocco Viggiano, Ph.D.', 'NASA Glenn Research Center', '2025', None),
         'Ri2ZwFK5Uz8': ('NASA Job: Communications Systems Engineer — Behind the Spacecraft: Europa Clipper', 'NASA 360', '2024', None),
         'fcdRQKA8Omg': ('Lecture 09: Shear and Moment on Wing An Aircraft', ASI[0], '2020', None), 'xHCMcB5ii3g': ('NASA | GPM Enters Thermal Vacuum Chamber', 'NASA Goddard', '2012', None)}
OLD = {2: 'Concept Generation and Selection', 3: 'Aircraft Track: Weight Sizing and Range', 4: 'Aircraft Track: Wing Loading and Power', 5: 'CubeSat Track: Sizing and Orbit', 6: 'CubeSat Track: Power and Link Budgets', 7: 'Structural and Thermal Checks', 8: 'Cost, Schedule and Risk', 9: 'Prototype, Test and Verification', 10: 'Design Reviews and the Final Report'}
WEEK = {1: 'Week 1', 2: 'Week 2', 3: 'Weeks 3–4', 4: 'Week 5', 5: 'Week 6', 6: 'Week 7', 8: 'Week 10'}
ref = lambda t: re.sub(r'\[\[(\w+)\]\]', lambda m: f'\x04web:{KEY[m[1]]}\x04', t)  # noqa: E731
fold = lambda label, inner: f'<details><summary class="btn">{E(label)}</summary>{inner}</details>'  # noqa: E731
li = lambda xs: ''.join(f'<li>{E(t)}</li>' for t in xs)  # noqa: E731


def tidy(t):
    """subscripts that the shared rules cut short"""
    for a, b in (('C_D0', 'C<sub>D0</sub>'), ('C_L,max', 'C<sub>L,max</sub>'), ('C<sub>L</sub>,max', 'C<sub>L,max</sub>'), ('g_rms', 'g<sub>rms</sub>'), ('d_o', 'd<sub>o</sub>'), ('σ<sub>S</sub>B', 'σ<sub>SB</sub>'), ('σ_SB', 'σ<sub>SB</sub>'), ('σ_allow', 'σ<sub>allow</sub>')):
        t = t.replace(a, b)
    return t



def plain_subs(s):
    """the last raw names such as C_D or m_fixed, outside of formulas, tags and scripts"""
    a, b = s.index('<main'), s.index('</main>')
    parts = re.split(r'(<svg.*?</svg>|<annotation.*?</annotation>|<[^>]*>)', s[a:b], flags=re.S)
    parts[::2] = [re.sub(r'\b(C|V|P|m|f)_(D|L|c|a|p|fixed)\b', r'\1<sub>\2</sub>', x) for x in parts[::2]]
    return s[:a] + ''.join(parts) + s[b:]


def eq(tex, plain, cap):
    return f'<figure class="crs-eq"><div class="crs-math">{tplus.tex_slot(tex)}</div><p class="crs-eqtext" dir="ltr">{E(plain)}</p><figcaption>{E(cap)}</figcaption></figure>'


def unit(n, x, extra):
    d = U[n]
    head, tail = x[:x.index('<h3>Learning objectives</h3>')], x[x.index('<div class="gc-slot"'):]
    tail = A.one(r'<ul class="crs-res">.*?</ul>', '<ul class="crs-res"><li><a href="https://www.nasa.gov/reference/systems-engineering-handbook/" rel="noopener">NASA Systems Engineering Handbook</a>: Free NASA handbook. Credit: <bdi dir="ltr">NASA</bdi>.</li>'
                 '<li><a href="https://www.nasa.gov/smallsat-institute/sst-soa/" rel="noopener">NASA Small Spacecraft Technology State of the Art</a>: Free NASA report on satellite parts. Credit: <bdi dir="ltr">NASA</bdi>.</li></ul>', tail)
    head = re.sub(r'<div class="crs-lec">.*?</div>', '', head, flags=re.S)
    film = W.films('en', n).replace('<span class="crs-film-time"><bdi dir="ltr">None</bdi></span>', '')
    for fid, _ in d['films']:
        film = A.one(r'(id="cite-apa-' + re.escape(fid) + r'"[^>]*>)[^<]*?\. (?=\(\d{4})', lambda m: m[1] + A.who(fid) + ' ', film)
    A.UNITS[n] = dict(tryit=d['tryit'], gloss=d['gloss'])
    back = ', '.join(f'<a href="{u}">{E(t)}</a>' for u, t in d['back'][:-1]) + ' or ' + '<a href="{}">{}</a>'.format(d['back'][-1][0], E(d['back'][-1][1]))
    o = ['<h3>Design walk-through</h3><p>Carry your own design through these steps. Read the step, open the example you want, and then do the same in the workbook.</p>']
    for k, (t, both, dr, sa) in enumerate(d['steps'], 1):
        o.append(f'<h4>Step {k}. {E(t)}</h4>{both}{fold("See the drone example", dr)}{fold("See the small satellite example", sa)}')
    o.append(f'<h3>Your workbook</h3><p>{E(d["book"])}</p><p>' + ' '.join(f'<a class="btn" href="assets/courses/capstone/{p["file"]}" download>Download the {p["name"].lower()} workbook (.xlsx)</a>' for p in V.PROJECTS)
             + '</p><p>Add one line to your learning log: one thing you taught yourself in this unit, and where you learned it.</p>')
    o.append('<h3>Check your own work</h3><p>Aim for “acceptable” everywhere, then improve two rows to “excellent”.</p>' + table(('Part', 'Acceptable', 'Excellent'), [(f'<strong>{E(a)}</strong>', E(b), E(c)) for a, b, c in d['rubric']]))
    if d['samples']:
        o.append(f'<p>{E(d["samples"][0])}:</p>' + ''.join(fold(f'{a} answer', f'<p>{E(t)}</p>') for a, t in d['samples'][1]))
    work = ''.join(f'<div class="crs-card crs-worked"><p class="crs-q"><strong>Example {n}.{i}</strong> {E(q)}</p><details><summary class="btn">Show the steps</summary><ol>{li(st)}</ol><p class="crs-ans"><strong>Answer:</strong> {E(a)}</p></details></div>'
                   for i, (q, st, a) in enumerate(d['worked'], 1))
    src = f'assets/courses/capstone/u{n}.en.json'
    return ref(head + f'<p class="crs-refresh">Need a refresher? Go back to {back}.</p>' + film
               + f'<h3>Learning objectives</h3><p>By the end of this unit you can:</p><ul class="crs-obj">{li(d["objectives"])}</ul><h3>Key concepts</h3><ul class="crs-key">{li(d["concepts"])}</ul>' + ''.join(o)
               + '<h3>Key equations</h3>' + ''.join(eq(*e) for e in d['eqs']) + '<h3>Worked examples, step by step</h3>' + work + A.content(n, extra)
               + '<h3>Practice problems</h3><p>Work each on paper first, then check.</p><ol class="crs-prac">' + ''.join(f'<li><p>{E(q)}</p><details><summary class="btn">Show answer</summary><p>{E(a)}</p></details></li>' for q, a in d['practice']) + '</ol>'
               + '<h3>Common misconceptions</h3><ul class="crs-mis">' + ''.join(f'<li><p><span class="crs-x">Myth:</span> {E(m)}</p><p><span class="crs-ok">Actually:</span> {E(t)}</p></li>' for m, t in d['misc']) + '</ul>'
               + f'<h3>Flashcards</h3><div class="crs-deck" data-unit="u{n}" data-src="{src}"><p class="crs-start-lead">20 flashcards</p><button type="button" class="btn crs-btn crs-go">Start</button></div>'
               + f'<h3>Self-check quiz</h3><div class="crs-quizapp" data-unit="u{n}" data-src="{src}"><p class="crs-start-lead">20 questions</p><button type="button" class="btn crs-btn crs-go">Start</button></div>'
               + '<div class="crs-planet"><h3>How this helps save the planet</h3>' + ''.join(f'<p>{E(t)}</p>' for t in d['planet'])
               + '<p class="crs-src">On Saving Planets: ' + ' · '.join(f'<a href="{u}">{E(t)}</a>' for t, u in d['links']) + '</p></div>' + tail)


def bank(n):
    d, slots = U[n], list(range(4)) * 5
    random.Random(f'Saving Planets Capstone u{n}').shuffle(slots)
    f, quiz = (lambda t: tidy(A.sub(tplus.sub_text(A.pre(tidy(t)))))), []
    for j, ((q, key, a, b, c, why), pos) in enumerate(zip(d['quiz'], slots, strict=True)):
        opts = [a, b, c]
        random.Random(f'Saving Planets Capstone u{n} q{j}').shuffle(opts)
        opts.insert(pos, key)
        assert len({o.casefold() for o in opts}) == 4, q
        quiz.append(dict(type='mc', topic=d['title'], q=f(q), opts=[f(o) for o in opts], ok=pos, why=f(why), src='https://www.nasa.gov/reference/systems-engineering-handbook/', srcName='NASA Systems Engineering Handbook'))
    cards = [dict(f=f(a), b=f(b)) for a, b in d['cards']]
    assert len(quiz) == len(cards) == 20 and Counter(q['ok'] for q in quiz) == {i: 5 for i in range(4)}
    return dict(quiz=quiz, cards=cards)


# ------------------------------------------------------------------------------------------------ labs A to E and the midterm set
SAFE = '<div class="crs-safe"><h4>Safety</h4><ul><li>Computer only. Do not build, fly, launch or charge anything for this lab.</li></ul></div><h4>Home or virtual alternative</h4><ul><li>Any free spreadsheet works. You can also do the lab on paper with a calculator.</li></ul>'
LABS = [
 ('A', 1, 'Requirements and margin tracker', 'Check your requirements, and watch the mass margin shrink as estimates grow.', (r'\text{Margin}=\frac{A-E}{E}', 'Margin = (A − E)/E', 'Margin of the limit A over the estimate E'),
  ['Open the sheets “Requirements” and “Mass budget” of your workbook.', 'Enter 10 to 15 requirements. Correct every row that the sheet marks.', 'Keep the mass limit at 5.0 kg. Enter the four estimates from the table, one after the other.', 'Note the estimate at which your margin falls below 10%.'],
  (('Estimate (kg)', 'Margin on 5.0 kg'), [('4.30', '16.3%'), ('4.35', '14.9%'), ('4.60', '8.7%'), ('4.80', '4.2%')]), ['(5.0 − 4.35)/4.35 = 14.9%.', '(5.0 − 4.60)/4.60 = 8.7%.', 'A 3U CubeSat may weigh 6.00 kg under the CubeSat Design Specification. Our own limit of 5.0 kg is stricter.[[CDS]]'],
  'At which estimate would you ask for a lighter part, and why there?'),
 ('B', 2, 'Concept choice under pressure', 'Score two concepts and find the weight at which the winner changes.', (r'S=\sum w_i s_i', 'S = Σ wᵢsᵢ', 'Weighted score'),
  ['Open the sheet “Concepts”.', 'Enter the scores of your two concepts and a reason for each one.', 'Raise the weight of one criterion step by step. Shrink the others in proportion.', 'Write down the weight at which the winner changes.'],
  (('Weight of “works from a beach”', 'A. Fixed wing', 'C. Hybrid'), [('20%', '7.5', '6.5'), ('36%', '7.0', '7.0'), ('50%', '6.6', '7.4')]), ['Without that criterion, A averages 8.125 and C averages 5.875.', 'At 50%: A = 0.5 × 5 + 0.5 × 8.125 = 6.6, and C = 0.5 × 9 + 0.5 × 5.875 = 7.4.'],
  'Who among your stakeholders would choose a different weight?'),
 ('C', 3, 'Sizing loop', 'Size your vehicle, and find out how quickly it stops closing.', (r'm=\frac{m_{fixed}+b_0}{1-f_a-f_p-k}', 'm = (m_fixed + b₀)/(1 − f_a − f_p − k)', 'Total mass of the drone'),
  ['Open the sheet “Sizing”.', 'Drone: change the flight time to 30, 40 and 50 minutes. Satellite: change the height to 500, 520 and 550 km.', 'Write down the result and compare it with your limits.', 'Name the first requirement that fails.'],
  (('Drone: flight time', 'Mass', 'Satellite: height', 'One pixel', 'Time in orbit, average air'), [('30 min', '3.16 kg', '500 km', '55.6 m', '3.2 years'), ('40 min', '4.18 kg', '520 km', '57.8 m', '4.4 years'), ('50 min', '5.95 kg', '550 km', '61.1 m', '7.0 years')]),
  ['50 min: k = 0.2452 × 50/40 = 0.3065 and b₀ = 0.1736 kg.', 'm = 0.9736/(1 − 0.53 − 0.3065) = 5.95 kg, above the limit of 5.0 kg.'], 'Which single assumption would you check before you order anything?'),
 ('D', 4, 'Performance under changing conditions', 'Run your model over a range, and turn the failure point into a rule.', (r'P=\frac{D\,V}{\eta}+P_a', 'P = D V/η + P_a', 'Electric power in level flight, with the avionics power P_a'),
  ['Open the sheet “Performance”.', 'Drone: change the speed. Satellite: change the angle between the panels and the Sun.', 'Compare what you have with what you need.', 'Make each input 10% worse, one at a time, and rank them.'],
  (('Drone: speed', 'We have / need', 'Satellite: angle', 'Power margin'), [('15 m/s', '61.2 / 42.6 min', '0°', '46%'), ('18 m/s', '43.5 / 36.8 min', '30°', '27%'), ('21 m/s', '30.7 / 32.6 min', '45°', '3%')]), ['Need at 21 m/s: (25,300/21/60 + 6)/0.80 = 32.6 min.', 'Average power at 0°: 24.13 × 0.85 × 0.6244 × 0.94 = 12.0 W. Margin on 8.24 W: 46%.'],
  'Write the rule that keeps your design away from its failure point.'),
 ('E', 5, 'Energy and data on a bad day', 'Close your budgets on a day when two things go wrong.', (r'E=\sum P_i t_i', 'E = Σ Pᵢ tᵢ', 'Energy, added up over all phases'),
  ['Open the sheet “Energy and data”.', 'Drone: add wind and weaken the battery. Satellite: take away one pass.', 'Compare with the reserve or with the data you have to send.', 'Write a go or no-go rule, or a plan for the backlog.'],
  (('Drone: day', 'Left at landing', 'Satellite: passes a day', 'Data sent'), [('Calm', '31%', '1', '184 Mbit'), ('Wind of 5 m/s', '26%', '2', '369 Mbit'), ('Wind and weak battery', '17%', '3', '553 Mbit')]), ['Wind and weak battery: 1 − 115.9/140.4 = 17%.', 'One pass: 512,000 × 360 = 184 Mbit. The satellite needs 256 Mbit a day.'],
  'Which two problems are most likely to come together at your site or in your orbit?'),
 ('F', 8, 'Progress and forecast', 'Follow cost and schedule over three dates, and forecast the end.', (r'CPI=\frac{EV}{AC},\quad SPI=\frac{EV}{PV}', 'CPI = EV/AC, SPI = EV/PV', 'Cost index and schedule index'),
  ['Open the sheet “Plan”.', 'Enter the planned value, the earned value and the actual cost for one date after the other. The planned cost of the drone project is $45k.', 'Write one line about each date: how are we doing, and what do we do now?', 'Compare each forecast with the budget of $54k.'],
  (('Planned, earned, actual ($k)', 'CPI', 'SPI', 'Forecast'), [('10, 10, 11', '0.909', '1.00', '$49.5k'), ('22, 20, 23', '0.870', '0.909', '$51.8k'), ('36, 35, 39', '0.897', '0.972', '$50.1k')]), ['20/23 = 0.870, and 45/0.8696 = $51.8k.', '35/39 = 0.897, and 45/0.8974 = $50.1k.'],
  'The forecast went up and then down again. What could the team have done between the second and the third date?')]
MID = [('A satellite has a mass limit of 5.0 kg and an estimate of 4.5 kg. What is its margin?', ['(5.0 − 4.5)/4.5.'], '11.1%.'),
       ('A drone has fixed parts of 1.2 kg. The airframe takes 42% of the total mass, the propulsion 12% and the battery 22%. What does it weigh?', ['1 − 0.42 − 0.12 − 0.22 = 0.24.', '1.2/0.24.'], '5.0 kg.'),
       ('A drone of 4.0 kg must not stall above 11 m/s. The largest lift coefficient is 1.2, and the air density is 1.225 kg/m³. How large must the wing be?', ['Weight: 4.0 × 9.80665 = 39.2 N.', '½ × 1.225 × 121 × 1.2 = 88.9 N/m².', '39.23/88.94.'], 'At least 0.44 m².'),
       ('How long is one orbit at a height of 600 km?', ['r = 6,378.1 + 600 = 6,978.1 km.', 'T = 2π √(6,978.1³/398,600) = 5,801 s.'], '96.7 minutes.'),
       ('A satellite must send 300 Mbit a day. It has three passes of 5 minutes at 400,000 bit/s. What is its margin?', ['400,000 × 900 s = 360 Mbit.', '(360 − 300)/300.'], '20%.'),
       ('A drone uses 100 Wh on a windy day, and 20% of the battery must be left at landing. How much energy must the battery give?', ['100/0.80.'], '125 Wh.')]

FIN = [('A drone flies 90 m high. Its camera has pixels of 4.0 µm and a lens of 20 mm. How much ground does one pixel cover?', ['90 × 4.0 × 10⁻⁶/0.020 = 0.018 m.'], '1.8 cm.'),
       ('A drone has fixed parts of 1.5 kg. The growing parts take 35%, 15% and 25% of the total mass. What does it weigh?', ['1 − 0.75 = 0.25.', '1.5/0.25.'], '6.0 kg.'),
       ('A drone weighs 50 N and flies at 20 m/s with a lift-to-drag ratio of 10 and an efficiency of 0.5. The avionics take 20 W. How much electric power does it need?', ['Drag: 50/10 = 5.0 N.', '5.0 × 20/0.5 + 20.'], '220 W.'),
       ('A satellite draws 6.0 W during a shadow of 36 minutes. Its battery holds 18 Wh. What is the depth of discharge?', ['6.0 × 0.6 = 3.6 Wh.', '3.6/18.'], '20%.'),
       ('A bracket sees 150 MPa. The metal yields at 276 MPa, and the safety factor is 1.25. What is the margin of safety?', ['276/(1.25 × 150) − 1.'], '0.47.'),
       ('A drone flies at 15 m/s, waits 4 s after losing its link and turns with a bank of 30°. How far can it stray in still air?', ['Straight on: 60 m.', 'Turn: 15²/(9.80665 × tan 30°) = 39.7 m.'], 'About 100 m.'),
       ('A project was planned at $200k. Work worth $60k is done, and it cost $75k. What is the forecast?', ['CPI = 60/75 = 0.80.', '200/0.80.'], '$250k.'),
       ('Three measurements are 20, 22 and 24. Find the mean and the sample standard deviation.', ['Mean: 66/3 = 22.', '√((4 + 0 + 4)/2).'], '22 and 2.'),
       ('A latch opens in 25 of 25 trials. How reliable is it at least, with 95% confidence?', ['0.05^(1/25).'], '88.7%.'),
       ('A design has 30 requirements. 27 are proven. What is the coverage, and what else belongs in the report?', ['27/30.', 'Name the three that are open and how they will be settled.'], '90%.')]


def lab(k, n, title, goal, e, proc, tab, calc, ask):
    return ref(f'<div class="crs-card crs-lab" id="lab{k}"><h3>Lab {k}: {E(title)}</h3><p class="crs-kicker">Unit {n} · {WEEK[n]}</p><p><strong>Goal:</strong> {E(goal)}</p>{eq(*e)}<h4>Procedure</h4><ol>{li(proc)}</ol><h4>Data table</h4>{table(*tab)}'
               f'<p class="crs-note">Worked out from the sample designs of the units.</p><h4>Sample calculation</h4><ol>{li(calc)}</ol><p><strong>Think about it:</strong> {E(ask)}</p>{SAFE}</div>')


def apply(s, extra):
    """Units 2 to 6 into the page s (Unit 1 is done)"""
    A.FILMS.update(FILMS)
    W.FILMS.update({k: v[:3] for k, v in A.FILMS.items()})
    A.UNIT_FILMS.update({n: d['films'] for n, d in U.items()})
    W.UNIT_FILMS.update({n: [(f, A.SAME(t)) for f, t in d['films']] for n, d in U.items()})
    A.MORE[2] = ('Session 4: System Architecture and Concept Generation', 'de Weck, O.', '2015', A.FS[0], A.FS[2] + 'resources/session-4-system-architecture-and-concept-generation/', 'MIT OpenCourseWare')
    for n, d in U.items():
        assert OLD[n] in s
        s = s.replace(OLD[n], d['title'])
    s = A.one(r'(<meta name="keywords" content="Capstone: Aircraft or CubeSat, AERO 490, free self-study course, )[^"]*', r'\1mission, requirements, concept selection, drone design, CubeSat design, sizing, performance, energy budget, safety, cost, schedule, risk, testing, design review, portfolio', s)
    old = 'tied to NASA CubeSats and PREFIRE.'
    assert s.count(old) >= 4
    s = s.replace(old, 'and two complete designs: a drone and a CubeSat.')
    old = 'Free, self-paced, and tied to NASA’s CubeSat Launch Initiative, the PREFIRE CubeSats and NASA’s Sustainable Flight National Partnership.'
    assert s.count(old) >= 1
    s = s.replace(old, 'Free and self-paced, with two complete examples: a drone that maps a beach after storms, and a small satellite that maps wildfire scars.')
    s = s.replace('pick an electric drone or a 3U CubeSat track, write requirements, select a concept, size it, close power, link, structural and thermal budgets, plan cost, schedule and risk, test, and present at a design review', 'pick an electric drone or a 3U CubeSat, write requirements, choose a concept, size it, check its performance, energy, structure and heat, make it safe, plan cost and schedule, prove that it works, and defend it in four design reviews')
    for n, d in U.items():
        a = s.index(f'<section class="crs-unit" id="u{n}"'); b = s.index('</section></details>', a)
        s = s[:a] + unit(n, s[a:b], extra) + s[b:]
        s = A.one(rf'(<h2 id="u{n}-h">(?:(?!</h2>).)*</h2></div><span class="crs-umeta">)[^<]*', lambda m: m[1] + E(d['lead']), s)
    rib = {'href="#u5" aria-label="n = 1440/T,': ('n = 1440/T', 'E = Σ Pᵢtᵢ'), 'href="#u6" aria-label="P = SηA cos θ,': ('P = SηA cos θ', 'σ = Mc/I'), 'href="#u3" aria-label="W = mg,': ('W = mg', 'T = 2π√(r³/μ)')}
    for k, (o, w) in rib.items():
        a = s.index(k); b = s.index('</a>', a); x = s[a:b]
        assert x.count(o) == 2, x
        s = s[:a] + x.replace(o, w) + s[b:]
    # outcomes
    a = s.index('<section id="outcomes">'); a = s.index('<tbody>', a) + 7; b = s.index('</tbody>', a)
    rows = re.findall(r'<tr>.*?</tr>', s[a:b], re.S)
    of = lambda r: int(re.search(r'<td>Unit (\d+)</td>', r)[1])  # noqa: E731
    new = [r for r in rows if of(r) == 1] + [f'<tr><td>{E(o)}</td><td>Unit {n}</td></tr>' for n, d in sorted(U.items()) for o in d['objectives']] + [r for r in rows if of(r) > 10]
    s = s[:a] + ''.join(new) + s[b:]
    # labs A to E, the midterm set
    a = s.index('<div class="crs-card crs-lab" id="labA"'); b = s.index('</section>', a)
    s = s[:a] + ''.join(lab(*x) for x in LABS) + s[b:]
    a = s.index('<h3>Midterm practice set (Units 1–5)</h3><ol class="crs-prac">'); a = s.index('<ol', a); b = s.index('<h3>Final practice set', a)
    s = s[:a] + '<ol class="crs-prac">' + ''.join(f'<li><p>{E(q)}</p><details><summary class="btn">Show full solution</summary><ol>{li(st)}</ol><p class="crs-ans"><strong>Answer:</strong> {E(x)}</p></details></li>' for q, st, x in MID) + '</ol>' + s[b:]
    a = s.index('<h3>Final practice set (Units 1–10)</h3><ol class="crs-prac">'); a = s.index('<ol', a); b = s.index('</section>', a)
    tail = s[a:b][s[a:b].rindex('</ol>') + 5:]
    s = s[:a] + '<ol class="crs-prac">' + ''.join(f'<li><p>{E(q)}</p><details><summary class="btn">Show full solution</summary><ol>{li(st)}</ol><p class="crs-ans"><strong>Answer:</strong> {E(x)}</p></details></li>' for q, st, x in FIN) + '</ol>' + tail + s[b:]
    # course glossary: new meanings win; four terms that the course no longer teaches go
    from capstone_plus import unit1_text as X
    a = s.index('<section id="glossary">'); a = s.index('<dl class="crs-gl">', a); b = s.index('</dl>', a) + 5
    terms = {html.unescape(t).casefold(): (html.unescape(t), html.unescape(m)) for t, m in re.findall(r'<dt>(.*?)</dt><dd>(.*?)</dd>', s[a:b], re.S)}
    for t in ('Breguet equation', 'Constraint diagram', 'Morphological chart', 'Pugh matrix', 'Eclipse fraction', 'CDR', 'PDR', 'Verification matrix', 'Action item'):
        del terms[t.casefold()]
    for g in [X.GLOSS] + [d['gloss'] for d in U.values()]:
        for t, m in g:
            terms[t.casefold()] = (t, m)
    s = s[:a] + glossary_dl([(E(t), E(m)) for t, m in terms.values()]) + s[b:]
    # formula sheet: the new formulas in place of the first seven old ones
    a = s.index('<section id="formulas">'); a = s.index('<div class="crs-fs">', a) + 20; b = s.index('</div><h3>Constants</h3>', a)
    parts = re.split(r'(?=<(?:div class="crs-math"|figure class="crs-eq"))', s[a:b])
    assert len(parts) == 11 and not parts[0], len(parts)
    s = s[:a] + ''.join(f'<div class="crs-math">{tplus.tex_slot(t)}</div>' for t in [r'\text{Margin}=(A-E)/E', r'\text{GSD}=H\,p/f'] + [e[0] for d in U.values() for e in d['eqs']]) + s[b:]
    return s, len(terms)


def save(out):
    fronts, qs = Counter(), Counter()
    for n in U:
        d = bank(n)
        (out / f'u{n}.en.json').write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    for p in out.glob('u*.en.json'):
        d = json.loads(p.read_text(encoding='utf-8'))
        fronts.update(re.sub(r'\W+', ' ', c['f'].lower()).strip() for c in d['cards']); qs.update(q['q'].lower() for q in d['quiz'])
    twice = [k for k, v in (fronts + qs).items() if v > 1]
    assert not twice, twice
