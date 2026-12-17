"""Unit 8: Thin-Walled Pressure Vessels and Combined Loading. English first (Dec 17 2026); every numeric answer worked by hand and
re-computed in Python before it went in."""
from .common import T, Q, TF, C, tr_unit
from .course import L14, SB14

U = {
'title': T('Thin-Walled Pressure Vessels and Combined Loading'),
'sec': L14,
'refresh': ['tk-units', 'tk-fbd', 'tk-prop'],
'films': [
 ('0AbW_guBj5Y', 'start', T('Hoop and axial stress in thin-walled pressure vessels.')),
],
'roadmap': [
 T('Check that the wall is thin: r/t of about 10 or more. Use the inner radius r.'),
 T('Cylinder: hoop stress σ_h = pr/t and axial stress σ_a = pr/(2t). Sphere: σ = pr/(2t) in every direction.'),
 T('For combined loads, find the stress from each load alone at the point: P/A, Mc/I, Tc/J, VQ/(It), pr/t.'),
 T('Add stresses of the same kind and direction with their signs (superposition), giving σ_x, σ_y and τ_xy at the point.'),
 T('Use Mohr’s circle (Unit 7) for the principal stresses and a failure check, and repeat at every point that could be critical.'),
],
'algebra': ['Cylinder: σ_h = pr/t,  σ_a = pr/(2t)', 'Sphere: σ = pr/(2t)', 'Wall needed: t = pr/σ_allow (cylinder)', 'Eccentric load: σ = −P/A ± Pe c/I', 'No tension in a rectangle: e ≤ h/6'],
'tryit': dict(q=T('A cylindrical tank has an inner radius of 500 mm, a 10 mm wall and 2 MPa inside. Find the hoop and axial stresses and the largest shear stress in the wall.'),
  given=['r/t = 50: thin-walled', 'σ_h = pr/t,  σ_a = pr/(2t)'],
  hint=T('The wall has σ_h, σ_a and almost zero stress through its thickness: three principal stresses.'),
  sol=['σ_h = 2 × 500/10 = 100 MPa', 'σ_a = 2 × 500/20 = 50 MPa', 'In-plane τ_max = (100 − 50)/2 = 25 MPa; absolute τ_max = (100 − 0)/2 = 50 MPa'],
  a=T('σ_h = 100 MPa, σ_a = 50 MPa; the largest shear is 50 MPa, out of the wall’s plane')),
'hints': [
 T('t = pr/σ: if p doubles with r and σ fixed, t doubles.'),
 T('σ_h = pr/t, σ_a = pr/(2t).'),
 T('t = pr/σ_allow.'),
 T('Multiply by 6894.757 Pa per psi.'),
],
'quiz_add': [
 Q(T('A tank (r = 500 mm, t = 10 mm) holds 2 MPa. The hoop stress is…'), ['100 MPa', '50 MPa', '200 MPa', '10 MPa'], 0, T('pr/t = 2 × 500/10'), L14),
 Q(T('…and the axial stress is…'), ['50 MPa', '100 MPa', '25 MPa', '200 MPa'], 0, T('pr/(2t)'), L14),
 Q(T('…and the largest in-plane shear in its wall is…'), ['25 MPa', '50 MPa', '75 MPa', '100 MPa'], 0, T('(100 − 50)/2'), L14),
 Q(T('A diving tank holds 20 MPa with r = 90 mm and σ_allow = 300 MPa. The wall needs to be at least…'), ['6 mm', '3 mm', '12 mm', '0.6 mm'], 0, T('t = 20 × 90/300'), L14),
 Q(T('A sphere with r = 1 m must hold 3 MPa at σ_allow = 150 MPa. Its wall is at least…'), ['10 mm', '20 mm', '5 mm', '40 mm'], 0, T('t = pr/(2σ) = 3 × 1000/300'), L14),
 Q(T('A pipe with r = 100 mm and t = 5 mm holds 1.5 MPa. Its hoop stress is…'), ['30 MPa', '15 MPa', '60 MPa', '3 MPa'], 0, T('1.5 × 100/5'), L14),
 TF(T('A thin-walled cylinder needs half the wall thickness of a sphere of the same radius, pressure and allowable stress.'), False,
   T('The other way round: the sphere needs half, because its stress is pr/(2t) in every direction.'), L14),
 TF(T('The thin-wall formulas assume the stress is uniform through the wall.'), True, T('That is close enough when r/t is about 10 or more.'), L14),
 Q(T('A 100 × 200 mm column carries 100 kN with an eccentricity of 50 mm along the 200 mm side. The largest compressive stress is…'), ['12.5 MPa', '5 MPa', '7.5 MPa', '2.5 MPa'], 0,
   T('P/A = 5 MPa plus Pe/S = 5 × 10⁶/666,667 = 7.5 MPa'), SB14),
 Q(T('…and on the opposite face the stress is…'), ['2.5 MPa tension', '2.5 MPa compression', '0', '12.5 MPa tension'], 0, T('−5 + 7.5 = +2.5 MPa'), SB14),
 Q(T('For no tension anywhere in a rectangular column, the eccentricity must stay within…'), ['h/6 of the center', 'h/2', 'h/3', 'h/12'], 0, T('The middle third: e ≤ h/6 (33.3 mm for h = 200 mm).'), SB14),
 Q(T('Superposition of stresses is allowed when…'), ['the material stays elastic and deflections are small', 'the loads are equal', 'the part is a cylinder', 'there is no shear'], 0,
   T('Each load’s stress then does not change the others.'), SB14),
 Q(T('A pressurized pipe also carries a torque. At its surface you add…'), ['the torsional shear to the hoop and axial stresses', 'the torque to the pressure', 'nothing: pressure governs', 'the bending stress only'], 0,
   T('σ_h and σ_a are the normal stresses; τ = Tc/J is the shear; then use Mohr’s circle.'), SB14),
 Q(T('Pressure tanks and pipes are made of welded rolled plate, so the welds along a cylinder are checked mostly for…'), ['hoop stress', 'axial stress', 'bearing stress', 'buckling'], 0,
   T('The longitudinal seam carries σ_h, twice the axial stress.'), L14),
 TF(T('Doubling a cylinder’s radius at the same pressure and wall thickness doubles its hoop stress.'), True, T('σ_h = pr/t is proportional to r.'), ('up1', '1.4')),
 Q(T('Doubling the wall thickness (same p and r) changes the hoop stress by a factor of…'), ['1/2', '2', '1/4', '1'], 0, T('σ_h = pr/t'), ('up1', '1.4')),
],
'cards_add': [
 C(T('Cylinder wall needed'), 't = pr/σ_allow'),
 C(T('Sphere wall needed'), 't = pr/(2σ_allow)'),
 C(T('Hoop vs axial'), T('In a cylinder the hoop stress is twice the axial stress')),
 C(T('Absolute max shear in a tank wall'), T('σ_h/2: the third principal stress, through the wall, is about 0')),
 C(T('Longitudinal seam'), T('The weld along a cylinder carries the larger hoop stress')),
 C(T('Gauge pressure'), T('Pressure above the outside air pressure, used in pr/t')),
 C(T('Eccentric axial load'), 'σ = −P/A ± (Pe)c/I'),
 C(T('Middle third rule'), T('A rectangle stays in compression when e ≤ h/6')),
 C(T('Combined loading steps'), T('Stress from each load alone, add at the point, then Mohr’s circle')),
 C(T('Critical points'), T('Check where the bending stress and the shear stress are largest, not only one point')),
 C(T('Pipe with torque'), T('Hoop and axial normal stresses plus torsional shear Tc/J')),
 C(T('Tank end caps'), T('The axial stress comes from pressure on the end caps: σ_a(2πrt) = pπr²')),
 C(T('Burst vs yield'), T('A ductile tank yields and bulges before it bursts')),
 C(T('Hydrogen storage'), T('700 bar tanks: wall thickness grows with pressure, so strength per weight matters')),
],
'deeper': [
 ('MIT OpenCourseWare: 2.001, Lecture 15', L14, T('Stress-strain-temperature relationships and thin-walled pressure vessels.')),
 ('Strength of Materials, Chapter 14: Combined Loads', SB14, T('Combined normal and shear stresses, with worked examples (free open textbook).')),
],
}

U = tr_unit(U)  # translation pass (owner OK on the English, Dec 17 2026 10:17 HST)
