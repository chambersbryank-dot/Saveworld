# Aerodynamics I (AERO 310), English: verification table

Made by `python3 scripts/courses/aero1_plus/checks.py --table` from the built page and banks in the same commit. Values are recomputed in checks.py without the formulas in aero1.py.

## Correction ledger: AERO1-001 and AERO1-002 (English)

| File / Section | Item Checked | Published Value | Recalculated Value | Status | Fix Required |
|---|---|---|---|---|---|
| AERO1-001a · Unit 2 key concept, caption, practice 2 and 4, Q4, Q13, cards, formula sheet | C_p = 1 − (V/V∞)² | No full scope | (p − p∞)/q∞ equals 1 − (V/V∞)² only for steady, inviscid, incompressible, level flow with one total pressure; stated in each place. 1 − 1.5² = −1.25; 1 − 2² = −3 | Pass | None |
| AERO1-001b · Unit 3 key concepts, captions, Example 3.3, Try it 3.2, cards, formula sheet | Mass flow; wake survey | ρAV with "average speed"; wake drag with pressure condition only | ṁ = ∫ρV_n dA; ρAV for uniform density and average normal speed. Wake: fixed control volume, steady, pressure recovered, no net force on the far sides. 7.35 and 12.3 N/m unchanged | Pass | None |
| AERO1-001c · Unit 7 key concepts, misconception, planet text, Q9, Q16, Q19, cards; Unit 1 Q and card | D_i = L²/(qπeb²) | "Same lift and dynamic pressure" | Same b and e also needed; doubling q gives 1/2. Q19 now asks about induced drag only and names the other parts of total drag and the extra weight | Pass | None |
| AERO1-001d · Unit 8 key concept, cards | Similarity | Re, M, shape, attitude, roughness | Gas properties, wall and stream conditions and every governing group added | Pass | None |
| AERO1-001e · Unit 10 key concepts, misconceptions, Example 10.4, planet text, Q1, Q9, Q11, Q16 to Q20, cards, glossary | Performance optimum, Breguet, TSFC | Scope partly missing | Fixed W, ρ and polar for minimum drag and power (ratio 3^(−1/4) = 0.7598); constant V, c, L/D for range; constant c and a reachable C_L for endurance; constant c is not constant fuel flow | Pass | None |
| AERO1-001f · Formula sheet | Captions | Scope partly missing | Thin airfoil, Blasius plate, shock, total conditions, expansion, wing, polar and Breguet captions state their conditions | Pass | None |
| AERO1-001g · checks.py | Displayed fields | Value accepted anywhere in the item | Each final answer (examples, practice, Try it, exams, right quiz options) is compared with a reviewed list of signed values, powers of ten and units; unit and sign slips made in the source and on the page are planted and caught | Pass | None |
| AERO1-001h · checks.py, VERIFICATION.md | Coverage claim | "Full coverage" | See "What the check covers" below; toolkit lines and results, constants and every formula slot are now asserted | Pass | None |
| AERO1-001i · Unit 2 Try it 2.3, practice 3, Q16 | Manometer | 785 Pa; 36.2 m/s | Air weight ignored (now stated): 784.8 Pa, 36.166 m/s. With it: 783.858 Pa, 36.145 m/s, printed 784 Pa and 36.1 m/s | Pass | None |
| AERO1-001j · Unit 10 Try it 10.2 | Glide from 1500 m | 23.8 km; 2.8 m/s | 23.8366 km; 2.80693 m/s with sea-level density (now stated). At 1500 m: ρ 1.058 (printed 1.06), first sink 3.0 m/s. Distance unchanged | Pass | None |
| AERO1-001k · Lab G | c_l ≈ c_n cos α | No scope | Thin symmetric section, small angle, negligible axial pressure and shear force; similarity needed for full size. Synthetic data and all values unchanged (q 540 Pa, 0.550, 0.548) | Pass | None |
| AERO1-001l · Unit 1 key concept, Q13, card, glossary | Continuum | "Distance between molecules" | Kn = ℓ/L much less than 1, ℓ the mean free path | Pass | None |
| AERO1-001m · Unit 2 key concept, card | Pitot tube at higher Mach number | Isentropic relation for all M | Subsonic only. M = 2: isentropic p₀/p = 7.8244; behind the shock p₀₂/p = 5.6404 | Pass | None |
| AERO1-001n · Toolkit | Scaling, integral, logarithm | Unchanged | Held with TOOLKIT-001 | Held | Later |
| AERO1-001o · checks.py | Formula slot 0 pointed at formula 1 | Not caught before | Every slot is read in order and compared with its source formula; planted error caught | Pass | None |
| AERO1-001p · checks.py | Toolkit 25 m/s to 250 m/s | Not caught before | 90/3.6 = 25; planted error caught in tk-units | Pass | None |
| AERO1-001q · checks.py | Try it 2.2 answer 463 Pa to 4630 Pa | Not caught before | Caught on the page alone, and also with the same slip in the source and a correct step | Pass | None |
| AERO1-001r · Preview films 9.1, 9.2, 10.1 | Playback | Not checked here | YouTube asks this workspace to sign in | Open | Chief of Staff or Bryan plays them |
| AERO1-002 · Films | Citation years | 2022; 2019 | Lecture 11 (buUHYy2azQs) 2021; Lecture 12 (3sB64Au76h0) 2020, by upload date on the board | Pass | None |

## What the check covers

- Recalculated without the course's own formulas: the numbers listed in the table below, every printed step with an equals sign that can be evaluated, and all lab cells.
- Compared with a reviewed list: sign, digits, power of ten and unit of every final answer.
- Compared with the source text: all other words, quiz options and keys, flashcards, glossary, toolkit lines, constants and formula slots. This shows the page matches its source. It does not prove a sentence is true; the wording was reviewed by reading.
- Not covered: film playback, whether outside links are live, and the translated pages.

## Values and second methods

| File / Section | Item Checked | Published Value | Recalculated Value | Status (Pass / Fail) | Fix Required |
|---|---|---|---|---|---|
| Aerodynamics_I.html / Unit 1 | Example 1.1 | 1.225 kg/m³ | 1.22523 | Pass | None |
| Aerodynamics_I.html / Unit 1 | Example 1.2 | −56.35 °C | -56.35 | Pass | None |
| Aerodynamics_I.html / Unit 1 | Example 1.2 | 22.71 kPa | 22.7074 | Pass | None |
| Aerodynamics_I.html / Unit 1 | Example 1.2 | 0.3652 kg/m³ | 0.365155 | Pass | None |
| Aerodynamics_I.html / Unit 1 | Example 1.2 | 29.8% | 29.8086 | Pass | None |
| Aerodynamics_I.html / Unit 1 | Example 1.3 | a₀ = 340.3 | 340.263 | Pass | None |
| Aerodynamics_I.html / Unit 1 | Example 1.3 | a = 295.1 | 295.144 | Pass | None |
| Aerodynamics_I.html / Unit 1 | Example 1.3 | M = 0.847 | 0.847043 | Pass | None |
| Aerodynamics_I.html / Unit 2 | Example 2.1 | V = 49.5 | 49.4872 | Pass | None |
| Aerodynamics_I.html / Unit 2 | Example 2.2 | V₂ = 20 | 20 | Pass | None |
| Aerodynamics_I.html / Unit 2 | Example 2.2 | Δp = 183.8 | 183.75 | Pass | None |
| Aerodynamics_I.html / Unit 2 | Example 2.3 | 12,005 Pa | 12005 | Pass | None |
| Aerodynamics_I.html / Unit 2 | Example 2.3 | q = 12.0 kPa | 12.005 | Pass | None |
| Aerodynamics_I.html / Unit 2 | Example 2.3 | V_true = 256.4 | 256.407 | Pass | None |
| Aerodynamics_I.html / Unit 2 | Example 2.3 | 0.869 | 0.868883 | Pass | None |
| Aerodynamics_I.html / Unit 2 | Example 2.3 | 14.4 kPa | 14.4409 | Pass | None |
| Aerodynamics_I.html / Unit 2 | Example 2.3 | about 20% | 20 | Pass | None |
| Aerodynamics_I.html / Unit 3 | Example 3.1 | 12.25 kg/s | 12.25 | Pass | None |
| Aerodynamics_I.html / Unit 3 | Example 3.1 | V₂ = 50 | 50 | Pass | None |
| Aerodynamics_I.html / Unit 3 | Example 3.2 | 78.54 | 78.5398 | Pass | None |
| Aerodynamics_I.html / Unit 3 | Example 3.2 | v = 7.14 | 7.14014 | Pass | None |
| Aerodynamics_I.html / Unit 3 | Example 3.2 | P = 70.0 kW | 70.0447 | Pass | None |
| Aerodynamics_I.html / Unit 3 | Example 3.3 | 7.35 N/m | 7.35 | Pass | None |
| Aerodynamics_I.html / Unit 3 | Example 3.4 | 269.9 K | 269.91 | Pass | None |
| Aerodynamics_I.html / Unit 4 | Example 4.1 | V_max = 40 | 40 | Pass | None |
| Aerodynamics_I.html / Unit 4 | Example 4.1 | −3 | -3 | Pass | None |
| Aerodynamics_I.html / Unit 4 | Example 4.2 | 1225 N/m | 1225 | Pass | None |
| Aerodynamics_I.html / Unit 4 | Example 4.3 | Speed 3.183 | 3.1831 | Pass | None |
| Aerodynamics_I.html / Unit 4 | Example 4.3 | V_θ = −3.183 | -3.1831 | Pass | None |
| Aerodynamics_I.html / Unit 5 | Example 5.1 | 2205 Pa | 2205 | Pass | None |
| Aerodynamics_I.html / Unit 5 | Example 5.1 | 17,640 N | 17640 | Pass | None |
| Aerodynamics_I.html / Unit 5 | Example 5.2 | 1531.25 Pa | 1531.25 | Pass | None |
| Aerodynamics_I.html / Unit 5 | Example 5.2 | C_L = 0.400 | 0.400408 | Pass | None |
| Aerodynamics_I.html / Unit 5 | Example 5.3 | V_stall = 25.0 | 25.0128 | Pass | None |
| Aerodynamics_I.html / Unit 5 | Example 5.3 | 48.6 knots | 48.6209 | Pass | None |
| Aerodynamics_I.html / Unit 6 | Example 6.1 | 0.08727 rad | 0.0872665 | Pass | None |
| Aerodynamics_I.html / Unit 6 | Example 6.1 | c_l = 0.548 | 0.548311 | Pass | None |
| Aerodynamics_I.html / Unit 6 | Example 6.2 | 0.10472 rad | 0.10472 | Pass | None |
| Aerodynamics_I.html / Unit 6 | Example 6.2 | c_l = 0.658 | 0.657974 | Pass | None |
| Aerodynamics_I.html / Unit 6 | Example 6.3 | c_m,LE = −0.137 | -0.137078 | Pass | None |
| Aerodynamics_I.html / Unit 6 | Example 6.3 | x_cp = 0.25c | 0.25 | Pass | None |
| Aerodynamics_I.html / Unit 7 | Example 7.1 | C_Di = 0.01105 | 0.0110524 | Pass | None |
| Aerodynamics_I.html / Unit 7 | Example 7.2 | 1.2778 | 1.27778 | Pass | None |
| Aerodynamics_I.html / Unit 7 | Example 7.2 | a = 4.917 | 4.91728 | Pass | None |
| Aerodynamics_I.html / Unit 7 | Example 7.2 | 0.0858 per degree | 0.0858226 | Pass | None |
| Aerodynamics_I.html / Unit 7 | Example 7.3 | 0.01989 rad | 0.0198944 | Pass | None |
| Aerodynamics_I.html / Unit 7 | Example 7.3 | 1.14° | 1.13986 | Pass | None |
| Aerodynamics_I.html / Unit 8 | Example 8.1 | Re = 7.19 × 10⁶ | 7.18977e+06 | Pass | None |
| Aerodynamics_I.html / Unit 8 | Example 8.2 | C_f = 0.00133 | 0.001328 | Pass | None |
| Aerodynamics_I.html / Unit 8 | Example 8.2 | 0.00467 | 0.00466908 | Pass | None |
| Aerodynamics_I.html / Unit 8 | Example 8.2 | 15.85 | 15.8489 | Pass | None |
| Aerodynamics_I.html / Unit 8 | Example 8.2 | 5.0 mm | 5 | Pass | None |
| Aerodynamics_I.html / Unit 8 | Example 8.2 | 23.3 mm | 23.3454 | Pass | None |
| Aerodynamics_I.html / Unit 8 | Example 8.3 | 551.25 Pa | 551.25 | Pass | None |
| Aerodynamics_I.html / Unit 8 | Example 8.3 | 2.054 × 10⁶ | 2.05422e+06 | Pass | None |
| Aerodynamics_I.html / Unit 8 | Example 8.3 | 0.000927 | 0.000926562 | Pass | None |
| Aerodynamics_I.html / Unit 8 | Example 8.3 | D = 0.511 | 0.510767 | Pass | None |
| Aerodynamics_I.html / Unit 9 | Example 9.1 | T₀/T = 1.1445 | 1.1445 | Pass | None |
| Aerodynamics_I.html / Unit 9 | Example 9.1 | p₀/p = 1.604 | 1.60382 | Pass | None |
| Aerodynamics_I.html / Unit 9 | Example 9.2 | M₂ = 0.577 | 0.57735 | Pass | None |
| Aerodynamics_I.html / Unit 9 | Example 9.2 | p₂/p₁ = 4.5 | 4.5 | Pass | None |
| Aerodynamics_I.html / Unit 9 | Example 9.2 | ρ₂/ρ₁ = 2.667 | 2.66667 | Pass | None |
| Aerodynamics_I.html / Unit 9 | Example 9.2 | T₂/T₁ = 1.688 | 1.6875 | Pass | None |
| Aerodynamics_I.html / Unit 9 | Example 9.3 | 295.0 m/s | 295.046 | Pass | None |
| Aerodynamics_I.html / Unit 9 | Example 9.3 | within 0.1% | 0.1 | Pass | None |
| Aerodynamics_I.html / Unit 9 | Example 9.4 | θ = 10.0 | 9.99639 | Pass | None |
| Aerodynamics_I.html / Unit 9 | Example 9.4 | 0.1763 | 0.176262 | Pass | None |
| Aerodynamics_I.html / Unit 9 | Example 9.4 | 1.267 | 1.26703 | Pass | None |
| Aerodynamics_I.html / Unit 9 | Example 9.4 | 0.8032 | 0.803248 | Pass | None |
| Aerodynamics_I.html / Unit 9 | Example 9.4 | p₂/p₁ = 1.71 | 1.70626 | Pass | None |
| Aerodynamics_I.html / Unit 9 | Example 9.4 | M₂ = 1.64 | 1.64066 | Pass | None |
| Aerodynamics_I.html / Unit 9 | Example 9.5 | ν(2) = 26.38 | 26.3798 | Pass | None |
| Aerodynamics_I.html / Unit 9 | Example 9.5 | 36.38 | 36.3798 | Pass | None |
| Aerodynamics_I.html / Unit 9 | Example 9.5 | M₂ = 2.385 | 2.38489 | Pass | None |
| Aerodynamics_I.html / Unit 9 | Example 9.5 | M₂ = 2.38 | 2.38489 | Pass | None |
| Aerodynamics_I.html / Unit 9 | Example 9.5 | p₂/p₁ = 0.548 | 0.547969 | Pass | None |
| Aerodynamics_I.html / Unit 10 | Example 10.1 | K = 0.04421 | 0.0442097 | Pass | None |
| Aerodynamics_I.html / Unit 10 | Example 10.1 | (L/D)max = 16.81 | 16.815 | Pass | None |
| Aerodynamics_I.html / Unit 10 | Example 10.1 | C_L* = 0.673 | 0.672599 | Pass | None |
| Aerodynamics_I.html / Unit 10 | Example 10.2 | V = 38.6 | 38.5783 | Pass | None |
| Aerodynamics_I.html / Unit 10 | Example 10.2 | distance 16.8 | 16.815 | Pass | None |
| Aerodynamics_I.html / Unit 10 | Example 10.3 | R = 5453 | 5453.07 | Pass | None |
| Aerodynamics_I.html / Unit 10 | Example 10.4 | 23,709 s | 23709 | Pass | None |
| Aerodynamics_I.html / Unit 10 | Example 10.4 | E = 6.59 | 6.58583 | Pass | None |
| Aerodynamics_I.html / Unit 10 | Example 10.4 | takes 23,709 | 23708.7 | Pass | None |
| Aerodynamics_I.html / Unit 1 | Practice 1.1 | 1.032 | 1.03239 | Pass | None |
| Aerodynamics_I.html / Unit 1 | Practice 1.2 | 231.5 | 231.5 | Pass | None |
| Aerodynamics_I.html / Unit 1 | Practice 1.3 | 1.460 × 10⁻⁵ | 1.46041e-05 | Pass | None |
| Aerodynamics_I.html / Unit 1 | Practice 1.4 | −17.41 | -17.41 | Pass | None |
| Aerodynamics_I.html / Unit 2 | Practice 2.1 | 6125 | 6125 | Pass | None |
| Aerodynamics_I.html / Unit 2 | Practice 2.2 | −1.25 | -1.25 | Pass | None |
| Aerodynamics_I.html / Unit 2 | Practice 2.3 | 490.5 | 490.5 | Pass | None |
| Aerodynamics_I.html / Unit 2 | Practice 2.4 | 1. | 1 | Pass | None |
| Aerodynamics_I.html / Unit 3 | Practice 3.1 | = 0 | 0 | Pass | None |
| Aerodynamics_I.html / Unit 3 | Practice 3.2 | 2.83 | 2.82843 | Pass | None |
| Aerodynamics_I.html / Unit 3 | Practice 3.3 | 0.707 | 0.707107 | Pass | None |
| Aerodynamics_I.html / Unit 3 | Practice 3.4 | 1000 N | 1000 | Pass | None |
| Aerodynamics_I.html / Unit 4 | Practice 4.1 | 30° | 30 | Pass | None |
| Aerodynamics_I.html / Unit 4 | Practice 4.1 | 150° | 150 | Pass | None |
| Aerodynamics_I.html / Unit 4 | Practice 4.1 | 210° | 210 | Pass | None |
| Aerodynamics_I.html / Unit 4 | Practice 4.1 | 330° | 330 | Pass | None |
| Aerodynamics_I.html / Unit 4 | Practice 4.2 | 2 − 2 = 0 | 0 | Pass | None |
| Aerodynamics_I.html / Unit 4 | Practice 4.3 | 2450 | 2450 | Pass | None |
| Aerodynamics_I.html / Unit 5 | Practice 5.1 | 12% | 12 | Pass | None |
| Aerodynamics_I.html / Unit 5 | Practice 5.2 | 2.25 | 2.25 | Pass | None |
| Aerodynamics_I.html / Unit 5 | Practice 5.3 | 45.8 | 45.8104 | Pass | None |
| Aerodynamics_I.html / Unit 6 | Practice 6.1 | 0.0796 rad | 0.0795775 | Pass | None |
| Aerodynamics_I.html / Unit 6 | Practice 6.1 | 4.56° | 4.55945 | Pass | None |
| Aerodynamics_I.html / Unit 6 | Practice 6.2 | 0.1097 | 0.109662 | Pass | None |
| Aerodynamics_I.html / Unit 7 | Practice 7.1 | = 9 | 9 | Pass | None |
| Aerodynamics_I.html / Unit 7 | Practice 7.2 | 0.00737 | 0.00736828 | Pass | None |
| Aerodynamics_I.html / Unit 7 | Practice 7.4 | e = 1 | 1 | Pass | None |
| Aerodynamics_I.html / Unit 8 | Practice 8.1 | 10 times | 10 | Pass | None |
| Aerodynamics_I.html / Unit 9 | Practice 9.1 | 7.82 | 7.82445 | Pass | None |
| Aerodynamics_I.html / Unit 9 | Practice 9.2 | 1.688 | 1.6875 | Pass | None |
| Aerodynamics_I.html / Unit 9 | Practice 9.3 | 0.3 | 0.3 | Pass | None |
| Aerodynamics_I.html / Unit 10 | Practice 10.1 | 5774 km | 5773.84 | Pass | None |
| Aerodynamics_I.html / Unit 10 | Practice 10.2 | 0.04 | 0.04 | Pass | None |
| Aerodynamics_I.html / Unit 10 | Practice 10.3 | 0.06421 | 0.0642097 | Pass | None |
| Aerodynamics_I.html / Unit 10 | Practice 10.3 | 15.57 | 15.574 | Pass | None |
| Aerodynamics_I.html / Unit 10 | Practice 10.4 | 80 km | 80 | Pass | None |
| Aerodynamics_I.html / Unit 1 | Try it 1.1 | ρ = 1.108 | 1.1075 | Pass | None |
| Aerodynamics_I.html / Unit 1 | Try it 1.1 | 0.904 | 0.904082 | Pass | None |
| Aerodynamics_I.html / Unit 1 | Try it 1.1 | about 90% | 90.4082 | Pass | None |
| Aerodynamics_I.html / Unit 1 | Try it 1.2 | a = 318.9 | 318.929 | Pass | None |
| Aerodynamics_I.html / Unit 1 | Try it 1.2 | M = 0.188 | 0.18813 | Pass | None |
| Aerodynamics_I.html / Unit 1 | Try it 1.3 | V₂ = 90.2 | 90.2041 | Pass | None |
| Aerodynamics_I.html / Unit 1 | Try it 1.3 | 29% | 28.863 | Pass | None |
| Aerodynamics_I.html / Unit 2 | Try it 2.1 | V = 31.3 | 31.2984 | Pass | None |
| Aerodynamics_I.html / Unit 2 | Try it 2.1 | 0.092 | 0.0919731 | Pass | None |
| Aerodynamics_I.html / Unit 2 | Try it 2.2 | V₂ = 30.0 | 30 | Pass | None |
| Aerodynamics_I.html / Unit 2 | Try it 2.2 | 463 Pa | 463.05 | Pass | None |
| Aerodynamics_I.html / Unit 2 | Try it 2.3 | p₀ − p = 785 | 784.8 | Pass | None |
| Aerodynamics_I.html / Unit 2 | Try it 2.3 | 784.8 | 784.8 | Pass | None |
| Aerodynamics_I.html / Unit 2 | Try it 2.3 | V = 36.2 | 36.1663 | Pass | None |
| Aerodynamics_I.html / Unit 2 | Try it 2.4 | V = 77.3 | 77.3178 | Pass | None |
| Aerodynamics_I.html / Unit 2 | Try it 2.4 | M = 0.241 | 0.241199 | Pass | None |
| Aerodynamics_I.html / Unit 2 | Try it 2.4 | a = 320.6 | 320.556 | Pass | None |
| Aerodynamics_I.html / Unit 3 | Try it 3.1 | ṁ = 5.40 | 5.4 | Pass | None |
| Aerodynamics_I.html / Unit 3 | Try it 3.1 | V₂ = 45.0 | 45 | Pass | None |
| Aerodynamics_I.html / Unit 3 | Try it 3.2 | = 100 | 100 | Pass | None |
| Aerodynamics_I.html / Unit 3 | Try it 3.2 | D′ = 12.3 | 12.25 | Pass | None |
| Aerodynamics_I.html / Unit 3 | Try it 3.3 | 12.263 N | 12.2625 | Pass | None |
| Aerodynamics_I.html / Unit 3 | Try it 3.3 | 0.07069 | 0.0706858 | Pass | None |
| Aerodynamics_I.html / Unit 3 | Try it 3.3 | = 8.415 | 8.41473 | Pass | None |
| Aerodynamics_I.html / Unit 3 | Try it 3.3 | 413 W | 412.743 | Pass | None |
| Aerodynamics_I.html / Unit 3 | Try it 3.4 | 31.1 K | 31.11 | Pass | None |
| Aerodynamics_I.html / Unit 3 | Try it 3.4 | T₀ = 251.1 | 251.11 | Pass | None |
| Aerodynamics_I.html / Unit 4 | Try it 4.1 | u = 6x = 6 | 6 | Pass | None |
| Aerodynamics_I.html / Unit 4 | Try it 4.1 | v = −6y = −12 | -12 | Pass | None |
| Aerodynamics_I.html / Unit 4 | Try it 4.1 | 13.4 | 13.4164 | Pass | None |
| Aerodynamics_I.html / Unit 4 | Try it 4.2 | 26.0 m/s | 25.9808 | Pass | None |
| Aerodynamics_I.html / Unit 4 | Try it 4.2 | C_p = −2 | -2 | Pass | None |
| Aerodynamics_I.html / Unit 4 | Try it 4.2 | 137.8 Pa | 137.812 | Pass | None |
| Aerodynamics_I.html / Unit 4 | Try it 4.2 | −275.6 | -275.625 | Pass | None |
| Aerodynamics_I.html / Unit 4 | Try it 4.2 | p − p∞ = −276 | -275.625 | Pass | None |
| Aerodynamics_I.html / Unit 4 | Try it 4.3 | Γ = 20.4 | 20.4082 | Pass | None |
| Aerodynamics_I.html / Unit 5 | Try it 5.1 | W = 750 × 9.81 = 7358 | 7357.5 | Pass | None |
| Aerodynamics_I.html / Unit 5 | Try it 5.1 | 1853 Pa | 1852.81 | Pass | None |
| Aerodynamics_I.html / Unit 5 | Try it 5.1 | C_L = 0.331 | 0.330916 | Pass | None |
| Aerodynamics_I.html / Unit 5 | Try it 5.2 | = 26.7 | 26.7398 | Pass | None |
| Aerodynamics_I.html / Unit 5 | Try it 5.2 | = 22.4 | 22.3721 | Pass | None |
| Aerodynamics_I.html / Unit 5 | Try it 5.2 | 16% | 16.334 | Pass | None |
| Aerodynamics_I.html / Unit 5 | Try it 5.3 | x_cp = 0.333c | 0.333333 | Pass | None |
| Aerodynamics_I.html / Unit 6 | Try it 6.1 | 0.06981 | 0.0698132 | Pass | None |
| Aerodynamics_I.html / Unit 6 | Try it 6.1 | 0.4386 | 0.438649 | Pass | None |
| Aerodynamics_I.html / Unit 6 | Try it 6.1 | 1531 Pa | 1531.25 | Pass | None |
| Aerodynamics_I.html / Unit 6 | Try it 6.1 | L′ = 806 | 806.018 | Pass | None |
| Aerodynamics_I.html / Unit 6 | Try it 6.1 | c_l = 0.439 | 0.438649 | Pass | None |
| Aerodynamics_I.html / Unit 6 | Try it 6.2 | 0.08727 | 0.0872665 | Pass | None |
| Aerodynamics_I.html / Unit 6 | Try it 6.2 | c_l = 0.548 | 0.548311 | Pass | None |
| Aerodynamics_I.html / Unit 6 | Try it 6.2 | x_cp = 0.378c | 0.377665 | Pass | None |
| Aerodynamics_I.html / Unit 6 | Try it 6.3 | −0.040 rad | -0.04 | Pass | None |
| Aerodynamics_I.html / Unit 6 | Try it 6.3 | α_L=0 = −2.29° | -2.29183 | Pass | None |
| Aerodynamics_I.html / Unit 6 | Try it 6.3 | −0.0628 | -0.0628319 | Pass | None |
| Aerodynamics_I.html / Unit 6 | Try it 6.3 | c_m,c/4 = −0.063 | -0.0628319 | Pass | None |
| Aerodynamics_I.html / Unit 6 | Try it 6.3 | c_l = 0.690 | 0.689976 | Pass | None |
| Aerodynamics_I.html / Unit 7 | Try it 7.1 | AR = 7.47 | 7.46914 | Pass | None |
| Aerodynamics_I.html / Unit 7 | Try it 7.1 | 0.00852 | 0.00852334 | Pass | None |
| Aerodynamics_I.html / Unit 7 | Try it 7.1 | C_Di = 0.0085 | 0.00852334 | Pass | None |
| Aerodynamics_I.html / Unit 7 | Try it 7.2 | 0.2010 | 0.201038 | Pass | None |
| Aerodynamics_I.html / Unit 7 | Try it 7.2 | a = 5.00 | 4.99568 | Pass | None |
| Aerodynamics_I.html / Unit 7 | Try it 7.2 | = 4.996 | 4.99568 | Pass | None |
| Aerodynamics_I.html / Unit 7 | Try it 7.2 | 0.0872 | 0.0871911 | Pass | None |
| Aerodynamics_I.html / Unit 7 | Try it 7.2 | 17% | 16.7387 | Pass | None |
| Aerodynamics_I.html / Unit 7 | Try it 7.3 | 0.04775 | 0.0477465 | Pass | None |
| Aerodynamics_I.html / Unit 7 | Try it 7.3 | α_i = 2.74° | 2.73567 | Pass | None |
| Aerodynamics_I.html / Unit 7 | Try it 7.3 | C_Di = 0.043 | 0.0429718 | Pass | None |
| Aerodynamics_I.html / Unit 7 | Try it 7.4 | 0.01040 | 0.0104023 | Pass | None |
| Aerodynamics_I.html / Unit 7 | Try it 7.4 | 0.00780 | 0.00780171 | Pass | None |
| Aerodynamics_I.html / Unit 7 | Try it 7.4 | 3120 N | 3120 | Pass | None |
| Aerodynamics_I.html / Unit 7 | Try it 7.4 | 3.1 kN | 3.12069 | Pass | None |
| Aerodynamics_I.html / Unit 8 | Try it 8.1 | 8.22 × 10⁶ | 8.21688e+06 | Pass | None |
| Aerodynamics_I.html / Unit 8 | Try it 8.1 | 60.0 m/s | 60 | Pass | None |
| Aerodynamics_I.html / Unit 8 | Try it 8.2 | Re_L = 3.42 × 10⁵ | 342370 | Pass | None |
| Aerodynamics_I.html / Unit 8 | Try it 8.2 | 0.00427 m | 0.0042726 | Pass | None |
| Aerodynamics_I.html / Unit 8 | Try it 8.2 | 0.00227 | 0.0022696 | Pass | None |
| Aerodynamics_I.html / Unit 8 | Try it 8.2 | δ = 4.3 mm | 4.2726 | Pass | None |
| Aerodynamics_I.html / Unit 8 | Try it 8.2 | D = 0.083 | 0.083408 | Pass | None |
| Aerodynamics_I.html / Unit 8 | Try it 8.3 | 5.48 × 10⁶ | 5.47792e+06 | Pass | None |
| Aerodynamics_I.html / Unit 8 | Try it 8.3 | 0.00332 | 0.00332283 | Pass | None |
| Aerodynamics_I.html / Unit 8 | Try it 8.3 | 980 Pa | 980 | Pass | None |
| Aerodynamics_I.html / Unit 8 | Try it 8.3 | D = 980 × (2 × 2.0 × 1.0) × 0.00332 = 13.0 | 13.0255 | Pass | None |
| Aerodynamics_I.html / Unit 8 | Try it 8.3 | About 13 | 13 | Pass | None |
| Aerodynamics_I.html / Unit 8 | Try it 8.4 | 0.146 m | 0.146041 | Pass | None |
| Aerodynamics_I.html / Unit 8 | Try it 8.4 | About 0.15 | 0.146 | Pass | None |
| Aerodynamics_I.html / Unit 9 | Try it 9.1 | T₀ = 246.6 | 246.56 | Pass | None |
| Aerodynamics_I.html / Unit 9 | Try it 9.1 | p₀ = 38.3 | 38.2651 | Pass | None |
| Aerodynamics_I.html / Unit 9 | Try it 9.1 | 182.4 | 182.398 | Pass | None |
| Aerodynamics_I.html / Unit 9 | Try it 9.1 | V = 182 | 182.398 | Pass | None |
| Aerodynamics_I.html / Unit 9 | Try it 9.2 | M₂ = 0.701 | 0.701089 | Pass | None |
| Aerodynamics_I.html / Unit 9 | Try it 9.2 | p₂/p₁ = 2.458 | 2.45833 | Pass | None |
| Aerodynamics_I.html / Unit 9 | Try it 9.2 | ρ₂/ρ₁ = 1.862 | 1.86207 | Pass | None |
| Aerodynamics_I.html / Unit 9 | Try it 9.2 | T₂/T₁ = 1.320 | 1.32022 | Pass | None |
| Aerodynamics_I.html / Unit 9 | Try it 9.2 | p₀₂/p₀₁ = 0.930 | 0.929787 | Pass | None |
| Aerodynamics_I.html / Unit 9 | Try it 9.2 | About 7% | 7.02135 | Pass | None |
| Aerodynamics_I.html / Unit 9 | Try it 9.3 | M_n1 = 1.50 | 1.5 | Pass | None |
| Aerodynamics_I.html / Unit 9 | Try it 9.3 | p₂/p₁ = 2.458 | 2.45833 | Pass | None |
| Aerodynamics_I.html / Unit 9 | Try it 9.3 | 0.2267 | 0.226708 | Pass | None |
| Aerodynamics_I.html / Unit 9 | Try it 9.3 | θ = 12.8° | 12.7735 | Pass | None |
| Aerodynamics_I.html / Unit 9 | Try it 9.3 | 30° − 12.77° | 12.7735 | Pass | None |
| Aerodynamics_I.html / Unit 9 | Try it 9.3 | M₂ = 2.37 | 2.36735 | Pass | None |
| Aerodynamics_I.html / Unit 9 | Try it 9.4 | ν(2.5) = 39.12 | 39.1236 | Pass | None |
| Aerodynamics_I.html / Unit 9 | Try it 9.4 | 54.12 | 54.1236 | Pass | None |
| Aerodynamics_I.html / Unit 9 | Try it 9.4 | M₂ = 3.237 | 3.23684 | Pass | None |
| Aerodynamics_I.html / Unit 9 | Try it 9.4 | M₂ = 3.24 | 3.23684 | Pass | None |
| Aerodynamics_I.html / Unit 9 | Try it 9.4 | p₂/p₁ = 0.327 | 0.327427 | Pass | None |
| Aerodynamics_I.html / Unit 10 | Try it 10.1 | (L/D)max = 15.9 | 15.891 | Pass | None |
| Aerodynamics_I.html / Unit 10 | Try it 10.1 | C_L = 0.699 | 0.699206 | Pass | None |
| Aerodynamics_I.html / Unit 10 | Try it 10.1 | 44.7 m/s | 44.7374 | Pass | None |
| Aerodynamics_I.html / Unit 10 | Try it 10.2 | 23,835 m | 23835 | Pass | None |
| Aerodynamics_I.html / Unit 10 | Try it 10.2 | 3.60° | 3.60079 | Pass | None |
| Aerodynamics_I.html / Unit 10 | Try it 10.2 | 2.81 m/s | 2.8097 | Pass | None |
| Aerodynamics_I.html / Unit 10 | Try it 10.2 | About 23.8 | 23.8366 | Pass | None |
| Aerodynamics_I.html / Unit 10 | Try it 10.2 | at about 2.8 m/s | 2.8097 | Pass | None |
| Aerodynamics_I.html / Unit 10 | Try it 10.2 | about 1.06 kg/m³ | 1.05969 | Pass | None |
| Aerodynamics_I.html / Unit 10 | Try it 10.2 | of about 3.0 m/s | 3.02091 | Pass | None |
| Aerodynamics_I.html / Unit 2 | Key concepts | 5.64p | 5.64044 | Pass | None |
| Aerodynamics_I.html / Unit 2 | Key concepts | 7.82p | 7.82445 | Pass | None |
| Aerodynamics_I.html / Unit 2 | Key concepts | M = 2 | 2 | Pass | None |
| Aerodynamics_I.html / Unit 10 | Try it 10.3 | 1,600,000 m | 1.6e+06 | Pass | None |
| Aerodynamics_I.html / Unit 10 | Try it 10.3 | 6,716,525 | 6.71653e+06 | Pass | None |
| Aerodynamics_I.html / Unit 10 | Try it 10.3 | R = 6717 | 6716.53 | Pass | None |
| Aerodynamics_I.html / Unit 10 | Try it 10.4 | = 19,305 s | 19304.6 | Pass | None |
| Aerodynamics_I.html / Unit 10 | Try it 10.4 | E = 5.36 | 5.3624 | Pass | None |
| Aerodynamics_I.html / Midterm | Exam 1.1 | 0.836 | 0.836237 | Pass | None |
| Aerodynamics_I.html / Midterm | Exam 1.2 | 42.2 | 42.1637 | Pass | None |
| Aerodynamics_I.html / Midterm | Exam 1.3 | 50.27 | 50.2655 | Pass | None |
| Aerodynamics_I.html / Midterm | Exam 1.3 | 31.0 kW | 30.9557 | Pass | None |
| Aerodynamics_I.html / Midterm | Exam 1.4 | −1. | -1 | Pass | None |
| Aerodynamics_I.html / Midterm | Exam 1.5 | 735 N/m | 735 | Pass | None |
| Aerodynamics_I.html / Final | Exam 2.1 | 0.329 | 0.328987 | Pass | None |
| Aerodynamics_I.html / Final | Exam 2.2 | 0.0135 | 0.0134814 | Pass | None |
| Aerodynamics_I.html / Final | Exam 2.3 | 6.85 × 10⁶ | 6.8474e+06 | Pass | None |
| Aerodynamics_I.html / Final | Exam 2.4 | M₂ = 0.475 | 0.475191 | Pass | None |
| Aerodynamics_I.html / Final | Exam 2.4 | p₂/p₁ = 10.33 | 10.3333 | Pass | None |
| Aerodynamics_I.html / Final | Exam 2.5 | 1.128 and | 1.128 | Pass | None |
| Aerodynamics_I.html / Final | Exam 2.5 | and 1.524 | 1.52434 | Pass | None |
| Aerodynamics_I.html / Final | Exam 2.6 | K = 0.03745 | 0.0374482 | Pass | None |
| Aerodynamics_I.html / Final | Exam 2.6 | 16.34 | 16.3412 | Pass | None |
| Aerodynamics_I.html / Lab A | Lab A | = 0.298 | 0.297693 | Pass | None |
| Aerodynamics_I.html / Lab A | Lab A | 295.1 | 295.144 | Pass | None |
| Aerodynamics_I.html / Lab B | Lab B | 28.6 m/s | 28.5714 | Pass | None |
| Aerodynamics_I.html / Lab B | Lab B | needs 4 | 4 | Pass | None |
| Aerodynamics_I.html / Lab C | Lab C | 0.110 per degree | 0.109662 | Pass | None |
| Aerodynamics_I.html / Lab C | Lab C | 0.548 | 0.548311 | Pass | None |
| Aerodynamics_I.html / Lab D | Lab D | AR = 0.30²/0.010 = 9 | 9 | Pass | None |
| Aerodynamics_I.html / Lab D | Lab D | 9.0/1.5 = 6.0 | 6 | Pass | None |
| Aerodynamics_I.html / Lab E | Lab E | = 0.98 | 0.98344 | Pass | None |
| Aerodynamics_I.html / Lab E | Lab E | = 1.70 | 1.69706 | Pass | None |
| Aerodynamics_I.html / Lab E | Lab E | = 2.40 | 2.4 | Pass | None |
| Aerodynamics_I.html / Lab F | Lab F | K = 0.04421 | 0.0442097 | Pass | None |
| Aerodynamics_I.html / Lab F | Lab F | 16.81 | 16.815 | Pass | None |
| Aerodynamics_I.html / Lab F | Lab F | K = 0.02947 | 0.0294731 | Pass | None |
| Aerodynamics_I.html / Lab F | Lab F | 20.59 | 20.5941 | Pass | None |
| Aerodynamics_I.html / Lab F | Lab F | 1.075 | 1.07527 | Pass | None |
| Aerodynamics_I.html / Lab F | Lab F | 7.5% | 7.52688 | Pass | None |
| Aerodynamics_I.html / Lab G | Lab G | 540 Pa | 540 | Pass | None |
| Aerodynamics_I.html / Lab G | Lab G | 0.065 | 0.065 | Pass | None |
| Aerodynamics_I.html / Lab G | Lab G | 0.220 | 0.22 | Pass | None |
| Aerodynamics_I.html / Lab G | Lab G | 0.140 | 0.14 | Pass | None |
| Aerodynamics_I.html / Lab G | Lab G | 0.080 | 0.08 | Pass | None |
| Aerodynamics_I.html / Lab G | Lab G | 0.045 | 0.045 | Pass | None |
| Aerodynamics_I.html / Lab G | Lab G | 0.550 | 0.55 | Pass | None |
| Aerodynamics_I.html / Lab G | Lab G | = 0.548 | 0.547907 | Pass | None |
| Aerodynamics_I.html / Lab G | Lab G | 3.00 × 10⁵ | 300000 | Pass | None |
| Aerodynamics_I.html / Lab G | Lab G | M = 30/343 = 0.087 | 0.0874636 | Pass | None |
| Aerodynamics_I.html / Lab G | Lab G | M = 0.87 | 0.874636 | Pass | None |
| assets/courses/aero1/u1.en.json / Unit 1 | Quiz 1.3 | constant | 0 | Pass | None |
| assets/courses/aero1/u1.en.json / Unit 1 | Quiz 1.4 | √2 | 1.41421 | Pass | None |
| assets/courses/aero1/u1.en.json / Unit 1 | Quiz 1.5 | 1.16 kg/m³ | 1.16144 | Pass | None |
| assets/courses/aero1/u1.en.json / Unit 1 | Quiz 1.6 | 0.80 | 0.8 | Pass | None |
| assets/courses/aero1/u1.en.json / Unit 1 | Quiz 1.9 | 13 K | 13 | Pass | None |
| assets/courses/aero1/u1.en.json / Unit 1 | Quiz 1.11 | 2 | 2 | Pass | None |
| assets/courses/aero1/u1.en.json / Unit 1 | Quiz 1.12 | 288 K | 288.15 | Pass | None |
| assets/courses/aero1/u1.en.json / Unit 1 | Quiz 1.15 | 30% | 30 | Pass | None |
| assets/courses/aero1/u1.en.json / Unit 1 | Quiz 1.16 | 51.4 m/s | 51.4444 | Pass | None |
| assets/courses/aero1/u1.en.json / Unit 1 | Quiz 1.19 | 30% of its sea-level value | 30 | Pass | None |
| assets/courses/aero1/u2.en.json / Unit 2 | Quiz 2.3 | 4 | 4 | Pass | None |
| assets/courses/aero1/u2.en.json / Unit 2 | Quiz 2.4 | 1 | 1 | Pass | None |
| assets/courses/aero1/u2.en.json / Unit 2 | Quiz 2.6 | 20 m/s | 20 | Pass | None |
| assets/courses/aero1/u2.en.json / Unit 2 | Quiz 2.11 | drops by 184 Pa | 183.75 | Pass | None |
| assets/courses/aero1/u2.en.json / Unit 2 | Quiz 2.12 | 3 times as large | 3 | Pass | None |
| assets/courses/aero1/u2.en.json / Unit 2 | Quiz 2.13 | −3 | -3 | Pass | None |
| assets/courses/aero1/u2.en.json / Unit 2 | Quiz 2.16 | 981 Pa | 981 | Pass | None |
| assets/courses/aero1/u2.en.json / Unit 2 | Quiz 2.19 | 2 times as large | 2 | Pass | None |
| assets/courses/aero1/u3.en.json / Unit 3 | Quiz 3.3 | T^1.5 | 1.5 | Pass | None |
| assets/courses/aero1/u3.en.json / Unit 3 | Quiz 3.5 | 6.0 kg/s | 6 | Pass | None |
| assets/courses/aero1/u3.en.json / Unit 3 | Quiz 3.7 | 0.71 | 0.707107 | Pass | None |
| assets/courses/aero1/u3.en.json / Unit 3 | Quiz 3.8 | 60 N | 60 | Pass | None |
| assets/courses/aero1/u3.en.json / Unit 3 | Quiz 3.11 | 285 K | 284.978 | Pass | None |
| assets/courses/aero1/u3.en.json / Unit 3 | Quiz 3.17 | 2 times as large | 2 | Pass | None |
| assets/courses/aero1/u4.en.json / Unit 4 | Quiz 4.3 | −3 | -3 | Pass | None |
| assets/courses/aero1/u4.en.json / Unit 4 | Quiz 4.6 | −0.95 m/s | -0.95493 | Pass | None |
| assets/courses/aero1/u4.en.json / Unit 4 | Quiz 4.11 | 490 N/m | 490 | Pass | None |
| assets/courses/aero1/u4.en.json / Unit 4 | Quiz 4.12 | No, ∇²φ = 4 | 4 | Pass | None |
| assets/courses/aero1/u4.en.json / Unit 4 | Quiz 4.14 | 1 | 1 | Pass | None |
| assets/courses/aero1/u4.en.json / Unit 4 | Quiz 4.19 | 2 | 2 | Pass | None |
| assets/courses/aero1/u5.en.json / Unit 5 | Quiz 5.2 | 2% of chord | 2 | Pass | None |
| assets/courses/aero1/u5.en.json / Unit 5 | Quiz 5.5 | a thickness of 12% of chord | 12 | Pass | None |
| assets/courses/aero1/u5.en.json / Unit 5 | Quiz 5.9 | 8000 N | 8000 | Pass | None |
| assets/courses/aero1/u5.en.json / Unit 5 | Quiz 5.10 | 10% | 10 | Pass | None |
| assets/courses/aero1/u5.en.json / Unit 5 | Quiz 5.14 | 1.41 | 1.41421 | Pass | None |
| assets/courses/aero1/u5.en.json / Unit 5 | Quiz 5.19 | 21% more lift | 21 | Pass | None |
| assets/courses/aero1/u6.en.json / Unit 6 | Quiz 6.1 | 2π per radian | 2 | Pass | None |
| assets/courses/aero1/u6.en.json / Unit 6 | Quiz 6.5 | 0.33 | 0.328987 | Pass | None |
| assets/courses/aero1/u6.en.json / Unit 6 | Quiz 6.6 | 0.11 per degree | 0.109662 | Pass | None |
| assets/courses/aero1/u6.en.json / Unit 6 | Quiz 6.9 | −0.20 | -0.2 | Pass | None |
| assets/courses/aero1/u6.en.json / Unit 6 | Quiz 6.12 | 0.55 | 0.548311 | Pass | None |
| assets/courses/aero1/u6.en.json / Unit 6 | Quiz 6.13 | 5.5° | 5.47134 | Pass | None |
| assets/courses/aero1/u7.en.json / Unit 7 | Quiz 7.2 | 1/2 | 0.5 | Pass | None |
| assets/courses/aero1/u7.en.json / Unit 7 | Quiz 7.6 | 10 | 10 | Pass | None |
| assets/courses/aero1/u7.en.json / Unit 7 | Quiz 7.8 | 0.032 | 0.031831 | Pass | None |
| assets/courses/aero1/u7.en.json / Unit 7 | Quiz 7.16 | 1/2 | 0.5 | Pass | None |
| assets/courses/aero1/u7.en.json / Unit 7 | Quiz 7.18 | 4 | 4 | Pass | None |
| assets/courses/aero1/u8.en.json / Unit 8 | Quiz 8.5 | 6.8 × 10⁵ | 684740 | Pass | None |
| assets/courses/aero1/u8.en.json / Unit 8 | Quiz 8.10 | 4 times as large | 4 | Pass | None |
| assets/courses/aero1/u8.en.json / Unit 8 | Quiz 8.16 | 1/2 | 0.5 | Pass | None |
| assets/courses/aero1/u9.en.json / Unit 9 | Quiz 9.1 | 1.2 | 1.2 | Pass | None |
| assets/courses/aero1/u9.en.json / Unit 9 | Quiz 9.3 | 4.5 | 4.5 | Pass | None |
| assets/courses/aero1/u9.en.json / Unit 9 | Quiz 9.7 | 1.20 | 1.2 | Pass | None |
| assets/courses/aero1/u9.en.json / Unit 9 | Quiz 9.14 | 5% | 5 | Pass | None |
| assets/courses/aero1/u9.en.json / Unit 9 | Quiz 9.17 | 7.8 | 7.82445 | Pass | None |
| assets/courses/aero1/u9.en.json / Unit 9 | Quiz 9.18 | 0.58 | 0.57735 | Pass | None |
| assets/courses/aero1/u9.en.json / Unit 9 | Quiz 9.20 | 21.9° | 21.9 | Pass | None |
| assets/courses/aero1/u10.en.json / Unit 10 | Quiz 10.5 | 0.038 | 0.038 | Pass | None |
| assets/courses/aero1/u10.en.json / Unit 10 | Quiz 10.7 | 16.7 | 16.6667 | Pass | None |
| assets/courses/aero1/u10.en.json / Unit 10 | Quiz 10.8 | 30 km | 30 | Pass | None |
| assets/courses/aero1/u10.en.json / Unit 10 | Quiz 10.12 | 3000 km | 3000 | Pass | None |
| assets/courses/aero1/u10.en.json / Unit 10 | Quiz 10.14 | +12.5% | 12.5 | Pass | None |
| assets/courses/aero1/u10.en.json / Unit 10 | Quiz 10.15 | 5.3% | 5.26316 | Pass | None |
| assets/courses/aero1/u10.en.json / Unit 10 | Quiz 10.20 | 0.223 | 0.223144 | Pass | None |
| assets/courses/aero1/u6.en.json / Unit 6 | Quiz 6.20 | 0.105 rad | 0.10472 | Pass | None |
| assets/courses/aero1/u2.en.json / Unit 2 | Quiz 2.11 | 183.75 | 183.75 | Pass | None |
| assets/courses/aero1/u3.en.json / Unit 3 | Quiz 3.11 | 4.98 K | 4.9776 | Pass | None |
| assets/courses/aero1/u8.en.json / Unit 8 | Quiz 8.6 | 0.00467 | 0.00466908 | Pass | None |
| assets/courses/aero1/u9.en.json / Unit 9 | Quiz 9.14 | 1.046 | 1.04561 | Pass | None |
| assets/courses/aero1/u9.en.json / Unit 9 | Quiz 9.20 | ν = 11.9 | 11.9052 | Pass | None |
| assets/courses/aero1/u10.en.json / Unit 10 | Quiz 10.11 | 0.76 | 0.759836 | Pass | None |
| assets/courses/aero1/u1.en.json / Unit 1 | Quiz 1.15 | 0.3652 | 0.365155 | Pass | None |
| assets/courses/aero1/u1.en.json / Unit 1 | Flashcard 1.11 | 340.3 | 340.263 | Pass | None |
| assets/courses/aero1/u1.en.json / Unit 1 | Flashcard 1.12 | 0.3652 | 0.365155 | Pass | None |
| assets/courses/aero1/u1.en.json / Unit 1 | Flashcard 1.13 | 273.15 | 273.15 | Pass | None |
| assets/courses/aero1/u1.en.json / Unit 1 | Flashcard 1.14 | 0.514444 | 0.514444 | Pass | None |
| assets/courses/aero1/u1.en.json / Unit 1 | Flashcard 1.8 | 1.225 | 1.22523 | Pass | None |
| assets/courses/aero1/u3.en.json / Unit 3 | Flashcard 3.8 | 1004.5 | 1004.5 | Pass | None |
| assets/courses/aero1/u3.en.json / Unit 3 | Flashcard 3.11 | 2.83 | 2.82843 | Pass | None |
| assets/courses/aero1/u4.en.json / Unit 4 | Flashcard 4.14 | θ = 30 | 30 | Pass | None |
| assets/courses/aero1/u6.en.json / Unit 6 | Flashcard 6.2 | 0.1097 | 0.109662 | Pass | None |
| assets/courses/aero1/u6.en.json / Unit 6 | Flashcard 6.3 | 6.28 | 6.28319 | Pass | None |
| assets/courses/aero1/u6.en.json / Unit 6 | Flashcard 6.19 | 0.0873 | 0.0872665 | Pass | None |
| assets/courses/aero1/u9.en.json / Unit 9 | Flashcard 9.6 | 1.6875 | 1.6875 | Pass | None |
| assets/courses/aero1/u9.en.json / Unit 9 | Flashcard 9.7 | 0.577 | 0.57735 | Pass | None |
| assets/courses/aero1/u9.en.json / Unit 9 | Flashcard 9.16 | 26.38 | 26.3798 | Pass | None |
| assets/courses/aero1/u10.en.json / Unit 10 | Flashcard 10.15 | 0.76 | 0.759836 | Pass | None |
| assets/courses/aero1/u10.en.json / Unit 10 | Flashcard 10.18 | 1.075 | 1.07527 | Pass | None |
| assets/courses/aero1/u8.en.json / Unit 8 | Flashcard 8.4 | 1.328 | 1.328 | Pass | None |
| assets/courses/aero1/u8.en.json / Unit 8 | Flashcard 8.5 | 0.664 | 0.664 | Pass | None |
| Aerodynamics_I.html / Lab A | Data table, 12 cells | 0, 15.04, 101.40, 1.2266; 5,000, −17.41, 54.11, 0.7377; 11,000, −56.35, 22.71, 0.3652 | the same, cell by cell | Pass | None |
| Aerodynamics_I.html / Lab B | Data table, 6 cells | 100, 12.8; 500, 28.6; 1500, 49.5 | the same, cell by cell | Pass | None |
| Aerodynamics_I.html / Lab C | Data table, 8 cells | 0, 0; 2, 0.219; 4, 0.439; 6, 0.658 | the same, cell by cell | Pass | None |
| Aerodynamics_I.html / Lab D | Data table, 12 cells | Short wing, 0.20, 0.010, 4, 6.0, 4.0; Long wing, 0.30, 0.010, 9, 9.0, 6.0 | the same, cell by cell | Pass | None |
| Aerodynamics_I.html / Lab E | Data table, 8 cells | 1, 1.0, 1.20, 0.98; 2, 2.0, 1.70, 0.98 | the same, cell by cell | Pass | None |
| Aerodynamics_I.html / Lab F | Data table, 9 cells | 0.2, 0.0218, 9.19; 0.673, 0.0400, 16.81; 1.0, 0.0642, 15.57 | the same, cell by cell | Pass | None |
| Aerodynamics_I.html / Lab G | Data table, 30 cells | 0, 0, 0, 0, 0; 0.1, −540, 162, −1.00, 0.30; 0.3, −432, 54, −0.80, 0.10; 0.5, −270, 0, −0.50, 0; 0.7, −162, 0, −0.30, 0; 1.0, 0, 0, 0, 0 | the same, cell by cell | Pass | None |
| Aerodynamics_I.html / second method | hydrostatic integration to 11 km against the closed form | 22614.2 | 22614.2 | Pass | None |
| Aerodynamics_I.html / second method | and against NASA’s curve fit (0.5%) | 22.7074 | 22.6142 | Pass | None |
| Aerodynamics_I.html / second method | lift of a cylinder with clockwise circulation, by pressure integration | 1225 | 1225 | Pass | None |
| Aerodynamics_I.html / second method | its drag is zero (N/m) | 0 | 4.05349e-13 | Pass | None |
| Aerodynamics_I.html / second method | Γ = −∮V·ds counterclockwise for V_θ = −Γ/(2πr) | 20 | 20 | Pass | None |
| Aerodynamics_I.html / second method | parabolic camber c_l at 4° from the series | 0.689976 | 0.689976 | Pass | None |
| Aerodynamics_I.html / second method | and c_m,c/4 | -0.0628319 | -0.0628319 | Pass | None |
| Aerodynamics_I.html / second method | and the zero-lift angle | -0.04 | -0.04 | Pass | None |
| Aerodynamics_I.html / second method | elliptic loading: ∫sin²θ dθ gives C_Di = C_L²/(πAR) | 0.00994718 | 0.00994718 | Pass | None |
| Aerodynamics_I.html / second method | Blasius local coefficient 2f″(0) = 0.664 | 0.664 | 0.664115 | Pass | None |
| Aerodynamics_I.html / second method | and plate average 1.328 | 1.328 | 1.32823 | Pass | None |
| Aerodynamics_I.html / second method | and 99% thickness, printed as 5.0 (2%) | 5 | 4.91 | Pass | None |
| Aerodynamics_I.html / second method | shock M₁ = 1.5: conservation laws against the printed M₂ formula | 0.701089 | 0.701089 | Pass | None |
| Aerodynamics_I.html / second method | and the pressure formula | 2.45833 | 2.45833 | Pass | None |
| Aerodynamics_I.html / second method | shock M₁ = 2.0: conservation laws against the printed M₂ formula | 0.57735 | 0.57735 | Pass | None |
| Aerodynamics_I.html / second method | and the pressure formula | 4.5 | 4.5 | Pass | None |
| Aerodynamics_I.html / second method | shock M₁ = 3.0: conservation laws against the printed M₂ formula | 0.475191 | 0.475191 | Pass | None |
| Aerodynamics_I.html / second method | and the pressure formula | 10.3333 | 10.3333 | Pass | None |
| Aerodynamics_I.html / second method | oblique shock M₁ = 2.0: conserved tangential speed against the θ–β–M formula | 0.176262 | 0.176262 | Pass | None |
| Aerodynamics_I.html / second method | oblique shock M₁ = 3.0: conserved tangential speed against the θ–β–M formula | 0.226708 | 0.226708 | Pass | None |
| Aerodynamics_I.html / second method | ν(2.0) by integration | 26.3798 | 26.3798 | Pass | None |
| Aerodynamics_I.html / second method | ν(2.5) by integration | 39.1236 | 39.1236 | Pass | None |
| Aerodynamics_I.html / second method | least-drag speed by search | 38.5783 | 38.578 | Pass | None |
| Aerodynamics_I.html / second method | least-power speed over least-drag speed | 0.759836 | 0.759837 | Pass | None |
| Aerodynamics_I.html / second method | Breguet endurance by integrating dW/dt | 23709 | 23709 | Pass | None |

378 item-bound values, 191 printed steps, 85 lab cells, 2847 texts, 243 numbers and 326 signed values with units in answers, 78 formula slots, 200 keys and 200 cards match the built page and banks; 25 second-route checks agree; 18 of 18 planted errors caught; 180 legacy checks pass
