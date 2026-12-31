"""Unit 4: Torsion of Circular Shafts and Power Transmission. English first (Dec 17 2026); every numeric answer worked by hand and
re-computed in Python before it went in."""
from .common import T, Q, TF, C, tr_unit
from .course import L22

PH = 'https://phet.colorado.edu/en/simulations/'
U = {
'title': T('Torsion of Circular Shafts and Power Transmission'),
'sec': L22,
'refresh': ['tk-units', 'tk-prop', 'tk-fbd'],
'films': [
 ('HTW0PxHw_00', 'start', T('Shear stress from torsion and the polar moment of inertia J.')),
],
'roadmap': [
 T('Find the internal torque in each segment: cut the shaft and balance the torques on one side (use P = Tω first if you are given power and speed).'),
 T('Find J for the cross-section: πd⁴/32 for a solid shaft, π(d_o⁴ − d_i⁴)/32 for a hollow one.'),
 T('Shear stress grows from zero at the center to its largest value at the surface: τ_max = Tc/J, with c the outer radius.'),
 T('Angle of twist for each segment: φ = TL/(GJ) in radians; add the segments with signs for the total.'),
 T('Size the shaft from τ_allow (and from a twist limit if there is one) and take the larger diameter.'),
],
'algebra': ['τ = Tρ/J,  τ_max = Tc/J', 'Solid: J = πd⁴/32,  τ_max = 16T/(πd³)', 'Hollow: J = π(d_o⁴ − d_i⁴)/32', 'φ = TL/(GJ) (rad)', 'P = Tω,  ω = 2πn/60 (n in rpm)'],
'tryit': dict(q=T('A solid steel shaft 50 mm in diameter and 1.2 m long carries a torque of 1.5 kN·m (G = 80 GPa). Find τ_max and the angle of twist.'),
  given=['J = π(0.05)⁴/32 m⁴', 'G = 80 × 10⁹ Pa'],
  hint=T('Use metres and newtons here, so τ comes out in Pa and φ in radians.'),
  sol=['J = 6.136 × 10⁻⁷ m⁴', 'τ_max = 16T/(πd³) = 16 × 1500/(π × 0.05³) = 61.1 MPa', 'φ = TL/(GJ) = 1500 × 1.2/(80 × 10⁹ × 6.136 × 10⁻⁷) = 0.0367 rad = 2.10°'],
  a=T('τ_max = 61.1 MPa and φ = 0.0367 rad (2.10°)')),
'hints': [
 T('J = π(d_o⁴ − d_i⁴)/32 in m⁴, then τ = Tc/J with c = 0.03 m.'),
 T('Area fraction 1 − (d_i/d_o)², stiffness fraction 1 − (d_i/d_o)⁴.'),
 T('τ = 16T/(πd³), with d in m.'),
 T('ω = 2πn/60, then T = P/ω.'),
],
'quiz_add': [
 Q(T('A solid 50 mm shaft carries 1.5 kN·m. τ_max is about…'), ['61 MPa', '31 MPa', '122 MPa', '6.1 MPa'], 0, T('16 × 1500/(π × 0.05³) = 61.1 MPa'), L22),
 Q(T('…and over 1.2 m (G = 80 GPa) it twists about…'), ['2.1°', '0.037°', '21°', '0.21°'], 0, T('φ = TL/(GJ) = 0.0367 rad = 2.10°'), L22),
 Q(T('A motor delivers 30 kW at 1800 rpm. The shaft torque is about…'), ['159 N·m', '16.7 N·m', '955 N·m', '54 kN·m'], 0, T('ω = 188.5 rad/s; T = 30,000/188.5'), L22),
 Q(T('A solid shaft must carry 159 N·m with τ_allow = 60 MPa. The smallest diameter is about…'), ['23.8 mm', '11.9 mm', '47.6 mm', '15.0 mm'], 0,
   T('d = (16T/(πτ))^(1/3) = 0.0238 m'), L22),
 Q(T('A solid 20 mm shaft carries 100 N·m. τ_max is about…'), ['64 MPa', '32 MPa', '127 MPa', '16 MPa'], 0, T('16 × 100/(π × 0.02³) = 63.7 MPa'), L22),
 Q(T('In a solid shaft, the shear stress halfway out from the center is…'), ['half of τ_max', 'equal to τ_max', 'zero', 'twice τ_max'], 0, T('τ = Tρ/J grows linearly with ρ.'), L22),
 Q(T('A 10 kW motor at 1500 rpm delivers a torque of about…'), ['63.7 N·m', '6.67 N·m', '15 kN·m', '400 N·m'], 0, T('ω = 157.1 rad/s; T = 10,000/157.1'), L22),
 TF(T('Plane cross-sections of a circular shaft stay plane and do not warp when it twists.'), True, T('That is why τ grows linearly from the center; it is not true for square shafts.'), L22),
 TF(T('The angle of twist is proportional to the shaft length.'), True, T('φ = TL/(GJ): twice as long, twice the twist.'), L22),
 Q(T('Doubling the torque on a shaft changes τ_max by a factor of…'), ['2', '4', '8', '1/2'], 0, T('τ_max = Tc/J is proportional to T.'), ('up1', '1.4')),
 Q(T('Halving a solid shaft’s diameter (same torque) changes τ_max by a factor of…'), ['8', '4', '2', '16'], 0, T('τ_max = 16T/(πd³): (1/2)³ in the denominator gives 8.'), ('up1', '1.4')),
 Q(T('The product GJ is called the…'), ['torsional rigidity', 'polar moment', 'section modulus', 'shear flow'], 0, T('It sets how much a shaft twists per unit torque and length.'), L22),
 Q(T('A shaft carries +400 N·m in one segment and −200 N·m in the next, both with the same L/(GJ) = 0.0005 rad/(N·m). The total twist is…'),
   ['0.1 rad', '0.3 rad', '0.2 rad', '0'], 0, T('0.0005 × (400 − 200) = 0.1 rad'), L22),
 TF(T('Gears in mesh carry equal torques.'), False, T('They carry equal tooth forces; the torques are in the ratio of the gear radii.'), L22),
 Q(T('A hollow shaft beats a solid one of the same weight because…'), ['material far from the center carries more torque', 'it has no center to fail', 'G is larger', 'it twists more'], 0,
   T('J grows with ρ²: moving material outward raises stiffness and strength per kilogram.'), L22),
 Q(T('Torque times angular speed gives…'), ['power', 'energy', 'stress', 'twist'], 0, T('P = Tω, in watts when T is in N·m and ω in rad/s.'), '10.6'),
],
'cards_add': [
 C(T('Stress at the bore of a hollow shaft'), 'τ_inner = τ_max × d_i/d_o'),
 C(T('Thin-walled tube in torsion'), 'τ ≈ T/(2A_m t), A_m inside the mid-wall line'),
 C(T('Solid shaft, short form'), 'τ_max = 16T/(πd³)'),
 C(T('Polar moment J'), T('The cross-section’s resistance to twisting, in m⁴')),
 C(T('Torsional rigidity'), 'GJ'),
 C(T('Twist of a stepped shaft'), 'φ = Σ T_iL_i/(G_iJ_i), with signs'),
 C(T('Shaft speed'), 'ω = 2πn/60 rad/s for n in rpm'),
 C(T('Gear torques'), T('T₂/T₁ = r₂/r₁: the slower gear carries the larger torque')),
 C(T('Plane sections in torsion'), T('A circular section stays plane and rotates as a rigid disc')),
 C(T('Pure shear on the surface'), T('Torsion puts the surface in pure shear; brittle shafts break on a 45° helix')),
 C(T('Sizing for stiffness'), T('Choose d so that φ = TL/(GJ) stays under the allowed twist')),
 C(T('Statically indeterminate shaft'), T('Fixed at both ends: the twists of the two parts must add to zero')),
 C(T('Hollow vs solid'), T('Same weight, hollow is stiffer and stronger in torsion')),
 C(T('Units for twist'), T('φ comes out in radians: multiply by 180/π for degrees')),
],
'deeper': [
 ('MIT OpenCourseWare: 2.001, Lecture 24', L22, T('Torsion and twisting, worked in the lecture notes.')),
 ('PhET: Torque', PH + 'torque', T('Turn a platform and see how force and lever arm make torque.')),
],
}

U = tr_unit(U)  # translation pass (owner OK on the English, Dec 17 2026 10:17 HST)
