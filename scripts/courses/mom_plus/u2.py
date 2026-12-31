"""Unit 2: Strain and Material Behavior: Hooke’s Law, Poisson’s Ratio and the Stress–Strain Curve. English first (Dec 17 2026); every
numeric answer worked by hand and re-computed in Python before it went in."""
from .common import T, Q, TF, C, tr_unit

PH = 'https://phet.colorado.edu/en/simulations/'
U = {
'title': T('Strain and Material Behavior: Hooke’s Law, Poisson’s Ratio and the Stress–Strain Curve'),
'sec': '12.3',
'refresh': ['tk-units', 'tk-prop'],
'films': [
 ('P38xMOqvytU', 'start', T('Reading the stress–strain diagram: elastic range, yield, ultimate and fracture.')),
],
'roadmap': [
 T('Find the stress first (σ = P/A or τ = V/A) and check it is below the yield stress, so the material is still elastic.'),
 T('Use Hooke’s law for the strain: ε = σ/E along the load, γ = τ/G in shear.'),
 T('Get the change in length from the strain: δ = εL (and the change in width from the lateral strain −νε times the width).'),
 T('Relate the three elastic constants when you need the third: G = E/[2(1 + ν)].'),
 T('Check the size: steel strains are about 10⁻³ at working stress, so a strain near 1 means a lost factor of 10³ in the units.'),
],
'algebra': ['ε = δ/L,  γ = change in angle (rad)', 'σ = Eε,  τ = Gγ', 'ε_lat = −ν ε', 'G = E/[2(1 + ν)]', 'u_r = σ_Y²/(2E)'],
'tryit': dict(q=T('A 10 mm steel rod, 2 m long, carries 20 kN in tension. With E = 200 GPa, find the stress and how much the rod stretches.'),
  given=['A = π(10)²/4 = 78.54 mm²', 'E = 200,000 MPa'],
  hint=T('Find σ first, then ε = σ/E, then δ = εL with L in mm.'),
  sol=['σ = 20,000/78.54 = 254.6 MPa', 'ε = 254.6/200,000 = 1.273 × 10⁻³', 'δ = 1.273 × 10⁻³ × 2000 = 2.55 mm'],
  a=T('σ = 254.6 MPa and δ = 2.55 mm (check that 254.6 MPa is below this steel’s yield stress before trusting Hooke’s law)')),
'hints': [
 T('Divide each E by its density: E/ρ.'),
 T('Elongation at break = (final length − gauge length)/gauge length.'),
 T('u_r = σ_Y²/(2E); keep both in MPa.'),
 T('Multiply the mileage by 1.06 and by 1.08.'),
],
'quiz_add': [
 Q(T('A 250 mm gauge length stretches 0.5 mm. The normal strain is…'), ['0.002', '0.5', '500', '0.02'], 0, T('0.5/250 = 0.002'), '12.3'),
 Q(T('A stress of 200 MPa gives a strain of 0.001. E is…'), ['200 GPa', '200 MPa', '0.2 GPa', '2000 GPa'], 0, T('200/0.001 = 200,000 MPa = 200 GPa'), '12.3'),
 Q(T('With ν = 0.3, an axial strain of 0.002 gives a lateral strain of…'), ['−0.0006', '0.0006', '−0.006', '0.002'], 0, T('ε_lat = −0.3 × 0.002'), '12.3'),
 Q(T('An aluminum alloy has E = 70 GPa and ν = 0.33. Its shear modulus is about…'), ['26.3 GPa', '52.6 GPa', '35 GPa', '23.1 GPa'], 0, T('70/(2 × 1.33) = 26.3 GPa'), '12.3'),
 Q(T('A shear stress of 40 MPa in steel (G = 80 GPa) gives a shear strain of…'), ['0.0005 rad', '0.5 rad', '0.002 rad', '2 rad'], 0, T('γ = 40/80,000 = 5 × 10⁻⁴'), '12.3'),
 Q(T('A 10 mm steel rod, 2 m long, carries 20 kN (E = 200 GPa). It stretches about…'), ['2.55 mm', '0.25 mm', '25.5 mm', '1.27 mm'], 0, T('δ = PL/(AE) = 20,000 × 2000/(78.54 × 200,000)'), '12.3'),
 TF(T('In the elastic range a part returns to its original length when the load is removed.'), True, T('Elastic deformation is fully recovered; plastic deformation is not.'), '12.4'),
 TF(T('The ultimate stress is always lower than the yield stress.'), False, T('A ductile metal hardens after yield and reaches its ultimate stress later.'), '12.4'),
 Q(T('The 0.2% offset method is used to find…'), ['the yield stress of a metal with no sharp yield point', 'Young’s modulus', 'Poisson’s ratio', 'the fracture stress'], 0,
   T('Draw a line of slope E from ε = 0.002; where it meets the curve is the yield stress.'), '12.4'),
 Q(T('A material that stretches a lot before it breaks is…'), ['ductile', 'brittle', 'elastic only', 'anisotropic'], 0, T('Steel and aluminum are ductile; cast iron and glass are brittle.'), '12.4'),
 Q(T('Necking happens…'), ['after the ultimate stress', 'before yield', 'only in compression', 'in brittle materials'], 0,
   T('Past the ultimate stress the cross-section narrows locally and the engineering stress falls.'), '12.4'),
 Q(T('A 20 mm bar with ν = 0.3 has an axial strain of 0.001. Its diameter changes by…'), ['−0.006 mm', '−0.06 mm', '+0.006 mm', '−0.6 mm'], 0, T('−0.3 × 0.001 × 20 mm'), '12.3'),
 TF(T('Poisson’s ratio for ordinary materials lies between 0 and 0.5.'), True, T('Most metals are near 0.3; rubber approaches 0.5.'), '12.3'),
 Q(T('Strain has the units…'), ['none (mm/mm)', 'MPa', 'N', 'm'], 0, T('It is a length over a length.'), '12.3'),
 Q(T('The area under the elastic part of the stress–strain curve is the…'), ['modulus of resilience', 'modulus of toughness', 'yield stress', 'shear modulus'], 0,
   T('Strain energy per unit volume stored up to yield: σ_Y²/(2E).'), '12.4'),
 Q(T('Doubling the load on an elastic bar (same bar) changes its stretch by a factor of…'), ['2', '4', '1/2', '1'], 0, T('δ = PL/(AE) is proportional to P.'), ('up1', '1.4')),
],
'cards_add': [
 C(T('Shear strain'), T('The change in a right angle, in radians: γ')),
 C(T('Hooke’s law in shear'), 'τ = Gγ'),
 C(T('Volume change in tension'), 'ΔV/V = ε(1 − 2ν)'),
 C(T('Proportional limit'), T('The highest stress at which σ is still proportional to ε')),
 C(T('Elastic region'), T('Stress proportional to strain; unloading returns the part to its length')),
 C(T('Plastic region'), T('Past yield: part of the strain stays when the load comes off')),
 C(T('0.2% offset yield'), T('Line of slope E from ε = 0.002; its crossing with the curve')),
 C(T('Strain hardening'), T('After yield, more stress is needed to keep straining a ductile metal')),
 C(T('Necking'), T('Local narrowing after the ultimate stress, just before fracture')),
 C(T('Ductile vs brittle'), T('Ductile: large strain before fracture. Brittle: little or none')),
 C(T('Modulus of resilience'), 'u_r = σ_Y²/(2E)'),
 C(T('Modulus of toughness'), T('The whole area under the stress–strain curve, to fracture')),
 C(T('Stretch of a bar'), 'δ = εL = PL/(AE)'),
 C(T('Typical E'), T('Steel about 200 GPa, aluminum about 70 GPa')),
],
'deeper': [
 ('PhET: Hooke’s Law', PH + 'hookes-law', T('Stretch springs and see force grow in proportion to extension.')),
 ('MIT OpenCourseWare: 2.001 Mechanics and Materials I', 'https://ocw.mit.edu/courses/2-001-mechanics-materials-i-fall-2006/', T('Lecture 8 covers uniaxial loading and material properties.')),
],
}

U = tr_unit(U)  # translation pass (owner OK on the English, Dec 17 2026 10:17 HST)
