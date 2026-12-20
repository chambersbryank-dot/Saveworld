"""Circuits translation pass (Dec 20 2026): "Algebra you need" lines that mix words with formulas.
Each English line becomes a tuple, as in Statics and Mechanics of Materials: plain strings are formulas (kept left to right),
T(...) parts are words in six languages."""
from .common import T

ALG = {
'i = dq/dt  (q = it for a steady current)': ('i = dq/dt  (q = it', T('for a steady current)', 'pour un courant constant)', 'para una corriente constante)',
                                              'لتيار ثابت)', 'per una corrente costante)', 'לזרם קבוע)')),
'Series: R_eq = R₁ + R₂ + …': (T('Series:', 'Série :', 'Serie:', 'التوالي:', 'Serie:', 'טור:'), 'R_eq = R₁ + R₂ + …'),
'Parallel: 1/R_eq = 1/R₁ + 1/R₂ + …': (T('Parallel:', 'Parallèle :', 'Paralelo:', 'التوازي:', 'Parallelo:', 'מקביל:'), '1/R_eq = 1/R₁ + 1/R₂ + …'),
'Two in parallel: R₁R₂/(R₁ + R₂)': (T('Two in parallel:', 'Deux en parallèle :', 'Dos en paralelo:', 'اثنتان على التوازي:', 'Due in parallelo:', 'שניים במקביל:'),
                                     'R₁R₂/(R₁ + R₂)'),
'KCL at node k: Σ (v_k − v_j)/R = sources leaving': (
    T('KCL at node k:', 'Loi des nœuds au nœud k :', 'LCK en el nodo k:', 'قانون كيرشوف للتيار عند العقدة k:', 'LKC al nodo k:', 'חוק הזרמים של קירכהוף בצומת k:'),
    'Σ (v_k − v_j)/R =',
    T('sources leaving', 'courants de source sortants', 'fuentes que salen', 'تيارات المصادر الخارجة', 'correnti di sorgente uscenti', 'זרמי מקורות יוצאים')),
'KVL in mesh k: Σ R·(i_k − i_j) = Σ source voltages': (
    T('KVL in mesh k:', 'Loi des mailles dans la maille k :', 'LTK en la malla k:', 'قانون كيرشوف للجهد في العروة k:', 'LKT nella maglia k:', 'חוק המתחים של קירכהוף בלולאה k:'),
    'Σ R·(i_k − i_j) = Σ',
    T('source voltages', 'tensions de source', 'tensiones de fuente', 'جهود المصادر', 'tensioni di sorgente', 'מתחי המקורות')),
'Gv = i  (or Ri = v)': ('Gv = i', T('(or Ri = v)', '(ou Ri = v)', '(o Ri = v)', '(أو Ri = v)', '(oppure Ri = v)', '(או Ri = v)')),
'Cramer: x = det(Aₓ)/det(A)': (T('Cramer:', 'Cramer :', 'Cramer:', 'كرامر:', 'Cramer:', 'קרמר:'), 'x = det(Aₓ)/det(A)'),
'Inverting: v_o = −(R_f/R_in)v_in': (T('Inverting:', 'Inverseur :', 'Inversor:', 'العاكس:', 'Invertente:', 'מהפך:'), 'v_o = −(R_f/R_in)v_in'),
'Non-inverting: v_o = (1 + R_f/R₁)v_in': (T('Non-inverting:', 'Non inverseur :', 'No inversor:', 'غير العاكس:', 'Non invertente:', 'לא מהפך:'), 'v_o = (1 + R_f/R₁)v_in'),
'Summing: v_o = −R_f(v₁/R₁ + v₂/R₂ + …)': (T('Summing:', 'Sommateur :', 'Sumador:', 'الجامع:', 'Sommatore:', 'מסכם:'), 'v_o = −R_f(v₁/R₁ + v₂/R₂ + …)'),
'Difference (matched): v_o = (R₂/R₁)(v₂ − v₁)': (
    T('Difference (matched):', 'Différentiel (résistances appariées) :', 'Diferencial (resistencias emparejadas):', 'الفرقي (بمقاومات متطابقة):',
      'Differenziale (resistenze accoppiate):', 'הפרשי (נגדים מותאמים):'),
    'v_o = (R₂/R₁)(v₂ − v₁)'),
'|v_o| ≤ supply rail': ('|v_o| ≤', T('supply rail', 'tension d’alimentation', 'tensión de alimentación', 'جهد التغذية', 'tensione di alimentazione', 'מתח ההזנה')),
'C_parallel = C₁ + C₂': (T('`C_parallel = C₁ + C₂`', '`C_parallèle = C₁ + C₂`', '`C_paralelo = C₁ + C₂`', '`C_توازي = C₁ + C₂`', '`C_parallelo = C₁ + C₂`', '`C_מקביל = C₁ + C₂`'),),
'1/C_series = 1/C₁ + 1/C₂': (T('`1/C_series = 1/C₁ + 1/C₂`', '`1/C_série = 1/C₁ + 1/C₂`', '`1/C_serie = 1/C₁ + 1/C₂`', '`1/C_توالٍ = 1/C₁ + 1/C₂`', '`1/C_serie = 1/C₁ + 1/C₂`', '`1/C_טור = 1/C₁ + 1/C₂`'),),
'L_series = L₁ + L₂': (T('`L_series = L₁ + L₂`', '`L_série = L₁ + L₂`', '`L_serie = L₁ + L₂`', '`L_توالٍ = L₁ + L₂`', '`L_serie = L₁ + L₂`', '`L_טור = L₁ + L₂`'),),
'τ = RC  or  τ = L/R': ('τ = RC', T('or', 'ou', 'o', 'أو', 'oppure', 'או'), 'τ = L/R'),
'Series: α = R/(2L)': (T('Series:', 'Série :', 'Serie:', 'التوالي:', 'Serie:', 'טור:'), 'α = R/(2L)'),
'Parallel: α = 1/(2RC)': (T('Parallel:', 'Parallèle :', 'Paralelo:', 'التوازي:', 'Parallelo:', 'מקביל:'), 'α = 1/(2RC)'),
}
