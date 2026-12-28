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
