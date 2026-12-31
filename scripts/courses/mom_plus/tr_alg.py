"""Mechanics of Materials translation pass (Dec 17 2026): "Algebra you need" lines that mix words with formulas.
Each English line becomes a tuple, as in Statics: plain strings are formulas (kept left to right), T(...) parts are words in six languages."""
from .common import T

ALG = {
'ε = δ/L,  γ = change in angle (rad)': ('ε = δ/L,  γ =', T('change in angle (rad)', 'variation d’angle (rad)', 'cambio de ángulo (rad)', 'تغيّر الزاوية (rad)', 'variazione d’angolo (rad)', 'שינוי בזווית (rad)')),
'Fully restrained: σ = −EαΔT': (T('Fully restrained:', 'Totalement bloqué :', 'Totalmente restringido:', 'مقيّد كليًا:', 'Completamente vincolato:', 'מרוסן לחלוטין:'), 'σ = −EαΔT'),
'Fixed–fixed bar, load P at a from the left: R_L = P(L − a)/L,  R_R = Pa/L': (
 T('Fixed–fixed bar, load P at a from the left:', 'Barre encastrée aux deux bouts, charge P à a de la gauche :', 'Barra empotrada en ambos extremos, carga P a una distancia a desde la izquierda:',
   'قضيب مثبّت الطرفين، حمل P على بُعد a من اليسار:', 'Barra incastrata agli estremi, carico P a distanza a da sinistra:', 'מוט מרותק בשני קצותיו, עומס P במרחק a משמאל:'),
 'R_L = P(L − a)/L,  R_R = Pa/L'),
'k = AE/L (axial stiffness)': ('k = AE/L', T('(axial stiffness)', '(rigidité axiale)', '(rigidez axial)', '(الصلابة المحورية)', '(rigidezza assiale)', '(קשיחות צירית)')),
'Solid: J = πd⁴/32,  τ_max = 16T/(πd³)': (T('Solid:', 'Plein :', 'Macizo:', 'مصمت:', 'Pieno:', 'מלא:'), 'J = πd⁴/32,  τ_max = 16T/(πd³)'),
'Hollow: J = π(d_o⁴ − d_i⁴)/32': (T('Hollow:', 'Creux :', 'Hueco:', 'مجوّف:', 'Cavo:', 'חלול:'), 'J = π(d_o⁴ − d_i⁴)/32'),
'P = Tω,  ω = 2πn/60 (n in rpm)': ('P = Tω,  ω = 2πn/60', T('(n in rpm)', '(n en tr/min)', '(n en rpm)', '(n بوحدة rpm)', '(n in giri/min)', '(n בסל"ד)')),
'Rectangle: I = bh³/12,  S = bh²/6': (T('Rectangle:', 'Rectangle :', 'Rectángulo:', 'المستطيل:', 'Rettangolo:', 'מלבן:'), 'I = bh³/12,  S = bh²/6'),
'Simply supported, uniform w: M_max = wL²/8,  V_max = wL/2': (
 T('Simply supported, uniform w:', 'Sur deux appuis, w uniforme :', 'Simplemente apoyada, w uniforme:', 'بسيطة الارتكاز، w منتظم:', 'Appoggiata, w uniforme:', 'פשוטה בתמיכה, w אחיד:'), 'M_max = wL²/8,  V_max = wL/2'),
'Simply supported, center load P: M_max = PL/4': (
 T('Simply supported, center load P:', 'Sur deux appuis, charge P centrée :', 'Simplemente apoyada, carga central P:', 'بسيطة الارتكاز، حمل P في المنتصف:', 'Appoggiata, carico P in mezzeria:', 'פשוטה בתמיכה, עומס P במרכז:'), 'M_max = PL/4'),
'Rectangle: τ_max = 3V/(2A)': (T('Rectangle:', 'Rectangle :', 'Rectángulo:', 'المستطيل:', 'Rettangolo:', 'מלבן:'), 'τ_max = 3V/(2A)'),
'Solid circle: τ_max = 4V/(3A)': (T('Solid circle:', 'Cercle plein :', 'Círculo macizo:', 'الدائرة المصمتة:', 'Cerchio pieno:', 'עיגול מלא:'), 'τ_max = 4V/(3A)'),
'Cylinder: σ_h = pr/t,  σ_a = pr/(2t)': (T('Cylinder:', 'Cylindre :', 'Cilindro:', 'الأسطوانة:', 'Cilindro:', 'גליל:'), 'σ_h = pr/t,  σ_a = pr/(2t)'),
'Sphere: σ = pr/(2t)': (T('Sphere:', 'Sphère :', 'Esfera:', 'الكرة:', 'Sfera:', 'כדור:'), 'σ = pr/(2t)'),
'Wall needed: t = pr/σ_allow (cylinder)': (
 T('Wall needed:', 'Paroi nécessaire :', 'Pared necesaria:', 'الجدار اللازم:', 'Parete necessaria:', 'הדופן הנדרשת:'), 't = pr/σ_allow',
 T('(cylinder)', '(cylindre)', '(cilindro)', '(أسطوانة)', '(cilindro)', '(גליל)')),
'Eccentric load: σ = −P/A ± Pe c/I': (T('Eccentric load:', 'Charge excentrée :', 'Carga excéntrica:', 'حمل لامركزي:', 'Carico eccentrico:', 'עומס אקסצנטרי:'), 'σ = −P/A ± Pe c/I'),
'No tension in a rectangle: e ≤ h/6': (T('No tension in a rectangle:', 'Aucune traction dans un rectangle :', 'Sin tracción en un rectángulo:', 'لا شد في المستطيل:', 'Nessuna trazione in un rettangolo:', 'ללא מתיחה במלבן:'), 'e ≤ h/6'),
'Cantilever, tip load: δ = PL³/(3EI),  θ = PL²/(2EI)': (
 T('Cantilever, tip load:', 'Console, charge en bout :', 'Voladizo, carga en el extremo:', 'كابولي، حمل عند الطرف:', 'Mensola, carico in punta:', 'זיז, עומס בקצה:'), 'δ = PL³/(3EI),  θ = PL²/(2EI)'),
'Cantilever, uniform load: δ = wL⁴/(8EI)': (
 T('Cantilever, uniform load:', 'Console, charge uniforme :', 'Voladizo, carga uniforme:', 'كابولي، حمل منتظم:', 'Mensola, carico uniforme:', 'זיז, עומס אחיד:'), 'δ = wL⁴/(8EI)'),
'Simply supported, center load: δ = PL³/(48EI)': (
 T('Simply supported, center load:', 'Sur deux appuis, charge centrée :', 'Simplemente apoyada, carga central:', 'بسيطة الارتكاز، حمل في المنتصف:', 'Appoggiata, carico in mezzeria:', 'פשוטה בתמיכה, עומס במרכז:'), 'δ = PL³/(48EI)'),
'Simply supported, uniform load: δ = 5wL⁴/(384EI)': (
 T('Simply supported, uniform load:', 'Sur deux appuis, charge uniforme :', 'Simplemente apoyada, carga uniforme:', 'بسيطة الارتكاز، حمل منتظم:', 'Appoggiata, carico uniforme:', 'פשוטה בתמיכה, עומס אחיד:'), 'δ = 5wL⁴/(384EI)'),
'K: 1 (pin–pin), 2 (fixed–free), 0.7 (fixed–pin), 0.5 (fixed–fixed)': (
 'K:', T('1 (pin–pin), 2 (fixed–free), 0.7 (fixed–pin), 0.5 (fixed–fixed)', '1 (articulé–articulé), 2 (encastré–libre), 0,7 (encastré–articulé), 0,5 (encastré–encastré)',
         '1 (articulada–articulada), 2 (empotrada–libre), 0,7 (empotrada–articulada), 0,5 (empotrada–empotrada)',
         '1 (مفصلي–مفصلي)، 2 (مثبّت–حر)، 0.7 (مثبّت–مفصلي)، 0.5 (مثبّت–مثبّت)',
         '1 (cerniera–cerniera), 2 (incastro–libero), 0,7 (incastro–cerniera), 0,5 (incastro–incastro)',
         '1 (ציר–ציר), 2 (מרותק–חופשי), 0.7 (מרותק–ציר), 0.5 (מרותק–מרותק)')),
'Solid circle: I = πd⁴/64,  r = d/4': (T('Solid circle:', 'Cercle plein :', 'Círculo macizo:', 'الدائرة المصمتة:', 'Cerchio pieno:', 'עיגול מלא:'), 'I = πd⁴/64,  r = d/4'),
}
