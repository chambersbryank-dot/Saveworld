from .common import make
U = make(9,'5.6',refresh=['la-eigen','la-matrix'],
 roadmap=['Set the transition order and decide whether state vectors are columns.', 'Check nonnegativity and column sums when modeling probability transfers.', 'Use iteration for a few steps or an eigenbasis when valid to analyze repeated steps.', 'Check normalization of a stationary vector and test whether convergence assumptions really hold.'],
 algebra=['A = PDP⁻¹ if P is an invertible eigenbasis', 'Aᵏ = PDᵏP⁻¹', 'pₖ₊₁ = Mpₖ for column-state transitions', 'Mq = q and q₁ + ⋯ + qₙ = 1'],
 example=('A sample habitat model has M = [[0.8, 0.3], [0.2, 0.7]]. Find a stationary distribution.',
          ['Each column sums to 1. Write q₂ = 1 − q₁.', 'From q₁ = 0.8q₁ + 0.3q₂ get 0.2q₁ = 0.3q₂.', 'The ratio q₁:q₂ is 3:2, giving q = (0.6, 0.4).'], '(0.6, 0.4), unchanged by one multiplication with M.'),
 attempt=('A sample system starts in state 1 with p₀ = (1, 0) and updates by M = [[3/4, 1/2], [1/4, 1/2]]. Find p₁ and p₂.',
          ['Columns give the destination probabilities from a starting state.', 'p₁ is column 1 of M: (3/4, 1/4).'],
          'For p₂, combine the first column with weight 3/4 and the second with weight 1/4.',
          ['The first component is (3/4)(3/4) + (1/2)(1/4) = 11/16.', 'The second is (1/4)(3/4) + (1/2)(1/4) = 5/16.', 'The two values are nonnegative and sum to 1.'], 'p₁ = (3/4, 1/4), p₂ = (11/16, 5/16).'),
 hints=['In the column-state convention, add within each column.', 'Solve the fixed-point equation and use a total probability of 1.', 'For each mode, repeated multiplication raises its eigenvalue to a power.', 'For λ = 1, solve (A − I)v = 0 and count independent vectors.'],
 practice=[('If A has an eigenvector with λ = 1/2, by what factor does five applications of A scale that vector?','Raise the eigenvalue to the fifth power.','1/32.'),
           ('Is p = (1/2, 1/2) stationary for the swap matrix [[0, 1], [1, 0]]?','Swap the components.','Yes. The distribution is unchanged, although other initial distributions can alternate rather than converge.')],
 misconception=('The existence of a stationary distribution proves all states converge to it.','A swap matrix is a counterexample: many initial distributions cycle with period two.'),
 quiz='''
When does A = PDP⁻¹ hold with D diagonal and P made of eigenvectors? | When A has a full basis of independent eigenvectors | When its trace is zero | When its entries are nonnegative | Whenever it has at least one eigenvector | P must be invertible; its columns must form an eigenbasis.
For P = [v₁ v₂], which choice of D is correct? | diag(λ₁, λ₂), matching that column order | diag(λ₂, λ₁) regardless of order | The matrix of all ones | The transpose of P | AP = PD scales matching eigenvector columns by corresponding eigenvalues.
If A = PDP⁻¹, which expression equals A⁴? | PD⁴P⁻¹ | P⁴DP⁻¹ | DP⁴D⁻¹ | P⁻¹D⁴P | Adjacent P⁻¹P cancel in repeated multiplication.
For D = diag(2, −1), what is D³? | diag(8, −1) | diag(6, −3) | diag(8, 1) | diag(2, −1) | Cube each diagonal entry, keeping the sign for an odd power.
A mode has eigenvalue 0.8. What happens to a state along that mode under repeated updates? | Its amplitude decays | Its amplitude grows without bound | Its amplitude is constant | Its sign flips at each step | Repeated updates scale it by 0.8ᵏ, which tends to zero.
A mode has eigenvalue −1. What happens to its nonzero amplitude under repeated updates? | It alternates sign without shrinking | It decays monotonically to zero | It grows without bound | It jumps to zero after two steps | Powers of −1 alternate between 1 and −1.
Which matrix is a transition matrix for column-state probabilities? | [[0.6, 0.2], [0.4, 0.8]] | [[0.6, 0.2], [0.2, 0.6]] | [[1.2, 0.3], [−0.2, 0.7]] | [[0.6, 0.7], [0.4, 0.1]] | All entries are nonnegative, and the column sums are 0.6 + 0.4 = 1 and 0.2 + 0.8 = 1.
For column-state probabilities, what does M₂₁ mean? | Probability of going to state 2 from state 1 | Probability of going to state 1 from state 2 | Probability of staying in state 2 | Total probability in state 1 | The destination is the row; the starting state is the column.
For a column-stochastic M, which quantity remains 1 if it begins at 1? | Sum of a probability vector’s components | Product of a probability vector’s components | Largest matrix entry | Trace of the probability vector | Column sums preserve the total probability.
What is the defining equation of a stationary column-state distribution q? | Mq = q | Mq = 0 | qᵀq = 0 | M = qI | A stationary distribution does not change after one update.
Which is a stationary probability distribution for [[1, 0], [0, 1]]? | Every nonnegative vector with components summing to 1 | Only (1, 0) | Only (0, 1) | No distribution | The identity never changes a state.
The transition matrix swaps two states on each step. Starting from (1, 0), what is the state after three steps? | (0, 1) | (1, 0) | (1/2, 1/2) | (0, 0) | An odd number of swaps moves the starting state to the opposite state.
If transition columns are identical and equal to (2/3, 1/3), what is the distribution after one step for any valid initial distribution? | (2/3, 1/3) | (1/3, 2/3) | The initial distribution | (1, 1) | The output is that column multiplied by the sum of initial probabilities, which is 1.
For M = [[3/4, 1/4], [1/4, 3/4]], what is a stationary distribution? | (1/2, 1/2) | (1, 0) | (0, 1) | (1/4, 3/4) | Symmetry gives balance; multiplication returns (1/2, 1/2).
A 2 × 2 matrix has a repeated eigenvalue and two independent eigenvectors. Can it be diagonalized? | Yes | No, repeated roots prevent diagonalization | Only if it is singular | Only over the complex numbers | Two independent eigenvectors form a basis in two dimensions.
Why distinguish a data-fitted transition model from actual habitat observations? | Its probabilities describe the model under assumptions; it may miss processes or change over time | Its states have no meaning when probabilities sum to 1 | Its predictions cannot depend on the starting state | Stationarity proves the real habitat is unchanged | The matrix is a simplified model, not direct evidence that a system stays fixed.
''',
 deck='''
Diagonalizable matrix | A square matrix with an eigenbasis over the field being used.
Eigenbasis matrix P | The matrix whose columns are independent eigenvectors corresponding to the order used in D.
Diagonal powers | Raise each diagonal entry separately to form Dᵏ for nonnegative integer k.
Column-state convention | Keep the state in a column and multiply by the transition matrix on its left.
Transition-matrix entry | Probability of reaching the row’s state in one step from the column’s state.
Conserved probability mass | The components of a probability state vector sum to 1 after every valid transition.
Absorbing state | A state that transitions to itself with probability 1.
Periodic chain | A chain with cycling behavior; a unique stationary distribution alone need not imply convergence.
Stationarity versus convergence | Stationarity means update leaves q fixed; convergence describes what happens to the sequence from a starting state.
Transient evolution | Changes from a specified initial state before any limiting behavior is reached.
Stable discrete eigenmode | A direction with λ of absolute value less than 1; its amplitude tends to zero under repeated updates.
Undamped alternating mode | An eigenmode with λ = −1 whose amplitude changes sign each step without shrinking.
Symmetric diagonalization | A real symmetric matrix admits an orthonormal basis of eigenvectors and a real diagonal eigenvalue matrix.
Transition model validation | Compare predicted distributions against separate observations rather than declaring a good fit from normalization alone.
''')
