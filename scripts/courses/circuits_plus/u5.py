"""Unit 5: Operational Amplifiers. English first (Dec 16 2026); every numeric answer worked by hand and re-computed in Python before it went in.
No OpenStax section covers op amps, so the unit and its quiz cite MIT OCW 6.002 Lecture 19 (CFG['web'])."""
from .common import T, Q, TF, C, tr_unit

PH = 'https://phet.colorado.edu/en/simulations/'
L19 = 'https://ocw.mit.edu/courses/6-002-circuits-and-electronics-spring-2007/resources/lecture-19/'
U = {
'title': T('Operational Amplifiers'),
'sec': L19,
'refresh': ['tk-units'],
'films': [
 ('V0z_f7qxLcY', 'start', T('The op-amp abstraction: a huge gain plus negative feedback gives circuits whose gain depends only on two resistors.')),
 ('2SwT6JnfCq8', 'start', T('Op-amp circuits in action: inverting and non-inverting amplifiers, adders and integrators built from the same rules.')),
],
'roadmap': [
 T('Check for negative feedback (a path from the output back to the − input). Only then do the two ideal rules hold.'),
 T('Rule 1: no current flows into either input. Rule 2: the two input voltages are equal (v₋ = v₊).'),
 T('Write KCL at the − input, using v₋ = v₊ (0 V when + is grounded).'),
 T('Solve for v_o, then compare with the supply rails: the output cannot go beyond them (it saturates).'),
 T('Check the sign and size: inverting gives −R_f/R_in, non-inverting gives 1 + R_f/R₁, a follower gives exactly 1.'),
],
'algebra': ['Inverting: v_o = −(R_f/R_in)v_in', 'Non-inverting: v_o = (1 + R_f/R₁)v_in', 'Summing: v_o = −R_f(v₁/R₁ + v₂/R₂ + …)',
            'Difference (matched): v_o = (R₂/R₁)(v₂ − v₁)', '|v_o| ≤ supply rail'],
'tryit': dict(q=T('A summing amplifier has R_f = 10 kΩ and inputs v₁ = 0.5 V through 5 kΩ and v₂ = −0.2 V through 2 kΩ. Find v_o.'),
  given=['v_o = −R_f(v₁/R₁ + v₂/R₂)'],
  hint=T('Each input adds its own −R_f/R_k times its voltage.'),
  sol=['v₁ term: −(10/5) × 0.5 = −1.0 V', 'v₂ term: −(10/2) × (−0.2) = +1.0 V', 'v_o = −1.0 + 1.0 = 0 V'],
  a=T('v_o = 0 V: the two inputs cancel')),
'hints': [
 T('Inverting gain: −R_f/R_in.'),
 T('A follower copies its input: gain 1.'),
 T('Multiply the gains of the stages.'),
 T('v_o = (R₂/R₁)(v₂ − v₁) for a matched difference amplifier.'),
],
'quiz_add': [
 Q(T('A non-inverting amplifier has R_f = 90 kΩ and R₁ = 10 kΩ. Its gain is…'), ['10', '9', '−9', '0.9'], 0, T('1 + R_f/R₁ = 1 + 9 = 10'), L19),
 Q(T('An inverting amplifier with gain −5 has R_in = 2 kΩ. R_f is…'), ['10 kΩ', '0.4 kΩ', '7 kΩ', '2.5 kΩ'], 0, T('R_f = 5 × R_in = 10 kΩ'), L19),
 Q(T('An inverting amplifier with gain −20 on ±12 V supplies gets v_in = 1 V. The output is about…'), ['−12 V (saturated)', '−20 V', '+12 V', '0 V'], 0,
   T('−20 × 1 = −20 V is beyond the −12 V rail, so the output saturates near −12 V.'), L19),
 TF(T('The ideal-op-amp rule v₋ = v₊ holds whenever the op amp has negative feedback and is not saturated.'), True,
    T('The huge open-loop gain drives the inputs together through the feedback path.'), L19),
 Q(T('The current into the inputs of an ideal op amp is…'), ['zero', 'v_in/R_in', 'very large', 'equal to the output current'], 0,
   T('An ideal op amp has infinite input resistance.'), L19),
 Q(T('A summing amplifier with R_f = 20 kΩ and two 10 kΩ inputs at 0.3 V and 0.2 V gives…'), ['−1.0 V', '+1.0 V', '−0.5 V', '−2.0 V'], 0,
   T('v_o = −2(0.3 + 0.2) = −1.0 V'), L19),
 Q(T('The input resistance seen by the source of an inverting amplifier is…'), ['R_in', 'infinite', 'R_f', 'zero'], 0,
   T('The − input is a virtual ground, so the source sees R_in to 0 V.'), L19),
 Q(T('Why use a voltage follower if its gain is 1?'), ['To buffer: it draws almost no current from the source yet can drive a load', 'To double the voltage', 'To invert the signal', 'To filter the signal'], 0,
   T('It isolates a weak source (a sensor) from the load.'), L19),
 Q(T('A difference amplifier with R₂/R₁ = 10 has v₂ = 2.05 V and v₁ = 2.00 V. Its output is…'), ['0.5 V', '20.5 V', '−0.5 V', '0.05 V'], 0,
   T('10 × (2.05 − 2.00) = 0.5 V: the common 2 V is rejected'), L19),
 TF(T('Swapping the + and − inputs of a working inverting amplifier keeps it working, just with the opposite sign.'), False,
    T('The feedback would then be positive and the output would run to a rail.'), L19),
 Q(T('Two cascaded stages have gains of −4 and −5. The overall gain is…'), ['20', '−20', '−9', '1.25'], 0, T('(−4)(−5) = 20'), L19),
 Q(T('An integrator uses a capacitor in place of…'), ['R_f in an inverting amplifier', 'R_in in an inverting amplifier', 'the power supply', 'the + input'], 0,
   T('Then v_o = −(1/RC)∫v_in dt.'), L19),
 Q(T('A 1 V step goes into an inverting integrator with R = 10 kΩ and C = 1 µF. After 5 ms the output is…'), ['−0.5 V', '−5 V', '+0.5 V', '−0.05 V'], 0,
   T('v_o = −(1/RC)·v·t = −(1/0.01) × 1 × 0.005 = −0.5 V'), L19),
 Q(T('A sensor gives 0 to 50 mV. To fill a 0 to 3.3 V converter input you need a non-inverting gain of…'), ['66', '6.6', '660', '33'], 0,
   T('3.3/0.050 = 66'), L19),
 TF(T('An op amp’s output current comes from its power supply, not from its inputs.'), True, T('The inputs draw almost nothing; the supply pins provide the output power.'), L19),
 Q(T('Smart meters and line sensors use op-amp stages mainly to…'), ['scale small sensor signals up to a range a converter can read', 'store energy', 'raise the line voltage', 'replace transformers'], 0,
   T('Amplifiers fit a small current-sensor or divider signal to the input range of an analog-to-digital converter.'), L19),
],
'cards_add': [
 C(T('Golden rule 1'), T('No current flows into the inputs')),
 C(T('Golden rule 2 (with negative feedback)'), 'v₋ = v₊'),
 C(T('Virtual ground'), T('The − input of an inverting amplifier sits at 0 V without being connected to ground')),
 C(T('Inverting gain'), '−R_f/R_in'),
 C(T('Non-inverting gain'), '1 + R_f/R₁'),
 C(T('Summing amplifier'), 'v_o = −R_f Σ vₖ/Rₖ'),
 C(T('Difference amplifier (matched)'), 'v_o = (R₂/R₁)(v₂ − v₁)'),
 C(T('Op-amp integrator: feedback part'), T('A capacitor takes R_f’s place, so its current C dv/dt matches v_in/R.')),  # Dec 17: was a second "Integrator" card (Unit 6 has it)
 C(T('Differentiator'), 'v_o = −RC dv_in/dt'),
 C(T('Cascaded stages'), T('Multiply the gains (with ideal op amps)')),
 C(T('Buffer'), T('A follower that isolates a source from its load')),
 C(T('Open-loop gain'), T('Very large (often 10⁵ or more) in a real op amp')),
 C(T('Positive feedback'), T('Drives the output to a rail: used in comparators, not amplifiers')),
 C(T('Rails'), T('The supply voltages that limit the output swing')),
],
'deeper': [
 ('MIT OpenCourseWare: 6.002 Lecture 19', L19, T('The op-amp abstraction, with lecture notes.')),
 ('MIT OpenCourseWare: 6.002 Circuits and Electronics', 'https://ocw.mit.edu/courses/6-002-circuits-and-electronics-spring-2007/', T('More op-amp circuits in Lectures 20 and 21, with problem sets.')),
],
}

U = tr_unit(U)  # translation pass (owner OK on the English, Dec 20 2026 10:13 HST)
