"""Unit 5: Shear and Moment Diagrams and Bending Stress. English first (Dec 17 2026); every numeric answer worked by hand and
re-computed in Python before it went in."""
from .common import T, Q, TF, C, tr_unit
from .course import L5, L18

U = {
'title': T('Shear and Moment Diagrams and Bending Stress'),
'sec': L18,
'refresh': ['tk-fbd', 'tk-antideriv', 'tk-prop'],
'films': [
 ('eQvCvbse20M', 'start', T('The flexure formula applied to a beam, starting from its shear and moment diagram.')),
],
'roadmap': [
 T('Find the support reactions from equilibrium of the whole beam.'),
 T('Draw the shear diagram from left to right: jump with each point load, slope −w under a distributed load (dV/dx = −w).'),
 T('Draw the moment diagram from the shear: the change in M is the area under V (dM/dx = V); M is largest where V crosses zero.'),
 T('Find I about the neutral axis (through the centroid) and the distance c to the farthest fiber.'),
 T('Bending stress: σ = My/I, largest at y = c: σ_max = Mc/I = M/S. Compare with σ_allow, or pick a section with S ≥ M/σ_allow.'),
],
'algebra': ['dV/dx = −w,  dM/dx = V', 'σ = −My/I,  σ_max = M/S', 'Rectangle: I = bh³/12,  S = bh²/6', 'Simply supported, uniform w: M_max = wL²/8,  V_max = wL/2', 'Simply supported, center load P: M_max = PL/4'],
'tryit': dict(q=T('A simply supported beam spans 6 m and carries 4 kN/m along its whole length. It is a 100 mm × 300 mm rectangle (on edge). Find M_max and σ_max.'),
  given=['M_max = wL²/8', 'S = bh²/6 = 100 × 300²/6 mm³'],
  hint=T('Put M in N·mm and S in mm³ so σ comes out in MPa.'),
  sol=['M_max = 4 × 6²/8 = 18 kN·m = 18 × 10⁶ N·mm', 'S = 1.5 × 10⁶ mm³', 'σ_max = 18 × 10⁶/(1.5 × 10⁶) = 12 MPa'],
  a=T('M_max = 18 kN·m at midspan; σ_max = 12 MPa (tension at the bottom, compression at the top)')),
'hints': [
 T('For a cantilever the moment is largest at the wall: P × L.'),
 T('I = bh³/12: compare h = 200 with h = 50 in the cube.'),
 T('σ = 32M/(πd³) for a solid circle.'),
 T('σ = M/S with M in N·m and S in m³.'),
],
'quiz_add': [
 Q(T('A simply supported 6 m beam carries 4 kN/m. M_max is…'), ['18 kN·m', '36 kN·m', '12 kN·m', '24 kN·m'], 0, T('wL²/8 = 4 × 36/8'), L5),
 Q(T('…and the largest shear in that beam is…'), ['12 kN', '24 kN', '6 kN', '18 kN'], 0, T('V_max = wL/2 at each support'), L5),
 Q(T('A 100 × 300 mm rectangle on edge has a section modulus of…'), ['1.5 × 10⁶ mm³', '2.25 × 10⁸ mm³', '5 × 10⁵ mm³', '3 × 10⁴ mm³'], 0, T('bh²/6 = 100 × 300²/6'), L18),
 Q(T('A beam with a section modulus of 1.5 × 10⁶ mm³ carries M = 18 kN·m. Its σ_max is…'), ['12 MPa', '1.2 MPa', '120 MPa', '24 MPa'], 0, T('18 × 10⁶/(1.5 × 10⁶)'), L18),
 Q(T('A 3 m cantilever carries 5 kN at its tip. The largest moment is…'), ['15 kN·m', '7.5 kN·m', '5 kN·m', '45 kN·m'], 0, T('M = PL at the wall'), L5),
 Q(T('A section must carry 15 kN·m with σ_allow = 165 MPa. The smallest S is about…'), ['90,900 mm³', '9,090 mm³', '2.5 × 10⁶ mm³', '0.09 mm³'], 0, T('S = M/σ = 15 × 10⁶/165'), L18),
 Q(T('A simply supported 4 m beam with 20 kN at midspan has M_max of…'), ['20 kN·m', '40 kN·m', '80 kN·m', '10 kN·m'], 0, T('PL/4 = 20 × 4/4'), L5),
 TF(T('Under a uniform load the shear diagram is a sloped straight line.'), True, T('dV/dx = −w is constant, so V changes linearly.'), L5),
 TF(T('The bending moment is largest where the shear is largest.'), False, T('It is largest where the shear crosses zero, since dM/dx = V.'), L5),
 Q(T('Under a uniform load the moment diagram is a…'), ['parabola', 'straight line', 'step', 'circle'], 0, T('V is linear, so M, its integral, is quadratic.'), L5),
 Q(T('A point load makes the shear diagram…'), ['jump by the size of the load', 'curve', 'drop to zero', 'stay the same'], 0, T('The shear jumps at each point load; the moment diagram gets a kink.'), L5),
 Q(T('In a beam bent so it sags, the bottom fibers are in…'), ['tension', 'compression', 'pure shear', 'no stress'], 0, T('Sagging stretches the bottom and shortens the top.'), L18),
 Q(T('Bending stress at the neutral axis is…'), ['zero', 'largest', 'equal to M/A', 'equal to the shear stress'], 0, T('σ = My/I with y = 0.'), L18),
 TF(T('Plane sections of a beam stay plane in pure bending.'), True, T('That is why strain, and so stress, grows linearly with y.'), L18),
 Q(T('Turning a 50 × 200 mm plank from flat to on edge multiplies its S by…'), ['4', '16', '2', '8'], 0, T('S = bh²/6: (200/50) = 4 times larger for S (16 times for I).'), L18),
 Q(T('An I-beam is efficient in bending because…'), ['most material sits far from the neutral axis', 'its web carries all the moment', 'it has a large area', 'it is symmetric'], 0,
   T('The flanges, far from the neutral axis, add most of I for little weight.'), L18),
],
'cards_add': [
 C(T('Load–shear relation'), 'dV/dx = −w'),
 C(T('Parallel-axis theorem'), 'I = I_c + Ad²'),
 C(T('Neutral axis'), T('The line of zero bending stress, through the centroid')),
 C(T('Largest moment'), T('Where the shear diagram crosses zero')),
 C(T('Point load on the diagrams'), T('A jump in V and a kink in M')),
 C(T('Couple on the diagrams'), T('A jump in M, no change in V')),
 C(T('Cantilever moment at the wall'), 'M_max = PL'),
 C(T('Uniform load, simply supported'), 'V_max = wL/2 at the supports'),
 C(T('Sizing a beam'), 'S_needed = M_max/σ_allow'),
 C(T('Pure bending'), T('A constant moment with no shear: plane sections stay plane')),
 C(T('Sagging vs hogging'), T('Sagging: positive M, tension at the bottom. Hogging: negative M, tension at the top')),
 C(T('I-beam'), T('Flanges far from the neutral axis carry the bending; the web carries the shear')),
 C(T('Curvature'), '1/ρ = M/(EI)'),
 C(T('Sign convention for shear'), T('Positive V turns the beam segment clockwise')),
],
'deeper': [
 ('MIT OpenCourseWare: 2.001, Lectures 5 and 6', L5, T('Shear force and bending moment diagrams, worked in the lecture notes.')),
 ('MIT OpenCourseWare: 2.001, Lecture 20', L18, T('Pure bending and the flexure formula.')),
],
}

U = tr_unit(U)  # translation pass (owner OK on the English, Dec 17 2026 10:17 HST)
