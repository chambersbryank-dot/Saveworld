"""Unit 6: Transverse Shear in Beams, Shear Flow and Composite Sections. English first (Dec 17 2026); every numeric answer worked by hand
and re-computed in Python before it went in."""
from .common import T, Q, TF, C, tr_unit
from .course import SB10, L18

U = {
'title': T('Transverse Shear in Beams, Shear Flow and Composite Sections'),
'sec': SB10,
'refresh': ['tk-fbd', 'tk-prop', 'tk-units'],
'films': [
 ('Vs9tSeZPoZk', 'start', T('What transverse shear is, and why it peaks at the neutral axis.')),
],
'roadmap': [
 T('Find the shear force V at the section from the shear diagram (Unit 5).'),
 T('Find I of the whole section about the neutral axis.'),
 T('Find Q for the level you care about: the area beyond that level times the distance from its centroid to the neutral axis (Q = A′ȳ′).'),
 T('Shear stress at that level: τ = VQ/(It), with t the width cut at that level. For a rectangle the largest is 1.5V/A at the neutral axis.'),
 T('For built-up beams use shear flow q = VQ/I (force per length) and space each nail, bolt or weld so that its capacity is at least q × s.'),
],
'algebra': ['τ = VQ/(It)', 'Q = A′ȳ′', 'q = VQ/I,  s_max = F_fastener/q', 'Rectangle: τ_max = 3V/(2A)', 'Solid circle: τ_max = 4V/(3A)'],
'tryit': dict(q=T('An 80 mm × 200 mm rectangular beam carries V = 30 kN. Find τ_max with τ = VQ/(It), then check it with 1.5V/A.'),
  given=['I = 80 × 200³/12 mm⁴', 'Q at the neutral axis = (80 × 100) × 50 mm³', 't = 80 mm'],
  hint=T('Q uses the area above the neutral axis (half the section) and the distance from its centroid, 50 mm.'),
  sol=['I = 5.333 × 10⁷ mm⁴; Q = 4.0 × 10⁵ mm³', 'τ = 30,000 × 4.0 × 10⁵/(5.333 × 10⁷ × 80) = 2.81 MPa', 'Check: 1.5 × 30,000/(80 × 200) = 2.81 MPa'],
  a=T('τ_max = 2.81 MPa at the neutral axis')),
'hints': [
 T('Solid circle: τ_max = 4V/(3A).'),
 T('Rectangle: τ_max = 1.5V/A.'),
 T('Divide σ = 1.5PL/(bh²) by τ = 0.75P/(bh).'),
 T('Take 13% and 26.5% of 1,000 t.'),
],
'quiz_add': [
 Q(T('An 80 × 200 mm rectangle carries V = 30 kN. τ_max is about…'), ['2.81 MPa', '1.88 MPa', '5.63 MPa', '0.28 MPa'], 0, T('1.5 × 30,000/16,000'), SB10),
 Q(T('For an 80 × 200 mm rectangle on edge, Q at the neutral axis is…'), ['4.0 × 10⁵ mm³', '8.0 × 10⁵ mm³', '1.6 × 10⁴ mm³', '5.3 × 10⁷ mm³'], 0, T('A′ȳ′ = (80 × 100) × 50'), SB10),
 Q(T('A built-up beam has V = 6 kN, Q = 4.5 × 10⁵ mm³ and I = 1.2 × 10⁸ mm⁴. The shear flow is…'), ['22.5 N/mm', '2.25 N/mm', '225 N/mm', '0.225 N/mm'], 0,
   T('q = VQ/I = 6000 × 4.5 × 10⁵/1.2 × 10⁸'), SB10),
 Q(T('…so nails that each carry 900 N can be spaced at most…'), ['40 mm', '400 mm', '20 mm', '4 mm'], 0, T('s = 900/22.5 = 40 mm'), SB10),
 Q(T('A solid 60 mm round bar carries V = 15 kN. τ_max is about…'), ['7.07 MPa', '5.31 MPa', '10.6 MPa', '15.9 MPa'], 0, T('4V/(3A) = 4 × 15,000/(3 × 2827)'), SB10),
 TF(T('Transverse shear stress is largest at the top and bottom of a rectangular beam.'), False, T('It is zero there and largest at the neutral axis.'), SB10),
 TF(T('In an I-beam the web carries most of the shear.'), True, T('The flanges are wide but Q/t is small in them; the shear stress is nearly uniform in the web.'), SB10),
 Q(T('Q is…'), ['the first moment of the area beyond the level about the neutral axis', 'the second moment of area', 'the shear force', 'the load per length'], 0,
   T('Q = A′ȳ′ for the area between the level and the outer edge.'), SB10),
 Q(T('Shear flow has units of…'), ['force per length', 'force per area', 'force', 'length'], 0, T('q = VQ/I in N/mm, carried by fasteners along the length.'), SB10),
 Q(T('Doubling the shear force (same section) changes the nail spacing needed by a factor of…'), ['1/2', '2', '1/4', '1'], 0, T('q doubles, so s = F/q halves.'), SB10),
 Q(T('The ratio τ_max/τ_avg for a rectangle is…'), ['1.5', '1.33', '2', '1'], 0, T('τ_max = 1.5V/A'), SB10),
 Q(T('…and for a solid circle it is…'), ['4/3', '3/2', '2', '1'], 0, T('τ_max = 4V/(3A)'), SB10),
 TF(T('In long, slender beams bending stress usually governs over transverse shear stress.'), True, T('σ_max/τ_max grows with span over depth (2L/h for a center load).'), SB10),
 Q(T('For a simply supported rectangular beam with a center load and L/h = 10, σ_max/τ_max is…'), ['20', '10', '5', '40'], 0, T('2L/h = 2 × 10'), SB10),
 Q(T('Why does wood often fail in horizontal shear near the supports?'), ['shear is largest there and wood is weak along the grain', 'the moment is largest there', 'the nails are missing', 'compression crushes it'], 0,
   T('V is largest at the supports, and wood’s shear strength parallel to the grain is low.'), SB10),
 Q(T('In τ = VQ/(It), t is…'), ['the width of the section at the level', 'the depth of the beam', 'time', 'the flange thickness always'], 0,
   T('It is the width cut through at that level (the web thickness in the web of an I-beam).'), L18),
],
'cards_add': [
 C(T('Shear stress profile'), T('Parabolic over a rectangle: zero at the top and bottom, 1.5V/A at the middle')),
 C(T('Width t'), T('The width of the section cut at the level being checked')),
 C(T('Where τ is largest'), T('At the neutral axis (for most shapes); zero at the top and bottom')),
 C(T('Average shear'), 'τ_avg = V/A'),
 C(T('Q at a rectangle’s neutral axis'), 'Q = bh²/8'),
 C(T('Thin-walled tube'), 'τ_max = 2V/A at the neutral axis'),
 C(T('I-beam web'), T('Carries nearly all the shear, with τ nearly uniform: τ ≈ V/A_web')),
 C(T('Built-up beam'), T('Pieces joined by nails, bolts or welds that must carry the shear flow')),
 C(T('Two rows of nails'), T('Each row carries half the shear flow: s = 2F/q')),
 C(T('Horizontal shear'), T('Equal to the vertical shear at the same point: τ on matching faces is the same')),
 C(T('Bending vs shear'), T('Slender beams: bending governs. Short, deep beams: check shear too')),
 C(T('Composite section'), T('Two materials: transform one into the other with n = E₁/E₂, then use the formulas')),
 C(T('Wood beams'), T('Weak in shear along the grain: check shear near the supports')),
 C(T('Shear and moment together'), T('Check σ = My/I at the extreme fiber and τ = VQ/(It) at the neutral axis')),
],
'deeper': [
 ('Strength of Materials, Chapter 10: Shear Loading in Beams', SB10, T('First moment of area, shear stress and shear flow, with worked examples (free open textbook).')),
 ('MIT OpenCourseWare: 2.002 Mechanics and Materials II', 'https://ocw.mit.edu/courses/2-002-mechanics-and-materials-ii-spring-2004/', T('The next course: materials, fracture and fatigue.')),
],
}

U = tr_unit(U)  # translation pass (owner OK on the English, Dec 17 2026 10:17 HST)
