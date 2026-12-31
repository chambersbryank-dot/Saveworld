#!/usr/bin/env python3
"""Statics, Arabic and Hebrew (Dec 20 2026): follow-up language pass after PR #828.

    NODE_PATH=/opt/npm-tools/node_modules python3 scripts/statics-rtl-language-pass.py

PR #828 brought ar/he Statics.html to Calculus I Template+ parity, but some English course text from the base build
was still on both pages, where fr/es/it had already localized it:

1. Textbook card: "Published 2020".
2. Try it hints/answers/steps with English words inside formula spans ("Along:", "magnitude", "gives", "so",
   "area", subscripts pin/jaw/grip, F(north)/F(east), I(centroid)).
3. Every "Algebra you need" list (ul.crs-how): labels such as "Symmetric cables:", "Simple beam, …",
   "(3 equations)", "(static)" were English inside one LTR span. Each label is now Arabic/Hebrew text with only the
   formula kept in <bdi dir="ltr">, so the line reads right-to-left like the rest of the page.
4. Key-formula cards: the plain-text line (p.crs-eqtext) and the KaTeX formula itself. ar/he shared the English
   KaTeX cache (assets/courses/kx/Statics.53c3f2f7c3.json, also used by the English page and left unchanged).
   Formulas 19, 23, 24, 25, 26, 29, 42 and 48 have words inside \\text, so Arabic and Hebrew each get their own cache
   (Statics.<first 10 hex of SHA-1>.json) with those formulas localized, as fr/es/it already have. Rendered with
   KaTeX strict "ignore" (strict mode rejects non-Latin text) and the 0.18 class names the vendored CSS uses
   (same steps as scripts/diffeq-rtl-finish.py).

Source titles (books, films, PhET sims) stay in their published English, as on fr/es/it.
Safe to re-run: it stops if a string it expects is missing and the page has not already been converted.
"""
import hashlib
import json
import os
import re
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
PAGE = 'Statics.html'
STEM = PAGE[:-5]
EN_KX = 'assets/courses/kx/Statics.53c3f2f7c3.json'
NODE_PATH = os.environ.get('NODE_PATH', '/opt/npm-tools/node_modules')
MAP = {'base': 'katex-base', 'strut': 'katex-strut', 'sizing': 'katex-sizing'}
META = re.compile(r'<meta name="crs-kx" content="[^"]*">')


def L(s):
    return f'<bdi dir="ltr">{s}</bdi>'


def R(s):
    return f'<bdi dir="rtl">{s}</bdi>'


# (English HTML, Arabic HTML, Hebrew HTML). Every English string must occur at least once on both pages.
STRINGS = [
    # 1. textbook card
    (L('Published 2020'), 'نُشر عام 2020', 'פורסם בשנת 2020'),
    # 2. Try it hints, answers and steps
    (L('(4.0, 4.0) m/s, magnitude 5.7 m/s'),
     L('(4.0, 4.0) m/s') + '، ومقدارها ' + L('5.7 m/s'),
     L('(4.0, 4.0) m/s') + ', בגודל ' + L('5.7 m/s')),
    (L('Along: 98.1 × sin 20° = 33.6 N. Perpendicular: 98.1 × cos 20° = 92.2 N'),
     'موازيًا للمنحدر: ' + L('98.1 × sin 20° = 33.6 N') + '. عموديًا على المنحدر: ' + L('98.1 × cos 20° = 92.2 N'),
     'במקביל למדרון: ' + L('98.1 × sin 20° = 33.6 N') + '. בניצב למדרון: ' + L('98.1 × cos 20° = 92.2 N')),
    (L('1/4 = (R/r)², so r/R = 2'),
     L('1/4 = (R/r)²') + '، إذن ' + L('r/R = 2'),
     L('1/4 = (R/r)²') + ', ולכן ' + L('r/R = 2')),
    ('<p>P ∝ area ∝ r²</p>',
     '<p>' + L('P') + ' ∝ المساحة ∝ ' + L('r²') + '</p>',
     '<p>' + L('P') + ' ∝ השטח ∝ ' + L('r²') + '</p>'),
    (L('v(0) = 2 gives C = 2'),
     L('v(0) = 2') + ' يعطي ' + L('C = 2'),
     L('v(0) = 2') + ' נותן ' + L('C = 2')),
    ('ΣM<sub>pin</sub>', 'ΣM<sub>مفصل</sub>', 'ΣM<sub>פרק</sub>'),
    ('F<sub>jaw</sub>', 'F<sub>فك</sub>', 'F<sub>לסת</sub>'),
    ('F<sub>grip</sub>', 'F<sub>قبض</sub>', 'F<sub>אחיזה</sub>'),
    ('F(north)', 'F(شمال)', 'F(צפון)'),
    ('F(east)', 'F(شرق)', 'F(מזרח)'),
    ('I(centroid)', 'I(المركز)', 'I(מרכז)'),
    # 3. "Algebra you need" lists
    (L('ΣF<sub>x</sub> = 0,  ΣF<sub>y</sub> = 0  (ΣF<sub>z</sub> = 0 in 3D)'),
     L('ΣF<sub>x</sub> = 0,  ΣF<sub>y</sub> = 0') + ' (و' + L('ΣF<sub>z</sub> = 0') + ' في 3D)',
     L('ΣF<sub>x</sub> = 0,  ΣF<sub>y</sub> = 0') + ' (ו־' + L('ΣF<sub>z</sub> = 0') + ' ב-3D)'),
    (L('Symmetric cables: T = W/(2 sin θ), θ above horizontal'),
     'كابلان متماثلان: ' + L('T = W/(2 sin θ)') + '، حيث θ الزاوية فوق الأفقي',
     'כבלים סימטריים: ' + L('T = W/(2 sin θ)') + ', כאשר θ היא הזווית מעל האופק'),
    (L('Spring: F = kx'), 'نابض: ' + L('F = kx'), 'קפיץ: ' + L('F = kx')),
    (L('Smooth incline: N = W cos θ, T = W sin θ'),
     'منحدر أملس: ' + L('N = W cos θ, T = W sin θ'),
     'מישור משופע חלק: ' + L('N = W cos θ, T = W sin θ')),
    (L('M = F·d (d ⊥ to the line of action)'),
     L('M = F·d') + ' (حيث ' + L('d') + ' عمودي على خط عمل القوة)',
     L('M = F·d') + ' (כאשר ' + L('d') + ' ניצב לקו הפעולה)'),
    (L('Couple: M = F·d about any point'),
     'مزدوجة: ' + L('M = F·d') + ' حول أي نقطة',
     'זוג כוחות: ' + L('M = F·d') + ' סביב כל נקודה'),
    (L('Simple beam, point load P at a from A: R<sub>B</sub> = Pa/L,  R<sub>A</sub> = P − R<sub>B</sub>'),
     'عارضة بسيطة الارتكاز، حمل مركّز ' + L('P') + ' على بعد ' + L('a') + ' من ' + L('A') + ': '
     + L('R<sub>B</sub> = Pa/L,  R<sub>A</sub> = P − R<sub>B</sub>'),
     'קורה פשוטה, עומס נקודתי ' + L('P') + ' במרחק ' + L('a') + ' מ-' + L('A') + ': '
     + L('R<sub>B</sub> = Pa/L,  R<sub>A</sub> = P − R<sub>B</sub>')),
    (L('Uniform load w over L: resultant wL at L/2'),
     'حمل منتظم ' + L('w') + ' على الطول ' + L('L') + ': المحصلة ' + L('wL') + ' عند ' + L('L/2'),
     'עומס אחיד ' + L('w') + ' לאורך ' + L('L') + ': שקול ' + L('wL') + ' ב-' + L('L/2')),
    (L('ΣF = 0 (3 equations)'), L('ΣF = 0') + ' (3 معادلات)', L('ΣF = 0') + ' (3 משוואות)'),
    (L('ΣM<sub>O</sub> = Σ r × F = 0 (3 equations)'),
     L('ΣM<sub>O</sub> = Σ r × F = 0') + ' (3 معادلات)',
     L('ΣM<sub>O</sub> = Σ r × F = 0') + ' (3 משוואות)'),
    (L('For vertical loads on a flat plate: ΣF<sub>z</sub> = 0, ΣM<sub>x</sub> = Σ yF = 0, ΣM<sub>y</sub> = Σ xF = 0'),
     'لأحمال رأسية على صفيحة مستوية: ' + L('ΣF<sub>z</sub> = 0, ΣM<sub>x</sub> = Σ yF = 0, ΣM<sub>y</sub> = Σ xF = 0'),
     'לעומסים אנכיים על לוח שטוח: ' + L('ΣF<sub>z</sub> = 0, ΣM<sub>x</sub> = Σ yF = 0, ΣM<sub>y</sub> = Σ xF = 0')),
    (L('Joint: ΣF<sub>x</sub> = 0,  ΣF<sub>y</sub> = 0'),
     'العقدة: ' + L('ΣF<sub>x</sub> = 0,  ΣF<sub>y</sub> = 0'),
     'צומת: ' + L('ΣF<sub>x</sub> = 0,  ΣF<sub>y</sub> = 0')),
    (L('Section: ΣF<sub>x</sub> = ΣF<sub>y</sub> = ΣM = 0 (3 unknowns at most)'),
     'المقطع: ' + L('ΣF<sub>x</sub> = ΣF<sub>y</sub> = ΣM = 0') + ' (3 مجاهيل على الأكثر)',
     'חתך: ' + L('ΣF<sub>x</sub> = ΣF<sub>y</sub> = ΣM = 0') + ' (לכל היותר 3 נעלמים)'),
    (L('Plane truss check: m + r = 2j'),
     'تحقّق الجملون المستوي: ' + L('m + r = 2j'),
     'בדיקת מסבך מישורי: ' + L('m + r = 2j')),
    (L('Slope 3–4–5: sin = 3/5, cos = 4/5'),
     'ميل ' + L('3–4–5') + ': ' + L('sin = 3/5, cos = 4/5'),
     'שיפוע ' + L('3–4–5') + ': ' + L('sin = 3/5, cos = 4/5')),
    (L('Each member: ΣF<sub>x</sub> = 0, ΣF<sub>y</sub> = 0, ΣM = 0'),
     'كل عنصر: ' + L('ΣF<sub>x</sub> = 0, ΣF<sub>y</sub> = 0, ΣM = 0'),
     'כל איבר: ' + L('ΣF<sub>x</sub> = 0, ΣF<sub>y</sub> = 0, ΣM = 0')),
    (L('Lever: F<sub>in</sub>·d<sub>in</sub> = F<sub>out</sub>·d<sub>out</sub>'),
     'الرافعة: ' + L('F<sub>دخل</sub>·d<sub>دخل</sub> = F<sub>خرج</sub>·d<sub>خرج</sub>'),
     'מנוף: ' + L('F<sub>כניסה</sub>·d<sub>כניסה</sub> = F<sub>יציאה</sub>·d<sub>יציאה</sub>')),
    (L('Mechanical advantage MA = F<sub>out</sub>/F<sub>in</sub>'),
     'الفائدة الآلية ' + L('MA = F<sub>خرج</sub>/F<sub>دخل</sub>'),
     'יתרון מכני ' + L('MA = F<sub>יציאה</sub>/F<sub>כניסה</sub>')),
    (L('Ideal pulley system: effort = W/n'),
     'نظام بكرات مثالي: الجهد = ' + L('W/n'),
     'מערכת גלגלות אידיאלית: מאמץ = ' + L('W/n')),
    (L('Rectangle I<sub>c</sub> = bh³/12'), 'مستطيل: ' + L('I<sub>c</sub> = bh³/12'), 'מלבן: ' + L('I<sub>c</sub> = bh³/12')),
    (L('Parallel axis: I = I<sub>c</sub> + Ad²'),
     'المحاور المتوازية: ' + L('I = I<sub>c</sub> + Ad²'),
     'צירים מקבילים: ' + L('I = I<sub>c</sub> + Ad²')),
    (L('Uniform load: wL at L/2;  triangular: ½w₀L at L/3 from the large end'),
     'حمل منتظم: ' + L('wL') + ' عند ' + L('L/2') + '؛ حمل مثلثي: ' + L('½w₀L') + ' عند ' + L('L/3')
     + ' من الطرف الذي يكون فيه الحمل أكبر',
     'עומס אחיד: ' + L('wL') + ' ב-' + L('L/2') + '; עומס משולשי: ' + L('½w₀L') + ' ב-' + L('L/3')
     + ' מהקצה שבו העומס הגדול ביותר'),
    (L('ΔM = area under V'),
     L('ΔM') + ' = المساحة تحت مخطط ' + L('V'),
     L('ΔM') + ' = השטח מתחת לדיאגרמת ' + L('V')),
    (L('Simple beam, uniform w: R = wL/2, M<sub>max</sub> = wL²/8'),
     'عارضة بسيطة الارتكاز، حمل منتظم ' + L('w') + ': ' + L('R = wL/2, M<sub>max</sub> = wL²/8'),
     'קורה פשוטה, עומס אחיד ' + L('w') + ': ' + L('R = wL/2, M<sub>max</sub> = wL²/8')),
    (L('Simple beam, mid-span P: M<sub>max</sub> = PL/4'),
     'عارضة بسيطة الارتكاز، حمل ' + L('P') + ' في منتصف البحر: ' + L('M<sub>max</sub> = PL/4'),
     'קורה פשוטה, ' + L('P') + ' באמצע המפתח: ' + L('M<sub>max</sub> = PL/4')),
    (L('Parabolic cable: H = wL²/(8h)'), 'كابل قطعي مكافئ: ' + L('H = wL²/(8h)'), 'כבל פרבולי: ' + L('H = wL²/(8h)')),
    (L('F ≤ μ<sub>s</sub>N (static)'), L('F ≤ μ<sub>s</sub>N') + ' (سكوني)', L('F ≤ μ<sub>s</sub>N') + ' (סטטי)'),
    (L('F = μ<sub>k</sub>N (sliding)'), L('F = μ<sub>k</sub>N') + ' (عند الانزلاق)', L('F = μ<sub>k</sub>N') + ' (בהחלקה)'),
    (L('Angle of repose: tan φ = μ<sub>s</sub>'),
     'زاوية السكون: ' + L('tan φ = μ<sub>s</sub>'),
     'זווית המנוחה: ' + L('tan φ = μ<sub>s</sub>')),
    (L('Belt or rope: T₂/T₁ = e^(μβ), β in radians'),
     'سير أو حبل: ' + L('T₂/T₁ = e^(μβ)') + '، حيث ' + L('β') + ' بالراديان',
     'רצועה או חבל: ' + L('T₂/T₁ = e^(μβ)') + ', כאשר ' + L('β') + ' ברדיאנים'),
    (L('Tipping: P·h = W·b/2'), 'الانقلاب: ' + L('P·h = W·b/2'), 'התהפכות: ' + L('P·h = W·b/2')),
    # 4. key-formula cards, plain-text line (the paragraph itself is dir="ltr")
    (L('unknowns=3') + ' ⇒ determinate (if properly supported)',
     R('عدد المجاهيل') + '=3 ⇒ ' + R('محدد استاتيكيًا إذا كانت الركائز مناسبة'),
     R('נעלמים') + '=3 ⇒ ' + R('מסוים אם הסמכים מתאימים')),
    (L('∑ Fₓ=∑ F<sub>y</sub>=0 at each joint'),
     L('∑ Fₓ=∑ F<sub>y</sub>=0') + ' ' + R('عند كل عقدة'),
     L('∑ Fₓ=∑ F<sub>y</sub>=0') + ' ' + R('בכל צומת')),
    (L('F_(chord)=M/h'), L('F_(' + R('وتر') + ')=M/h'), L('F_(' + R('חגורה') + ')=M/h')),
    (L('MA=(Fₒᵤₜ)/(Fᵢₙ)=(dᵢₙ)/(dₒᵤₜ)'),
     L('MA=(F_(' + R('خرج') + '))/(F_(' + R('دخل') + '))=(d_(' + R('دخل') + '))/(d_(' + R('خرج') + '))'),
     L('MA=(F_(' + R('יציאה') + '))/(F_(' + R('כניסה') + '))=(d_(' + R('כניסה') + '))/(d_(' + R('יציאה') + '))')),
    (L('F_(effort)=W/n'), L('F_(' + R('جهد') + ')=W/n'), L('F_(' + R('מאמץ') + ')=W/n')),
    (L('Iₓ=∫ y² dA, I_(rect)=(bh³)/12'),
     L('Iₓ=∫ y² dA, I_(' + R('مستطيل') + ')=(bh³)/12'),
     L('Iₓ=∫ y² dA, I_(' + R('מלבן') + ')=(bh³)/12')),
    ('μₛ=tan θₛₗᵢₚ, (T₂)/(T₁)=e^(μβ)',
     'μₛ=tan θ_(' + R('انزلاق') + '), (T₂)/(T₁)=e^(μβ)',
     'μₛ=tan θ_(' + R('החלקה') + '), (T₂)/(T₁)=e^(μβ)'),
    # 5. subscripts left in running text (after the list rows above, which contain them too)
    ('F<sub>out</sub>/F<sub>in</sub>', 'F<sub>خرج</sub>/F<sub>دخل</sub>', 'F<sub>יציאה</sub>/F<sub>כניסה</sub>'),
    ('I<sub>base</sub>', 'I<sub>قاعدة</sub>', 'I<sub>בסיס</sub>'),
]

# KaTeX formulas with words in \text: index -> (English TeX, Arabic TeX, Hebrew TeX)
KX = {
    19: (r'\text{unknowns}=3\ \Rightarrow\ \text{determinate (if properly supported)}',
         r'\text{عدد المجاهيل}=3\ \Rightarrow\ \text{محدد استاتيكيًا إذا كانت الركائز مناسبة}',
         r'\text{נעלמים}=3\ \Rightarrow\ \text{מסוים אם הסמכים מתאימים}'),
    23: (r'\sum F_x=\sum F_y=0\ \text{at each joint}',
         r'\sum F_x=\sum F_y=0\ \text{عند كل عقدة}',
         r'\sum F_x=\sum F_y=0\ \text{בכל צומת}'),
    24: (r'F_{\text{chord}}=\frac{M}{h}', r'F_{\text{وتر}}=\frac{M}{h}', r'F_{\text{חגורה}}=\frac{M}{h}'),
    25: (r'MA=\frac{F_{\text{out}}}{F_{\text{in}}}=\frac{d_{\text{in}}}{d_{\text{out}}}',
         r'MA=\frac{F_{\text{خرج}}}{F_{\text{دخل}}}=\frac{d_{\text{دخل}}}{d_{\text{خرج}}}',
         r'MA=\frac{F_{\text{יציאה}}}{F_{\text{כניסה}}}=\frac{d_{\text{כניסה}}}{d_{\text{יציאה}}}'),
    26: (r'F_{\text{effort}}=\frac{W}{n}', r'F_{\text{جهد}}=\frac{W}{n}', r'F_{\text{מאמץ}}=\frac{W}{n}'),
    29: (r'I_x=\int y^2\,dA,\quad I_{\text{rect}}=\frac{bh^3}{12}',
         r'I_x=\int y^2\,dA,\quad I_{\text{مستطيل}}=\frac{bh^3}{12}',
         r'I_x=\int y^2\,dA,\quad I_{\text{מלבן}}=\frac{bh^3}{12}'),
    42: (r'\mu_s=\tan\theta_{\text{slip}},\quad \frac{T_2}{T_1}=e^{\mu\beta}',
         r'\mu_s=\tan\theta_{\text{انزلاق}},\quad \frac{T_2}{T_1}=e^{\mu\beta}',
         r'\mu_s=\tan\theta_{\text{החלקה}},\quad \frac{T_2}{T_1}=e^{\mu\beta}'),
    48: (r'F_R=\int w\,dx\ \text{at the centroid}',
         r'F_R=\int w\,dx\ \text{عند المركز الهندسي}',
         r'F_R=\int w\,dx\ \text{במרכז הכובד הגאומטרי}'),
}


def kfix(s):
    return re.sub(r'class="([^"]*)"', lambda m: 'class="' + ' '.join(MAP.get(t, t) for t in m.group(1).split(' ')) + '"', s)


def render(texs):
    js = ("const k=require('katex');let s='';process.stdin.on('data',c=>s+=c).on('end',()=>{"
          "process.stdout.write(JSON.stringify(JSON.parse(s).map(t=>k.renderToString(t,{displayMode:true,"
          "output:'htmlAndMathml',throwOnError:true,strict:'ignore'}))))});")
    r = subprocess.run(['node', '-e', js], input=json.dumps(texs), capture_output=True, text=True, check=True,
                       env=dict(os.environ, NODE_PATH=NODE_PATH))
    return [kfix(x) for x in json.loads(r.stdout)]


def tex_of(rec):
    return re.search(r'<annotation encoding="application/x-tex">(.*?)</annotation>', rec, re.S).group(1)


def main():
    en_recs = json.load(open(EN_KX, encoding='utf8'))
    for i, (en, _, _) in KX.items():
        assert tex_of(en_recs[i]) == en.replace("'", '&#x27;'), (i, tex_of(en_recs[i]))
    # check our renderer reproduces the English cache before trusting it for the localized formulas
    assert render([KX[24][0]])[0] == en_recs[24], 'local KaTeX does not reproduce the English cache'
    for li, lang in ((1, 'ar'), (2, 'he')):
        path = f'{lang}/{PAGE}'
        s = open(path, encoding='utf8').read()
        for row in STRINGS:
            en, loc = row[0], row[li]
            if en in s:
                s = s.replace(en, loc)
            else:
                assert loc in s, (lang, 'missing', en)
        recs = list(en_recs)
        idx = list(KX)
        for i, rec in zip(idx, render([KX[i][li] for i in idx])):
            recs[i] = rec
        data = json.dumps(recs, ensure_ascii=False, separators=(',', ':'))
        name = f'assets/courses/kx/{STEM}.{hashlib.sha1(data.encode()).hexdigest()[:10]}.json'
        with open(name, 'w', encoding='utf8') as f:
            f.write(data)
        s = META.sub(f'<meta name="crs-kx" content="../{name}">', s)
        open(path, 'w', encoding='utf8').write(s)
        print(lang, 'kx', name)


if __name__ == '__main__':
    main()
