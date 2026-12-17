"""Unit 7: Stress Transformation, Mohr’s Circle, Failure Theories and Fatigue. English first (Dec 17 2026); every numeric answer worked
by hand and re-computed in Python before it went in."""
from .common import T, Q, TF, C, tr_unit
from .course import L15, L17

U = {
'title': T('Stress Transformation, Mohr’s Circle, Failure Theories and Fatigue'),
'sec': L15,
'refresh': ['tk-trig', 'tk-units', 'tk-prop'],
'films': [
 ('q3xpMLFnGeY', 'start', T('Mohr’s circle step by step: principal stresses and the largest in-plane shear.')),
],
'roadmap': [
 T('Find σ_x, σ_y and τ_xy at the point from the loads (axial, bending, torsion, pressure), with their signs.'),
 T('Plot Mohr’s circle: center C = (σ_x + σ_y)/2, radius R = √[((σ_x − σ_y)/2)² + τ_xy²].'),
 T('Read the principal stresses σ₁,₂ = C ± R and the largest in-plane shear R; the principal planes are at θ_p from tan 2θ_p = 2τ_xy/(σ_x − σ_y).'),
 T('For a ductile material, compare with yield: Tresca uses the largest shear (σ_max − σ_min)/2, von Mises uses σ_vm = √(σ₁² − σ₁σ₂ + σ₂²) in plane stress.'),
 T('Factor of safety FS = σ_Y/σ_vm (or σ_Y/(σ₁ − σ₂) for Tresca with σ₁ > 0 > σ₂). If the load repeats millions of times, check fatigue too.'),
],
'algebra': ['C = (σ_x + σ_y)/2,  R = √[((σ_x − σ_y)/2)² + τ_xy²]', 'σ₁,₂ = C ± R,  τ_max,in-plane = R', 'tan 2θ_p = 2τ_xy/(σ_x − σ_y)',
            'σ_x′ = C + ((σ_x − σ_y)/2) cos 2θ + τ_xy sin 2θ', 'σ_vm = √(σ_x² − σ_xσ_y + σ_y² + 3τ_xy²)'],
'tryit': dict(q=T('A point has σ_x = 80 MPa, σ_y = −20 MPa and τ_xy = 30 MPa. Find the principal stresses, the principal angle and the von Mises stress.'),
  given=['C = (80 − 20)/2 = 30 MPa', 'R = √(50² + 30²) MPa'],
  hint=T('R comes from the half-difference 50 MPa and the shear 30 MPa, like a right triangle.'),
  sol=['R = 58.31 MPa; σ₁ = 30 + 58.31 = 88.31 MPa; σ₂ = 30 − 58.31 = −28.31 MPa', 'tan 2θ_p = 60/100: θ_p = 15.5°', 'σ_vm = √(80² + 80 × 20 + 20² + 3 × 30²) = 105.4 MPa'],
  a=T('σ₁ = 88.3 MPa, σ₂ = −28.3 MPa at θ_p = 15.5°; σ_vm = 105.4 MPa')),
'hints': [
 T('Pure shear plots as a circle centered at the origin with radius τ.'),
 T('Uniaxial σ: the circle runs from 0 to σ; its radius is the largest shear.'),
 T('σ_vm = √(σ² + 3τ²) for one normal stress and one shear stress.'),
 T('Seconds in 20 years: 20 × 365.25 × 86,400.'),
],
'quiz_add': [
 Q(T('σ_x = 80, σ_y = −20 and τ_xy = 30 MPa. The radius of Mohr’s circle is about…'), ['58.3 MPa', '50 MPa', '30 MPa', '80 MPa'], 0, T('√(50² + 30²)'), L15),
 Q(T('…so σ₁ is about…'), ['88.3 MPa', '80 MPa', '58.3 MPa', '110 MPa'], 0, T('C + R = 30 + 58.3'), L15),
 Q(T('…and σ₂ is about…'), ['−28.3 MPa', '−20 MPa', '28.3 MPa', '−58.3 MPa'], 0, T('C − R = 30 − 58.3'), L15),
 Q(T('…and the principal planes are turned from x by about…'), ['15.5°', '31.0°', '45°', '59.0°'], 0, T('tan 2θ_p = 60/100, 2θ_p = 31.0°'), L15),
 Q(T('For that point the von Mises stress is about…'), ['105 MPa', '88 MPa', '117 MPa', '58 MPa'], 0, T('√(80² + 80 × 20 + 20² + 3 × 900) = 105.4 MPa'), L17),
 Q(T('With σ_Y = 250 MPa, the von Mises factor of safety is about…'), ['2.4', '2.1', '2.8', '4.3'], 0, T('250/105.4 = 2.37'), L17),
 Q(T('…and the Tresca factor of safety is about…'), ['2.1', '2.4', '2.8', '4.3'], 0, T('250/(88.3 + 28.3) = 2.14: Tresca is the more cautious of the two.'), L17),
 Q(T('Rotating the element by 30° from x (same stresses) gives σ_x′ of about…'), ['81.0 MPa', '30 MPa', '58.3 MPa', '−21.0 MPa'], 0, T('30 + 50 cos 60° + 30 sin 60° = 81.0 MPa'), L15),
 TF(T('σ_x + σ_y is the same in every orientation.'), True, T('It is an invariant: the center of Mohr’s circle does not move.'), L15),
 TF(T('A rotation θ of the element is a rotation 2θ on Mohr’s circle.'), True, T('That is why principal and maximum-shear planes, 90° apart on the circle, are 45° apart on the element.'), L15),
 Q(T('Equal biaxial stress σ_x = σ_y = 100 MPa, τ_xy = 0, gives a Mohr’s circle that is…'), ['a single point', 'centered at 0', 'of radius 100 MPa', 'of radius 50 MPa'], 0,
   T('R = 0: every plane carries 100 MPa and no in-plane shear.'), L15),
 Q(T('σ_x = 100, σ_y = −100 MPa, τ_xy = 0: the von Mises stress is about…'), ['173 MPa', '100 MPa', '200 MPa', '0'], 0, T('√(100² + 100² + 100²) = 173.2 MPa'), L17),
 Q(T('A shaft surface has σ = 120 MPa from bending and τ = 50 MPa from torsion. σ_vm is about…'), ['148 MPa', '170 MPa', '138 MPa', '130 MPa'], 0, T('√(120² + 3 × 50²) = 148.0 MPa'), L17),
 Q(T('Brittle materials are usually checked with…'), ['the maximum normal stress', 'von Mises', 'Tresca', 'the bearing stress'], 0, T('They break when σ₁ reaches the ultimate tensile stress.'), L17),
 TF(T('A part can fail by fatigue at stresses well below its yield stress.'), True, T('Repeated cycles grow a crack a little each time.'), L17),
 Q(T('An S–N curve plots…'), ['stress amplitude against cycles to failure', 'stress against strain', 'shear against normal stress', 'load against deflection'], 0,
   T('Steels show an endurance limit: below it the part survives indefinitely.'), L17),
],
'cards_add': [
 C(T('Center of Mohr’s circle'), 'C = (σ_x + σ_y)/2'),
 C(T('Principal angle'), 'tan 2θ_p = 2τ_xy/(σ_x − σ_y)'),
 C(T('Rotated normal stress'), 'σ_x′ = C + ((σ_x − σ_y)/2) cos 2θ + τ_xy sin 2θ'),
 C(T('Rotated shear stress'), 'τ_x′y′ = −((σ_x − σ_y)/2) sin 2θ + τ_xy cos 2θ'),
 C(T('Stress invariant'), 'σ_x + σ_y = σ₁ + σ₂ in every orientation'),
 C(T('Angle on Mohr’s circle'), T('2θ on the circle for θ on the element')),
 C(T('Plane stress'), T('σ_z = τ_xz = τ_yz = 0: thin plates and free surfaces')),
 C(T('Absolute maximum shear'), T('In plane stress with σ₁ and σ₂ the same sign: σ₁/2 (the third principal stress is 0)')),
 C(T('Von Mises in plane stress'), 'σ_vm = √(σ₁² − σ₁σ₂ + σ₂²)'),
 C(T('Brittle failure check'), T('Maximum normal stress: σ₁ ≤ σ_ult')),
 C(T('Tresca vs von Mises'), T('Tresca is a little more cautious: it predicts yield at up to 15% lower stress')),
 C(T('S–N curve'), T('Stress amplitude against the number of cycles to failure')),
 C(T('Endurance limit'), T('For many steels, a stress amplitude below which fatigue does not occur')),
 C(T('Fatigue crack start'), T('Usually at a surface notch, hole or scratch, where stress concentrates')),
],
'deeper': [
 ('MIT OpenCourseWare: 2.001, Lectures 16 and 17', L15, T('Stress and strain transformations and principal stresses.')),
 ('MIT OpenCourseWare: 2.001, Lecture 18', L17, T('Failure of materials, with examples.')),
],
}

U = tr_unit(U)  # translation pass (owner OK on the English, Dec 17 2026 10:17 HST)
