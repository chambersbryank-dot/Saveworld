"""Dynamics translation pass (Dec 20 2026): "Algebra you need" lines that mix words with formulas.
Each English line becomes a tuple, as in Statics, Mechanics of Materials and Circuits: plain strings are formulas (kept left to right),
T(...) parts are words in six languages. Lines that are only formulas (v = v₀ + at, 1 rpm = 2π/60 rad/s …) stay as they are."""
from .common import T

ALG = {
'v = ωr (circle)': ('v = ωr', T('(circle)', '(cercle)', '(círculo)', '(دائرة)', '(cerchio)', '(מעגל)')),
'F_f = μ_k N (sliding)': ('F_f = μ_k N', T('(sliding)', '(glissement)', '(deslizamiento)', '(انزلاق)', '(strisciamento)', '(החלקה)')),
'Incline: mg sin θ along, mg cos θ across': (
    T('Incline:', 'Plan incliné :', 'Plano inclinado:', 'السطح المائل:', 'Piano inclinato:', 'מישור משופע:'), 'mg sin θ',
    T('along,', 'le long du plan,', 'a lo largo,', 'على امتداده،', 'lungo il piano,', 'לאורכו,'), 'mg cos θ',
    T('across', 'perpendiculairement', 'perpendicular', 'عموديًا عليه', 'perpendicolare', 'בניצב לו')),
'Rolling: v_G = ωR, a_G = αR': (T('Rolling:', 'Roulement :', 'Rodadura:', 'التدحرج:', 'Rotolamento:', 'גלגול:'), 'v_G = ωR, a_G = αR'),
'I = mk² (radius of gyration k)': ('I = mk²', T('(radius of gyration k)', '(rayon de giration k)', '(radio de giro k)', '(نصف قطر التدويم k)',
                                              '(raggio d’inerzia k)', '(רדיוס הסבסוב k)')),
'Rod about its center: mL²/12; about an end: mL²/3': (
    T('Rod about its center:', 'Tige autour de son centre :', 'Barra respecto a su centro:', 'قضيب حول مركزه:', 'Asta attorno al centro:', 'מוט סביב מרכזו:'), 'mL²/12;',
    T('about an end:', 'autour d’une extrémité :', 'respecto a un extremo:', 'حول أحد طرفيه:', 'attorno a un estremo:', 'סביב קצה:'), 'mL²/3'),
'Disk: ½mR²; hoop: mR²; sphere: ⅖mR²': (
    T('Disk:', 'Disque :', 'Disco:', 'قرص:', 'Disco:', 'דיסקה:'), '½mR²;',
    T('hoop:', 'anneau :', 'aro:', 'حلقة:', 'anello:', 'חישוק:'), 'mR²;',
    T('sphere:', 'sphère :', 'esfera:', 'كرة:', 'sfera:', 'כדור:'), '⅖mR²'),
'Rolling: T = ½(m + I_G/R²)v_G²': (T('Rolling:', 'Roulement :', 'Rodadura:', 'التدحرج:', 'Rotolamento:', 'גלגול:'), 'T = ½(m + I_G/R²)v_G²'),
'U = Mθ (constant couple)': ('U = Mθ', T('(constant couple)', '(couple constant)', '(par constante)', '(مزدوجة ثابتة)', '(coppia costante)', '(צמד כוחות קבוע)')),
'Peak magnification ≈ 1/(2ζ)': (T('Peak magnification ≈', 'Amplification maximale ≈', 'Amplificación máxima ≈', 'أقصى تضخيم ≈', 'Amplificazione massima ≈',
                                    'הגברה מרבית ≈'), '1/(2ζ)'),
}
