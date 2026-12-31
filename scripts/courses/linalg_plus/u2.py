from .common import make
U = make(2,'1.2',refresh=['la-row','la-vector'],
 roadmap=['List the unknowns in a fixed order.', 'Put coefficients and right-hand sides into one augmented matrix.', 'Use invertible row operations; calculate the same operation on the chosen row of the right-hand side.', 'Read the pivots, free parameters, or contradiction. Substitute in the original equations.'],
 algebra=['Rᵢ ↔ Rⱼ', 'Rᵢ ← cRᵢ (c ≠ 0)', 'Rᵢ ← Rᵢ + cRⱼ (i ≠ j)', 'Ax = b'],
 example=('In a sample water-mixing model, x + y = 8 and x + 3y = 14. Find the two contributions.',
          ['Subtract the first row from the second to get 2y = 6.', 'Use y = 3 in x + y = 8.', 'Check x + 3y = 5 + 9 = 14.'], 'x = 5 and y = 3 in the original units.'),
 attempt=('Find all solutions of x + y + z = 4, 2x − y + 2z = 5.',
          ['Subtract 2 times the first row from the second.', 'The resulting second row says −3y = −3.'],
          'Choose z as a free parameter and substitute y in the first equation.',
          ['Find y = 1.', 'The first equation becomes x + z = 3. Write z = t, so x = 3 − t.', 'Substituting in the second gives 2(3 − t) − 1 + 2t = 5.'],
          '(x, y, z) = (3 − t, 1, t) for all real t.'),
 hints=['Add the equations before substituting into either one.', 'Distance = speed × elapsed time; the answer is in meters before conversion.', 'Eliminate the first entry in row 2, then use its pivot to clear the second entry in row 1.', 'Subtract the number of pivot columns from the number of unknowns.'],
 practice=[('Classify x + 2y = 1 and 3x + 6y = 4.','Compare the second equation with three times the first.','No solution: elimination gives 0 = 1.'),
           ('Solve 4x + 2y = 18 and y = 3.','Substitute the second equation into the first.','x = 3, y = 3.')],
 misconception=('Changing only the coefficient matrix is enough.','Repeat each row operation on the right-hand side so the solution set stays the same.'),
 quiz='''
Which ordered pair solves 2x + y = 7 and x − y = 2? | (3, 1) | (2, 3) | (1, 5) | (4, −1) | Adding the equations gives 3x = 9 and then y = 1.
The second equation is 4x − 2y = 8 and the first is 2x − y = 4. What happens if you subtract twice the first from the second? | 0 = 0 | 0 = 4 | x = 4 | y = 2 | The two equations represent the same line.
Two equations have proportional left-hand sides and incompatible right-hand sides. How many solutions do they have? | Zero | One | Two | Infinitely many | An elimination step gives a contradiction.
Which augmented row gives no constraint at all? | [0, 0, 0 : 0] | [0, 0, 0 : 1] | [0, 1, 0 : 0] | [1, 0, 0 : 0] | Only the zero row expresses the identity 0 = 0 and imposes no constraint.
There are 6 variables, 4 pivot columns in the coefficient matrix, and no contradiction. How many free parameters are needed? | 2 | 0 | 4 | 6 | One parameter is needed for each of the 6 − 4 nonpivot columns.
What is the result of R₂ ← R₂ − 3R₁ for rows [2, 1 : 4] and [6, 5 : 14]? | [0, 2 : 2] | [0, 2 : 14] | [0, 8 : 2] | [0, 2 : −2] | The right-hand side changes by −3 × 4 as well.
Which operation is permitted if the leading coefficient in the first row is zero, but the row below has a nonzero coefficient there? | Swap those rows | Divide the first row by zero | Delete both rows | Square the row below | Row swaps are invertible and bring a nonzero pivot into position.
Which condition distinguishes reduced row echelon form from ordinary echelon form? | Every pivot is 1 and is the only nonzero in its column | Every row starts with a nonzero | Every finished system is square | Each free column consists of zeros | Reduced form clears above pivots as well as below.
The equations x + y = 6 and x + y = 6 describe what geometry in the plane? | One line | Two parallel distinct lines | An isolated point | The entire plane | The two equations are identical, so their common solutions lie on one line.
What should you do after finding (x, y) in an exact model? | Substitute it into each original equation | Check only the first reduced row | Divide its components by their sum | Assume it fits if x and y are positive | Substitution in all original equations tests the result directly.
For x + 2y = 5, which parameterization describes all solutions? | (x, y) = (5 − 2t, t) | (x, y) = (5 + 2t, t) | (x, y) = (t, 5 − 2t) | (x, y) = (5, t) | Let y = t and solve the original equation for x.
A consistent linear system has a pivot in every variable column. How many solutions does it have? | Exactly one | None | Two | Infinitely many | No variable is free, and consistency guarantees existence.
What does the coefficient entry in row 3, column 2 tell you? | The multiplier of unknown 2 in equation 3 | The right-hand side of equation 3 | The solution for unknown 2 | The second entry of the third unknown | Row indexes equations; column indexes variables.
Why use back substitution after reaching triangular form? | The last pivot equation isolates one leading unknown | It swaps the meaning of inputs and outputs | It removes the need to read the right-hand side | It makes an inconsistent system consistent | Start at the bottom, then insert each known value into equations above.
For x + y = 3 and x − y = 1, which variable is eliminated when the equations are added? | y | x | Both | Neither | The y terms have coefficients +1 and −1.
How many equations are represented by a 4 × 6 augmented matrix whose last column is the right-hand side? | 4 | 5 | 6 | 10 | Each of the 4 rows is one equation; 5 columns are variable coefficients.
''',
 deck='''
Echelon form | Nonzero rows above zero rows; each leading entry lies right of the leading entry in the preceding row.
Row replacement | Add a multiple of a different row to one row; undo it by subtracting the same multiple.
Equation coefficient | The scalar that multiplies a given unknown in one equation.
Right-hand side | The prescribed vector b in Ax = b; its entries must travel through the same row operations.
Consistent system | A set of equations with at least one simultaneous solution.
Equivalent systems | Systems with exactly the same solution set.
Parametric form | A representation of every solution in terms of one or more free parameters, when present.
Underdetermined linear system | A system with fewer equations than unknowns; if consistent, its solution cannot be unique.
Overdetermined linear system | A system with more equations than unknowns; it may still be consistent.
Pivot search | Find a nonzero candidate before dividing; use a row swap if necessary.
Forward elimination | Clear entries below pivot positions to obtain an echelon or triangular system.
Column picture of Ax = b | Find coefficients x that combine the columns of A into b.
Homogeneous system and existence | A system Ax = 0 always admits x = 0.
Coefficient-column count | The number of unknowns, not including the augmented right-hand side.
''')
