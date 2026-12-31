"""Course refreshers: original examples, linked readings, and separate practice hints."""
from .common import T, worked, context

def panel(id, label, read, explain, tex, accessible, example, practice, mistake):
    return dict(id='la-' + id, title=T(label), short=T(label), read=read, explain=list(map(T, explain)), tex=tex, textx=accessible,
                examples=[worked(*example)], practice=context(practice), mistake=tuple(map(T,mistake)))

PANELS = [
 panel('vector','Vector components and scaling','2.1',
       ['A vector records a component for each coordinate direction. Add components only after putting them in the same order and unit system. A negative sign tells direction along a coordinate axis.'],
       r'\mathbf{u}+\mathbf{v}=(u_1+v_1,u_2+v_2)', 'u + v equals (u₁ + v₁, u₂ + v₂)',
       ('Add (3, 2) and (−1, 5).',['For the first component, 3 − 1 = 2.','For the second, 2 + 5 = 7.'],'(2, 7).'),
       [('Find 2(−2, 3).','Multiply both components by 2.','(−4, 6).')],
       ('It is fine to add components measured in different units without converting.','Convert to compatible units first, and make sure the two coordinate frames agree.')),
 panel('dot','Dot products and lengths','6.1',
       ['Multiply matching components then add the products. The dot product of a vector with itself is its squared length. For nonzero vectors, a zero dot product means their directions are perpendicular.'],
       r'\mathbf{u}\cdot\mathbf{v}=\sum_{i=1}^{n}u_i v_i', 'u dot v is the sum of uᵢ times vᵢ.',
       ('Are (2, −1) and (2, 4) perpendicular?',['Compute (2)(2) + (−1)(4) = 0.','Both vectors are nonzero.'],'Yes, the directions are perpendicular.'),
       [('Find the length of (−8, 6).','Take the square root after summing the squares.','10.')],
       ('Taking absolute values of the dot-product terms keeps the result correct.','Keep every sign; cancellation can be exactly what makes a sum zero.')),
 panel('row','Equation balances and row operations','1.2',
       ['A row in an augmented matrix represents an equation. Swap rows, scale a row by a nonzero number, or add a multiple of one row to a different row. All three operations are reversible.'],
       r'R_2\gets R_2-2R_1', 'Replace the second row with the second row minus twice the first.',
       ('Eliminate x from x + y = 3 and 2x + 3y = 8.',['Subtract two copies of the first equation from the second: y = 2.','Use y = 2 in the first equation to get x = 1.'],'(x, y) = (1, 2).'),
       [('Use one elimination step in x + y = 4 and x − y = 2.','Add the two equations to eliminate y.','2x = 6, so x = 3 and y = 1.')],
       ('Only coefficients on the left get row operations.','Apply the operation to both sides, including the augmented column.')),
 panel('matrix','Matrix sizes, products and transposes','3.4',
       ['In A times B, columns of A match rows of B. To find a single entry, use the row of A and column of B at the desired indexes. Transposing exchanges rows and columns.'],
       r'(AB)_{ij}=\sum_k A_{ik}B_{kj}', 'Entry i,j of AB is the dot product of row i of A and column j of B.',
       ('Find [[2, 3], [1, 0]](4, 5)ᵀ.',['Use row 1: 2 × 4 + 3 × 5 = 23.','Use row 2: 1 × 4 + 0 × 5 = 4.'],'(23, 4)ᵀ.'),
       [('What size is the product (2 × 3)(3 × 7)?','Check that the two inner sizes agree.','2 × 7.')],
       ('If AB exists, BA must exist.','Check the inner sizes for each order separately; even if both exist, the products can differ.')),
 panel('eigen','Eigenpairs and repeated updates','5.1',
       ['An eigenvector points along a line that a square matrix maps back to itself or to zero. The eigenvalue is the signed scale factor. The vector must be nonzero.'],
       r'A\mathbf{v}=\lambda\mathbf{v}', 'Av equals lambda times v, where v is nonzero.',
       ('Verify an eigenpair for A = diag(3, −1) using v = (0, 2).',['Multiply to obtain Av = (0, −2).','This equals −1 times the nonzero input.'],'λ = −1 for v = (0, 2).'),
       [('If Av = 2v, what is A⁴v?','Each application multiplies this fixed direction by 2.','16v.')],
       ('Every vector belongs to an eigenline of a given matrix.','An eigenvector must satisfy the same scalar ratio across all its components; most individual directions need not be eigenvectors.')),
]
