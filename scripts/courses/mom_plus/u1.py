"""Unit 1: Stress: Normal, Shear and Bearing; Allowable Stress and Factor of Safety. English first (Dec 17 2026); every numeric answer
worked by hand and re-computed in Python before it went in."""
from .common import T, Q, TF, C, tr_unit

PH = 'https://phet.colorado.edu/en/simulations/'
U = {
'title': T('Stress: Normal, Shear and Bearing; Allowable Stress and Factor of Safety'),
'sec': '12.3',
'refresh': ['tk-units', 'tk-fbd', 'tk-trig'],
'films': [
 ('_muJSo9l18A', 'start', T('Normal stress from the free-body diagram, with a careful review of units.')),
],
'roadmap': [
 T('Sketch the member and the connection, and mark every load with its size and direction.'),
 T('Cut through the part you care about and draw a free-body diagram of one piece: equilibrium gives the internal force (axial P or shear V) on the cut.'),
 T('Find the area that carries it: the cross-section for normal stress, every sheared plane of a pin or bolt for shear stress (two in double shear), and d × t for bearing.'),
 T('Divide: σ = P/A, τ = V/A, σ_b = P/(d t). Keep forces in N and lengths in mm so the stress comes out in MPa.'),
 T('Compare with the allowable stress, or find the factor of safety FS = failure load / working load, and size the part so FS is at least the one you need.'),
],
'algebra': ['σ = P/A,  τ = V/A,  σ_b = P/(d t)', 'A = πd²/4', '1 MPa = 1 N/mm² = 10⁶ Pa', 'σ_allow = σ_fail/FS,  A_needed = P/σ_allow', 'σ_n = σ cos²θ,  τ_n = σ sin θ cos θ'],
'tryit': dict(q=T('A 20 mm steel rod carries 50 kN in tension. It is held by a 16 mm pin in double shear. Find the normal stress in the rod and the average shear stress in the pin.'),
  given=['A_rod = π(20)²/4 mm²', 'A_pin = π(16)²/4 mm², two shear planes'],
  hint=T('In double shear each of the two planes carries half the load.'),
  sol=['A_rod = 314.2 mm²; σ = 50,000/314.2 = 159.2 MPa', 'A_pin = 201.1 mm²; τ = 50,000/(2 × 201.1) = 124.3 MPa'],
  a=T('σ = 159.2 MPa in the rod; τ = 124.3 MPa in the pin')),
'hints': [
 T('Stress is force over area: 200,000 N over 100 × 100 mm².'),
 T('A single-shear bolt has one plane: A = πd²/4.'),
 T('Bearing area is the projected area d × t, not the curved surface.'),
 T('FS = failure load / working load.'),
],
'quiz_add': [
 Q(T('A 20 mm rod carries 50 kN in tension. Its normal stress is about…'), ['159 MPa', '80 MPa', '318 MPa', '2.5 MPa'], 0, T('50,000/(π × 10²) = 159.2 MPa'), '12.3'),
 Q(T('A 16 mm pin in double shear carries 50 kN. Its average shear stress is about…'), ['124 MPa', '249 MPa', '62 MPa', '196 MPa'], 0,
   T('Two planes: 50,000/(2 × 201.1) = 124.3 MPa'), '12.3'),
 Q(T('A 16 mm pin bears on a 10 mm plate with 50 kN. The bearing stress is…'), ['312.5 MPa', '124 MPa', '50 MPa', '625 MPa'], 0, T('50,000/(16 × 10) = 312.5 MPa'), '12.3'),
 Q(T('A 12 mm bolt in single shear carries 20 kN. τ is about…'), ['177 MPa', '88 MPa', '354 MPa', '53 MPa'], 0, T('20,000/(π × 6²) = 176.8 MPa'), '12.3'),
 Q(T('A 30 mm × 40 mm bar carries 60 kN in tension. σ = …'), ['50 MPa', '2 MPa', '500 MPa', '20 MPa'], 0, T('60,000/1200 = 50 MPa'), '12.3'),
 Q(T('A link fails at 250 MPa and works at 100 MPa. Its factor of safety is…'), ['2.5', '0.4', '150', '350'], 0, T('250/100 = 2.5'), '12.3'),
 Q(T('A rod must carry 90 kN with σ_allow = 150 MPa. The smallest area is…'), ['600 mm²', '1.67 mm²', '13,500 mm²', '60 mm²'], 0, T('90,000/150 = 600 mm²'), '12.3'),
 Q(T('…so the smallest round rod has a diameter of about…'), ['27.6 mm', '13.8 mm', '24.5 mm', '600 mm'], 0, T('d = √(4 × 600/π) = 27.6 mm'), '12.3'),
 Q(T('A bar in uniaxial tension σ is cut at 45°. The shear stress on that plane is…'), ['σ/2', 'σ', '0', '2σ'], 0, T('τ = σ sin 45° cos 45° = σ/2, the largest of any plane'), '12.3'),
 Q(T('The same bar cut at 30° from the cross-section (σ = 100 MPa) has a normal stress of…'), ['75 MPa', '50 MPa', '86.6 MPa', '100 MPa'], 0, T('100 cos² 30° = 75 MPa'), '12.3'),
 TF(T('Normal stress acts parallel to the cut surface.'), False, T('Normal stress acts perpendicular to the surface; shear stress acts along it.'), '12.3'),
 TF(T('Average shear stress in a bolt in double shear is half of what it would be in single shear, for the same load.'), True, T('Two planes share the load, so each carries half.'), '12.3'),
 Q(T('1 N/mm² is the same as…'), ['1 MPa', '1 kPa', '1 GPa', '1 Pa'], 0, T('1 N/mm² = 10⁶ N/m² = 1 MPa'), ('up1', '1.3')),
 Q(T('Why do designers use a factor of safety?'), ['loads, materials and models are uncertain', 'to make parts heavier', 'stress formulas are exact', 'it is required only for wood'], 0,
   T('It covers scatter in strength, unexpected loads and simplifications in the analysis.'), '12.3'),
 Q(T('The internal force on a cut is found from…'), ['equilibrium of one piece', 'the material’s strength', 'the factor of safety', 'the area alone'], 0,
   T('Cut, draw the free-body diagram of one side, and apply ΣF = 0.'), ('up1', '5.7')),
 TF(T('Bearing stress uses the projected area d × t of the hole.'), True, T('The contact pressure is averaged over the projected area.'), '12.3'),
],
'cards_add': [
 C(T('Uniaxial stress'), T('Only one normal stress acts; the others are zero')),
 C(T('Shear stress pairs'), T('Shear on one face comes with equal shear on the face at right angles')),
 C(T('Single shear'), T('One shear plane: τ = V/A')),
 C(T('Bearing area'), T('The projected area d × t of the pin or bolt hole')),
 C(T('Allowable stress'), 'σ_allow = σ_fail/FS'),
 C(T('Sizing a tie'), 'A_needed = P/σ_allow'),
 C(T('Stress on an inclined plane'), 'σ_n = σ cos²θ,  τ_n = σ sin θ cos θ'),
 C(T('Largest shear in uniaxial tension'), T('σ/2, on planes at 45° to the load')),
 C(T('Tension vs compression'), T('Tension pulls the cut faces apart (+); compression pushes them together (−)')),
 C(T('Internal force'), T('Found by cutting the member and applying equilibrium to one piece')),
 C(T('psi and ksi'), '1 ksi = 1000 psi ≈ 6.895 MPa'),
 C(T('Area of a circle'), 'A = πd²/4'),
 C(T('Saint-Venant’s principle'), T('Away from where a load is applied, the stress evens out to P/A')),
 C(T('Ultimate stress'), T('The largest stress a material reaches before it breaks')),
],
'deeper': [
 ('MIT OpenCourseWare: 2.001 Mechanics and Materials I', 'https://ocw.mit.edu/courses/2-001-mechanics-materials-i-fall-2006/', T('Lecture notes and problem sets for the whole course.')),
 ('PhET: Balancing Act', PH + 'balancing-act', T('Practice the equilibrium that gives every internal force.')),
],
}

U = tr_unit(U)  # translation pass (owner OK on the English, Dec 17 2026 10:17 HST)
