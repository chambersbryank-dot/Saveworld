#!/usr/bin/env python3
"""Formula Help for Introduction to Aerospace Engineering (AERO 101).

Numbers are the course's checked examples (scripts/courses/aero101.py CHECKS).
Sources are pages already cited by that course, each confirmed to respond.
"""
import html
import re
from pathlib import Path
from urllib.parse import quote, unquote

ROOT = Path(__file__).resolve().parents[1]
LANGS = ['en', 'fr', 'es', 'ar', 'it', 'he']
COURSE = 'Intro_to_Aerospace_Engineering.html'
IDS = ['level', 'weight', 'trade', 'tropo-t', 'tropo-p', 'density', 'mach', 'lift', 'drag', 'bernoulli',
       'reynolds', 'thin', 'finite', 'polar', 'ldmax', 'glide', 'power', 'climb', 'breguet', 'sm', 'cg',
       'pitch', 'jet', 'etap', 'isp', 'rocket', 'rthrust', 'massratio', 'vorbit', 'period', 'visviva',
       'hohmann', 'co2', 'fuel', 'thin', 'rocket', 'glide', 'stall']

G = 'https://www1.grc.nasa.gov/beginners-guide-to-aeronautics/'
OS = 'https://openstax.org/books/university-physics-volume-1/pages/'
NASA_LIFT = (G + 'lift-equation/', 'NASA Glenn: the lift equation')
NASA_DRAG = (G + 'drag-equation/', 'NASA Glenn: the drag equation')
NASA_BERN = (G + 'bernoullis-equation/', 'NASA Glenn: Bernoulli’s equation')
NASA_ATM = (G + 'earth-atmosphere-equation-metric/', 'NASA Glenn: Earth atmosphere model (metric)')
NASA_4 = (G + 'four-forces-on-an-airplane/', 'NASA Glenn: four forces on an airplane')
NASA_IND = (G + 'induced-drag-coefficient/', 'NASA Glenn: induced drag coefficient')
NASA_GLIDE = (G + 'glide-angle/', 'NASA Glenn: glide angle')
NASA_TW = (G + 'thrust-to-weight-ratio/', 'NASA Glenn: thrust-to-weight ratio')
NASA_ROT = (G + 'aircraft-rotations/', 'NASA Glenn: aircraft rotations')
NASA_ISP = (G + 'specific-impulse/', 'NASA Glenn: specific impulse')
NASA_ROCK = (G + 'ideal-rocket-equation/', 'NASA Glenn: ideal rocket equation')
NASA_RTH = (G + 'rocket-thrust-equation/', 'NASA Glenn: rocket thrust equation')
NASA_SFC = ('https://www.grc.nasa.gov/www/k-12/airplane/sfc.html', 'NASA Glenn: specific fuel consumption')
NASA_ASTAR = ('https://www.grc.nasa.gov/www/k-12/airplane/astar.html', 'NASA Glenn: compressible area ratio')
NASA_SUS = ('https://www.nasa.gov/aeronautics/sustainable-aviation/', 'NASA: Sustainable aviation')
OS_BERN = (OS + '14-6-bernoullis-equation', 'OpenStax University Physics Volume 1, 14.6 Bernoulli’s equation')
OS_N2 = (OS + '5-3-newtons-second-law', 'OpenStax University Physics Volume 1, 5.3 Newton’s second law')
OS_VIS = (OS + '14-7-viscosity-and-turbulence', 'OpenStax University Physics Volume 1, 14.7 Viscosity and turbulence')
PHAK = ('https://www.faa.gov/regulations_policies/handbooks_manuals/aviation/phak', 'FAA Pilot’s Handbook of Aeronautical Knowledge')
JPL = ('https://science.nasa.gov/learn/basics-of-space-flight/', 'NASA JPL: Basics of Space Flight')
FOIL = ('https://www.nasa.gov/stem-content/foilsim/', 'NASA Glenn: FoilSim')


def T(en, fr, es, ar, it, he):
    return {'en': en, 'fr': fr, 'es': es, 'ar': ar, 'it': it, 'he': he}


UI = {
    'title': T('Formula Help | Saving Planets', 'Aide aux formules | Saving Planets', 'Ayuda con fórmulas | Saving Planets', 'مساعدة الصيغ | Saving Planets', 'Aiuto sulle formule | Saving Planets', 'עזרה בנוסחאות | Saving Planets'),
    'h1': T('Formula Help', 'Aide aux formules', 'Ayuda con fórmulas', 'مساعدة الصيغ', 'Aiuto sulle formule', 'עזרה בנוסחאות'),
    'lead': T(
        'Beginner notes for every formula in Introduction to Aerospace Engineering (AERO 101). Each section gives the plain meaning, the symbols, one checked example from that course, and the source.',
        'Notes pour débutants sur chaque formule d’Introduction à l’ingénierie aérospatiale (AERO 101). Chaque section donne le sens, les symboles, un exemple vérifié de ce cours et la source.',
        'Notas para principiantes de cada fórmula de Introducción a la ingeniería aeroespacial (AERO 101). Cada sección da el sentido, los símbolos, un ejemplo verificado de ese curso y la fuente.',
        'ملاحظات للمبتدئين عن كل صيغة في مقدمة هندسة الطيران والفضاء (AERO 101). كل قسم يعطي المعنى والرموز ومثالاً واحداً تم التحقق منه من ذلك المقرر والمصدر.',
        'Note per chi inizia, per ogni formula di Introduzione all’ingegneria aerospaziale (AERO 101). Ogni sezione dà il senso, i simboli, un esempio verificato di quel corso e la fonte.',
        'הערות למתחילים לכל נוסחה במבוא להנדסת אווירונאוטיקה וחלל (AERO 101). כל סעיף נותן את המשמעות, את הסמלים, דוגמה אחת שנבדקה מאותו קורס, ואת המקור.',
    ),
    'desc': T(
        'Plain-language help for the AERO 101 formulas, with symbols, one checked example, and a named source.',
        'Aide en langage clair pour les formules d’AERO 101, avec les symboles, un exemple vérifié et une source nommée.',
        'Ayuda en lenguaje claro para las fórmulas de AERO 101, con símbolos, un ejemplo verificado y una fuente nombrada.',
        'مساعدة بلغة واضحة لصيغ AERO 101، مع الرموز ومثال تم التحقق منه ومصدر مسمى.',
        'Aiuto in parole chiare per le formule di AERO 101, con i simboli, un esempio verificato e una fonte indicata.',
        'עזרה בשפה פשוטה לנוסחאות AERO 101, עם הסמלים, דוגמה שנבדקה ומקור בשמו.',
    ),
    'back': T('Back to your course', 'Retour à votre cours', 'Volver a tu curso', 'العودة إلى مقررك', 'Torna al tuo corso', 'חזרה לקורס שלך'),
    'meaning': T('Plain meaning', 'En clair', 'En palabras simples', 'المعنى بلغة بسيطة', 'In parole semplici', 'משמעות פשוטה'),
    'symbols': T('Symbols', 'Symboles', 'Símbolos', 'الرموز', 'Simboli', 'סמלים'),
    'example': T('Worked example', 'Exemple chiffré', 'Ejemplo resuelto', 'مثال محلول', 'Esempio svolto', 'דוגמה פתורה'),
    'source': T('Source', 'Source', 'Fuente', 'المصدر', 'Fonte', 'מקור'),
    'contents': T('Formulas on this page', 'Formules de cette page', 'Fórmulas de esta página', 'صيغ هذه الصفحة', 'Formule di questa pagina', 'נוסחאות בעמוד זה'),
    'from': T('From the course, Example {n}.', 'Tiré du cours, exemple {n}.', 'Del curso, ejemplo {n}.', 'من المقرر، المثال {n}.', 'Dal corso, esempio {n}.', 'מתוך הקורס, דוגמה {n}.'),
    'from410': T('From AERO 410, Example {n}.', 'D’après AERO 410, exemple {n}.', 'De AERO 410, ejemplo {n}.', 'من مقرر AERO 410، المثال {n}.', 'Da AERO 410, esempio {n}.', 'מתוך AERO 410, דוגמה {n}.'),
    'answer': T('Answer:', 'Réponse :', 'Respuesta:', 'الإجابة:', 'Risposta:', 'תשובה:'),
    'credit': T(
        'Every number below is a checked example from Introduction to Aerospace Engineering (AERO 101) or, where noted, from Jet Engines and Rockets (AERO 410). Saving Planets does not grant credit for this page.',
        'Chaque nombre ci-dessous est un exemple vérifié d’Introduction à l’ingénierie aérospatiale (AERO 101) ou, lorsqu’indiqué, de Moteurs à réaction et fusées (AERO 410). Saving Planets ne délivre pas de crédit pour cette page.',
        'Cada número de abajo es un ejemplo verificado de Introducción a la ingeniería aeroespacial (AERO 101) o, cuando se indica, de Motores a reacción y cohetes (AERO 410). Saving Planets no otorga crédito por esta página.',
        'كل رقم أدناه مثال تم التحقق منه من مقدمة هندسة الطيران والفضاء (AERO 101) أو، حيث يُذكر، من المحركات النفاثة والصواريخ (AERO 410). لا تمنح Saving Planets شهادة عن هذه الصفحة.',
        'Ogni numero qui sotto è un esempio verificato di Introduzione all’ingegneria aerospaziale (AERO 101) o, dove indicato, di Motori a getto e razzi (AERO 410). Saving Planets non rilascia crediti per questa pagina.',
        'כל מספר למטה הוא דוגמה שנבדקה מתוך מבוא להנדסת אווירונאוטיקה וחלל (AERO 101) או, במקומות שמצוין, מתוך מנועי סילון ורקטות (AERO 410). Saving Planets אינה נותנת קרדיט אקדמי על עמוד זה.',
    ),
    'stick': {
        'bernoulli': T('Bernoulli’s equation, Formula Help', 'Équation de Bernoulli, aide aux formules', 'Ecuación de Bernoulli, ayuda con fórmulas', 'معادلة برنولي، مساعدة الصيغ', 'Equazione di Bernoulli, aiuto sulle formule', 'משוואת ברנולי, עזרה בנוסחאות'),
        'lift': T('Lift equation, Formula Help', 'Équation de portance, aide aux formules', 'Ecuación de sustentación, ayuda con fórmulas', 'معادلة الرفع، مساعدة الصيغ', 'Equazione della portanza, aiuto sulle formule', 'משוואת העילוי, עזרה בנוסחאות'),
    },
    'entry': T('Formula Help for every equation on this page', 'Aide aux formules pour chaque équation de cette page', 'Ayuda con fórmulas para cada ecuación de esta página', 'مساعدة الصيغ لكل معادلة في هذه الصفحة', 'Aiuto sulle formule per ogni equazione di questa pagina', 'עזרה בנוסחאות לכל משוואה בעמוד זה'),
}

# Readable form of the course LaTeX. The course page keeps the typeset version.
EQ = {
    'level': 'L = W,   T = D',
    'weight': 'W = mg',
    'trade': 'Score = Σ wᵢ sᵢ',
    'tropo-t': 'T = 15.04 − 0.00649 h    (°C, h in m)',
    'tropo-p': 'p = 101.29 [(T + 273.1) / 288.08] ^ 5.256    kPa',
    'density': 'ρ = p / [0.2869 (T + 273.1)]',
    'mach': 'a = √(γ R T),   M = V / a',
    'lift': 'L = ½ ρ V² S C_L',
    'drag': 'D = ½ ρ V² S C_D',
    'bernoulli': 'p + ½ ρ V² = constant    (along a streamline)',
    'reynolds': 'Re = ρ V c / μ',
    'thin': 'c_l = 2 π α    (α in radians)',
    'finite': 'a = a₀ / (1 + a₀ / (π e AR)),   AR = b² / S',
    'polar': 'C_D = C_D0 + C_L² / (π e AR)',
    'ldmax': '(L/D)_max = 1 / (2 √(C_D0 K)),   C_L* = √(C_D0 / K)',
    'glide': 'tan γ = D / L = 1 / (L/D)',
    'power': 'P_R = D V',
    'climb': 'RC = (P_A − P_R) / W',
    'breguet': 'R = (V / c) (L/D) ln(W_i / W_f)',
    'sm': 'SM = (x_np − x_cg) / c̄',
    'cg': 'x_cg = Σ mᵢ xᵢ / Σ mᵢ',
    'pitch': 'dC_m / dα < 0',
    'jet': 'F = ṁ (v_e − v_0)',
    'etap': 'η_p = 2 / (1 + v_e / v_0)',
    'isp': 'I_sp = F / (ṁ_f g₀)',
    'rocket': 'Δv = I_sp g₀ ln(m₀ / m_f)',
    'rthrust': 'F = ṁ v_e + (p_e − p_a) A_e',
    'massratio': 'm₀ / m_f = e ^ (Δv / (I_sp g₀))',
    'vorbit': 'v = √(μ / r)',
    'period': 'T = 2 π √(a³ / μ)',
    'visviva': 'v = √[ μ (2/r − 1/a) ]',
    'hohmann': 'Δv₁ = √(μ / r₁) ( √(2 r₂ / (r₁ + r₂)) − 1 )',
    'co2': 'm_CO₂ ≈ 3.16 m_fuel',
    'fuel': 'fuel₂ / fuel₁ ≈ (L/D)₁ / (L/D)₂',
    'stall': 'V_s = √( 2 W / (ρ S C_L,max) )',
}

# (example number or label, steps, answer). Steps are the course's own arithmetic.
EX = {
    'level': ('1.1', ['L = W = 1,100 × 9.81 = 10,791 N.'], '10,791 N ≈ 10.8 kN'),
    'weight': ('1.1', ['The course uses g = 9.81 m/s² for this airplane.', 'W = 1,100 × 9.81 = 10,791 N.'], '10,791 N'),
    'trade': ('1.2', ['A: 0.3(8) + 0.5(6) + 0.2(9) = 7.2.', 'B: 0.3(5) + 0.5(9) + 0.2(6) = 7.2.'], 'A tie at 7.2'),
    'tropo-t': ('2.1', ['T = 15.04 − 0.00649 × 5,000 = −17.41 °C.'], 'T ≈ −17.4 °C at 5,000 m'),
    'tropo-p': ('2.1', ['T = −17.41 °C, so T + 273.1 = 255.69.', 'p = 101.29 × (255.69 / 288.08) ^ 5.256 = 54.11 kPa.'], 'p ≈ 54.1 kPa at 5,000 m'),
    'density': ('2.1', ['ρ = 54.11 / (0.2869 × 255.69).'], 'ρ ≈ 0.738 kg/m³ at 5,000 m'),
    'mach': ('2.2', ['a = √(1.4 × 287 × 288.15) = 340.3 m/s at 15 °C.', 'a = √(1.4 × 287 × 216.65) = 295.0 m/s at −56.5 °C.', 'An airliner at 230 m/s and 11 km: M = 230 / 295.0.'], '340 m/s, 295 m/s, and M ≈ 0.78'),
    'lift': ('3.1', ['L = W = 1,100 × 9.81 = 10,791 N. The course uses g = 9.81 m/s² here.', 'q = ½ × 1.227 × 55² = 1,855 Pa.', 'C_L = 10,791 / (1,855 × 16.2).'], 'C_L ≈ 0.36'),
    'drag': ('3.1', ['Same airplane, C_D = 0.032, q = 1,855 Pa, S = 16.2 m².', 'D = 1,855 × 16.2 × 0.032.'], 'D ≈ 962 N'),
    'bernoulli': ('3.1', ['The dynamic-pressure term is q = ½ ρ V².', 'ρ = 1.227 kg/m³ and V = 55 m/s, from Example 3.1.', 'q = ½ × 1.227 × 55² = 1,855 Pa.'], 'q = 1,855 Pa'),
    'reynolds': ('3.3', ['Re = 1.227 × 55 × 1.5 / (1.789 × 10⁻⁵).'], 'Re ≈ 5.7 million'),
    'thin': ('4.1', ['α = 5 × π / 180 = 0.0873 rad.', 'c_l = 2π × 0.0873.'], 'c_l ≈ 0.548'),
    'finite': ('4.2', ['a₀ = 2π.', 'a = 2π / (1 + 2π / (π × 0.9 × 8)) = 6.283 / 1.278.'], '4.92 per radian, about 0.086 per degree'),
    'polar': ('4.3', ['K = 1 / (π × 0.8 × 7.5) = 0.0531.', 'At C_L = 0.36: C_D = 0.025 + 0.0531 × 0.36².'], 'C_D ≈ 0.0319'),
    'ldmax': ('4.3', ['K = 0.0531, C_D0 = 0.025.', '(L/D)_max = 1 / (2 √(0.025 × 0.0531)).', 'C_L* = √(0.025 / 0.0531).'], '(L/D)_max ≈ 13.7 at C_L ≈ 0.69'),
    'glide': ('5.1', ['Distance = 1,000 × 20.', 'γ = arctan(1/20).'], '20 km, at about 2.9°'),
    'power': ('5.3', ['The course’s drag at this condition is about 957 N.', 'P = D V = 957 × 55.'], '≈ 52.6 kW (about 71 hp)'),
    'climb': ('5, practice', ['Excess power 30 kW = 30,000 W. Weight 10,800 N.', 'RC = 30,000 / 10,800.'], '≈ 2.8 m/s'),
    'breguet': ('5.2', ['c = 0.6 / 3,600 = 1.667 × 10⁻⁴ s⁻¹.', 'R = (230 / 1.667 × 10⁻⁴) × 17 × ln 1.25.'], '≈ 5,235 km'),
    'sm': ('6.1', ['SM = 0.40 − 0.25.'], '0.15 (15%): stable'),
    'cg': ('6.2', ['Σ m x = 50(10) + 10(40) + 20(0) = 900 g·cm.', 'Σ m = 80 g.', 'x_cg = 900 / 80.'], '11.25 cm from the nose'),
    'pitch': ('6.3', ['Mean chord 8 cm. Neutral point 13 cm. CG 11.25 cm.', 'SM = (13 − 11.25) / 8.'], 'SM ≈ 0.22, so dC_m/dα is negative: stable'),
    'jet': ('7.1', ['F = 500 × (320 − 250) = 500 × 70.'], 'F = 35 kN'),
    'etap': ('7.1', ['η_p = 2 / (1 + 320/250) = 2 / 2.28.'], 'η_p ≈ 0.88'),
    'isp': ('7.3', ['The course uses g₀ = 9.80665 m/s².', 'I_sp = 100,000 / (2.5 × 9.80665).'], '≈ 4,079 s'),
    'rocket': ('8.1', ['g₀ = 9.80665 m/s².', 'v_e = 450 × 9.80665 = 4,413 m/s.', 'Δv = 4,413 × ln 5.'], '≈ 7,102 m/s'),
    'rthrust': ('8.1', ['The course states F = ṁ v_e + (p_e − p_a) A_e.', 'The numbered example uses the ideal rocket equation, with v_e = I_sp g₀ and g₀ = 9.80665 m/s².', 'v_e = 450 × 9.80665 = 4,413 m/s.'], 'v_e = 4,413 m/s. The course does not print a separate pressure-thrust number.'),
    'massratio': ('8.2', ['For 9.4 km/s and I_sp = 300 s: e ^ (9,400 / (300 × 9.80665)).', 'For I_sp = 450 s: e ^ (9,400 / (450 × 9.80665)).'], '≈ 24.4 and ≈ 8.4'),
    'vorbit': ('9.1', ['r = 6,371 + 400 = 6,771 km.', 'v = √(3.986 × 10¹⁴ / 6.771 × 10⁶).'], '7,673 m/s (7.67 km/s)'),
    'period': ('9.1', ['T = 2π √(r³ / μ) with r = 6.771 × 10⁶ m and μ = 3.986 × 10¹⁴ m³/s².'], '5,545 s, about 92.4 minutes'),
    'visviva': ('9.1', ['On a circle, a = r, so 2/r − 1/a = 1/r.', 'v = √(μ / r) = 7,673 m/s, the same speed as Example 9.1.'], '7,673 m/s'),
    'hohmann': ('9.3', ['r₁ = 6,671 km, r₂ = 42,164 km.', 'Δv₁ = 2,428 m/s. Δv₂ = 1,468 m/s.'], 'Total ≈ 3.90 km/s. Transfer ≈ 5.27 hours.'),
    'co2': ('10.1', ['Model jet fuel as C₁₂H₂₃.', 'Molar mass 12(12.011) + 23(1.008) = 167.3 g/mol.', '12 CO₂: 12 × 44.01 = 528.1 g.', '528.1 / 167.3.'], '≈ 3.16 kg of CO₂ per kg of fuel'),
    'fuel': ('10.3', ['Fuel ≈ 20 × 17/19 = 17.9 t.', 'Fuel saved ≈ 2.1 t. CO₂ saved ≈ 2.1 × 3.16.'], '≈ 2.1 t of fuel and ≈ 6.7 t of CO₂'),
    'stall': ('3.2', ['V_s = √(2 × 10,791 / (1.227 × 16.2 × 1.6)).'], 'V_s ≈ 26.1 m/s (about 51 knots)'),
}

MEAN = {
    'level': T('In steady level flight the upward lift equals the weight, and the forward thrust equals the drag.', 'En palier stabilisé, la portance égale le poids et la poussée égale la traînée.', 'En vuelo nivelado y estable, la sustentación iguala al peso y el empuje iguala a la resistencia.', 'في الطيران الأفقي المستقر، الرفع يساوي الوزن والدفع يساوي السحب.', 'In volo livellato e stabile, la portanza uguaglia il peso e la spinta uguaglia la resistenza.', 'בטיסה אופקית יציבה העילוי שווה למשקל, והדחף שווה לגרר.'),
    'weight': T('Weight is mass times the gravitational acceleration. This course uses g = 9.81 m/s² for airplane weights.', 'Le poids est la masse fois l’accélération de la pesanteur. Ce cours utilise g = 9,81 m/s² pour les avions.', 'El peso es la masa por la aceleración de la gravedad. Este curso usa g = 9,81 m/s² para los aviones.', 'الوزن هو الكتلة مضروبة في تسارع الجاذبية. يستخدم هذا المقرر g = 9.81 م/ث² لأوزان الطائرات.', 'Il peso è la massa per l’accelerazione di gravità. Questo corso usa g = 9,81 m/s² per gli aerei.', 'המשקל הוא המסה כפול תאוצת הכובד. הקורס משתמש ב-g = 9.81 מ׳/ש² למשקלי מטוסים.'),
    'trade': T('A trade study adds each score times its weight. The weights are the team’s choices and they add to 1.', 'Une étude de compromis additionne chaque note fois son poids. Les poids sont le choix de l’équipe et leur somme vaut 1.', 'Un estudio de compromiso suma cada nota por su peso. Los pesos los elige el equipo y suman 1.', 'دراسة الموازنة تجمع كل درجة مضروبة في وزنها. الأوزان اختيار الفريق ومجموعها 1.', 'Uno studio di compromesso somma ogni voto per il suo peso. I pesi li sceglie il gruppo e la somma è 1.', 'ניתוח חלופות מחבר כל ציון כפול משקלו. המשקלות הם בחירת הצוות וסכומם 1.'),
    'tropo-t': T('NASA’s metric model makes temperature fall in a straight line from the surface to 11,000 m.', 'Le modèle métrique de la NASA fait baisser la température en ligne droite de la surface à 11 000 m.', 'El modelo métrico de la NASA hace bajar la temperatura en línea recta desde la superficie hasta 11.000 m.', 'نموذج ناسا المتري يُنزل درجة الحرارة بخط مستقيم من السطح حتى 11٬000 م.', 'Il modello metrico della NASA fa scendere la temperatura in linea retta dalla superficie a 11.000 m.', 'המודל המטרי של נאס״א מוריד את הטמפרטורה בקו ישר מהקרקע עד 11,000 מ׳.'),
    'tropo-p': T('The same NASA fit gives pressure in kilopascals. The 101.29 is the fit’s surface number, not a pressure you plug into Bernoulli’s equation.', 'Le même ajustement NASA donne la pression en kilopascals. Le 101,29 est le nombre de surface de l’ajustement, pas une pression à mettre dans Bernoulli.', 'El mismo ajuste de la NASA da la presión en kilopascales. El 101,29 es el número de superficie del ajuste, no una presión para la ecuación de Bernoulli.', 'المطابقة نفسها من ناسا تعطي الضغط بالكيلوباسكال. العدد 101.29 هو عدد السطح في المطابقة، وليس ضغطاً يُوضع في معادلة برنولي.', 'Lo stesso adattamento NASA dà la pressione in kilopascal. Il 101,29 è il numero al suolo dell’adattamento, non una pressione da mettere in Bernoulli.', 'אותה התאמה של נאס״א נותנת לחץ בקילופסקל. 101.29 הוא מספר פני השטח של ההתאמה, לא לחץ שמכניסים למשוואת ברנולי.'),
    'density': T('NASA’s model turns that pressure and temperature into density. p is in kPa and ρ comes out in kg/m³.', 'Le modèle NASA transforme cette pression et cette température en masse volumique. p est en kPa et ρ sort en kg/m³.', 'El modelo de la NASA convierte esa presión y esa temperatura en densidad. p está en kPa y ρ sale en kg/m³.', 'نموذج ناسا يحوّل ذلك الضغط وتلك الحرارة إلى كثافة. p بالكيلوباسكال وρ تخرج بوحدة kg/m³.', 'Il modello NASA trasforma quella pressione e quella temperatura in densità. p è in kPa e ρ esce in kg/m³.', 'המודל של נאס״א הופך את הלחץ והטמפרטורה לצפיפות. p בקילופסקל ו-ρ יוצא ב-kg/m³.'),
    'mach': T('For air treated as an ideal gas, the speed of sound depends only on temperature. Mach number is true airspeed divided by that speed.', 'Pour l’air traité comme un gaz parfait, la vitesse du son ne dépend que de la température. Le nombre de Mach est la vitesse vraie divisée par cette vitesse.', 'Si el aire se trata como gas ideal, la velocidad del sonido depende solo de la temperatura. El número de Mach es la velocidad verdadera dividida por esa velocidad.', 'إذا عُومل الهواء كغاز مثالي، فسرعة الصوت تعتمد على درجة الحرارة فقط. عدد ماخ هو السرعة الجوية الحقيقية مقسومة على تلك السرعة.', 'Se l’aria è un gas ideale, la velocità del suono dipende solo dalla temperatura. Il numero di Mach è la velocità vera divisa per quella velocità.', 'כשאוויר נחשב גז אידיאלי, מהירות הקול תלויה רק בטמפרטורה. מספר מאך הוא מהירות האוויר האמיתית חלקי המהירות הזאת.'),
    'lift': T('Lift grows with air density, the square of speed, wing area, and the lift coefficient.', 'La portance croît avec la masse volumique, le carré de la vitesse, la surface de l’aile et le coefficient de portance.', 'La sustentación crece con la densidad del aire, el cuadrado de la velocidad, el área del ala y el coeficiente de sustentación.', 'يرتفع الرفع مع كثافة الهواء ومربع السرعة ومساحة الجناح ومعامل الرفع.', 'La portanza cresce con la densità dell’aria, il quadrato della velocità, l’area alare e il coefficiente di portanza.', 'העילוי גדל עם צפיפות האוויר, ריבוע המהירות, שטח הכנף ומקדם העילוי.'),
    'drag': T('Drag uses the same dynamic pressure and area as lift, with the drag coefficient in place of the lift coefficient.', 'La traînée utilise la même pression dynamique et la même surface que la portance, avec le coefficient de traînée à la place du coefficient de portance.', 'La resistencia usa la misma presión dinámica y la misma área que la sustentación, con el coeficiente de resistencia en lugar del de sustentación.', 'يستخدم السحب الضغط الديناميكي والمساحة نفسها كالرفع، مع معامل السحب مكان معامل الرفع.', 'La resistenza usa la stessa pressione dinamica e la stessa area della portanza, con il coefficiente di resistenza al posto di quello di portanza.', 'הגרר משתמש באותו לחץ דינמי ובאותו שטח כמו העילוי, עם מקדם הגרר במקום מקדם העילוי.'),
    'bernoulli': T('Along a streamline, pressure plus dynamic pressure stays constant when density does not change. Faster flow means lower pressure.', 'Le long d’une ligne de courant, pression plus pression dynamique reste constante si la masse volumique ne change pas. Un écoulement plus rapide veut dire une pression plus basse.', 'A lo largo de una línea de corriente, la presión más la presión dinámica se mantiene constante si la densidad no cambia. Un flujo más rápido significa menos presión.', 'على طول خط الانسياب، الضغط زائد الضغط الديناميكي يبقى ثابتاً إذا لم تتغير الكثافة. الجريان الأسرع يعني ضغطاً أقل.', 'Lungo una linea di corrente, pressione più pressione dinamica resta costante se la densità non cambia. Un flusso più veloce vuol dire pressione più bassa.', 'לאורך קו זרם, לחץ ועוד לחץ דינמי נשארים קבועים כשהצפיפות לא משתנה. זרימה מהירה יותר פירושה לחץ נמוך יותר.'),
    'reynolds': T('Reynolds number compares the push of inertia with the drag of viscosity. A large value means the flow is dominated by inertia.', 'Le nombre de Reynolds compare la poussée de l’inertie au frein de la viscosité. Une grande valeur veut dire que l’inertie domine.', 'El número de Reynolds compara el empuje de la inercia con el freno de la viscosidad. Un valor grande significa que domina la inercia.', 'يقارن عدد رينولدز دفع القصور بلزوجة المائع. القيمة الكبيرة تعني أن القصور هو الغالب.', 'Il numero di Reynolds confronta la spinta dell’inerzia con il freno della viscosità. Un valore grande vuol dire che domina l’inerzia.', 'מספר ריינולדס משווה את דחיפת ההתמד לבלימת הצמיגות. ערך גדול אומר שההתמד שולט.'),
    'thin': T('Thin-airfoil theory says a symmetric airfoil’s lift coefficient rises by 2π for each radian of angle of attack, until the flow separates.', 'La théorie des profils minces dit que le coefficient de portance d’un profil symétrique monte de 2π par radian d’incidence, jusqu’au décollement.', 'La teoría del perfil delgado dice que el coeficiente de un perfil simétrico sube 2π por cada radián de ángulo de ataque, hasta que el flujo se separa.', 'تقول نظرية المقطع الرقيق إن معامل رفع المقطع المتماثل يزيد بمقدار 2π لكل راديان من زاوية الهجوم، إلى أن ينفصل الجريان.', 'La teoria del profilo sottile dice che il coefficiente di un profilo simmetrico sale di 2π per ogni radiante di incidenza, finché il flusso si stacca.', 'תאוריית הפרופיל הדק אומרת שמקדם העילוי של פרופיל סימטרי עולה ב-2π לכל רדיאן של זווית התקפה, עד שהזרימה נפרדת.'),
    'finite': T('A real wing is not infinitely long. Tip vortices lower the lift slope. Aspect ratio is span squared divided by area.', 'Une aile réelle n’est pas infinie. Les tourbillons de bout abaissent la pente de portance. L’allongement est l’envergure au carré divisée par la surface.', 'Un ala real no es infinita. Los torbellinos de punta bajan la pendiente de sustentación. El alargamiento es la envergadura al cuadrado dividida por el área.', 'الجناح الحقيقي ليس لانهائياً. دوامات الطرف تخفض ميل الرفع. نسبة الباعية هي مربع الامتداد مقسوماً على المساحة.', 'Un’ala vera non è infinita. I vortici d’estremità abbassano la pendenza di portanza. L’allungamento è l’apertura al quadrato divisa per l’area.', 'כנף אמיתית אינה אינסופית. מערבולות הקצה מורידות את שיפוע העילוי. מנת הממדים היא מוטת הכנף בריבוע חלקי השטח.'),
    'polar': T('Total drag coefficient is the parasite part plus the induced part, which grows with the square of lift coefficient.', 'Le coefficient de traînée total est la part parasite plus la part induite, qui croît avec le carré du coefficient de portance.', 'El coeficiente total de resistencia es la parte parásita más la inducida, que crece con el cuadrado del coeficiente de sustentación.', 'معامل السحب الكلي هو الجزء الطفيلي زائد الجزء المستحث، الذي يكبر مع مربع معامل الرفع.', 'Il coefficiente di resistenza totale è la parte parassita più quella indotta, che cresce con il quadrato del coefficiente di portanza.', 'מקדם הגרר הכולל הוא החלק הטפילי ועוד החלק המושרה, שגדל עם ריבוע מקדם העילוי.'),
    'ldmax': T('The best lift-to-drag ratio happens when induced drag equals parasite drag. K is 1/(π e AR).', 'La meilleure finesse arrive quand la traînée induite égale la traînée parasite. K vaut 1/(π e AR).', 'La mejor relación sustentación-resistencia ocurre cuando la resistencia inducida iguala a la parásita. K es 1/(π e AR).', 'أفضل نسبة رفع إلى سحب تحصل عندما يساوي السحب المستحث السحب الطفيلي. K تساوي 1/(π e AR).', 'La migliore efficienza arriva quando la resistenza indotta uguaglia quella parassita. K vale 1/(π e AR).', 'יחס העילוי לגרר הטוב ביותר קורה כשהגרר המושרה שווה לגרר הטפילי. K הוא 1/(π e AR).'),
    'glide': T('In a steady glide, the distance traveled forward for each meter of height lost is the lift-to-drag ratio.', 'En plané stabilisé, la distance parcourue vers l’avant pour chaque mètre de hauteur perdue est la finesse.', 'En un planeo estable, la distancia hacia adelante por cada metro de altura perdida es la relación sustentación-resistencia.', 'في الانزلاق المستقر، المسافة إلى الأمام لكل متر من الارتفاع المفقود هي نسبة الرفع إلى السحب.', 'In una planata stabile, la distanza in avanti per ogni metro di quota persa è l’efficienza.', 'בדאייה יציבה, המרחק קדימה לכל מטר גובה שאבד הוא יחס העילוי לגרר.'),
    'power': T('Power required to hold level flight is drag times true airspeed.', 'La puissance nécessaire au palier est la traînée fois la vitesse vraie.', 'La potencia necesaria para el vuelo nivelado es la resistencia por la velocidad verdadera.', 'القدرة اللازمة للطيران الأفقي هي السحب مضروباً في السرعة الجوية الحقيقية.', 'La potenza necessaria al volo livellato è la resistenza per la velocità vera.', 'ההספק הנדרש לטיסה אופקית הוא הגרר כפול מהירות האוויר האמיתית.'),
    'climb': T('What is left after the power that balances drag becomes climb. Rate of climb is that extra power divided by weight.', 'Ce qui reste après la puissance qui équilibre la traînée devient la montée. Le taux de montée est cette puissance en trop divisée par le poids.', 'Lo que queda después de la potencia que equilibra la resistencia se vuelve trepada. El régimen de ascenso es esa potencia de más dividida por el peso.', 'ما يتبقى بعد القدرة التي توازن السحب يصبح صعوداً. معدل الصعود هو تلك القدرة الزائدة مقسومة على الوزن.', 'Ciò che resta dopo la potenza che equilibra la resistenza diventa salita. Il rateo di salita è quella potenza in più divisa per il peso.', 'מה שנשאר אחרי ההספק שמאזן את הגרר הופך לטיפוס. קצב הטיפוס הוא ההספק העודף חלקי המשקל.'),
    'breguet': T('For a jet, range grows with speed, lift-to-drag ratio, and the logarithm of the weight ratio, and it shrinks when the engine burns more fuel per unit thrust.', 'Pour un réacteur, la distance croît avec la vitesse, la finesse et le logarithme du rapport de poids, et elle baisse si le moteur brûle plus de carburant par unité de poussée.', 'En un reactor, el alcance crece con la velocidad, la relación sustentación-resistencia y el logaritmo del cociente de pesos, y baja si el motor quema más combustible por unidad de empuje.', 'للمحرك النفاث، يزيد المدى مع السرعة ونسبة الرفع إلى السحب ولوغاريتم نسبة الوزن، وينقص إذا حرق المحرك وقوداً أكثر لكل وحدة دفع.', 'Per un jet, l’autonomia cresce con la velocità, l’efficienza e il logaritmo del rapporto dei pesi, e cala se il motore brucia più combustibile per unità di spinta.', 'במנוע סילון הטווח גדל עם המהירות, יחס העילוי לגרר והלוגריתם של יחס המשקלים, וקטן אם המנוע שורף יותר דלק ליחידת דחף.'),
    'sm': T('Static margin is how far the center of gravity sits ahead of the neutral point, measured in mean chords. Positive means the nose tends to come back down.', 'La marge statique est l’avance du centre de gravité sur le point neutre, en cordes moyennes. Positive, le nez tend à redescendre.', 'El margen estático es cuánto va el centro de gravedad por delante del punto neutro, en cuerdas medias. Positivo: el morro tiende a bajar.', 'الهامش الساكن هو بُعد مركز الثقل أمام النقطة الحيادية، بوحدات الوتر المتوسط. إذا كان موجباً يميل الأنف إلى العودة للأسفل.', 'Il margine statico è quanto il baricentro sta davanti al punto neutro, in corde medie. Se è positivo, il muso tende a tornare giù.', 'השוליים הסטטיים הם כמה מרכז הכובד נמצא לפני הנקודה הנייטרלית, במיתרים ממוצעים. ערך חיובי אומר שהאף נוטה לחזור למטה.'),
    'cg': T('The center of gravity is the balance point: each mass times its position, divided by the total mass.', 'Le centre de gravité est le point d’équilibre : chaque masse fois sa position, divisé par la masse totale.', 'El centro de gravedad es el punto de equilibrio: cada masa por su posición, dividido por la masa total.', 'مركز الثقل هو نقطة التوازن: كل كتلة مضروبة في موضعها، مقسومة على الكتلة الكلية.', 'Il baricentro è il punto di equilibrio: ogni massa per la sua posizione, divisa per la massa totale.', 'מרכז הכובד הוא נקודת האיזון: כל מסה כפול מקומה, חלקי המסה הכוללת.'),
    'pitch': T('The airplane is statically stable in pitch when a nose-up change makes a nose-down moment. That is a negative slope of pitching moment with angle of attack.', 'L’avion est stable en tangage si un cabré crée un moment à piquer. C’est une pente négative du moment de tangage avec l’incidence.', 'El avión es estable en cabeceo si un encabritado crea un momento a picar. Es una pendiente negativa del momento de cabeceo con el ángulo de ataque.', 'تكون الطائرة مستقرة في الانحدار إذا أنشأ رفع الأنف عزماً يخفضه. ذلك ميل سالب لعزم الانحدار مع زاوية الهجوم.', 'L’aereo è stabile in beccheggio se un assetto a cabrare crea un momento a picchiare. È una pendenza negativa del momento di beccheggio con l’incidenza.', 'המטוס יציב בעלרוד אם הרמת אף יוצרת מומנט שמוריד את האף. זה שיפוע שלילי של מומנט העלרוד עם זווית ההתקפה.'),
    'jet': T('An air-breathing engine pushes air backward. Thrust is the mass flow times how much the engine speeds that air up. This form leaves out the pressure term.', 'Un moteur aérobie pousse l’air vers l’arrière. La poussée est le débit massique fois l’accélération de cet air. Cette forme laisse de côté le terme de pression.', 'Un motor que respira aire empuja el aire hacia atrás. El empuje es el caudal másico por cuánto acelera ese aire. Esta forma deja fuera el término de presión.', 'المحرك الذي يتنفس الهواء يدفع الهواء إلى الخلف. الدفع هو تدفق الكتلة مضروباً في مقدار زيادة سرعة ذلك الهواء. هذا الشكل يترك حد الضغط.', 'Un motore che respira aria spinge l’aria all’indietro. La spinta è la portata massica per quanto quel motore accelera l’aria. Questa forma lascia fuori il termine di pressione.', 'מנוע שנושם אוויר דוחף אוויר לאחור. הדחף הוא ספיקת המסה כפול כמה המנוע מאיץ את האוויר. הצורה הזאת משמיטה את איבר הלחץ.'),
    'etap': T('Propulsive efficiency is higher when the exhaust is only a little faster than the airplane. That is why a big fan that moves a lot of air slowly saves fuel.', 'Le rendement propulsif est plus haut quand l’échappement n’est qu’un peu plus rapide que l’avion. C’est pourquoi un grand fan qui déplace beaucoup d’air lentement économise du carburant.', 'La eficiencia propulsiva es mayor cuando el escape es solo un poco más rápido que el avión. Por eso un ventilador grande que mueve mucho aire despacio ahorra combustible.', 'كفاءة الدفع أعلى عندما تكون سرعة العادم أعلى قليلاً فقط من سرعة الطائرة. لذلك مروحة كبيرة تحرك هواء كثيراً ببطء توفر الوقود.', 'Il rendimento propulsivo è più alto quando lo scarico è solo un po’ più veloce dell’aereo. Per questo un grande fan che muove tanta aria piano risparmia combustibile.', 'נצילות ההנעה גבוהה יותר כשהפליטה מהירה רק מעט מהמטוס. לכן מניפה גדולה שמזיזה הרבה אוויר לאט חוסכת דלק.'),
    'isp': T('Specific impulse is thrust per weight of fuel burned each second. The course divides by g₀ = 9.80665 m/s², so the result is in seconds.', 'L’impulsion spécifique est la poussée par poids de carburant brûlé chaque seconde. Le cours divise par g₀ = 9,80665 m/s², donc le résultat est en secondes.', 'El impulso específico es el empuje por peso de combustible quemado cada segundo. El curso divide por g₀ = 9,80665 m/s², así que el resultado está en segundos.', 'الدفع النوعي هو الدفع لكل وزن من الوقود المحترق في كل ثانية. يقسم المقرر على g₀ = 9.80665 م/ث²، فتكون النتيجة بالثواني.', 'L’impulso specifico è la spinta per peso di combustibile bruciato ogni secondo. Il corso divide per g₀ = 9,80665 m/s², quindi il risultato è in secondi.', 'המתקף הסגולי הוא דחף לכל משקל דלק שנשרף בכל שנייה. הקורס מחלק ב-g₀ = 9.80665 מ׳/ש², ולכן התוצאה בשניות.'),
    'rocket': T('The ideal rocket equation says the change in speed is the exhaust speed times the natural log of the mass ratio. Exhaust speed here is I_sp times g₀, and g₀ is 9.80665 m/s².', 'L’équation idéale de la fusée dit que le gain de vitesse est la vitesse d’éjection fois le logarithme du rapport de masse. La vitesse d’éjection est I_sp fois g₀, et g₀ vaut 9,80665 m/s².', 'La ecuación ideal del cohete dice que el cambio de velocidad es la velocidad de escape por el logaritmo natural del cociente de masas. La velocidad de escape es I_sp por g₀, y g₀ es 9,80665 m/s².', 'تقول معادلة الصاروخ المثالية إن تغير السرعة هو سرعة العادم مضروبة في اللوغاريتم الطبيعي لنسبة الكتلة. سرعة العادم هنا هي I_sp مضروبة في g₀، وg₀ تساوي 9.80665 م/ث².', 'L’equazione ideale del razzo dice che il cambio di velocità è la velocità di scarico per il logaritmo del rapporto di massa. La velocità di scarico è I_sp per g₀, e g₀ è 9,80665 m/s².', 'משוואת הרקטה האידיאלית אומרת ששינוי המהירות הוא מהירות הפליטה כפול הלוגריתם הטבעי של יחס המסות. מהירות הפליטה כאן היא I_sp כפול g₀, ו-g₀ הוא 9.80665 מ׳/ש².'),
    'rthrust': T('Rocket thrust is the momentum of the exhaust plus a pressure force if the nozzle exit pressure differs from the air outside.', 'La poussée d’une fusée est la quantité de mouvement de l’éjection plus une force de pression si la pression en sortie de tuyère diffère de l’air extérieur.', 'El empuje del cohete es el impulso del escape más una fuerza de presión si la presión a la salida de la tobera difiere del aire exterior.', 'دفع الصاروخ هو زخم العادم زائد قوة ضغط إذا اختلف ضغط مخرج الفوهة عن الهواء الخارجي.', 'La spinta del razzo è la quantità di moto dello scarico più una forza di pressione se la pressione all’uscita dell’ugello differisce dall’aria esterna.', 'דחף הרקטה הוא התנע של הפליטה ועוד כוח לחץ אם לחץ יציאת הנחיר שונה מלחץ האוויר בחוץ.'),
    'massratio': T('Rearranging the rocket equation gives the mass ratio a single stage needs for a chosen change in speed.', 'En retournant l’équation de la fusée on obtient le rapport de masse qu’un étage doit avoir pour un gain de vitesse choisi.', 'Al despejar la ecuación del cohete se obtiene el cociente de masas que una etapa necesita para un cambio de velocidad elegido.', 'بإعادة ترتيب معادلة الصاروخ نحصل على نسبة الكتلة التي يحتاجها مرحلة واحدة لتغير سرعة مختار.', 'Riordinando l’equazione del razzo si ottiene il rapporto di massa che uno stadio deve avere per un cambio di velocità scelto.', 'סידור מחדש של משוואת הרקטה נותן את יחס המסות ששלב אחד צריך לשינוי מהירות שנבחר.'),
    'vorbit': T('In a circular orbit, Earth’s gravity supplies the inward acceleration. Speed depends on how far you are from Earth’s center.', 'Sur une orbite circulaire, la gravité de la Terre fournit l’accélération vers le centre. La vitesse dépend de la distance au centre de la Terre.', 'En una órbita circular, la gravedad de la Tierra da la aceleración hacia el centro. La velocidad depende de la distancia al centro de la Tierra.', 'في المدار الدائري، جاذبية الأرض توفر التسارع نحو المركز. السرعة تعتمد على البعد عن مركز الأرض.', 'In un’orbita circolare, la gravità della Terra fornisce l’accelerazione verso il centro. La velocità dipende dalla distanza dal centro della Terra.', 'במסלול מעגלי כבידת הארץ מספקת את התאוצה פנימה. המהירות תלויה במרחק ממרכז הארץ.'),
    'period': T('Kepler’s third law: the time for one orbit grows with the three-halves power of the orbit’s size.', 'Troisième loi de Kepler : la durée d’une orbite croît comme la taille de l’orbite à la puissance trois demis.', 'Tercera ley de Kepler: el tiempo de una órbita crece con la potencia tres medios del tamaño de la órbita.', 'قانون كبلر الثالث: زمن المدار يكبر مع حجم المدار مرفوعاً إلى القوة ثلاثة أنصاف.', 'Terza legge di Keplero: il tempo di un’orbita cresce con la potenza tre mezzi della dimensione dell’orbita.', 'החוק השלישי של קפלר: זמן הקפה אחד גדל עם גודל המסלול בחזקת שלושה חצאים.'),
    'visviva': T('Vis-viva gives the speed at any point of an ellipse. On a circle the semi-major axis equals the radius, and the formula becomes the circular-orbit speed.', 'La vis viva donne la vitesse en tout point d’une ellipse. Sur un cercle le demi-grand axe égale le rayon, et la formule redevient la vitesse circulaire.', 'La vis viva da la velocidad en cualquier punto de una elipse. En un círculo el semieje mayor iguala al radio, y la fórmula vuelve a ser la velocidad circular.', 'تعطي معادلة vis-viva السرعة عند أي نقطة من القطع. على الدائرة يساوي نصف المحور الأكبر نصف القطر، فتعود الصيغة إلى سرعة المدار الدائري.', 'La vis viva dà la velocità in ogni punto di un’ellisse. Su un cerchio il semiasse maggiore uguaglia il raggio, e la formula torna la velocità circolare.', 'vis-viva נותנת את המהירות בכל נקודה של אליפסה. במעגל הציר הגדול למחצה שווה לרדיוס, והנוסחה חוזרת למהירות המסלול המעגלי.'),
    'hohmann': T('A Hohmann transfer is an ellipse that touches the inner orbit and the outer orbit. The first burn lifts the spacecraft onto that ellipse.', 'Un transfert de Hohmann est une ellipse qui touche l’orbite intérieure et l’orbite extérieure. La première poussée place le véhicule sur cette ellipse.', 'Una transferencia de Hohmann es una elipse que toca la órbita interior y la exterior. El primer encendido sube la nave a esa elipse.', 'نقل هوهمان قطع يلمس المدار الداخلي والمدار الخارجي. الدفعة الأولى ترفع المركبة إلى ذلك القطع.', 'Un trasferimento di Hohmann è un’ellisse che tocca l’orbita interna e quella esterna. La prima accensione porta il veicolo su quell’ellisse.', 'מעבר הוהמן הוא אליפסה שנוגעת במסלול הפנימי ובמסלול החיצוני. ההפעלה הראשונה מעלה את החללית אל האליפסה.'),
    'co2': T('Burning jet fuel joins its carbon with oxygen from the air. Modeling the fuel as C₁₂H₂₃ gives about 3.16 kg of CO₂ for each kilogram of fuel.', 'Brûler du kérosène unit son carbone à l’oxygène de l’air. En prenant le carburant pour C₁₂H₂₃, on obtient environ 3,16 kg de CO₂ par kilogramme de carburant.', 'Quemar queroseno une su carbono con el oxígeno del aire. Si el combustible se modela como C₁₂H₂₃, salen unos 3,16 kg de CO₂ por kilogramo de combustible.', 'حرق وقود الطائرات يربط كربونه بأكسجين الهواء. إذا مُثّل الوقود بـ C₁₂H₂₃ نحصل على نحو 3.16 كغ من CO₂ لكل كيلوغرام من الوقود.', 'Bruciare cherosene unisce il suo carbonio all’ossigeno dell’aria. Se il combustibile è modellato come C₁₂H₂₃, escono circa 3,16 kg di CO₂ per chilogrammo di combustibile.', 'שריפת דלק סילוני מחברת את הפחמן שלו לחמצן מהאוויר. אם מדמים את הדלק כ-C₁₂H₂₃ מתקבלים כ-3.16 ק״ג CO₂ לכל קילוגרם דלק.'),
    'fuel': T('For the same trip, with the other Breguet terms held fixed, fuel burned scales as 1 over the lift-to-drag ratio.', 'Pour le même trajet, les autres termes de Breguet étant fixes, le carburant brûlé varie comme 1 sur la finesse.', 'Para el mismo viaje, con los demás términos de Breguet fijos, el combustible quemado varía como 1 partido por la relación sustentación-resistencia.', 'للرحلة نفسها، مع ثبات حدود بريغيه الأخرى، يتناسب الوقود المحترق مع 1 مقسوماً على نسبة الرفع إلى السحب.', 'Per lo stesso viaggio, con gli altri termini di Breguet fissi, il combustibile bruciato varia come 1 sull’efficienza.', 'לאותה נסיעה, כששאר איברי בריגה קבועים, הדלק שנשרף משתנה כמו 1 חלקי יחס העילוי לגרר.'),
    'stall': T('Stall speed is the slowest steady speed at which the wing can still hold the airplane up, using the highest lift coefficient.', 'La vitesse de décrochage est la plus petite vitesse stable à laquelle l’aile porte encore l’avion, avec le plus grand coefficient de portance.', 'La velocidad de pérdida es la menor velocidad estable a la que el ala todavía sostiene el avión, con el mayor coeficiente de sustentación.', 'سرعة الانهيار هي أبطأ سرعة مستقرة يستطيع عندها الجناح أن يحمل الطائرة، باستخدام أعلى معامل رفع.', 'La velocità di stallo è la più bassa velocità stabile a cui l’ala regge ancora l’aereo, con il massimo coefficiente di portanza.', 'מהירות ההזדקרות היא המהירות היציבה האיטית ביותר שבה הכנף עדיין נושאת את המטוס, במקדם העילוי הגבוה ביותר.'),
}

SRC = {
    'level': [NASA_4], 'weight': [OS_N2], 'trade': [],
    'tropo-t': [NASA_ATM], 'tropo-p': [NASA_ATM], 'density': [NASA_ATM], 'mach': [NASA_ATM],
    'lift': [NASA_LIFT], 'drag': [NASA_DRAG], 'bernoulli': [NASA_BERN, OS_BERN], 'reynolds': [OS_VIS],
    'thin': [FOIL], 'finite': [NASA_IND], 'polar': [NASA_IND], 'ldmax': [NASA_IND],
    'glide': [NASA_GLIDE], 'power': [NASA_TW], 'climb': [NASA_TW], 'breguet': [PHAK],
    'sm': [NASA_ROT], 'cg': [NASA_ROT], 'pitch': [NASA_ROT],
    'jet': [NASA_TW], 'etap': [NASA_ISP], 'isp': [NASA_ISP],
    'rocket': [NASA_ROCK], 'rthrust': [NASA_RTH], 'massratio': [NASA_ROCK],
    'vorbit': [JPL], 'period': [JPL], 'visviva': [JPL], 'hohmann': [JPL],
    'co2': [NASA_SUS], 'fuel': [NASA_SUS], 'stall': [NASA_LIFT],
}
COURSE_NOTE = T(
    'The weighted score is defined in AERO 101, Unit 1. It is a decision tool, not a law of nature.',
    'Le score pondéré est défini dans AERO 101, unité 1. C’est un outil de décision, pas une loi de la nature.',
    'La puntuación ponderada se define en AERO 101, unidad 1. Es una herramienta de decisión, no una ley de la naturaleza.',
    'تُعرَّف الدرجة المرجحة في AERO 101، الوحدة 1. إنها أداة قرار، وليست قانوناً طبيعياً.',
    'Il punteggio pesato è definito in AERO 101, unità 1. È uno strumento di decisione, non una legge di natura.',
    'הציון המשוקלל מוגדר ב-AERO 101, יחידה 1. זה כלי להחלטה, לא חוק טבע.',
)

SYMS = {
    'level': [('L', T('lift, N', 'portance, N', 'sustentación, N', 'الرفع، N', 'portanza, N', 'עילוי, N')),
              ('W', T('weight, N', 'poids, N', 'peso, N', 'الوزن، N', 'peso, N', 'משקל, N')),
              ('T', T('thrust, N', 'poussée, N', 'empuje, N', 'الدفع، N', 'spinta, N', 'דחף, N')),
              ('D', T('drag, N', 'traînée, N', 'resistencia, N', 'السحب، N', 'resistenza, N', 'גרר, N'))],
    'weight': [('W', T('weight, N', 'poids, N', 'peso, N', 'الوزن، N', 'peso, N', 'משקל, N')),
               ('m', T('mass, kg', 'masse, kg', 'masa, kg', 'الكتلة، kg', 'massa, kg', 'מסה, kg')),
               ('g', T('9.81 m/s² in this course’s airplane examples', '9,81 m/s² dans les exemples d’avion de ce cours', '9,81 m/s² en los ejemplos de avión de este curso', '9.81 م/ث² في أمثلة الطائرات في هذا المقرر', '9,81 m/s² negli esempi di aereo di questo corso', '9.81 מ׳/ש² בדוגמאות המטוס של הקורס'))],
    'trade': [('wᵢ', T('weight of criterion i', 'poids du critère i', 'peso del criterio i', 'وزن المعيار i', 'peso del criterio i', 'משקל הקריטריון i')),
              ('sᵢ', T('score of that criterion', 'note de ce critère', 'puntuación de ese criterio', 'درجة ذلك المعيار', 'voto di quel criterio', 'ציון הקריטריון'))],
    'tropo-t': [('T', T('temperature, °C', 'température, °C', 'temperatura, °C', 'درجة الحرارة، °C', 'temperatura, °C', 'טמפרטורה, °C')),
                ('h', T('altitude, m', 'altitude, m', 'altitud, m', 'الارتفاع، m', 'quota, m', 'גובה, m'))],
    'tropo-p': [('p', T('pressure, kPa', 'pression, kPa', 'presión, kPa', 'الضغط، kPa', 'pressione, kPa', 'לחץ, kPa')),
                ('T', T('temperature from the NASA fit, °C', 'température de l’ajustement NASA, °C', 'temperatura del ajuste NASA, °C', 'درجة الحرارة من مطابقة ناسا، °C', 'temperatura dell’adattamento NASA, °C', 'טמפרטורה מהתאמת נאס״א, °C'))],
    'density': [('ρ', T('density, kg/m³', 'masse volumique, kg/m³', 'densidad, kg/m³', 'الكثافة، kg/m³', 'densità, kg/m³', 'צפיפות, kg/m³')),
                ('p', T('pressure, kPa', 'pression, kPa', 'presión, kPa', 'الضغط، kPa', 'pressione, kPa', 'לחץ, kPa'))],
    'mach': [('a', T('speed of sound, m/s', 'vitesse du son, m/s', 'velocidad del sonido, m/s', 'سرعة الصوت، m/s', 'velocità del suono, m/s', 'מהירות הקול, מ׳/ש')),
             ('γ', T('1.4 for air', '1,4 pour l’air', '1,4 para el aire', '1.4 للهواء', '1,4 per l’aria', '1.4 לאוויר')),
             ('R', T('287 J/(kg·K) for air', '287 J/(kg·K) pour l’air', '287 J/(kg·K) para el aire', '287 J/(kg·K) للهواء', '287 J/(kg·K) per l’aria', '287 J/(kg·K) לאוויר')),
             ('V', T('true airspeed, m/s', 'vitesse vraie, m/s', 'velocidad verdadera, m/s', 'السرعة الجوية الحقيقية، m/s', 'velocità vera, m/s', 'מהירות אוויר אמיתית, מ׳/ש')),
             ('M', T('Mach number', 'nombre de Mach', 'número de Mach', 'عدد ماخ', 'numero di Mach', 'מספר מאך'))],
    'lift': [('L', T('lift, N', 'portance, N', 'sustentación, N', 'الرفع، N', 'portanza, N', 'עילוי, N')),
             ('ρ', T('air density, kg/m³', 'masse volumique de l’air, kg/m³', 'densidad del aire, kg/m³', 'كثافة الهواء، kg/m³', 'densità dell’aria, kg/m³', 'צפיפות האוויר, kg/m³')),
             ('V', T('true airspeed, m/s', 'vitesse vraie, m/s', 'velocidad verdadera, m/s', 'السرعة الجوية الحقيقية، m/s', 'velocità vera, m/s', 'מהירות אוויר אמיתית, מ׳/ש')),
             ('S', T('wing area, m²', 'surface alaire, m²', 'área alar, m²', 'مساحة الجناح، m²', 'area alare, m²', 'שטח כנף, מ²')),
             ('C_L', T('lift coefficient', 'coefficient de portance', 'coeficiente de sustentación', 'معامل الرفع', 'coefficiente di portanza', 'מקדם עילוי'))],
    'drag': [('D', T('drag, N', 'traînée, N', 'resistencia, N', 'السحب، N', 'resistenza, N', 'גרר, N')),
             ('C_D', T('drag coefficient', 'coefficient de traînée', 'coeficiente de resistencia', 'معامل السحب', 'coefficiente di resistenza', 'מקדם גרר'))],
    'bernoulli': [('p', T('static pressure, Pa', 'pression statique, Pa', 'presión estática, Pa', 'الضغط الساكن، Pa', 'pressione statica, Pa', 'לחץ סטטי, Pa')),
                  ('ρ', T('density, kg/m³', 'masse volumique, kg/m³', 'densidad, kg/m³', 'الكثافة، kg/m³', 'densità, kg/m³', 'צפיפות, kg/m³')),
                  ('V', T('speed along the streamline, m/s', 'vitesse le long de la ligne de courant, m/s', 'velocidad a lo largo de la línea de corriente, m/s', 'السرعة على خط الانسياب، m/s', 'velocità lungo la linea di corrente, m/s', 'מהירות לאורך קו הזרם, מ׳/ש'))],
    'reynolds': [('Re', T('Reynolds number', 'nombre de Reynolds', 'número de Reynolds', 'عدد رينولدز', 'numero di Reynolds', 'מספר ריינולדס')),
                 ('c', T('chord, m', 'corde, m', 'cuerda, m', 'الوتر، m', 'corda, m', 'מיתר, מ')),
                 ('μ', T('viscosity, kg/(m·s)', 'viscosité, kg/(m·s)', 'viscosidad, kg/(m·s)', 'اللزوجة، kg/(m·s)', 'viscosità, kg/(m·s)', 'צמיגות, kg/(m·s)'))],
    'thin': [('c_l', T('section lift coefficient', 'coefficient de portance du profil', 'coeficiente de sustentación del perfil', 'معامل رفع المقطع', 'coefficiente di portanza del profilo', 'מקדם עילוי של החתך')),
             ('α', T('angle of attack, radians', 'incidence, radians', 'ángulo de ataque, radianes', 'زاوية الهجوم، راديان', 'angolo di incidenza, radianti', 'זווית התקפה, רדיאנים'))],
    'finite': [('a', T('wing lift slope, per radian', 'pente de portance de l’aile, par radian', 'pendiente de sustentación del ala, por radián', 'ميل رفع الجناح، لكل راديان', 'pendenza di portanza dell’ala, per radiante', 'שיפוע עילוי הכנף, לרדיאן')),
               ('a₀', T('airfoil lift slope, 2π per radian here', 'pente du profil, 2π par radian ici', 'pendiente del perfil, 2π por radián aquí', 'ميل المقطع، 2π لكل راديان هنا', 'pendenza del profilo, 2π per radiante qui', 'שיפוע הפרופיל, 2π לרדיאן כאן')),
               ('e', T('Oswald efficiency factor', 'facteur d’Oswald', 'factor de eficiencia de Oswald', 'عامل كفاءة أوزوالد', 'fattore di efficienza di Oswald', 'מקדם היעילות של אוסוולד')),
               ('AR', T('aspect ratio b²/S', 'allongement b²/S', 'alargamiento b²/S', 'نسبة الباعية b²/S', 'allungamento b²/S', 'מנת ממדים b²/S')),
               ('b', T('span, m', 'envergure, m', 'envergadura, m', 'الامتداد، m', 'apertura, m', 'מוטה, מ'))],
    'polar': [('C_D0', T('parasite drag coefficient', 'coefficient de traînée parasite', 'coeficiente de resistencia parásita', 'معامل السحب الطفيلي', 'coefficiente di resistenza parassita', 'מקדם גרר טפילי')),
              ('C_L', T('lift coefficient', 'coefficient de portance', 'coeficiente de sustentación', 'معامل الرفع', 'coefficiente di portanza', 'מקדם עילוי'))],
    'ldmax': [('K', T('1/(π e AR)', '1/(π e AR)', '1/(π e AR)', '1/(π e AR)', '1/(π e AR)', '1/(π e AR)')),
              ('C_L*', T('lift coefficient at best L/D', 'coefficient de portance à la meilleure finesse', 'coeficiente de sustentación en la mejor L/D', 'معامل الرفع عند أفضل L/D', 'coefficiente di portanza alla migliore L/D', 'מקדם עילוי ביחס L/D הטוב ביותר'))],
    'glide': [('γ', T('glide angle', 'angle de plané', 'ángulo de planeo', 'زاوية الانزلاق', 'angolo di planata', 'זווית דאייה')),
              ('L/D', T('lift-to-drag ratio', 'finesse', 'relación sustentación-resistencia', 'نسبة الرفع إلى السحب', 'efficienza', 'יחס עילוי לגרר'))],
    'power': [('P_R', T('power required, W', 'puissance nécessaire, W', 'potencia necesaria, W', 'القدرة اللازمة، W', 'potenza necessaria, W', 'הספק נדרש, W')),
              ('D', T('drag, N', 'traînée, N', 'resistencia, N', 'السحب، N', 'resistenza, N', 'גרר, N')),
              ('V', T('true airspeed, m/s', 'vitesse vraie, m/s', 'velocidad verdadera, m/s', 'السرعة الجوية الحقيقية، m/s', 'velocità vera, m/s', 'מהירות אוויר אמיתית, מ׳/ש'))],
    'climb': [('RC', T('rate of climb, m/s', 'taux de montée, m/s', 'régimen de ascenso, m/s', 'معدل الصعود، m/s', 'rateo di salita, m/s', 'קצב טיפוס, מ׳/ש')),
              ('P_A', T('power available, W', 'puissance disponible, W', 'potencia disponible, W', 'القدرة المتاحة، W', 'potenza disponibile, W', 'הספק זמין, W')),
              ('P_R', T('power required, W', 'puissance nécessaire, W', 'potencia necesaria, W', 'القدرة اللازمة، W', 'potenza necessaria, W', 'הספק נדרש, W')),
              ('W', T('weight, N', 'poids, N', 'peso, N', 'الوزن، N', 'peso, N', 'משקל, N'))],
    'breguet': [('R', T('range, m in the calculation', 'distance, m dans le calcul', 'alcance, m en el cálculo', 'المدى، m في الحساب', 'autonomia, m nel calcolo', 'טווח, מ׳ בחישוב')),
                ('V', T('cruise speed, m/s', 'vitesse de croisière, m/s', 'velocidad de crucero, m/s', 'سرعة الطيران المستوي، m/s', 'velocità di crociera, m/s', 'מהירות שיוט, מ׳/ש')),
                ('c', T('thrust-specific fuel consumption, 1/s', 'consommation spécifique de poussée, 1/s', 'consumo específico de empuje, 1/s', 'الاستهلاك النوعي للدفع، 1/s', 'consumo specifico di spinta, 1/s', 'צריכת דלק סגולית לדחף, 1/ש')),
                ('W_i', T('weight at the start', 'poids au départ', 'peso al inicio', 'الوزن في البداية', 'peso all’inizio', 'משקל בהתחלה')),
                ('W_f', T('weight at the end', 'poids à l’arrivée', 'peso al final', 'الوزن في النهاية', 'peso alla fine', 'משקל בסוף'))],
    'sm': [('SM', T('static margin', 'marge statique', 'margen estático', 'الهامش الساكن', 'margine statico', 'שוליים סטטיים')),
           ('x_np', T('neutral point', 'point neutre', 'punto neutro', 'النقطة الحيادية', 'punto neutro', 'נקודה נייטרלית')),
           ('x_cg', T('center of gravity', 'centre de gravité', 'centro de gravedad', 'مركز الثقل', 'baricentro', 'מרכז כובד')),
           ('c̄', T('mean chord', 'corde moyenne', 'cuerda media', 'الوتر المتوسط', 'corda media', 'מיתר ממוצע'))],
    'cg': [('mᵢ', T('mass of part i', 'masse de la partie i', 'masa de la parte i', 'كتلة الجزء i', 'massa della parte i', 'מסת חלק i')),
           ('xᵢ', T('position of that part', 'position de cette partie', 'posición de esa parte', 'موضع ذلك الجزء', 'posizione di quella parte', 'מיקום החלק'))],
    'pitch': [('C_m', T('pitching-moment coefficient', 'coefficient de moment de tangage', 'coeficiente de momento de cabeceo', 'معامل عزم الانحدار', 'coefficiente di momento di beccheggio', 'מקדם מומנט עלרוד')),
              ('α', T('angle of attack', 'incidence', 'ángulo de ataque', 'زاوية الهجوم', 'incidenza', 'זווית התקפה'))],
    'jet': [('F', T('thrust, N', 'poussée, N', 'empuje, N', 'الدفع، N', 'spinta, N', 'דחף, N')),
            ('ṁ', T('mass flow of air, kg/s', 'débit massique d’air, kg/s', 'caudal másico de aire, kg/s', 'تدفق كتلة الهواء، kg/s', 'portata massica d’aria, kg/s', 'ספיקת מסת אוויר, kg/s')),
            ('v_e', T('exhaust speed, m/s', 'vitesse d’éjection, m/s', 'velocidad de escape, m/s', 'سرعة العادم، m/s', 'velocità di scarico, m/s', 'מהירות פליטה, מ׳/ש')),
            ('v_0', T('flight speed, m/s', 'vitesse de vol, m/s', 'velocidad de vuelo, m/s', 'سرعة الطيران، m/s', 'velocità di volo, m/s', 'מהירות טיסה, מ׳/ש'))],
    'etap': [('η_p', T('propulsive efficiency', 'rendement propulsif', 'eficiencia propulsiva', 'كفاءة الدفع', 'rendimento propulsivo', 'נצילות הנעה'))],
    'isp': [('I_sp', T('specific impulse, s', 'impulsion spécifique, s', 'impulso específico, s', 'الدفع النوعي، s', 'impulso specifico, s', 'מתקף סגולי, ש')),
            ('ṁ_f', T('fuel mass flow, kg/s', 'débit massique de carburant, kg/s', 'caudal másico de combustible, kg/s', 'تدفق كتلة الوقود، kg/s', 'portata massica di combustibile, kg/s', 'ספיקת מסת דלק, kg/s')),
            ('g₀', T('9.80665 m/s²', '9,80665 m/s²', '9,80665 m/s²', '9.80665 م/ث²', '9,80665 m/s²', '9.80665 מ׳/ש²'))],
    'rocket': [('Δv', T('change in speed, m/s', 'gain de vitesse, m/s', 'cambio de velocidad, m/s', 'تغير السرعة، m/s', 'cambio di velocità, m/s', 'שינוי מהירות, מ׳/ש')),
               ('m₀', T('mass at ignition', 'masse à l’allumage', 'masa al encendido', 'الكتلة عند الإشعال', 'massa all’accensione', 'מסה בהצתה')),
               ('m_f', T('mass after the burn', 'masse après la combustion', 'masa después del encendido', 'الكتلة بعد الاحتراق', 'massa dopo l’accensione', 'מסה אחרי השריפה'))],
    'rthrust': [('p_e', T('pressure at the nozzle exit', 'pression à la sortie de la tuyère', 'presión a la salida de la tobera', 'الضغط عند مخرج الفوهة', 'pressione all’uscita dell’ugello', 'לחץ ביציאת הנחיר')),
                ('p_a', T('outside air pressure', 'pression de l’air extérieur', 'presión del aire exterior', 'ضغط الهواء الخارجي', 'pressione dell’aria esterna', 'לחץ האוויר בחוץ')),
                ('A_e', T('nozzle exit area', 'aire de sortie de la tuyère', 'área de salida de la tobera', 'مساحة مخرج الفوهة', 'area di uscita dell’ugello', 'שטח יציאת הנחיר'))],
    'massratio': [('m₀/m_f', T('mass ratio', 'rapport de masse', 'cociente de masas', 'نسبة الكتلة', 'rapporto di massa', 'יחס מסות'))],
    'vorbit': [('v', T('circular speed, m/s', 'vitesse circulaire, m/s', 'velocidad circular, m/s', 'السرعة الدائرية، m/s', 'velocità circolare, m/s', 'מהירות מעגלית, מ׳/ש')),
               ('μ', T('Earth’s GM, 3.986 × 10¹⁴ m³/s²', 'GM de la Terre, 3,986 × 10¹⁴ m³/s²', 'GM de la Tierra, 3,986 × 10¹⁴ m³/s²', 'GM للأرض، 3.986 × 10¹⁴ m³/s²', 'GM della Terra, 3,986 × 10¹⁴ m³/s²', 'GM של הארץ, 3.986 × 10¹⁴ m³/s²')),
               ('r', T('radius from Earth’s center, m', 'rayon depuis le centre de la Terre, m', 'radio desde el centro de la Tierra, m', 'نصف القطر من مركز الأرض، m', 'raggio dal centro della Terra, m', 'רדיוס ממרכז הארץ, מ'))],
    'period': [('T', T('orbital period, s', 'période orbitale, s', 'período orbital, s', 'الدور المداري، s', 'periodo orbitale, s', 'זמן מחזור, ש')),
               ('a', T('semi-major axis, m', 'demi-grand axe, m', 'semieje mayor, m', 'نصف المحور الأكبر، m', 'semiasse maggiore, m', 'חצי הציר הגדול, מ'))],
    'visviva': [('a', T('semi-major axis, m', 'demi-grand axe, m', 'semieje mayor, m', 'نصف المحور الأكبر، m', 'semiasse maggiore, m', 'חצי הציר הגדול, מ')),
                ('r', T('radius at the point, m', 'rayon au point considéré, m', 'radio en el punto, m', 'نصف القطر عند النقطة، m', 'raggio nel punto, m', 'רדיוס בנקודה, מ'))],
    'hohmann': [('r₁', T('inner orbit radius', 'rayon de l’orbite intérieure', 'radio de la órbita interior', 'نصف قطر المدار الداخلي', 'raggio dell’orbita interna', 'רדיוס המסלול הפנימי')),
                ('r₂', T('outer orbit radius', 'rayon de l’orbite extérieure', 'radio de la órbita exterior', 'نصف قطر المدار الخارجي', 'raggio dell’orbita esterna', 'רדיוס המסלול החיצוני')),
                ('Δv₁', T('first burn, m/s', 'première poussée, m/s', 'primer encendido, m/s', 'الدفعة الأولى، m/s', 'prima accensione, m/s', 'ההפעלה הראשונה, מ׳/ש'))],
    'co2': [('m_CO₂', T('mass of carbon dioxide', 'masse de dioxyde de carbone', 'masa de dióxido de carbono', 'كتلة ثاني أكسيد الكربون', 'massa di diossido di carbonio', 'מסת פחמן דו-חמצני')),
            ('m_fuel', T('mass of jet fuel burned', 'masse de kérosène brûlé', 'masa de queroseno quemado', 'كتلة وقود الطائرات المحروق', 'massa di cherosene bruciato', 'מסת דלק סילוני שנשרף'))],
    'fuel': [('fuel', T('fuel burned on the trip', 'carburant brûlé pour le trajet', 'combustible quemado en el viaje', 'الوقود المحترق في الرحلة', 'combustibile bruciato nel viaggio', 'דלק שנשרף בנסיעה')),
             ('L/D', T('lift-to-drag ratio', 'finesse', 'relación sustentación-resistencia', 'نسبة الرفع إلى السحب', 'efficienza', 'יחס עילוי לגרר'))],
    'stall': [('V_s', T('stall speed, true airspeed', 'vitesse de décrochage, vitesse vraie', 'velocidad de pérdida, velocidad verdadera', 'سرعة الانهيار، سرعة جوية حقيقية', 'velocità di stallo, velocità vera', 'מהירות הזדקרות, מהירות אוויר אמיתית')),
              ('C_L,max', T('maximum lift coefficient', 'coefficient de portance maximal', 'coeficiente máximo de sustentación', 'أقصى معامل رفع', 'coefficiente massimo di portanza', 'מקדם עילוי מרבי'))],
}


def esc(s):
    return html.escape(s, quote=True)


def formula_captions(text):
    out = []
    for inner in re.findall(r'<figcaption>(.*?)</figcaption>', text):
        if 'crs-film' in inner or inner.startswith('<p>'):
            continue
        inner = re.sub(r'^<a href="[^"]*">', '', inner)
        if inner.endswith('</a>'):
            inner = inner[:-4]
        out.append(inner)
    return out



EXTRA_IDS = ['tsfc', 'areamach']
EXTRA_TITLES = {
    'tsfc': T('Thrust-specific fuel consumption', 'Consommation spécifique de carburant (TSFC)', 'Consumo específico de combustible (TSFC)', 'الاستهلاك النوعي للوقود للدفع (TSFC)', 'Consumo specifico di combustibile (TSFC)', 'צריכת דלק סגולית לדחף (TSFC)'),
    'areamach': T('Area-Mach relation', 'Relation aire-Mach', 'Relación área-Mach', 'علاقة المساحة وعدد ماخ', 'Relazione area-Mach', 'יחס שטח–מאך'),
}
EQ['tsfc'] = 'TSFC = ṁ_f / F'
EQ['areamach'] = 'A / A* = {[(γ+1)/2]^[−(γ+1)/(2(γ−1))]} / M × [1 + M²(γ−1)/2]^[(γ+1)/(2(γ−1))]'
EX['tsfc'] = ('6.2', ['1.2/70,000 kg/(N·s).'], '17.14 mg/(N·s)')
EX['areamach'] = ('3.2', ['Area–Mach relation with γ = 1.4, at Mach 2.'], 'A/A* = 1.6875')
MEAN['tsfc'] = T(
    'TSFC is the fuel mass flow needed for each unit of thrust. A lower TSFC means the engine burns less fuel for the same thrust. NASA Glenn writes this as TSFC = ṁ_f / F.',
    'Le TSFC est le débit massique de carburant nécessaire pour chaque unité de poussée. Un TSFC plus bas signifie que le moteur brûle moins de carburant pour la même poussée. La NASA Glenn l’écrit TSFC = ṁ_f / F.',
    'El TSFC es el flujo másico de combustible necesario por cada unidad de empuje. Un TSFC menor significa que el motor quema menos combustible para el mismo empuje. NASA Glenn lo escribe TSFC = ṁ_f / F.',
    'الاستهلاك النوعي TSFC هو تدفق كتلة الوقود اللازم لكل وحدة دفع. كلما انخفض TSFC احترق وقود أقل لنفس الدفع. تكتبه ناسا غلين: TSFC = ṁ_f / F.',
    'Il TSFC è la portata in massa di combustibile necessaria per ogni unità di spinta. Un TSFC più basso significa che il motore brucia meno combustibile a parità di spinta. NASA Glenn lo scrive TSFC = ṁ_f / F.',
    'TSFC הוא ספיקת המסה של הדלק הנדרשת לכל יחידת דחף. TSFC נמוך יותר פירושו שהמנוע שורף פחות דלק לאותו דחף. בנאס״א גלן נכתב TSFC = ṁ_f / F.',
)
MEAN['areamach'] = T(
    'For isentropic choked flow, the duct area divided by the throat area depends only on the Mach number and the ratio of specific heats. At the throat, M = 1 and A = A*. NASA Glenn gives this compressible area-ratio equation.',
    'Pour un écoulement isentropique étranglé, l’aire du conduit divisée par l’aire du col ne dépend que du nombre de Mach et du rapport des chaleurs spécifiques. Au col, M = 1 et A = A*. La NASA Glenn donne cette équation du rapport d’aires compressibles.',
    'En un flujo isentrópico ahogado, el área del conducto dividida por el área de la garganta depende solo del número de Mach y de la razón de calores específicos. En la garganta, M = 1 y A = A*. NASA Glenn da esta ecuación del cociente de áreas en flujo compresible.',
    'لتدفق أيزنتروبي مختنق، تعتمد مساحة المجرى مقسومة على مساحة الرقبة على عدد ماخ ونسبة السعات الحرارية فقط. عند الرقبة M = 1 و A = A*. تعطي ناسا غلين معادلة نسبة المساحة هذه للجريان القابل للانضغاط.',
    'Per un flusso isoentropico strozzato, l’area del condotto divisa per l’area della gola dipende solo dal numero di Mach e dal rapporto dei calori specifici. Alla gola, M = 1 e A = A*. NASA Glenn dà questa equazione del rapporto d’area in flusso comprimibile.',
    'בזרימה איזנטרופית חנוקה, שטח הצינור חלקי שטח הצוואר תלוי רק במספר מאך וביחס קיבולי החום. בצוואר, M = 1 ו-A = A*. נאס״א גלן נותנת את משוואת יחס השטח הדחיס הזה.',
)
SYMS['tsfc'] = [
    ('TSFC', T('thrust-specific fuel consumption, kg/(N·s) in this calculation', 'consommation spécifique de carburant, kg/(N·s) dans ce calcul', 'consumo específico de combustible, kg/(N·s) en este cálculo', 'الاستهلاك النوعي للوقود للدفع، kg/(N·s) في هذا الحساب', 'consumo specifico di combustibile, kg/(N·s) in questo calcolo', 'צריכת דלק סגולית לדחף, kg/(N·s) בחישוב זה')),
    ('ṁ_f', T('fuel mass flow, kg/s', 'débit massique de carburant, kg/s', 'flujo másico de combustible, kg/s', 'تدفق كتلة الوقود، kg/s', 'portata in massa di combustibile, kg/s', 'ספיקת מסת דלק, kg/s')),
    ('F', T('thrust, N', 'poussée, N', 'empuje, N', 'الدفع، N', 'spinta, N', 'דחף, N')),
]
SYMS['areamach'] = [
    ('A', T('cross-section area at a station, m²', 'aire de section en une station, m²', 'área de la sección en una estación, m²', 'مساحة المقطع عند محطة، m²', 'area della sezione in una stazione, m²', 'שטח חתך בתחנה, m²')),
    ('A*', T('sonic throat area, m²', 'aire du col sonique, m²', 'área de la garganta sónica, m²', 'مساحة الرقبة الصوتية، m²', 'area della gola sonica, m²', 'שטח צוואר קולי, m²')),
    ('M', T('Mach number', 'nombre de Mach', 'número de Mach', 'عدد ماخ', 'numero di Mach', 'מספר מאך')),
    ('γ', T('ratio of specific heats (1.4 for air in the example)', 'rapport des chaleurs spécifiques (1,4 pour l’air dans l’exemple)', 'razón de calores específicos (1,4 para el aire en el ejemplo)', 'نسبة السعات الحرارية (1.4 للهواء في المثال)', 'rapporto dei calori specifici (1,4 per l’aria nell’esempio)', 'יחס קיבולי חום (1.4 לאוויר בדוגמה)')),
]
SRC['tsfc'] = [NASA_SFC]
SRC['areamach'] = [NASA_ASTAR]


def unique_ids():
    seen = []
    for i in IDS:
        if i not in seen:
            seen.append(i)
    return seen


FH_CSS = """<style id="fh-css">
.fh{max-width:52rem;margin:0 auto;padding:.25rem 1.25rem 2.75rem}
.fh-back{margin:0 0 1rem}
.fh-back a,.fh-toc a{display:inline-flex;align-items:center;min-height:44px;padding:.35rem .9rem;border-radius:999px;color:#171717;font-weight:600;text-decoration:none;background:rgba(255,255,255,.45);border:1.5px solid rgba(255,255,255,.95);box-shadow:inset 0 1px 0 rgba(255,255,255,.95)}
.fh-back a:hover,.fh-toc a:hover,.fh-back a:focus-visible,.fh-toc a:focus-visible{background:#0a4f78;color:#fff}
.fh-toc{display:flex;flex-wrap:wrap;gap:.45rem;list-style:none;padding:0;margin:.4rem 0 1.2rem}
.fh-sec{background:#f1f1f1;color:#171717;border-radius:20px;padding:1rem 1.15rem 1.15rem;margin:1rem 0;scroll-margin-top:calc(var(--spn-h,140px) + .8rem)}
.fh-sec h2{margin:.1rem 0 .45rem;font-size:1.28rem;font-weight:800;color:#0a4f78}
html body.pranjay.edu-page main .fh-sec h2{color:#0a4f78 !important}
.fh-sec h3{margin:.85rem 0 .25rem;font-size:1rem;font-weight:800;color:#111}
.fh-sec p,.fh-sec li,.fh-sec dd{font-weight:400;color:#171717;line-height:1.5}
.fh-eq{direction:ltr;text-align:start;unicode-bidi:isolate;font-family:Georgia,"Times New Roman",serif;font-size:1.2rem;background:#fff;border-radius:12px;padding:.7rem .85rem;overflow-x:auto}
.fh-sec ol{direction:ltr;text-align:start;unicode-bidi:isolate}
.fh dt{font-weight:700;margin-top:.35rem}
.fh dd{margin:0 0 .2rem}
.fh-closer{width:min(100%,44rem);margin-inline:auto}
.fh a{color:#0a4f78}
</style>"""

FH_JS = """<script>
(function(){
  var a=document.getElementById('fh-back');
  if(!a) return;
  var raw='';
  try{ raw=new URLSearchParams(location.search).get('return')||''; }catch(e){ raw=''; }
  if(!raw||raw.length>180) return;
  if(/^[a-z][a-z0-9+.-]*:/i.test(raw)||raw.indexOf('//')>=0||raw.indexOf('\\\\')>=0||raw.indexOf('..')>=0) return;
  var path=raw.split('#')[0].split('?')[0];
  if(!/^[A-Za-z0-9_.\\/-]+\\.html$/.test(path)) return;
  a.setAttribute('href', raw);
})();
</script>"""


def section_html(lang, fid, title, closer):
    n, steps, ans = EX[fid]
    lis = ''.join(f'<li>{esc(s)}</li>' for s in steps)
    syms = ''.join(f'<dt dir="ltr">{esc(sym)}</dt><dd>{esc(text[lang])}</dd>' for sym, text in SYMS[fid])
    sources = SRC[fid]
    if sources:
        src = '<ul>' + ''.join(f'<li><a href="{esc(url)}" rel="noopener noreferrer">{esc(name)}</a></li>' for url, name in sources) + '</ul>'
    else:
        src = f'<p>{esc(COURSE_NOTE[lang])}</p>'
    cls = 'fh-sec fh-closer' if closer else 'fh-sec'
    return (
        f'<section class="{cls}" id="{fid}">'
        f'<h2>{title}</h2>'
        f'<p class="fh-eq" dir="ltr">{esc(EQ[fid])}</p>'
        f'<h3>{esc(UI["meaning"][lang])}</h3><p>{esc(MEAN[fid][lang])}</p>'
        f'<h3>{esc(UI["symbols"][lang])}</h3><dl>{syms}</dl>'
        f'<h3>{esc(UI["example"][lang])}</h3>'
        f'<p>{esc((UI["from410"] if fid in EXTRA_IDS else UI["from"])[lang].replace("{n}", n))}</p>'
        f'<ol>{lis}</ol>'
        f'<p><strong>{esc(UI["answer"][lang])}</strong> <span dir="ltr">{esc(ans)}</span></p>'
        f'<h3>{esc(UI["source"][lang])}</h3>{src}'
        f'</section>'
    )


def page_body(lang, titles):
    first = {}
    for fid, title in zip(IDS, titles):
        first.setdefault(fid, title)
    order = unique_ids()
    extra = [(fid, EXTRA_TITLES[fid][lang]) for fid in EXTRA_IDS]
    toc = ''.join(f'<li><a href="#{fid}">{title}</a></li>' for fid, title in list((i, first[i]) for i in order) + extra)
    all_ids = order + EXTRA_IDS
    titles_map = dict(first)
    titles_map.update({fid: title for fid, title in extra})
    blocks = ''.join(section_html(lang, fid, titles_map[fid], fid == all_ids[-1]) for fid in all_ids)
    # The default target is the course. The script replaces it only for a safe return.
    return (
        f'<div class="fh"><p class="fh-back"><a id="fh-back" href="{esc(COURSE)}#top">{esc(UI["back"][lang])}</a></p>'
        f'<p>{esc(UI["credit"][lang])}</p>'
        f'<h2>{esc(UI["contents"][lang])}</h2><ul class="fh-toc">{toc}</ul>'
        f'{blocks}</div>{FH_JS}'
    )


def build_page(lang):
    folder = ROOT if lang == 'en' else ROOT / lang
    learn = (folder / 'Learn.html').read_text(encoding='utf-8')
    course = (folder / COURSE).read_text(encoding='utf-8')
    titles = formula_captions(course)
    if len(titles) != len(IDS):
        raise SystemExit(f'{lang}: {len(titles)} captions, expected {len(IDS)}')
    og = re.search(r'og:image" content="([^"]+)"', course).group(1)
    og_alt = re.search(r'og:image:alt" content="([^"]*)"', course)
    old_title = re.search(r'<title>(.*?)</title>', learn).group(1)
    old_desc = re.search(r'name="description" content="(.*?)"', learn).group(1)
    old_h1 = re.search(r'<h1>(.*?)</h1>', learn).group(1)
    doc = learn.replace(old_title, UI['title'][lang]).replace(old_desc, UI['desc'][lang])
    doc = doc.replace('Learn.html', 'Formula_Help.html')
    doc = re.sub(r'(<meta property="og:image" content=").*?(")', rf'\1{og}\2', doc, count=1)
    doc = re.sub(r'(<meta name="twitter:image" content=").*?(")', rf'\1{og}\2', doc, count=1)
    if og_alt:
        doc = re.sub(r'(<meta property="og:image:alt" content=").*?(")', rf'\1{og_alt.group(1)}\2', doc, count=1)
    doc = doc.replace(f'<h1>{old_h1}</h1>', f'<h1>{esc(UI["h1"][lang])}</h1>', 1)
    doc = doc.replace(f'"name": "{old_h1}"', f'"name": "{UI["h1"][lang]}"')
    doc = doc.replace('"dateModified": "2026-11-13"', '"dateModified": "2026-11-29"')
    doc = re.sub(r'(<meta name="keywords" content=").*?(")', rf'\1{esc(UI["h1"][lang])}, AERO 101, lift, drag, Bernoulli\2', doc, count=1)
    shared = quote(UI['title'][lang], safe='')
    for enc in set(re.findall(r'(?:subject|body|text)=([^"&]+)', learn)):
        plain = unquote(enc)
        if plain.endswith('| Saving Planets') and 'STEM' in plain:
            doc = doc.replace(enc, shared)
    doc = re.sub(r'(<p class="lhv">).*?(</p>)', rf'\1{esc(UI["lead"][lang])}\2', doc, count=1)
    if '<style id="fh-css">' not in doc:
        doc = doc.replace('</head>', FH_CSS + '</head>', 1)
    i = doc.find('<div class="lw">')
    j = doc.find('</main>', i)
    if i < 0 or j < 0:
        raise SystemExit('shell missing main content ' + lang)
    doc = doc[:i] + page_body(lang, titles) + doc[j:]
    (folder / 'Formula_Help.html').write_text(doc, encoding='utf-8')
    return titles


def patch_course(lang):
    folder = ROOT if lang == 'en' else ROOT / lang
    path = folder / COURSE
    text = path.read_text(encoding='utf-8')
    n = {'i': 0}

    def repl(m):
        inner = m.group(1)
        if 'crs-film' in inner or inner.startswith('<p>') or 'Formula_Help.html' in inner:
            if 'Formula_Help.html' in inner:
                n['i'] += 1
            return m.group(0)
        fid = IDS[n['i']]
        n['i'] += 1
        href = f'Formula_Help.html?return={quote(COURSE + "#top")}#{fid}'
        return f'<figcaption><a href="{href}">{inner}</a></figcaption>'

    text = re.sub(r'<figcaption>(.*?)</figcaption>', repl, text, flags=re.S)
    if n['i'] != len(IDS):
        raise SystemExit(f'{lang} linked {n["i"]} captions')
    ret = quote(COURSE + '#top')

    def stick(m):
        href = m.group(1)
        fid = {'https://openstax.org/books/university-physics-volume-1/pages/14-6-bernoullis-equation': 'bernoulli',
               'https://www.grc.nasa.gov/www/k-12/airplane/lifteq.html': 'lift'}.get(href)
        if not fid:
            return m.group(0)
        new = f'Formula_Help.html?return={ret}#{fid}'
        label = esc(UI['stick'][fid][lang])
        tag = m.group(0)
        tag = re.sub(r'href="[^"]+"', f'href="{new}"', tag, count=1)
        tag = re.sub(r'aria-label="[^"]*"', f'aria-label="{label}"', tag, count=1)
        return tag

    text = re.sub(r'<a class="sp-stick-link" href="([^"]+)"[^>]*>.*?</a>', stick, text)
    if 'class="crs-fh"' not in text:
        link = (f'<p class="crs-fh"><a href="Formula_Help.html?return={ret}">{esc(UI["entry"][lang])}</a></p>')
        m = re.search(r'<p class="crs-need" id="glance">.*?</p>', text)
        if not m:
            raise SystemExit('glance missing ' + lang)
        text = text[:m.end()] + link + text[m.end():]
    path.write_text(text, encoding='utf-8')


def patch_sitemaps():
    for name in ['sitemap-en.xml', 'sitemap-fr.xml', 'sitemap-es.xml', 'sitemap-ar.xml', 'sitemap-it.xml', 'sitemap-he.xml']:
        path = ROOT / name
        lines = path.read_text(encoding='utf-8').splitlines()
        if any('Formula_Help.html' in line and 'Play_and_Learn' not in line for line in lines):
            continue
        out = []
        for line in lines:
            out.append(line)
            if '<loc>' in line and 'Learn.html' in line and 'Play_and_Learn' not in line:
                out.append(line.replace('Learn.html', 'Formula_Help.html').replace('2026-11-18', '2026-11-29'))
        path.write_text('\n'.join(out) + '\n', encoding='utf-8')


def main():
    for lang in LANGS:
        build_page(lang)
        patch_course(lang)
    patch_sitemaps()
    # Guard the Bernoulli example.
    en = (ROOT / 'Formula_Help.html').read_text(encoding='utf-8')
    block = en[en.find('id="bernoulli"'):en.find('id="reynolds"')]
    if '1,855 Pa' not in block or '101.29' in block:
        raise SystemExit('Bernoulli example drifted')
    if en.count('id="fh-back"') != 1 or 'URLSearchParams' not in en:
        raise SystemExit('return link missing')
    print('formula help pages written')


if __name__ == '__main__':
    main()
