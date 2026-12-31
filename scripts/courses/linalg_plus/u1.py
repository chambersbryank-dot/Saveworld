from .common import make
U = make(1, '2.1', refresh=['la-vector','la-dot'],
 roadmap=['Choose one coordinate frame, component order, and set of units.', 'Add displacements component by component; multiply every component to rescale a vector.', 'Use a dot product for a perpendicular test or to compare directions.', 'Check lengths for nonnegativity and keep direction distinct from displacement magnitude.'],
 algebra=['u + v = (u₁ + v₁, u₂ + v₂)', 'u·v = u₁v₁ + u₂v₂', '‖v‖² = v·v', 'v̂ = v/‖v‖ when v ≠ 0'],
 example=('A coastal survey moves 3 m east and 4 m north, then 3 m west and 8 m north. Find the net displacement and tell whether the two survey legs are perpendicular.',
          ['Use a common east/north frame: (3, 4) and (−3, 8).', 'Add to get (0, 12). The dot product is −9 + 32 = 23 m², so the legs are not perpendicular.'], '12 m north; the legs are not perpendicular.'),
 attempt=('Two sample surface-current components are (2, 1) and (−1, 3) cm/s in an east/north frame. Find their vector sum and its speed.',
          ['Add east to east and north to north.', 'The east component is 2 − 1 = 1 cm/s.'], 'Find the north component, then take the square root of the sum of squared components.',
          ['The north component is 1 + 3 = 4 cm/s.', 'The net vector is (1, 4) cm/s. Its squared length is 1² + 4² = 17 (cm/s)².'], '(1, 4) cm/s; speed √17 cm/s.'),
 hints=['Square the three components before adding them.', 'Multiply entries in matching positions; keep their signs.', 'Two nonzero vectors are perpendicular exactly when their dot product is zero.', 'Divide each component by the same length.'],
 practice=[('Can (4, 7) be a combination of (1, 0) and (1, 1)?','Start with the second component.','Yes: −3(1, 0) + 7(1, 1) = (4, 7).'),
           ('What is the angle between any nonzero vector and its negative?','Their lengths are equal; their dot product has a negative sign.','180°, or π radians.')],
 misconception=('Adding lengths produces the length of the sum.','Add components first. Equal displacements in opposite directions cancel.'),
 quiz='''
A tide-gauge technician moves (4, −1) m and then (−6, 5) m in one coordinate frame. What is the net move? | (−2, 4) m | (10, −6) m | (−2, −4) m | (2, 4) m | Add the east components and the north components separately.
What is 3(−2, 4) − (1, 5)? | (−7, 7) | (−5, 17) | (−7, 17) | (−6, 7) | First scale to (−6, 12), then subtract components.
The components of a displacement are (−4, 3, 12) m. How far apart are its endpoints? | 13 m | 11 m | 19 m | 169 m | The length is √(16 + 9 + 144) = 13 m.
If v ≠ 0, what can v/‖v‖ have in common with v? | Its direction | Its magnitude in every case | The opposite direction | A zero length | Dividing by a positive length rescales without changing direction.
Which vector in the plane is perpendicular to (5, 2)? | (−2, 5) | (2, 5) | (5, −2) | (−5, −2) | The dot product is −10 + 10 = 0.
If a and b are nonzero and a·b < 0, how are they oriented? | Their smaller angle is obtuse | Their smaller angle is acute | They must be perpendicular | They must point in the same direction | The cosine of their smaller angle is negative.
Can (4, 3) lie in the span of (2, 1) alone? | No | Yes, multiply by 2 | Yes, multiply by 3 | Yes, add a second copy of (2, 1) to (4, 3) | Twice (2, 1) is (4, 2), and the first component forces the multiplier to be 2.
Which two vectors span the entire plane? | (1, 2) and (2, 1) | (1, 2) and (2, 4) | (0, 1) and (0, −3) | (1, 0) and (−2, 0) | Only (1, 2) and (2, 1) are not collinear.
What is the dot product of (3, −1) and (2, 4)? | 2 | 10 | −2 | 6 | Multiply matching entries and add: 6 − 4 = 2.
If a·b = 7, what is (−2a)·b? | −14 | −7 | 7 | 14 | A scalar factor in either vector factors out of the dot product.
For two nonzero vectors of lengths 2 and 3, which dot product is impossible? | 7 | 0 | −6 | 6 | The absolute dot product is at most 2 × 3 by Cauchy–Schwarz.
If v = (0, 0), what is v/‖v‖? | Undefined | (0, 0) | (1, 0) | (1, 1) | Its denominator is zero, so the zero vector cannot be normalized.
Which operation always produces a scalar? | Dot product | Addition of equal-length vectors | Scaling a vector | Subtracting a vector from another | A dot product sums matching products to one number.
Which set is the span of an empty list of vectors? | Only the zero vector | Every vector in the ambient space | The empty set | A line through the origin | The empty linear combination has value zero.
A map uses east and north as its coordinate labels. What changes if both components are converted from m to km? | Both components and the numerical length divide by 1000; the direction is unchanged | The direction rotates | The length doubles | Only the east component changes | A unit change rescales both axes by the same positive factor.
Two equal-length displacements point in opposite directions. What is their vector sum? | The zero vector | A vector of twice the length | A unit vector | A perpendicular displacement | Opposite components cancel exactly.
''',
 deck='''
Component | The scalar value of a vector along one chosen coordinate axis.
Coordinate frame | An origin and organized directions used to express positions or displacement components.
Vector subtraction | Adding the negation: u − v = u + (−v).
Net displacement | Final position minus initial position, not the length of the path followed.
Magnitude after rescaling | ‖cv‖ = |c|‖v‖.
Zero vector | The additive identity having every component equal to zero.
Collinear vectors | Vectors on one line through the origin; if one is nonzero, the other is its scalar multiple.
Signed dot product | For nonzero vectors its sign distinguishes acute, right, and obtuse angles.
Triangle inequality | ‖u + v‖ ≤ ‖u‖ + ‖v‖.
Cauchy–Schwarz bound | The absolute value of u·v cannot exceed ‖u‖‖v‖.
Component units | Comparable vector components must use compatible units; the dot product multiplies their units.
Empty linear combination | The sum with no terms, equal to the zero vector.
Coordinate vector eᵢ | A vector with 1 in position i and 0 in every other position.
Norm and squared norm | For v, the squared norm is v·v; the norm is its nonnegative square root.
'''.replace('‖cv‖ = |c|‖v‖.', '‖cv‖ equals the absolute value of c times ‖v‖.'))
