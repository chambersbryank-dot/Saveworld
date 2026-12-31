"""Unit 10: Buckling of Columns. English first (Dec 17 2026); every numeric answer worked by hand and re-computed in Python before it went in."""
from .common import T, Q, TF, C, tr_unit
from .course import SB15

U = {
'title': T('Buckling of Columns'),
'sec': SB15,
'refresh': ['tk-prop', 'tk-units'],
'films': [
 ('ai4nS1t7LeY', 'start', T('Euler’s buckling load and how end supports change it.')),
],
'roadmap': [
 T('Identify the end conditions in each bending direction and pick K: pinned–pinned 1, fixed–free 2, fixed–pinned 0.7, fixed–fixed 0.5.'),
 T('Find I and r = √(I/A) for each axis; the column buckles about the axis with the larger KL/r (usually the smaller I).'),
 T('Euler’s load: P_cr = π²EI/(KL)², or as a stress σ_cr = π²E/(KL/r)².'),
 T('Check that σ_cr is below the yield stress; if it is above, the column is short and yields (or crushes) before it buckles.'),
 T('Apply a factor of safety: P_allow = P_cr/FS, and compare with the load.'),
],
'algebra': ['P_cr = π²EI/(KL)²', 'σ_cr = π²E/(KL/r)²', 'r = √(I/A)', 'K: 1 (pin–pin), 2 (fixed–free), 0.7 (fixed–pin), 0.5 (fixed–fixed)', 'Solid circle: I = πd⁴/64,  r = d/4'],
'tryit': dict(q=T('A pinned–pinned steel column is 3 m long with I = 2 × 10⁶ mm⁴ (E = 200 GPa). Find P_cr, then P_cr if the base is fixed and the top free.'),
  given=['P_cr = π²EI/(KL)²', 'E = 200,000 MPa, L = 3000 mm'],
  hint=T('With N, mm and MPa, P_cr comes out in N.'),
  sol=['Pinned–pinned, K = 1: P_cr = π² × 200,000 × 2 × 10⁶/3000² = 438,600 N', 'Fixed–free, K = 2: (KL)² is 4 times larger, so P_cr = 438.6/4 = 109.7 kN'],
  a=T('438.6 kN pinned–pinned; 109.7 kN fixed–free')),
'hints': [
 T('P_cr is proportional to 1/L².'),
 T('K = 0.5 for fixed–fixed: (KL)² is a quarter.'),
 T('1 lbf = 4.448222 N.'),
 T('Multiply by 1.28.'),
],
'quiz_add': [
 Q(T('A pinned–pinned steel column, 3 m long, with I = 2 × 10⁶ mm⁴ (E = 200 GPa) buckles at about…'), ['439 kN', '110 kN', '1755 kN', '43.9 kN'], 0, T('π² × 200,000 × 2 × 10⁶/3000²'), SB15),
 Q(T('The same column fixed at the base and free at the top buckles at about…'), ['110 kN', '439 kN', '219 kN', '877 kN'], 0, T('K = 2: P_cr/4'), SB15),
 Q(T('…and fixed at both ends at about…'), ['1755 kN', '877 kN', '439 kN', '3510 kN'], 0, T('K = 0.5: 4 × P_cr'), SB15),
 Q(T('…and fixed at the base, pinned at the top, at about…'), ['895 kN', '627 kN', '439 kN', '1755 kN'], 0, T('K = 0.7: 438.6/0.49'), SB15),
 Q(T('A solid 40 mm steel rod has a radius of gyration of…'), ['10 mm', '20 mm', '40 mm', '5 mm'], 0, T('r = d/4 for a solid circle'), SB15),
 Q(T('That rod, 2 m long and pinned at both ends, has a slenderness ratio of…'), ['200', '50', '100', '20'], 0, T('L/r = 2000/10'), SB15),
 Q(T('…so its critical stress (E = 200 GPa) is about…'), ['49 MPa', '99 MPa', '250 MPa', '4.9 MPa'], 0, T('π² × 200,000/200² = 49.3 MPa'), SB15),
 Q(T('…and its critical load is about…'), ['62 kN', '124 kN', '31 kN', '6.2 kN'], 0, T('49.35 × 1257 mm² = 62.0 kN'), SB15),
 Q(T('A 50 × 100 mm rectangular column buckles about the axis with I equal to…'), ['1.04 × 10⁶ mm⁴', '4.17 × 10⁶ mm⁴', '5.0 × 10³ mm⁴', '8.33 × 10⁶ mm⁴'], 0,
   T('The weak axis: 100 × 50³/12; the strong axis has 4 times more.'), SB15),
 Q(T('A column with P_cr = 438.6 kN carries 100 kN. Its factor of safety against buckling is about…'), ['4.4', '0.23', '43.9', '1.0'], 0, T('438.6/100'), SB15),
 TF(T('Buckling depends on the material’s strength, not its stiffness.'), False, T('Euler’s load depends on E (stiffness) and geometry, not on the yield stress.'), SB15),
 TF(T('A short, stocky column fails by yielding or crushing rather than by elastic buckling.'), True, T('Its σ_cr from Euler would be above the yield stress, so it yields first.'), SB15),
 Q(T('Swapping a steel column for an aluminum one of the same shape (E 70 vs 200 GPa) changes P_cr by a factor of about…'), ['0.35', '2.9', '1', '0.5'], 0, T('70/200 = 0.35'), ('up1', '1.4')),
 Q(T('Bracing a pinned column at its midpoint (against sideways motion) changes P_cr by a factor of…'), ['4', '2', '1/2', '8'], 0, T('The buckling length halves, and P_cr grows as 1/L².'), SB15),
 Q(T('Which tube resists buckling best for the same weight and length?'), ['a wide, thin-walled tube', 'a narrow solid rod', 'a flat bar', 'a cross made of two flat bars'], 0,
   T('Moving material outward raises I (and r) without adding weight, up to where the wall itself starts to wrinkle.'), SB15),
 TF(T('Thin-walled shells buckle at loads below the classical prediction because of small imperfections.'), True, T('That is why designers apply a knockdown factor to the theory.'), SB15),
],
'cards_add': [
 C(T('Buckling'), T('Sudden sideways bending of a slender member under compression')),
 C(T('Critical load scaling'), 'P_cr ∝ EI/L²'),
 C(T('Where Euler applies'), T('Only while σ_cr = P_cr/A stays below the yield stress')),
 C(T('Intermediate columns'), T('Part of the section yields before buckling; Euler overestimates their strength')),
 C(T('Off-center load on a column'), T('It bends from the start; the secant formula covers it')),
 C(T('Slenderness ratio'), 'KL/r'),
 C(T('Solid circle r'), 'r = d/4'),
 C(T('Short vs long columns'), T('Short: yields first. Long: buckles first')),
 C(T('Euler’s assumptions'), T('Straight, elastic, centrally loaded column')),
 C(T('Material and buckling'), T('Only E matters for elastic buckling, not strength')),
 C(T('Bracing'), T('A brace at midspan halves the buckling length and multiplies P_cr by 4')),
 C(T('Buckling mode'), T('Half a sine wave for a pinned column')),
 C(T('Buckling design'), 'P_allow = P_cr/FS'),
 C(T('Tubes for columns'), T('Large r for their weight: efficient in compression')),
],
'deeper': [
 ('Strength of Materials, Chapter 15: Columns', SB15, T('Euler’s formula and the effect of supports, with worked examples (free open textbook).')),
 ('NASA: Shell Buckling Knockdown Factor', 'https://www.nasa.gov/centers-and-facilities/nesc/proving-management-skills-on-the-shell-buckling-knockdown-factor-project/', T('How NASA tests and updates knockdown factors for rocket structures.')),
],
}

U = tr_unit(U)  # translation pass (owner OK on the English, Dec 17 2026 10:17 HST)
