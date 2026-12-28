# Aerospace Structures (AERO 330), English: verification

First-principles check by Claude, Dec 28 2026, under SCIENTIFIC_VERIFICATION_AGREEMENT.md. Made with `python3 scripts/courses/struct_plus/checks.py --table`; the commit reviewed is the head of the pull request.

Result: 348 item-bound values, 115 printed steps, 80 formula slots, 45 lab cells, 2783 texts, 200 keys and 200 cards match the built page and banks; 19 second-route checks agree; 18 of 18 planted errors caught; 172 legacy checks pass

Not checked here: playing the ten films (YouTube is blocked in Claude's workspace). Their IDs, titles and posters were confirmed by the film-posters workflow, run 52340508434.

## 1. Corrections to inherited content

| File / Section | Item Checked | Published Value (before) | Recalculated Value / Correction | Status (Pass / Fail) | Fix Required |
|---|---|---|---|---|---|
| Unit 1, planet section (STRUCT-001) | Titanium weight saving | "40–55% for titanium", cited to DOE | Not on the cited page. Removed | Fail, fixed | Done (English); translations later |
| Units 1 and 10, Lab A | DOE web page "Lightweight materials for cars and trucks" | Cited as a live source | Page not found on Dec 28 2026. Replaced by DOE Program Record 20-01 (Dec 31 2019), read the same day. Kept only what it states: 10% less weight, 6–8% better fuel economy in traditional engine-powered cars; lighter materials offset batteries. The 50–70%, 30–60% and 5-billion-gallon figures were removed | Fail, fixed | Done (English); translations later |
| Unit 1, planet section | "Aircraft gain even more than cars" | Unsourced comparison | Removed; the reason (weight is held up all flight) stays | Fail, fixed | Done |
| Unit 2, practice 3 | Wing-fuel question | "Why do airliners use wing fuel first or last?" | Reworded: center-tank fuel is burned first, so wing fuel keeps relieving the root | Fail, fixed | Done |
| Lab C, data table | Third column | "Scale reading" (38.9 g, 155.5 g) | Both are predictions. Column renamed "Predicted scale reading"; note and steps say to record your own readings | Fail, fixed | Done |
| Unit 9, concepts, equations, examples, practice; final exam 4 | Crack length in K = σ√(πa) | a called "the crack length" | For a central through crack a is half the length. Restated everywhere; 43.6 mm is the half-length, about 87 mm tip to tip. Numbers unchanged | Fail, fixed | Done |
| Unit 10, practice 3 | Index for a wing spar | E^(1/2)/ρ | That is for a solid beam whose section can grow both ways. With depth fixed by the airfoil only the flange area changes, so E/ρ applies | Fail, fixed | Done |
| Lab E, step 4 | "Explain why E₂ barely changes" | 5.77 to 8.55 GPa is a 48% rise | Now asks why E₂ stays close to the matrix stiffness | Fail, fixed | Done |
| Unit 7, Example 7.2 | Step "55,000 × 2/100 × 10⁶" | Reads as 1.1 × 10⁹ | 55,000 × 2/(100 × 10⁶) = 0.0011 m | Fail, fixed | Done |
| Unit 7, concepts | "Sharp corners … factor of three or more" | Mixed two cases | A round hole in a wide sheet under one-way tension gives 3; sharp corners can go further | Fail, fixed | Done |
| Unit 4 | Constant shear flow, Bredt–Batho, twist rate | Stated without scope; multi-cell boxes named in the summary but not taught | Limited to a single closed cell in one material; multi-cell concept, equation and a worked Try it added | Fail, fixed | Done |
| Unit 6 | Buckling | "High-strength materials do not help"; skins "are allowed to buckle" | Limited to elastic, slender columns, with a check against yield; only some thin metal panels are designed to buckle | Fail, fixed | Done |
| Units 1, 2, 3, 5, 8, 10 | Scope wording | See the diff of scripts/courses/struct.py | Conditions added (no bending relief, principal axis, same lift shape, solid rectangle, first estimate, constant V, c and L/D) | Fail, fixed | Done |
| Unit 9, Try it 9.1 (review of `6ea265a5b1`) | Life in flights, three figures | 46,100, from the rounded damage 2.167 × 10⁻⁵ | 1/(1/60,000 + 10/2,000,000) = 600,000/13 = 46,154, or 46,200 | Fail, fixed | Done |
| Units 8 and 10, Sources, APA, MLA (review of `6ea265a5b1`) | Year of films `X08j9Wl7AMI` and `5Huoj62ulcg` | 2022, the course's first run | 2023: YouTube upload date 2023-02-02, read by Chief of Staff. All ten upload dates are now in `film_meta.json` | Fail, fixed | Done |

## 2. Every checked value (373 rows)

| File / Section | Item Checked | Published Value | Recalculated Value | Status (Pass / Fail) | Fix Required |
|---|---|---|---|---|---|
| Aerospace_Structures.html / Unit 1 | Example 1.1 | Limit 1471.5 | 1471.5 | Pass | None |
| Aerospace_Structures.html / Unit 1 | Example 1.1 | ultimate 2207 | 2207.25 | Pass | None |
| Aerospace_Structures.html / Unit 1 | Example 1.2 | MS = 0.258 | 0.2575 | Pass | None |
| Aerospace_Structures.html / Unit 1 | Example 1.3 | 25.5 | 25.516 | Pass | None |
| Aerospace_Structures.html / Unit 1 | Example 1.3 | 43.75 | 43.75 | Pass | None |
| Aerospace_Structures.html / Unit 1 | Example 1.3 | 1.71 | 1.71461 | Pass | None |
| Aerospace_Structures.html / Unit 2 | Example 2.1 | 294.3 kN | 294.3 | Pass | None |
| Aerospace_Structures.html / Unit 2 | Example 2.1 | w = 17.31 | 17.3118 | Pass | None |
| Aerospace_Structures.html / Unit 2 | Example 2.1 | V = 294.3 | 294.3 | Pass | None |
| Aerospace_Structures.html / Unit 2 | Example 2.1 | 17,312 | 17311.8 | Pass | None |
| Aerospace_Structures.html / Unit 2 | Example 2.1 | M = 2.50 | 2.50155 | Pass | None |
| Aerospace_Structures.html / Unit 2 | Example 2.2 | M = 2.12 | 2.12338 | Pass | None |
| Aerospace_Structures.html / Unit 2 | Example 2.2 | 15.1 | 15.1174 | Pass | None |
| Aerospace_Structures.html / Unit 2 | Example 2.3 | Limit 6.25 | 6.25387 | Pass | None |
| Aerospace_Structures.html / Unit 2 | Example 2.3 | ultimate 9.38 | 9.38081 | Pass | None |
| Aerospace_Structures.html / Unit 3 | Example 3.1 | F = 15.6 | 15.6347 | Pass | None |
| Aerospace_Structures.html / Unit 3 | Example 3.2 | A = 0.0391 | 0.0390867 | Pass | None |
| Aerospace_Structures.html / Unit 3 | Example 3.2 | 391 | 390.867 | Pass | None |
| Aerospace_Structures.html / Unit 3 | Example 3.3 | 0.00704 | 0.00703561 | Pass | None |
| Aerospace_Structures.html / Unit 3 | Example 3.3 | σ = 400 | 400 | Pass | None |
| Aerospace_Structures.html / Unit 4 | Example 4.1 | A_e = 1.2 | 1.2 | Pass | None |
| Aerospace_Structures.html / Unit 4 | Example 4.1 | q = 208.3 | 208.333 | Pass | None |
| Aerospace_Structures.html / Unit 4 | Example 4.2 | 208,333 | 208333 | Pass | None |
| Aerospace_Structures.html / Unit 4 | Example 4.2 | τ = 52.1 | 52.0833 | Pass | None |
| Aerospace_Structures.html / Unit 4 | Example 4.3 | = 1300 | 1300 | Pass | None |
| Aerospace_Structures.html / Unit 4 | Example 4.3 | 4.18 × 10⁻³ | 0.00417953 | Pass | None |
| Aerospace_Structures.html / Unit 5 | Example 5.1 | 1200 | 1200 | Pass | None |
| Aerospace_Structures.html / Unit 5 | Example 5.1 | τ_max = 7.5 | 7.5 | Pass | None |
| Aerospace_Structures.html / Unit 5 | Example 5.2 | τ = 25 | 25 | Pass | None |
| Aerospace_Structures.html / Unit 5 | Example 5.3 | q = 100 | 100 | Pass | None |
| Aerospace_Structures.html / Unit 5 | Example 5.3 | (100 kN/m | 100 | Pass | None |
| Aerospace_Structures.html / Unit 6 | Example 6.1 | P_cr = 56.6 | 56.6121 | Pass | None |
| Aerospace_Structures.html / Unit 6 | Example 6.2 | P_cr = 226 | 226.448 | Pass | None |
| Aerospace_Structures.html / Unit 6 | Example 6.3 | 0.891 | 0.8911 | Pass | None |
| Aerospace_Structures.html / Unit 6 | Example 6.3 | σ_cr = 47.1 | 47.0596 | Pass | None |
| Aerospace_Structures.html / Unit 6 | Example 6.3 | 503 | 503 | Pass | None |
| Aerospace_Structures.html / Unit 7 | Example 7.1 | σ_h = 68.75 | 68.75 | Pass | None |
| Aerospace_Structures.html / Unit 7 | Example 7.1 | σ_a = 34.4 | 34.375 | Pass | None |
| Aerospace_Structures.html / Unit 7 | Example 7.2 | = 0.0011 | 0.0011 | Pass | None |
| Aerospace_Structures.html / Unit 7 | Example 7.2 | t = 1.1 | 1.1 | Pass | None |
| Aerospace_Structures.html / Unit 7 | Example 7.3 | σ = 34.4 | 34.375 | Pass | None |
| Aerospace_Structures.html / Unit 8 | Example 8.1 | E₁ = 139.4 | 139.4 | Pass | None |
| Aerospace_Structures.html / Unit 8 | Example 8.1 | ρ = 1560 | 1560 | Pass | None |
| Aerospace_Structures.html / Unit 8 | Example 8.2 | E₂ = 8.55 | 8.55473 | Pass | None |
| Aerospace_Structures.html / Unit 8 | Example 8.2 | 16.3 | 16.2951 | Pass | None |
| Aerospace_Structures.html / Unit 8 | Example 8.3 | = 0.574 | 0.573968 | Pass | None |
| Aerospace_Structures.html / Unit 8 | Example 8.3 | 42.6 | 42.6032 | Pass | None |
| Aerospace_Structures.html / Unit 9 | Example 9.1 | D = 0.30 | 0.3 | Pass | None |
| Aerospace_Structures.html / Unit 9 | Example 9.1 | 30% | 30 | Pass | None |
| Aerospace_Structures.html / Unit 9 | Example 9.2 | 0.01 m | 0.01 | Pass | None |
| Aerospace_Structures.html / Unit 9 | Example 9.2 | K = 17.7 | 17.7245 | Pass | None |
| Aerospace_Structures.html / Unit 9 | Example 9.3 | = 0.0436 | 0.0435766 | Pass | None |
| Aerospace_Structures.html / Unit 9 | Example 9.3 | 87.2 | 87.2 | Pass | None |
| Aerospace_Structures.html / Unit 9 | Example 9.3 | a_c = 43.6 | 43.5766 | Pass | None |
| Aerospace_Structures.html / Unit 9 | Example 9.3 | about 87 | 87.1532 | Pass | None |
| Aerospace_Structures.html / Unit 10 | Example 10.1 | m_fuel = 15 | 15.0011 | Pass | None |
| Aerospace_Structures.html / Unit 10 | Example 10.2 | About 200 | 200.014 | Pass | None |
| Aerospace_Structures.html / Unit 10 | Example 10.3 | = 1.48 | 1.47843 | Pass | None |
| Aerospace_Structures.html / Unit 10 | Example 10.3 | Ti: 1.09 | 1.09454 | Pass | None |
| Aerospace_Structures.html / Unit 10 | Example 10.3 | steel: 0.75 | 0.75113 | Pass | None |
| Aerospace_Structures.html / Unit 10 | Example 10.3 | laminate: 2.58 | 2.5758 | Pass | None |
| Aerospace_Structures.html / Unit 1 | Practice 1.1 | = 179 | 179.004 | Pass | None |
| Aerospace_Structures.html / Unit 1 | Practice 1.2 | = 199 | 198.646 | Pass | None |
| Aerospace_Structures.html / Unit 1 | Practice 1.3 | = 26.1 | 26.1146 | Pass | None |
| Aerospace_Structures.html / Unit 2 | Practice 2.2 | = 0.849 | 0.848826 | Pass | None |
| Aerospace_Structures.html / Unit 2 | Practice 2.4 | = 735.8 | 735.75 | Pass | None |
| Aerospace_Structures.html / Unit 3 | Practice 3.3 | = 0.00125 | 0.00125 | Pass | None |
| Aerospace_Structures.html / Unit 4 | Practice 4.1 | = 79.6 | 79.5775 | Pass | None |
| Aerospace_Structures.html / Unit 4 | Practice 4.2 | 1.257 × 10⁻⁵ | 1.25664e-05 | Pass | None |
| Aerospace_Structures.html / Unit 5 | Practice 5.4 | 15 | 15 | Pass | None |
| Aerospace_Structures.html / Unit 6 | Practice 6.2 | 188 | 188.239 | Pass | None |
| Aerospace_Structures.html / Unit 6 | Practice 6.4 | 2 | 2 | Pass | None |
| Aerospace_Structures.html / Unit 7 | Practice 7.4 | 20% | 20 | Pass | None |
| Aerospace_Structures.html / Unit 8 | Practice 8.1 | = 116.8 | 116.75 | Pass | None |
| Aerospace_Structures.html / Unit 8 | Practice 8.3 | = 89.4 | 89.359 | Pass | None |
| Aerospace_Structures.html / Unit 9 | Practice 9.1 | 10.9 | 10.8942 | Pass | None |
| Aerospace_Structures.html / Unit 9 | Practice 9.2 | 1 | 1 | Pass | None |
| Aerospace_Structures.html / Unit 9 | Practice 9.4 | a = 40 | 40 | Pass | None |
| Aerospace_Structures.html / Unit 9 | Practice 9.4 | = 17.7 | 17.7245 | Pass | None |
| Aerospace_Structures.html / Unit 10 | Practice 10.1 | 200 | 200 | Pass | None |
| Aerospace_Structures.html / Unit 10 | Practice 10.2 | = 632 | 632 | Pass | None |
| Aerospace_Structures.html / Unit 1 | Try it 1.1 | 10,791 | 10791 | Pass | None |
| Aerospace_Structures.html / Unit 1 | Try it 1.1 | = 41,006 | 41005.8 | Pass | None |
| Aerospace_Structures.html / Unit 1 | Try it 1.1 | = 61,509 | 61508.7 | Pass | None |
| Aerospace_Structures.html / Unit 1 | Try it 1.1 | W = 10.8 | 10.791 | Pass | None |
| Aerospace_Structures.html / Unit 1 | Try it 1.1 | limit load 41.0 | 41.0058 | Pass | None |
| Aerospace_Structures.html / Unit 1 | Try it 1.1 | ultimate load 61.5 | 61.5087 | Pass | None |
| Aerospace_Structures.html / Unit 1 | Try it 1.2 | MS = 0.692 on | 0.692308 | Pass | None |
| Aerospace_Structures.html / Unit 1 | Try it 1.2 | 0.218 on | 0.217949 | Pass | None |
| Aerospace_Structures.html / Unit 1 | Try it 1.3 | 1.789 × 10⁻⁴ | 0.000178926 | Pass | None |
| Aerospace_Structures.html / Unit 1 | Try it 1.3 | 1.023 × 10⁻⁴ | 0.000102273 | Pass | None |
| Aerospace_Structures.html / Unit 1 | Try it 1.3 | 0.503 kg/m in | 0.502783 | Pass | None |
| Aerospace_Structures.html / Unit 1 | Try it 1.3 | 0.453 kg/m in | 0.453068 | Pass | None |
| Aerospace_Structures.html / Unit 1 | Try it 1.3 | about 10 | 10 | Pass | None |
| Aerospace_Structures.html / Unit 1 | Try it 1.4 | = 2.859 | 2.85914 | Pass | None |
| Aerospace_Structures.html / Unit 1 | Try it 1.4 | = 1.023 | 1.02346 | Pass | None |
| Aerospace_Structures.html / Unit 1 | Try it 1.4 | is 1.02 | 1.02346 | Pass | None |
| Aerospace_Structures.html / Unit 1 | Try it 1.4 | about 2 | 2.34612 | Pass | None |
| Aerospace_Structures.html / Unit 2 | Try it 2.1 | V = 1962 | 1962 | Pass | None |
| Aerospace_Structures.html / Unit 2 | Try it 2.1 | w = 261.6 N/m, | 261.6 | Pass | None |
| Aerospace_Structures.html / Unit 2 | Try it 2.1 | M = 7.36 | 7.3575 | Pass | None |
| Aerospace_Structures.html / Unit 2 | Try it 2.2 | V = 147 kN | 147.15 | Pass | None |
| Aerospace_Structures.html / Unit 2 | Try it 2.2 | = 147.2 | 147.15 | Pass | None |
| Aerospace_Structures.html / Unit 2 | Try it 2.2 | M = 625 kN | 625.388 | Pass | None |
| Aerospace_Structures.html / Unit 2 | Try it 2.2 | = 625.4 | 625.388 | Pass | None |
| Aerospace_Structures.html / Unit 2 | Try it 2.3 | = 49,050 | 49050 | Pass | None |
| Aerospace_Structures.html / Unit 2 | Try it 2.3 | = 245,250 | 245250 | Pass | None |
| Aerospace_Structures.html / Unit 2 | Try it 2.3 | = 2,256,300 | 2.2563e+06 | Pass | None |
| Aerospace_Structures.html / Unit 2 | Try it 2.3 | 2,501,550 | 2.50155e+06 | Pass | None |
| Aerospace_Structures.html / Unit 2 | Try it 2.3 | = 0.098 | 0.0980392 | Pass | None |
| Aerospace_Structures.html / Unit 2 | Try it 2.3 | By 0.245 | 0.24525 | Pass | None |
| Aerospace_Structures.html / Unit 2 | Try it 2.3 | about 10 | 9.80392 | Pass | None |
| Aerospace_Structures.html / Unit 2 | Try it 2.3 | to 2.26 | 2.2563 | Pass | None |
| Aerospace_Structures.html / Unit 2 | Try it 2.4 | w_0 = 34.6 kN/m and | 34.6235 | Pass | None |
| Aerospace_Structures.html / Unit 2 | Try it 2.4 | = 34.62 | 34.6235 | Pass | None |
| Aerospace_Structures.html / Unit 2 | Try it 2.4 | M = 1.67 | 1.6677 | Pass | None |
| Aerospace_Structures.html / Unit 2 | Try it 2.4 | = 1667.7 | 1667.7 | Pass | None |
| Aerospace_Structures.html / Unit 3 | Try it 3.1 | F = 66.7 kN | 66.6667 | Pass | None |
| Aerospace_Structures.html / Unit 3 | Try it 3.1 | σ = 111 MPa | 111.111 | Pass | None |
| Aerospace_Structures.html / Unit 3 | Try it 3.1 | = 111.1 | 111.111 | Pass | None |
| Aerospace_Structures.html / Unit 3 | Try it 3.2 | 106,667 | 106667 | Pass | None |
| Aerospace_Structures.html / Unit 3 | Try it 3.2 | σ = 150 MPa at | 150 | Pass | None |
| Aerospace_Structures.html / Unit 3 | Try it 3.3 | I = 2.576 × 10⁷ | 2.576e+07 | Pass | None |
| Aerospace_Structures.html / Unit 3 | Try it 3.3 | 69.9 MPa in | 69.8758 | Pass | None |
| Aerospace_Structures.html / Unit 3 | Try it 3.3 | 58.2 MPa in | 58.2298 | Pass | None |
| Aerospace_Structures.html / Unit 3 | Try it 3.4 | = 9848 | 9848.08 | Pass | None |
| Aerospace_Structures.html / Unit 3 | Try it 3.4 | = 1736 | 1736.48 | Pass | None |
| Aerospace_Structures.html / Unit 3 | Try it 3.4 | = 49.2 | 49.2404 | Pass | None |
| Aerospace_Structures.html / Unit 3 | Try it 3.4 | = 52.1 | 52.0945 | Pass | None |
| Aerospace_Structures.html / Unit 3 | Try it 3.4 | σ = 101 | 101.335 | Pass | None |
| Aerospace_Structures.html / Unit 4 | Try it 4.1 | 0.005027 | 0.00502655 | Pass | None |
| Aerospace_Structures.html / Unit 4 | Try it 4.1 | q = 59.7 kN/m and | 59.6831 | Pass | None |
| Aerospace_Structures.html / Unit 4 | Try it 4.1 | τ = 39.8 MPa | 39.7887 | Pass | None |
| Aerospace_Structures.html / Unit 4 | Try it 4.2 | = 2133 | 2133.33 | Pass | None |
| Aerospace_Structures.html / Unit 4 | Try it 4.2 | About 21 | 21.3333 | Pass | None |
| Aerospace_Structures.html / Unit 4 | Try it 4.3 | = 125,000 | 125000 | Pass | None |
| Aerospace_Structures.html / Unit 4 | Try it 4.3 | τ = 62.5 MPa in | 62.5 | Pass | None |
| Aerospace_Structures.html / Unit 4 | Try it 4.3 | and 31.25 | 31.25 | Pass | None |
| Aerospace_Structures.html / Unit 4 | Try it 4.3 | = 0.01302 | 0.0130208 | Pass | None |
| Aerospace_Structures.html / Unit 4 | Try it 4.3 | twists 0.0130 | 0.0130208 | Pass | None |
| Aerospace_Structures.html / Unit 4 | Try it 4.3 | about 0.75 | 0.746039 | Pass | None |
| Aerospace_Structures.html / Unit 4 | Try it 4.4 | q₁ = 0.8889 | 0.888889 | Pass | None |
| Aerospace_Structures.html / Unit 4 | Try it 4.4 | = 115,385 | 115385 | Pass | None |
| Aerospace_Structures.html / Unit 4 | Try it 4.4 | q₁ = 103 | 102.564 | Pass | None |
| Aerospace_Structures.html / Unit 4 | Try it 4.4 | q₂ = 115 kN | 115.385 | Pass | None |
| Aerospace_Structures.html / Unit 4 | Try it 4.4 | about 13 | 12.8205 | Pass | None |
| Aerospace_Structures.html / Unit 5 | Try it 5.1 | = 3000 | 3000 | Pass | None |
| Aerospace_Structures.html / Unit 5 | Try it 5.1 | Average 4 | 4 | Pass | None |
| Aerospace_Structures.html / Unit 5 | Try it 5.1 | largest 6 | 6 | Pass | None |
| Aerospace_Structures.html / Unit 5 | Try it 5.2 | q = 72 N/mm (72 | 72 | Pass | None |
| Aerospace_Structures.html / Unit 5 | Try it 5.2 | τ = 60 MPa. | 60 | Pass | None |
| Aerospace_Structures.html / Unit 5 | Try it 5.3 | e = 15 mm | 15 | Pass | None |
| Aerospace_Structures.html / Unit 5 | Try it 5.4 | = 30,000 | 30000 | Pass | None |
| Aerospace_Structures.html / Unit 5 | Try it 5.4 | = 426.7 | 426.667 | Pass | None |
| Aerospace_Structures.html / Unit 5 | Try it 5.4 | T = 30 N·m | 30 | Pass | None |
| Aerospace_Structures.html / Unit 5 | Try it 5.4 | τ = 141 MPa. | 140.625 | Pass | None |
| Aerospace_Structures.html / Unit 5 | Try it 5.4 | = 140.6 | 140.625 | Pass | None |
| Aerospace_Structures.html / Unit 6 | Try it 6.1 | = 10,484 | 10483.7 | Pass | None |
| Aerospace_Structures.html / Unit 6 | Try it 6.1 | P_cr = 10.5 | 10.4837 | Pass | None |
| Aerospace_Structures.html / Unit 6 | Try it 6.1 | only 74.9 | 74.8837 | Pass | None |
| Aerospace_Structures.html / Unit 6 | Try it 6.2 | = 0.4206 | 0.42061 | Pass | None |
| Aerospace_Structures.html / Unit 6 | Try it 6.2 | About 0.42 | 0.42061 | Pass | None |
| Aerospace_Structures.html / Unit 6 | Try it 6.3 | 2.647 × 10¹¹ | 2.64711e+11 | Pass | None |
| Aerospace_Structures.html / Unit 6 | Try it 6.3 | 3.778 × 10⁻⁴ | 0.000377771 | Pass | None |
| Aerospace_Structures.html / Unit 6 | Try it 6.3 | = 0.01944 | 0.0194363 | Pass | None |
| Aerospace_Structures.html / Unit 6 | Try it 6.3 | = 102.9 | 102.9 | Pass | None |
| Aerospace_Structures.html / Unit 6 | Try it 6.3 | about 102 | 102 | Pass | None |
| Aerospace_Structures.html / Unit 6 | Try it 6.4 | KL/r = 37.5. For | 37.5081 | Pass | None |
| Aerospace_Structures.html / Unit 7 | Try it 7.1 | σ_h = 67.7 MPa | 67.6667 | Pass | None |
| Aerospace_Structures.html / Unit 7 | Try it 7.1 | σ_a = 33.8 MPa | 33.8333 | Pass | None |
| Aerospace_Structures.html / Unit 7 | Try it 7.2 | = 0.000677 | 0.000676667 | Pass | None |
| Aerospace_Structures.html / Unit 7 | Try it 7.2 | t = 0.68 | 0.676667 | Pass | None |
| Aerospace_Structures.html / Unit 7 | Try it 7.3 | = 0.0402 | 0.0402124 | Pass | None |
| Aerospace_Structures.html / Unit 7 | Try it 7.3 | = 34.4 | 34.375 | Pass | None |
| Aerospace_Structures.html / Unit 7 | Try it 7.3 | = 59.7 | 59.6831 | Pass | None |
| Aerospace_Structures.html / Unit 7 | Try it 7.3 | 94.1 MPa in | 94.0581 | Pass | None |
| Aerospace_Structures.html / Unit 7 | Try it 7.3 | and 25.3 | 25.3081 | Pass | None |
| Aerospace_Structures.html / Unit 7 | Try it 7.4 | = 171.9 | 171.875 | Pass | None |
| Aerospace_Structures.html / Unit 7 | Try it 7.4 | 172 | 171.875 | Pass | None |
| Aerospace_Structures.html / Unit 7 | Try it 7.4 | = 85.9 | 85.9375 | Pass | None |
| Aerospace_Structures.html / Unit 7 | Try it 7.4 | about 86 | 85.9375 | Pass | None |
| Aerospace_Structures.html / Unit 8 | Try it 8.1 | E₁ = 41.2 GPa, | 41.175 | Pass | None |
| Aerospace_Structures.html / Unit 8 | Try it 8.1 | ρ = 1942.5 kg/m³ and | 1942.5 | Pass | None |
| Aerospace_Structures.html / Unit 8 | Try it 8.1 | E₁/ρ = 21.2 MJ | 21.1969 | Pass | None |
| Aerospace_Structures.html / Unit 8 | Try it 8.2 | = 138 | 138 | Pass | None |
| Aerospace_Structures.html / Unit 8 | Try it 8.2 | = 139.4 | 139.4 | Pass | None |
| Aerospace_Structures.html / Unit 8 | Try it 8.2 | = 0.990 | 0.989957 | Pass | None |
| Aerospace_Structures.html / Unit 8 | Try it 8.2 | About 99 | 98.9957 | Pass | None |
| Aerospace_Structures.html / Unit 8 | Try it 8.3 | V_f = 0.514, or | 0.514349 | Pass | None |
| Aerospace_Structures.html / Unit 8 | Try it 8.3 | about 51 | 51.4349 | Pass | None |
| Aerospace_Structures.html / Unit 8 | Try it 8.4 | = 2.016 | 2.01606 | Pass | None |
| Aerospace_Structures.html / Unit 8 | Try it 8.4 | t = 2.02 mm | 2.01606 | Pass | None |
| Aerospace_Structures.html / Unit 8 | Try it 8.4 | = 5.62 | 5.62 | Pass | None |
| Aerospace_Structures.html / Unit 8 | Try it 8.4 | = 3.23 | 3.2257 | Pass | None |
| Aerospace_Structures.html / Unit 8 | Try it 8.4 | saving 2.39 | 2.3943 | Pass | None |
| Aerospace_Structures.html / Unit 8 | Try it 8.4 | about 43 | 42.6032 | Pass | None |
| Aerospace_Structures.html / Unit 9 | Try it 9.1 | 1.667 × 10⁻⁵ | 1.66667e-05 | Pass | None |
| Aerospace_Structures.html / Unit 9 | Try it 9.1 | 5.0 × 10⁻⁶ | 5e-06 | Pass | None |
| Aerospace_Structures.html / Unit 9 | Try it 9.1 | flight = 2.167 × 10⁻⁵ | 2.16667e-05 | Pass | None |
| Aerospace_Structures.html / Unit 9 | Try it 9.1 | = 46,154 flights | 46153.8 | Pass | None |
| Aerospace_Structures.html / Unit 9 | Try it 9.1 | or 46,200 to | 46200 | Pass | None |
| Aerospace_Structures.html / Unit 9 | Try it 9.1 | About 46,200 | 46200 | Pass | None |
| Aerospace_Structures.html / Unit 9 | Try it 9.2 | 0.005 m | 0.005 | Pass | None |
| Aerospace_Structures.html / Unit 9 | Try it 9.2 | = 15.04 | 15.0398 | Pass | None |
| Aerospace_Structures.html / Unit 9 | Try it 9.2 | K = 15.0 | 15.0398 | Pass | None |
| Aerospace_Structures.html / Unit 9 | Try it 9.2 | = 2.46 | 2.46014 | Pass | None |
| Aerospace_Structures.html / Unit 9 | Try it 9.2 | about 2.5 | 2.46014 | Pass | None |
| Aerospace_Structures.html / Unit 9 | Try it 9.3 | = 0.0194 | 0.0193674 | Pass | None |
| Aerospace_Structures.html / Unit 9 | Try it 9.3 | = 0.0387 | 0.0387348 | Pass | None |
| Aerospace_Structures.html / Unit 9 | Try it 9.3 | a_c = 19.4 | 19.3674 | Pass | None |
| Aerospace_Structures.html / Unit 9 | Try it 9.3 | about 39 | 38.7348 | Pass | None |
| Aerospace_Structures.html / Unit 9 | Try it 9.4 | = 177.2 | 177.245 | Pass | None |
| Aerospace_Structures.html / Unit 9 | Try it 9.4 | 5.564 × 10⁻⁴ | 0.000556405 | Pass | None |
| Aerospace_Structures.html / Unit 9 | Try it 9.4 | N = 44,400 cycles. | 44400 | Pass | None |
| Aerospace_Structures.html / Unit 10 | Try it 10.1 | = 0.2840 | 0.284025 | Pass | None |
| Aerospace_Structures.html / Unit 10 | Try it 10.1 | = 113.6 | 113.61 | Pass | None |
| Aerospace_Structures.html / Unit 10 | Try it 10.1 | About 114 | 113.61 | Pass | None |
| Aerospace_Structures.html / Unit 10 | Try it 10.2 | 1.6667 × 10⁻⁴ | 0.000166667 | Pass | None |
| Aerospace_Structures.html / Unit 10 | Try it 10.2 | x = 0.213 and | 0.213129 | Pass | None |
| Aerospace_Structures.html / Unit 10 | Try it 10.2 | = 0.2131 | 0.213129 | Pass | None |
| Aerospace_Structures.html / Unit 10 | Try it 10.2 | = 11,877 | 11877.2 | Pass | None |
| Aerospace_Structures.html / Unit 10 | Try it 10.2 | about 11,900 | 11900 | Pass | None |
| Aerospace_Structures.html / Unit 10 | Try it 10.3 | 0.605, so | 0.605277 | Pass | None |
| Aerospace_Structures.html / Unit 10 | Try it 10.3 | about 39 | 39.4723 | Pass | None |
| Aerospace_Structures.html / Unit 10 | Try it 10.4 | = 1.4286 | 1.42857 | Pass | None |
| Aerospace_Structures.html / Unit 10 | Try it 10.4 | About 714 | 714.286 | Pass | None |
| Aerospace_Structures.html / Midterm | Exam 1.1 | 57 kN | 57 | Pass | None |
| Aerospace_Structures.html / Midterm | Exam 1.2 | 25 kN·m | 25 | Pass | None |
| Aerospace_Structures.html / Midterm | Exam 1.3 | 250 kN | 250 | Pass | None |
| Aerospace_Structures.html / Midterm | Exam 1.4 | 200 kN/m | 200 | Pass | None |
| Aerospace_Structures.html / Midterm | Exam 1.5 | 7.5 MPa | 7.5 | Pass | None |
| Aerospace_Structures.html / Final | Exam 2.1 | 6909 | 6908.72 | Pass | None |
| Aerospace_Structures.html / Final | Exam 2.2 | 72 MPa | 72 | Pass | None |
| Aerospace_Structures.html / Final | Exam 2.3 | 128.1 | 128.075 | Pass | None |
| Aerospace_Structures.html / Final | Exam 2.4 | = 0.0127 | 0.0127324 | Pass | None |
| Aerospace_Structures.html / Final | Exam 2.4 | 12.7 mm, | 12.7324 | Pass | None |
| Aerospace_Structures.html / Final | Exam 2.4 | about 25 | 25.4648 | Pass | None |
| Aerospace_Structures.html / Final | Exam 2.5 | 0.7 | 0.7 | Pass | None |
| Aerospace_Structures.html / Final | Exam 2.6 | 75 | 75 | Pass | None |
| Aerospace_Structures.html / Lab A | Lab A | = 25.5 | 25.516 | Pass | None |
| Aerospace_Structures.html / Lab A | Lab A | = 375 | 375 | Pass | None |
| Aerospace_Structures.html / Lab B | Lab B | 6.75 × 10⁻¹¹ | 6.75e-11 | Pass | None |
| Aerospace_Structures.html / Lab B | Lab B | = 7.72 | 7.71605 | Pass | None |
| Aerospace_Structures.html / Lab B | Lab B | about 1 | 0.981 | Pass | None |
| Aerospace_Structures.html / Lab C | Lab C | 5.15 × 10⁻¹³ | 5.153e-13 | Pass | None |
| Aerospace_Structures.html / Lab C | Lab C | = 0.381 | 0.381435 | Pass | None |
| Aerospace_Structures.html / Lab C | Lab C | 38.9 g | 38.8823 | Pass | None |
| Aerospace_Structures.html / Lab C | Lab C | factor of 4 | 4 | Pass | None |
| Aerospace_Structures.html / Lab D | Lab D | = 103.1 | 103.125 | Pass | None |
| Aerospace_Structures.html / Lab D | Lab D | = 1.65 | 1.65 | Pass | None |
| Aerospace_Structures.html / Lab E | Lab E | = 116.8 | 116.75 | Pass | None |
| Aerospace_Structures.html / Lab E | Lab E | = 5.77 | 5.77475 | Pass | None |
| Aerospace_Structures.html / Lab F | Lab F | = 0.5 | 0.5 | Pass | None |
| Aerospace_Structures.html / Lab F | Lab F | = 15 | 15 | Pass | None |
| assets/courses/struct/u1.en.json / Unit 1 | Quiz 1.2 | 2.5 | 2.5 | Pass | None |
| assets/courses/struct/u1.en.json / Unit 1 | Quiz 1.4 | 120 kN | 120 | Pass | None |
| assets/courses/struct/u1.en.json / Unit 1 | Quiz 1.5 | 0.25 | 0.25 | Pass | None |
| assets/courses/struct/u1.en.json / Unit 1 | Quiz 1.8 | 25 MJ/kg | 25 | Pass | None |
| assets/courses/struct/u1.en.json / Unit 1 | Quiz 1.11 | 1 | 1 | Pass | None |
| assets/courses/struct/u1.en.json / Unit 1 | Quiz 1.13 | 450 MPa | 450 | Pass | None |
| assets/courses/struct/u1.en.json / Unit 1 | Quiz 1.18 | 43.8 MJ/kg | 43.75 | Pass | None |
| assets/courses/struct/u1.en.json / Unit 1 | Quiz 1.19 | 3.2 kg | 3.2 | Pass | None |
| assets/courses/struct/u2.en.json / Unit 2 | Quiz 2.3 | 54 kN·m | 54 | Pass | None |
| assets/courses/struct/u2.en.json / Unit 2 | Quiz 2.4 | 20 kN | 20 | Pass | None |
| assets/courses/struct/u2.en.json / Unit 2 | Quiz 2.6 | 0.424 | 0.424413 | Pass | None |
| assets/courses/struct/u2.en.json / Unit 2 | Quiz 2.7 | 0.849 | 0.848826 | Pass | None |
| assets/courses/struct/u2.en.json / Unit 2 | Quiz 2.11 | 4 | 4 | Pass | None |
| assets/courses/struct/u2.en.json / Unit 2 | Quiz 2.12 | 2 | 2 | Pass | None |
| assets/courses/struct/u2.en.json / Unit 2 | Quiz 2.15 | 80 kN·m | 80 | Pass | None |
| assets/courses/struct/u2.en.json / Unit 2 | Quiz 2.16 | 1/4 | 0.25 | Pass | None |
| assets/courses/struct/u2.en.json / Unit 2 | Quiz 2.18 | 240 kN·m | 240 | Pass | None |
| assets/courses/struct/u3.en.json / Unit 3 | Quiz 3.3 | 120 kN | 120 | Pass | None |
| assets/courses/struct/u3.en.json / Unit 3 | Quiz 3.4 | 300 MPa | 300 | Pass | None |
| assets/courses/struct/u3.en.json / Unit 3 | Quiz 3.7 | 4.0 × 10⁶ mm⁴ | 4e+06 | Pass | None |
| assets/courses/struct/u3.en.json / Unit 3 | Quiz 3.10 | 8 | 8 | Pass | None |
| assets/courses/struct/u3.en.json / Unit 3 | Quiz 3.11 | 1/4 | 0.25 | Pass | None |
| assets/courses/struct/u3.en.json / Unit 3 | Quiz 3.16 | 0.80 | 0.8 | Pass | None |
| assets/courses/struct/u3.en.json / Unit 3 | Quiz 3.17 | 0.020 m² | 0.02 | Pass | None |
| assets/courses/struct/u3.en.json / Unit 3 | Quiz 3.18 | 360 MPa | 360 | Pass | None |
| assets/courses/struct/u4.en.json / Unit 4 | Quiz 4.2 | 80 kN/m | 80 | Pass | None |
| assets/courses/struct/u4.en.json / Unit 4 | Quiz 4.5 | 150 kN/m | 150 | Pass | None |
| assets/courses/struct/u4.en.json / Unit 4 | Quiz 4.7 | 1/2 | 0.5 | Pass | None |
| assets/courses/struct/u4.en.json / Unit 4 | Quiz 4.10 | 3.4° | 3.43775 | Pass | None |
| assets/courses/struct/u4.en.json / Unit 4 | Quiz 4.14 | 31.8 MPa | 31.831 | Pass | None |
| assets/courses/struct/u4.en.json / Unit 4 | Quiz 4.18 | 400 | 400 | Pass | None |
| assets/courses/struct/u5.en.json / Unit 5 | Quiz 5.3 | 6 MPa | 6 | Pass | None |
| assets/courses/struct/u5.en.json / Unit 5 | Quiz 5.9 | 45 MPa | 45 | Pass | None |
| assets/courses/struct/u5.en.json / Unit 5 | Quiz 5.10 | 150 kN/m | 150 | Pass | None |
| assets/courses/struct/u5.en.json / Unit 5 | Quiz 5.13 | 1/2 | 0.5 | Pass | None |
| assets/courses/struct/u5.en.json / Unit 5 | Quiz 5.15 | 50 N/mm | 50 | Pass | None |
| assets/courses/struct/u5.en.json / Unit 5 | Quiz 5.18 | 100 N·m | 100 | Pass | None |
| assets/courses/struct/u6.en.json / Unit 6 | Quiz 6.3 | 0.5 | 0.5 | Pass | None |
| assets/courses/struct/u6.en.json / Unit 6 | Quiz 6.4 | 2 | 2 | Pass | None |
| assets/courses/struct/u6.en.json / Unit 6 | Quiz 6.5 | 4 | 4 | Pass | None |
| assets/courses/struct/u6.en.json / Unit 6 | Quiz 6.8 | 4 | 4 | Pass | None |
| assets/courses/struct/u6.en.json / Unit 6 | Quiz 6.9 | 90 MPa | 90 | Pass | None |
| assets/courses/struct/u6.en.json / Unit 6 | Quiz 6.10 | 4 | 4 | Pass | None |
| assets/courses/struct/u6.en.json / Unit 6 | Quiz 6.13 | 9.5 mm | 9.48683 | Pass | None |
| assets/courses/struct/u6.en.json / Unit 6 | Quiz 6.14 | 100 | 100 | Pass | None |
| assets/courses/struct/u6.en.json / Unit 6 | Quiz 6.18 | 48 kN | 48 | Pass | None |
| assets/courses/struct/u7.en.json / Unit 7 | Quiz 7.2 | 50 MPa | 50 | Pass | None |
| assets/courses/struct/u7.en.json / Unit 7 | Quiz 7.6 | 1.5 times as large | 1.5 | Pass | None |
| assets/courses/struct/u7.en.json / Unit 7 | Quiz 7.7 | 3 times the nominal value | 3 | Pass | None |
| assets/courses/struct/u7.en.json / Unit 7 | Quiz 7.11 | 25% | 25 | Pass | None |
| assets/courses/struct/u7.en.json / Unit 7 | Quiz 7.13 | 100 MPa | 100 | Pass | None |
| assets/courses/struct/u7.en.json / Unit 7 | Quiz 7.17 | 100 kN/m | 100 | Pass | None |
| assets/courses/struct/u7.en.json / Unit 7 | Quiz 7.19 | 180 MPa | 180 | Pass | None |
| assets/courses/struct/u8.en.json / Unit 8 | Quiz 8.4 | 102 GPa | 102 | Pass | None |
| assets/courses/struct/u8.en.json / Unit 8 | Quiz 8.5 | 7.8 GPa | 7.84314 | Pass | None |
| assets/courses/struct/u8.en.json / Unit 8 | Quiz 8.11 | 0.4 | 0.4 | Pass | None |
| assets/courses/struct/u8.en.json / Unit 8 | Quiz 8.12 | 1500 kg/m³ | 1500 | Pass | None |
| assets/courses/struct/u8.en.json / Unit 8 | Quiz 8.14 | 50% | 50 | Pass | None |
| assets/courses/struct/u8.en.json / Unit 8 | Quiz 8.18 | 20% | 20 | Pass | None |
| assets/courses/struct/u9.en.json / Unit 9 | Quiz 9.3 | 1 | 1 | Pass | None |
| assets/courses/struct/u9.en.json / Unit 9 | Quiz 9.4 | 0.50 | 0.5 | Pass | None |
| assets/courses/struct/u9.en.json / Unit 9 | Quiz 9.5 | 20,000 | 20000 | Pass | None |
| assets/courses/struct/u9.en.json / Unit 9 | Quiz 9.8 | 25.1 MPa√m | 25.0663 | Pass | None |
| assets/courses/struct/u9.en.json / Unit 9 | Quiz 9.10 | 1/4 | 0.25 | Pass | None |
| assets/courses/struct/u9.en.json / Unit 9 | Quiz 9.11 | 4 times as large | 4 | Pass | None |
| assets/courses/struct/u9.en.json / Unit 9 | Quiz 9.13 | 8 times faster | 8 | Pass | None |
| assets/courses/struct/u10.en.json / Unit 10 | Quiz 10.2 | 0.40 kg of fuel per flight | 0.4 | Pass | None |
| assets/courses/struct/u10.en.json / Unit 10 | Quiz 10.10 | 180 tonnes | 180 | Pass | None |
| assets/courses/struct/u10.en.json / Unit 10 | Quiz 10.11 | 316 tonnes | 316 | Pass | None |
| assets/courses/struct/u10.en.json / Unit 10 | Quiz 10.16 | 2% | 2 | Pass | None |
| assets/courses/struct/u10.en.json / Unit 10 | Quiz 10.17 | 1/1.1 | 0.909091 | Pass | None |
| assets/courses/struct/u10.en.json / Unit 10 | Quiz 10.19 | 300 kg | 300 | Pass | None |
| assets/courses/struct/u2.en.json / Unit 2 | Quiz 2.6 | 0.424 | 0.424413 | Pass | None |
| assets/courses/struct/u4.en.json / Unit 4 | Quiz 4.10 | 3.44 | 3.43775 | Pass | None |
| assets/courses/struct/u6.en.json / Unit 6 | Quiz 6.13 | 9.49 | 9.48683 | Pass | None |
| assets/courses/struct/u8.en.json / Unit 8 | Quiz 8.5 | 7.84 | 7.84314 | Pass | None |
| assets/courses/struct/u1.en.json / Unit 1 | Quiz 1.18 | 43.75 | 43.75 | Pass | None |
| assets/courses/struct/u10.en.json / Unit 10 | Quiz 10.10 | 180,000 | 180000 | Pass | None |
| assets/courses/struct/u4.en.json / Unit 4 | Quiz 4.14 | 31.8 | 31.831 | Pass | None |
| assets/courses/struct/u1.en.json / Unit 1 | Flashcard 1.8 | About 26 | 26.1146 | Pass | None |
| assets/courses/struct/u1.en.json / Unit 1 | Flashcard 1.9 | 43.75 | 43.75 | Pass | None |
| assets/courses/struct/u2.en.json / Unit 2 | Flashcard 2.6 | 0.424 | 0.424413 | Pass | None |
| assets/courses/struct/u2.en.json / Unit 2 | Flashcard 2.8 | 0.849 | 0.848826 | Pass | None |
| assets/courses/struct/u2.en.json / Unit 2 | Flashcard 2.19 | 2.50 | 2.50155 | Pass | None |
| assets/courses/struct/u2.en.json / Unit 2 | Flashcard 2.20 | 9.38 | 9.38081 | Pass | None |
| assets/courses/struct/u3.en.json / Unit 3 | Flashcard 3.17 | 15.6 | 15.6347 | Pass | None |
| assets/courses/struct/u3.en.json / Unit 3 | Flashcard 3.18 | 0.0391 | 0.0390867 | Pass | None |
| assets/courses/struct/u4.en.json / Unit 4 | Flashcard 4.18 | 208.3 | 208.333 | Pass | None |
| assets/courses/struct/u6.en.json / Unit 6 | Flashcard 6.20 | 56.6 | 56.6121 | Pass | None |
| assets/courses/struct/u7.en.json / Unit 7 | Flashcard 7.4 | 2 | 2 | Pass | None |
| assets/courses/struct/u7.en.json / Unit 7 | Flashcard 7.18 | 68.75 | 68.75 | Pass | None |
| assets/courses/struct/u8.en.json / Unit 8 | Flashcard 8.19 | 139.4 | 139.4 | Pass | None |
| assets/courses/struct/u8.en.json / Unit 8 | Flashcard 8.20 | 8.55 | 8.55473 | Pass | None |
| assets/courses/struct/u9.en.json / Unit 9 | Flashcard 9.19 | 43.6 | 43.5766 | Pass | None |
| Aerospace_Structures.html / Lab A | Data table, 12 cells | 7075 Al, 25.5, 179; Ti-6Al-4V, 25.7, 199; 4130 steel, 26.1, 55.4; Carbon laminate, 43.75, 375 | the same, cell by cell | Pass | None |
| Aerospace_Structures.html / Lab B | Data table, 6 cells | 0.25 m, 1 N, 7.72 mm; 0.20 m, 1 N, 3.95 mm | the same, cell by cell | Pass | None |
| Aerospace_Structures.html / Lab C | Data table, 6 cells | 0.20 m, 0.381 N, 38.9 g; 0.10 m, 1.53 N, 155.5 g | the same, cell by cell | Pass | None |
| Aerospace_Structures.html / Lab D | Data table, 6 cells | 1.5 m, 51.6 MPa; 2.0 m, 68.75 MPa; 3.0 m, 103.1 MPa | the same, cell by cell | Pass | None |
| Aerospace_Structures.html / Lab E | Data table, 9 cells | 0.4, 94.1, 5.77; 0.5, 116.8, 6.90; 0.6, 139.4, 8.55 | the same, cell by cell | Pass | None |
| Aerospace_Structures.html / Lab F | Data table, 6 cells | ±90°, 12; ±45°, 30; 6 at ±90°, then ±45°, 15 more, predicted | the same, cell by cell | Pass | None |
| Aerospace_Structures.html / second method | root moment, elliptical lift, strips against (L/2) × 4s/(3π) (N·m) | 2.12338e+06 | 2.12338e+06 | Pass | None |
| Aerospace_Structures.html / second method | root moment, uniform lift, strips against ws²/2 (N·m) | 2.50155e+06 | 2.50155e+06 | Pass | None |
| Aerospace_Structures.html / second method | stringer buckling from the finite-difference column (N) | 56612.1 | 56611.8 | Pass | None |
| Aerospace_Structures.html / second method | spaghetti buckling the same way (N) | 0.3814 | 0.381433 | Pass | None |
| Aerospace_Structures.html / second method | channel shear center from the flange shear flows against 3b²/(h + 6b) (mm) | 15 | 15 | Pass | None |
| Aerospace_Structures.html / second method | largest shear stress in a rectangle, VQ/(It) by strips against 3V/(2A) (MPa) | 7.5 | 7.5 | Pass | None |
| Aerospace_Structures.html / second method | torque of the constant shear flow, ∮ q × arm ds, against 2A_e q (N·m) | 500000 | 500000 | Pass | None |
| Aerospace_Structures.html / second method | two-cell box: the two cells twist alike | 982906 | 982906 | Pass | None |
| Aerospace_Structures.html / second method | two-cell box: the torque comes back (N·m) | 60000 | 60000 | Pass | None |
| Aerospace_Structures.html / second method | work of the torque against strain energy of the wall, sample wing box (J per metre) | 2089.76 | 2089.76 | Pass | None |
| Aerospace_Structures.html / second method | hoop force by adding the pressure over half a shell (N/m) | 110000 | 110000 | Pass | None |
| Aerospace_Structures.html / second method | fuselage I by adding wall strips against πr³t (m⁴) | 0.0402124 | 0.0402124 | Pass | None |
| Aerospace_Structures.html / second method | ruler deflection from the moment-area integral (mm) | 7.72 | 7.71605 | Pass | None |
| Aerospace_Structures.html / second method | E₁ from equal strain in fiber and matrix (GPa) | 139.4 | 139.4 | Pass | None |
| Aerospace_Structures.html / second method | E₂ from equal stress: strains add by volume (GPa) | 8.55 | 8.55473 | Pass | None |
| Aerospace_Structures.html / second method | Paris-law life, block by block (cycles) | 44396 | 44410 | Pass | None |
| Aerospace_Structures.html / second method | Breguet fuel by stepping back from landing (kg) | 15000 | 15001.1 | Pass | None |
| Aerospace_Structures.html / second method | CO₂ for each kilogram of CH₂ fuel, 44.01/14.027 (textbook 3.16) | 3.16 | 3.13752 | Pass | None |
| Aerospace_Structures.html / second method | panel thickness ratio by search (Try it 8.4) | 1.00803 | 1.008 | Pass | None |
