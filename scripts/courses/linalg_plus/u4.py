from .common import make
U = make(4,'1.1',refresh=['la-matrix','la-row'],
 roadmap=['Choose the sector or flow order and specify units.', 'Distinguish quantities flowing internally from quantities demanded externally.', 'Write one balance equation per sector, node, or conserved element.', 'Solve and check the original balance; reject a result that violates the physical assumptions.'],
 algebra=['x = Ax + d', '(I − A)x = d', 'footprint = e·x', 'sum of inflows = sum of outflows'],
 example=('In a sample sorting system, A = [[0, 1/4], [1/2, 0]] and final demand d = (14, 7) tonnes per day. Find the gross outputs.',
          ['The equations are x₁ = x₂/4 + 14 and x₂ = x₁/2 + 7.', 'Substitute the second equation into the first: 7x₁/8 = 63/4.', 'Then x₁ = 18 and x₂ = 16. Check 18 − 16/4 = 14 and 16 − 18/2 = 7.'], '(18, 16) tonnes per day.'),
 attempt=('In a one-sector teaching model, producing one unit consumes 20% of a unit in the same sector. Final demand is 48 units. How much must be produced, and how much is used internally?',
          ['Let x be gross output in units.', 'Internal use is 0.20x; the balance is x = 0.20x + 48.'],
          'Subtract internal use from both sides before dividing.',
          ['0.80x = 48, so x = 60.', 'Internal use is 0.20 × 60 = 12; external demand gets the remaining 48.'], '60 units gross, of which 12 are used internally.'),
 hints=['Read column 2 of the total requirements matrix, not the direct-use matrix.','Begin with x = 0.25x + 300.','Add all inflows, and subtract the known outflow.','Balance hydrogen and oxygen with integer coefficients without changing any subscripts.'],
 practice=[('Inflows to a junction are 2.6 and 1.4 L/s; one outlet carries 1.2 L/s. Assume no accumulation. Find the other outlet.','Apply the flow balance in L/s.','2.8 L/s.'),
           ('A sample two-sector output is (30, 20) items and impact intensities are (2, 4) kg CO₂ per item by sector. Find the modeled impact.','Multiply the output and intensity of each sector before adding.','140 kg CO₂.')],
 misconception=('A column in a consumption matrix measures total upstream requirements.','The consumption matrix gives direct inputs only. The total requirements matrix includes indirect inputs too.'),
 quiz='''
In a two-sector model, a₂₁ = 0.3. What does it measure? | Input from sector 2 per unit of output of sector 1 | Final demand for sector 2 | Input from sector 1 per unit of output of sector 2 | Total output of sector 1 | The row is the supplying sector and the column is the producing sector.
Which vector gives demand outside the modeled industries in x = Ax + d? | d | x | Ax | x − d | d denotes final demand; Ax represents internal use.
If A = 0 in the model, what is gross output x? | d | 0 | 2d | −d | There is no intermediate demand to add.
One sector uses 1/5 of its output to produce output. If final demand is 40 units, what is gross output? | 50 units | 32 units | 40 units | 48 units | Solve (1 − 1/5)x = 40.
One sector produces 80 units and uses 25% internally. What remains for final demand? | 60 units | 20 units | 80 units | 100 units | Internal use is 20 units, leaving 60.
For a sample output vector (10, 30) tonnes and matching footprint intensities (1, 2) kg per tonne, what is the footprint? | 70 kg | 40 kg | 80 kg | 50 kg | Weight the sector outputs: 10 × 1 + 30 × 2 = 70.
Which operation turns a model output vector into a scalar footprint with two different sector intensities? | Dot it with the intensity vector | Add the two vectors | Divide by the sum of output | Take the determinant of the output vector | Each sector’s quantity is multiplied by its own intensity.
A node receives 12 and 8 L/s and has known outputs of 5 and 7 L/s. With no accumulation, what flow remains for a third outlet? | 8 L/s | 12 L/s | 20 L/s | 32 L/s | Inflow totals 20; the known outlets total 12.
A junction receives 10 L/s and sends out 11 L/s. Ignoring losses, what is its instantaneous storage rate? | −1 L/s | +1 L/s | 0 L/s | 21 L/s | Storage changes at inflow minus outflow.
How many oxygen atoms are in 3CO₂? | 6 | 2 | 3 | 9 | Three molecules each contain two oxygen atoms.
Which integer coefficient list balances N₂ + H₂ → NH₃ in the stated order? | 1, 3, 2 | 1, 2, 3 | 2, 1, 3 | 1, 1, 1 | Two nitrogen atoms require 2NH₃, which has six hydrogen atoms.
When balancing a chemical reaction, what can you change? | The coefficients in front of species | Atomic subscripts inside a species | The identity of the elements | The number of atoms represented by a subscript | Coefficients change amounts, not the chemical formula of a species.
For a closed network with directed internal edges, why do the node-balance equations add to zero? | Every edge appears once as inflow and once as outflow | All flows are individually zero | Every edge is counted twice as inflow | A network cannot make an equation | Internal transfers cancel across the full system.
If a nonnegative consumption matrix has every column sum below 1, what can you conclude? | Its spectral radius is below 1 | Its determinant is negative | It must be symmetric | A = I | The maximum column sum bounds the spectral radius.
If direct coefficients stay fixed and x solves (I − A)x = d, what gross output solves the model for demand 2d? | 2x | x + d | x/2 | x² entrywise | The balance equations are linear in the output and demand.
Which observation would make a fixed-coefficient model less credible at large production levels? | Input proportions change sharply when capacity is reached | The demand and output use the same units | The measured ratios remain stable | Input and output totals balance | The model assumes the same inputs per unit across the range used.
''',
 deck='''
Final demand | Demand outside the modeled production sectors, represented by d.
Gross output | Production needed for both final demand and modeled intermediate use.
Intermediate demand | Inputs consumed by production within the modeled system, represented by Ax.
Physical bill of materials | A list of quantities of direct inputs needed for a specified quantity of output.
Supplying sector index | The row index of a coefficient aᵢⱼ.
Producing sector index | The column index of a coefficient aᵢⱼ.
Footprint intensity | Modeled impact per unit of a sector’s output, such as kg CO₂ per dollar.
Direct versus total requirements | Direct requirements count immediate inputs; total requirements include upstream inputs.
Conservation with storage | Inflow minus outflow equals the rate of accumulation when other gains or losses are absent.
Incidence matrix | A signed matrix recording which directed edge enters or leaves each node.
Boundary flow | A transfer across the edge of the modeled system rather than between two modeled nodes.
Balancing coefficients | Numbers multiplying unchanged species formulas to conserve each type of atom.
Fixed-coefficient assumption | Input ratios are treated as constant across the operating range studied.
Feasible gross output | A solution compatible with constraints such as nonnegative production and capacity when modeled.
''')

from .course import CHEM, IO, MIT_LESSONS
for i in (0, 1, 2, 3, 4, 5, 6, 13, 14, 15):
    U['quiz_add'][i]['sec'] = IO
for i in (7, 8, 12):
    U['quiz_add'][i]['sec'] = MIT_LESSONS[4][2]
for i in (9, 10, 11):
    U['quiz_add'][i]['sec'] = CHEM
U['quiz_sec'] = {1: IO, 2: IO, 3: IO, 4: CHEM}
U['deeper'] += [('OpenStax Chemistry 2e: Writing and balancing chemical equations', CHEM,
                 {'en':'Review why coefficients change amounts while subscripts identify species.'})]
