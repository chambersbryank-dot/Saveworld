# Fluid Mechanics (ENGR 330): verification table

Made by `python3 scripts/courses/fluids_plus/checks.py --table`. "Pass" is the builder's own check; the independent review is separate.

## 1. Ledger rows

| Ledger ID | File / Section | Item Checked | Published Value | Recalculated Value | Status (Pass / Fail) | Fix Required |
|---|---|---|---|---|---|---|
| FLUIDS-001 | Unit 9, Try it 9.3 | Conclusion and wind equation | 252 kW; 17.4 m/s; Betz aside | 251,572.849 W; (2P/(1.225π5²))^(1/3) = 17.357584 m/s; Betz sentence removed; exact equation asserted on six pages, 0.40 deleted as a planted error on each | Pass | None |
| FLUIDS-002a | Unit 1, Try it 1.1 | Force direction | 30 N opposite to the motion, supplied by the puller | Pull +30 N, oil −30 N, net 0; both named | Pass | None |
| FLUIDS-002b | Unit 2, Example 2.3 | Manometer | 0.1 m; 12.4 kPa | (13,600 − 1000) × 9.81 × 0.100 = 12,360.6 Pa; taps level; 0.100 m difference between the mercury levels | Pass | None |
| FLUIDS-002c | Unit 4, key concept, equation caption, Example 4.3, flashcard | Pelton wheel | 294.9 N, 4.42 kW for "a bucket" | Whole wheel, full jet flow: 294.889 N, 4.42333 kW; one bucket alone: 0.005 m³/s, 147.444 N, now stated | Pass | None |
| FLUIDS-002d | Unit 6, Try it 6.1 | Pi group | "Up to a factor of 2" | (Δp/L)D/(ρV²) = f_D/2; Re 1000: f_D = 0.064, group 0.032; fully developed flow, smooth round pipe | Pass | None |
| FLUIDS-002e | Unit 6, planet text | DOE marine energy | About 57% of 2019 generation | Technical potential, not generation; DOE's assessment page added as a source. The page's 2300 TWh is not printed: with its 4126.7 TWh it gives 55.7%, not DOE's 57% (rounding in DOE's table) | Pass | None |
| FLUIDS-002f | Unit 8, key concept, equation caption, Try it 8.2, flashcard | Cavitation | Yes, safe; 5.9 m, margin 1.9 m | NPSH_A 5.90788 m, margin 1.90788 m; asks for the margin; no guarantee; NPSH_R usually set at a 3% head drop | Pass | None |
| FLUIDS-002g | Unit 8, key concept, misconception, practice 3, planet text, Try it 8.3, Q6–Q8 | Affinity savings | 15.4 kW, 5000 h, 43,200 kWh, 36% | 15.36 kW, 5000 h, 43,200 kWh, 36%, for friction only and unchanged efficiency; otherwise find the new operating point and its efficiency | Pass | None |
| FLUIDS-002h | Unit 9, key concept, caption, Example 9.3, misconception, planet text, Q15, flashcard, glossary | Betz limit | No turbine above 59.3% | 16/27 = 59.26%, for an ideal rotor in an open, unconfined stream | Pass | None |
| FLUIDS-002i | Unit 10, Try it 10.2 | Precision | E = 2.115 m | 2.114679 m: 2.11 m in the answer, 2.115 m kept as a working value; y_c 0.971683 m, step 0.657155 m | Pass | None |
| FLUIDS-002j | Unit 10, key concept, Try it 10.3, flashcard | Hydraulic jump | 228 kW into heat instead of erosion | y₂ 2.093287 m, h_L 1.449582 m, 227.526 kW dissipated; lowers the scour potential, does not rule scour out | Pass | None |
| FLUIDS-002k | Lab C | Method | Tap outlet; glassy jet | Bore of a straight hose; judged from Re, not from the jet; 1.98944 m/s, Re 31,704 | Pass | None |
| FLUIDS-002l | Lab D, checks_fields.py | Row check | 2.39, 8.82, 19.2 m | Each row recomputed on six pages: Re 49,800.4, 99,600.8, 149,401.2; f 0.0234592, 0.0216220, 0.0208992; h 2.39135, 8.81629, 19.1736 m; swapped rows caught | Pass | None |
| FLUIDS-002m | Lab E; Unit 9, key concept, Example 9.2, flashcard | Settling | Sand at 50 and 100 µm | 50 µm is silt, 100 µm very fine sand; 2.04239 and 8.16956 mm/s; Re 0.101712 and 0.813695 (marginal); 200 µm gives Re 6.51, not valid; unsized grains compared in words only | Pass | None |
| FLUIDS-002n | checks.py, checks_fields.py | Exact fields and signed exponents | Coefficients and token hits | Sign, digits and power of ten read together (1.460408 × 10⁻⁵); each value tied to its field on six pages and in 60 banks; exponent, row, slot, equation and answer errors planted and caught | Pass | None |

## 2. Values (each found in its field on the six pages or in the six banks)

| File / Section | Item Checked | Published Value | Recalculated Value | Status (Pass / Fail) | Fix Required |
|---|---|---|---|---|---|
| Fluid_Mechanics.html or bank, Unit 1 | Try it 1.1a | F = 30 N | 30 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 1 | Try it 1.2s1 | 3.77 m/s | 3.76991 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 1 | Try it 1.2s2 | 1885 Pa | 1884.96 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 1 | Try it 1.2s3 | 0.01508 | 0.0150796 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 1 | Try it 1.2s4 | 28.4 N | 28.4245 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 1 | Try it 1.2a | 107 W | 107.158 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 1 | Try it 1.3a | h = −4.6 mm | -4.6252 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 1 | Quiz question 1.3k, Quiz question 1.3w | 60 Pa | 60 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 1 | Quiz question 1.5k, Quiz question 1.5w | 848 kg/m³ | 848.3 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 1 | Quiz question 1.16k, Quiz question 1.16w | 291 Pa | 291.2 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 2 | Try it 2.1a | 32.1 kPa | 32.1277 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 2 | Try it 2.2s2, Try it 2.2a | 36.7 kN | 36.7286 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 2 | Try it 2.2a | 2.65 m | 2.64615 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 2 | Try it 2.3a | 24.0 kPa | 24.0149 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 2 | Try it 2.4s1, Try it 2.4a | 1.46 m | 1.46341 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 2 | Try it 2.4a | 0.49 m | 0.487805 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 2 | Try it 2.4a | 1.95 m | 1.95122 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 2 | Quiz question 2.1k, Quiz question 2.1w | 39.2 kPa | 39.24 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 2 | Quiz question 2.14k, Quiz question 2.14w | 1.36 m | 1.36 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 2 | Quiz question 2.17k, Quiz question 2.17w | 5000 N | 5000 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 2 | Quiz question 2.20k, Quiz question 2.20w | −46 kPa | -46 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 3 | Try it 3.1a | 28.6 m/s | 28.5714 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 3 | Try it 3.2s3 | 6.53 m/s | 6.53197 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 3 | Try it 3.2a | 0.0128 m³/s | 0.0128255 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 3 | Try it 3.3a | 106 kW | 105.948 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 3 | Try it 3.4s2, Try it 3.4a | 4.83 kW | 4.82954 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 3 | Try it 3.4s3, Try it 3.4a | 24.1 kWh | 24.1477 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 3 | Quiz question 3.5k, Quiz question 3.5w | 7.9 m/s | 7.92364 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 3 | Quiz question 3.11k, Quiz question 3.11w | 1.77 MW | 1.7658 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 3 | Quiz question 3.13k, Quiz question 3.13w | 0.82 m | 0.815494 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 3 | Quiz question 3.17k, Quiz question 3.17w | 15.3 m | 15.2905 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 4 | Try it 4.1s1 | 3.82 m/s | 3.81972 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 4 | Try it 4.1s2 | 1178 N | 1178.1 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 4 | Try it 4.1s3 | 114.6 N | 114.592 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 4 | Try it 4.1a | 1.83 kN | 1.82814 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 4 | Try it 4.2s1 | 4.52 m/s | 4.52038 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 4 | Try it 4.2s1 | 30.56 m/s | 30.5577 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 4 | Try it 4.2a | 457 kPa | 456.671 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 4 | Try it 4.2s3 | 1515 N | 1515.38 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 4 | Try it 4.2s4 | 390.6 | 390.561 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 4 | Try it 4.2a | 1.12 kN | 1.12481 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 4 | Try it 4.2s4 | 1124.4 N | 1124.4 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 4 | Try it 4.3s2, Try it 4.3a | 398 rpm | 397.887 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 4 | Try it 4.3s3 | 3932 N | 3931.85 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 4 | Try it 4.3a | 98.3 kW | 98.2963 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 4 | Try it 4.3a | 100 kW | 100 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 4 | Quiz question 4.3k, Quiz question 4.3w | 300 N | 300 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 4 | Quiz question 4.13k, Quiz question 4.13w | 0.50 | 0.5 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 4 | Quiz question 4.18k, Quiz question 4.18w | 30 kg/s | 30 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 5 | Try it 5.3s1, Try it 5.3a | 25.5 kPa | 25.4648 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 5 | Try it 5.3s2 | 0.318 m/s | 0.31831 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 5 | Try it 5.3a | Re = 55 | 55.3859 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 5 | Quiz question 5.14w | 1.46 | 1.4641 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 6 | Try it 6.2a | 6.88 m/s | 6.87671 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 6 | Try it 6.2q, Try it 6.2s2 | 1.460 × 10⁻⁵ | 1.46041e-05 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 6 | Try it 6.3s2, Try it 6.3s3 | 468,750 | 468750 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 6 | Try it 6.3a | 4.69 MW | 4.6875 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 7 | Try it 7.1s1 | 1.99 m/s | 1.98944 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 7 | Try it 7.1s1 | 0.202 m | 0.201726 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 7 | Try it 7.1s2 | 1.59 × 10⁵ | 158520 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 7 | Try it 7.1s3 | f = 0.0193 | 0.0193455 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 7 | Try it 7.1s4 | 12.2 m | 12.1953 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 7 | Try it 7.1s5 | 1.2 m | 1.21035 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 7 | Try it 7.1a | 13.4 m | 13.4056 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 7 | Try it 7.2s2, Try it 7.2s3 | 2.76 | 2.75568 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 7 | Try it 7.2a | 0.0133 | 0.0133132 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 7 | Try it 7.2a | 0.0367 | 0.0366868 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 7 | Try it 7.3s1, Try it 7.3a | 0.24 m | 0.24 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 7 | Try it 7.3s2, Try it 7.3a | 8.2 × 10⁴ | 82168.8 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 7 | Try it 7.3a | 18.2 Pa | 18.1836 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 7 | Try it 7.4s1 | = 5.2 | 5.2 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 7 | Try it 7.4s3, Try it 7.4a | 1.97 m | 1.97248 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 7 | Try it 7.4a | 70% | 69.7674 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 7 | Quiz question 7.10q, Quiz question 7.10k, Quiz question 7.10w | 2.0 m | 2 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 8 | Try it 8.1s1, Try it 8.1s2, Try it 8.1s4 | 7778 | 7777.78 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 8 | Try it 8.1s3, Try it 8.1a | 0.0309 m³/s | 0.0309233 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 8 | Try it 8.1a | 22.4 m | 22.4375 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 8 | Try it 8.2s1 | 10.11 m | 10.1079 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 8 | Try it 8.2s2 | 5.91 m | 5.90788 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 8 | Try it 8.3s1, Try it 8.3a | 15.4 kW | 15.36 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 8 | Try it 8.3s3 | 76,800 | 76800 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 8 | Try it 8.3a | 43,200 | 43200 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 8 | Try it 8.3a | 36% | 36 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 8 | Quiz question 8.2k | 70% | 70.0714 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 8 | Quiz question 8.8w | 0.729 | 0.729 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 9 | Try it 9.1s1, Try it 9.1s2, Try it 9.1s3 | 1.03 × 10⁵ | 102711 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 9 | Try it 9.1s2, Try it 9.1a | 7.8 mm | 7.80066 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 9 | Try it 9.1s3, Try it 9.1s4 | 0.00414 | 0.00414371 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 9 | Try it 9.1a | 0.023 N | 0.0228422 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 9 | Try it 9.2s1, Try it 9.2a | 364 N | 363.825 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 9 | Try it 9.2s2, Try it 9.2a | 10.9 kW | 10.9148 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 9 | Try it 9.2a | 1.8 kW | 1.81913 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 9 | Try it 9.3s2, Try it 9.3a | 252 kW | 251.573 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 9 | Try it 9.3s3 | = 17.4 m/s | 17.3576 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 9 | Try it 9.3s3, Try it 9.3a | 17.4 m/s | 17.3576 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 9 | Quiz question 9.14w | 3.375 | 3.375 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 9 | Quiz question 9.20k, Quiz question 9.20w | 2.25 | 2.25 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 10 | Try it 10.1s1 | 6.48 m² | 6.48 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 10 | Try it 10.1s2 | 8.37 m | 8.36656 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 10 | Try it 10.1s2 | 0.775 m | 0.774512 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 10 | Try it 10.1s3, Try it 10.1a | 0.675 m/s | 0.674697 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 10 | Try it 10.1a | 4.37 m³/s | 4.37203 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 10 | Try it 10.2s1, Try it 10.2a | 0.339 | 0.338643 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 10 | Try it 10.2s2 | 2.115 m | 2.11468 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 10 | Try it 10.2a | 2.11 m | 2.11468 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 10 | Try it 10.2s3, Try it 10.2a | 0.972 m | 0.971683 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 10 | Try it 10.2s3 | 1.458 m | 1.45752 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 10 | Try it 10.2s4, Try it 10.2a | 0.657 m | 0.657155 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 10 | Try it 10.3s1 | 4.04 | 4.03855 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 10 | Try it 10.3a | 2.09 m | 2.09329 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 10 | Try it 10.3s2 | 2.093 m | 2.09329 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 10 | Try it 10.3s3, Try it 10.3a | 1.45 m | 1.44958 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 10 | Try it 10.3a | 228 kW | 227.526 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 10 | Try it 10.4s2, Try it 10.4a | 0.246 m³/s | 0.245633 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 10 | Try it 10.4a, Quiz question 10.20k | 2.8 | 2.82843 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 10 | Quiz question 10.2k, Quiz question 10.2w | 0.67 m | 0.666667 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 10 | Quiz question 10.5k, Quiz question 10.5w | 0.64 | 0.638551 | Pass | None |
| Fluid_Mechanics.html or bank, Unit 10 | Quiz question 10.17k, Quiz question 10.17w | 3.8 | 3.772 | Pass | None |
| Fluid_Mechanics.html or bank | Example 1.1s1 | 2000 s⁻¹ | 2000 | Pass | None |
| Fluid_Mechanics.html or bank | Example 1.1a | 2.00 Pa | 2.004 | Pass | None |
| Fluid_Mechanics.html or bank | Example 1.2a | 29.7 mm | 29.7435 | Pass | None |
| Fluid_Mechanics.html or bank | Example 1.3a | 1.004 × 10⁻⁶ m²/s | 1.00401e-06 | Pass | None |
| Fluid_Mechanics.html or bank | Practice 1.1a | = 1.027 | 1.02705 | Pass | None |
| Fluid_Mechanics.html or bank | Practice 1.2a | 59.5 mm | 59.487 | Pass | None |
| Fluid_Mechanics.html or bank | Practice 1.3a | = 56.0 | 56.0089 | Pass | None |
| Fluid_Mechanics.html or bank | Practice 1.4a | 89.5% | 89.4634 | Pass | None |
| Fluid_Mechanics.html or bank | Example 2.1a | 97.9 kPa | 97.9038 | Pass | None |
| Fluid_Mechanics.html or bank | Example 2.2s2 | 88.1 kN | 88.1134 | Pass | None |
| Fluid_Mechanics.html or bank | Example 2.2s3 | 4.5 m⁴ | 4.5 | Pass | None |
| Fluid_Mechanics.html or bank | Example 2.2a | 88.1 kN | 88.1134 | Pass | None |
| Fluid_Mechanics.html or bank | Example 2.2a | 2.0 m | 2 | Pass | None |
| Fluid_Mechanics.html or bank | Example 2.3s2 | = 12,361 Pa | 12360.6 | Pass | None |
| Fluid_Mechanics.html or bank | Example 2.3a | 12.4 kPa | 12.3606 | Pass | None |
| Fluid_Mechanics.html or bank | Practice 2.1a | 19.6 N | 19.62 | Pass | None |
| Fluid_Mechanics.html or bank | Practice 2.2a | 199.2 kPa | 199.204 | Pass | None |
| Fluid_Mechanics.html or bank | Example 3.1a | 9.90 m/s | 9.90454 | Pass | None |
| Fluid_Mechanics.html or bank | Example 3.2a | 44.1 MW | 44.145 | Pass | None |
| Fluid_Mechanics.html or bank | Example 3.3a | 16.4 kW | 16.35 | Pass | None |
| Fluid_Mechanics.html or bank | Practice 3.1a | 1.27 m/s | 1.27324 | Pass | None |
| Fluid_Mechanics.html or bank | Practice 3.1a | 5.09 m/s | 5.09296 | Pass | None |
| Fluid_Mechanics.html or bank | Practice 3.2a | 20.4 m | 20.3874 | Pass | None |
| Fluid_Mechanics.html or bank | Example 4.1s1 | 1.963 × 10⁻³ m² | 0.0019635 | Pass | None |
| Fluid_Mechanics.html or bank | Example 4.1a | 785 N | 785.398 | Pass | None |
| Fluid_Mechanics.html or bank | Example 4.2a | 1178 N | 1178.1 | Pass | None |
| Fluid_Mechanics.html or bank | Example 4.3s1 | = 294.9 N | 294.889 | Pass | None |
| Fluid_Mechanics.html or bank | Example 4.3s3 | 0.005 m³/s | 0.005 | Pass | None |
| Fluid_Mechanics.html or bank | Example 4.3s3 | 147.4 N | 147.444 | Pass | None |
| Fluid_Mechanics.html or bank | Example 4.3a | 294.9 N | 294.889 | Pass | None |
| Fluid_Mechanics.html or bank | Example 4.3a | 4.42 kW | 4.42333 | Pass | None |
| Fluid_Mechanics.html or bank | Example 4.3a | 4.5 kW | 4.5 | Pass | None |
| Fluid_Mechanics.html or bank | Example 5.1s1 | 6.27 × 10⁻⁷ m³/s | 6.27064e-07 | Pass | None |
| Fluid_Mechanics.html or bank | Example 5.1a | 6.27 × 10⁻⁷ m³/s | 6.27064e-07 | Pass | None |
| Fluid_Mechanics.html or bank | Example 5.1a | 0.0499 m/s | 0.0499002 | Pass | None |
| Fluid_Mechanics.html or bank | Example 5.1a | 0.0998 m/s | 0.0998004 | Pass | None |
| Fluid_Mechanics.html or bank | Example 5.1a | Re = 199 | 198.804 | Pass | None |
| Fluid_Mechanics.html or bank | Example 5.2a | 0.501 Pa | 0.501 | Pass | None |
| Fluid_Mechanics.html or bank | Example 6.2a | 2.24 m/s | 2.23607 | Pass | None |
| Fluid_Mechanics.html or bank | Example 6.3a | × 8000 | 8000 | Pass | None |
| Fluid_Mechanics.html or bank | Example 6.3a | × 35,777 | 35777.1 | Pass | None |
| Fluid_Mechanics.html or bank | Example 7.1s1 | = 99,600 | 99600.8 | Pass | None |
| Fluid_Mechanics.html or bank | Example 7.1a | 9.96 × 10⁴ | 99600.8 | Pass | None |
| Fluid_Mechanics.html or bank | Example 7.1a | f = 0.0216 | 0.021622 | Pass | None |
| Fluid_Mechanics.html or bank | Example 7.2a | 8.82 m | 8.81629 | Pass | None |
| Fluid_Mechanics.html or bank | Example 7.3a | f = 0.0427 | 0.0426667 | Pass | None |
| Fluid_Mechanics.html or bank | Example 7.3a | 0.102 m | 0.101937 | Pass | None |
| Fluid_Mechanics.html or bank | Practice 7.1a | 0.133 m | 0.133333 | Pass | None |
| Fluid_Mechanics.html or bank | Example 8.1a | 0.05 m³/s | 0.05 | Pass | None |
| Fluid_Mechanics.html or bank | Example 8.1a | 22.5 m | 22.5 | Pass | None |
| Fluid_Mechanics.html or bank | Example 8.2a | 14.7 kW | 14.715 | Pass | None |
| Fluid_Mechanics.html or bank | Example 8.3a | 0.0417 m³/s | 0.0416667 | Pass | None |
| Fluid_Mechanics.html or bank | Example 8.3a | 20.8 m | 20.8333 | Pass | None |
| Fluid_Mechanics.html or bank | Example 8.3a | 57.9% | 57.8704 | Pass | None |
| Fluid_Mechanics.html or bank | Practice 8.3a | 51.2% | 51.2 | Pass | None |
| Fluid_Mechanics.html or bank | Example 9.1s1 | = 3.01 × 10⁵ | 301286 | Pass | None |
| Fluid_Mechanics.html or bank | Example 9.1a | 3.01 × 10⁵ | 301286 | Pass | None |
| Fluid_Mechanics.html or bank | Example 9.1a | 4.38 N | 4.37723 | Pass | None |
| Fluid_Mechanics.html or bank | Example 9.2s2 | = 0.102 | 0.101712 | Pass | None |
| Fluid_Mechanics.html or bank | Example 9.2a | 2.04 mm/s | 2.04239 | Pass | None |
| Fluid_Mechanics.html or bank | Example 9.3s1 | = 7854 m² | 7853.98 | Pass | None |
| Fluid_Mechanics.html or bank | Example 9.3a | 4.81 MW | 4.81056 | Pass | None |
| Fluid_Mechanics.html or bank | Example 9.3a | 2.85 MW | 2.8507 | Pass | None |
| Fluid_Mechanics.html or bank | Key concepts, Unit 9 | ≈ 59.3% | 59.2593 | Pass | None |
| Fluid_Mechanics.html or bank | Example 10.1a | 1.53 m/s | 1.53239 | Pass | None |
| Fluid_Mechanics.html or bank | Example 10.1a | 3.06 m³/s | 3.06478 | Pass | None |
| Fluid_Mechanics.html or bank | Example 10.2s1 | = 2.71 | 2.70914 | Pass | None |
| Fluid_Mechanics.html or bank | Example 10.2a | Fr = 2.71 | 2.70914 | Pass | None |
| Fluid_Mechanics.html or bank | Example 10.2a | 1.68 m | 1.6819 | Pass | None |
| Fluid_Mechanics.html or bank | Example 10.2a | 0.491 m | 0.490805 | Pass | None |
| Fluid_Mechanics.html or bank | Example 10.3a | 0.742 m | 0.741533 | Pass | None |
| Fluid_Mechanics.html or bank | Practice 10.1a | 0.958 | 0.957826 | Pass | None |
| Fluid_Mechanics.html or bank | Practice 10.2a | 1.459 m | 1.45872 | Pass | None |
| Fluid_Mechanics.html or bank | Practice 10.3a | 1.31 m | 1.30719 | Pass | None |
| Fluid_Mechanics.html or bank | Exam set 1.1a | 2.00 Pa | 2.004 | Pass | None |
| Fluid_Mechanics.html or bank | Exam set 1.2a | 251.4 kPa | 251.381 | Pass | None |
| Fluid_Mechanics.html or bank | Exam set 1.3a | 6.91 MW | 6.90624 | Pass | None |
| Fluid_Mechanics.html or bank | Exam set 1.4a | 500 N | 500 | Pass | None |
| Fluid_Mechanics.html or bank | Exam set 1.5a | 1.25 × 10⁻⁶ m³/s | 1.25413e-06 | Pass | None |
| Fluid_Mechanics.html or bank | Exam set 2.1a | 2 m/s | 2 | Pass | None |
| Fluid_Mechanics.html or bank | Exam set 2.2a | 4.59 m | 4.58716 | Pass | None |
| Fluid_Mechanics.html or bank | Exam set 2.3a | 39.1 m | 39.0625 | Pass | None |
| Fluid_Mechanics.html or bank | Exam set 2.4a | 1.58 MW | 1.57633 | Pass | None |
| Fluid_Mechanics.html or bank | Exam set 2.5a | 2.02 | 2.01928 | Pass | None |
| Fluid_Mechanics.html or bank | Exam set 2.6a | 0.972 m | 0.971683 | Pass | None |
| Fluid_Mechanics.html or bank | Lab En | Re = 0.102 | 0.101712 | Pass | None |
| Fluid_Mechanics.html or bank | Lab En | Re = 0.81 | 0.813695 | Pass | None |
| Fluid_Mechanics.html or bank | Lab En | Re = 6.5 | 6.50956 | Pass | None |
| Fluid_Mechanics.html or bank | Lab Cs1 | = 1.99 m/s | 1.98944 | Pass | None |
| Fluid_Mechanics.html or bank | Lab Cs2 | = 31,700 | 31703.9 | Pass | None |
| Fluid_Mechanics.html or bank | Lab Ds1 | = 8.82 m | 8.81629 | Pass | None |
| Fluid_Mechanics.html or bank | Lab Ds2 | = 8.0 | 8.01789 | Pass | None |
| Fluid_Mechanics.html or bank | Lab Es1 | = 2.04 mm/s | 2.04239 | Pass | None |
| Fluid_Mechanics.html or bank | Lab As1 | = 80 cm³ | 80 | Pass | None |
| Fluid_Mechanics.html or bank | Lab As2 | = 2.50 g/cm³ | 2.5 | Pass | None |
| Fluid_Mechanics.html or bank | Lab As2 | = 2500 kg/m³ | 2500 | Pass | None |
| Fluid_Mechanics.html or bank | Lab Bs1 | = 1.98 m/s | 1.98091 | Pass | None |
| Fluid_Mechanics.html or bank | Lab Bs2 | = 0.49 m | 0.489898 | Pass | None |
| Fluid_Mechanics.html or bank | Try it 8.2a | = 5.9 m | 5.90788 | Pass | None |
| Fluid_Mechanics.html or bank | Try it 8.2a | 1.9 m | 1.90788 | Pass | None |
| Fluid_Mechanics.html or bank | Try it 8.3a | 5000 | 5000 | Pass | None |
| Fluid_Mechanics.html or bank | Try it 3.2a | 12.8 L/s | 12.8255 | Pass | None |
| Fluid_Mechanics.html or bank | Try it 4.3a | U = 25 m/s | 25 | Pass | None |
| Fluid_Mechanics.html or bank | Try it 5.2a | 8.0 m/s² | 8 | Pass | None |
| Fluid_Mechanics.html or bank | Try it 5.2a | 16 m/s² | 16 | Pass | None |
| Fluid_Mechanics.html or bank | Try it 6.2a | 100 m/s | 100 | Pass | None |
| Fluid_Mechanics.html or bank | Try it 6.3a | 469 kN | 468.75 | Pass | None |
| Fluid_Mechanics.html or bank | Try it 6.3a | = 2.0 m/s | 2 | Pass | None |
| Fluid_Mechanics.html or bank | Example 5.3a | (4, 4) | 4 | Pass | None |
| Fluid_Mechanics.html or bank | Quiz question 2.7k | 4 | 4 | Pass | None |
| Fluid_Mechanics.html or bank | Quiz question 2.9k | 8 N | 8 | Pass | None |
| Fluid_Mechanics.html or bank | Quiz question 2.9w | = 8 N | 8 | Pass | None |
| Fluid_Mechanics.html or bank | Quiz question 2.10k | 0.70 | 0.7 | Pass | None |
| Fluid_Mechanics.html or bank | Quiz question 3.1k | 8.0 m/s | 8 | Pass | None |
| Fluid_Mechanics.html or bank | Quiz question 3.6k | 2 | 2 | Pass | None |
| Fluid_Mechanics.html or bank | Quiz question 4.7k | 20 m/s | 20 | Pass | None |
| Fluid_Mechanics.html or bank | Quiz question 4.7w | = 20 m/s | 20 | Pass | None |
| Fluid_Mechanics.html or bank | Quiz question 4.12k | 4 | 4 | Pass | None |
| Fluid_Mechanics.html or bank | Quiz question 5.14k | 46% | 46.41 | Pass | None |
| Fluid_Mechanics.html or bank | Quiz question 5.20k | 16 | 16 | Pass | None |
| Fluid_Mechanics.html or bank | Quiz question 6.2k | 4 | 4 | Pass | None |
| Fluid_Mechanics.html or bank | Quiz question 6.10k | 10 | 10 | Pass | None |
| Fluid_Mechanics.html or bank | Quiz question 6.18k | 5 | 5 | Pass | None |
| Fluid_Mechanics.html or bank | Quiz question 7.1k | = 1000 | 1000 | Pass | None |
| Fluid_Mechanics.html or bank | Quiz question 7.2k | 0.080 | 0.08 | Pass | None |
| Fluid_Mechanics.html or bank | Quiz question 7.2w | = 0.080 | 0.08 | Pass | None |
| Fluid_Mechanics.html or bank | Quiz question 7.7k | 4 | 4 | Pass | None |
| Fluid_Mechanics.html or bank | Quiz question 7.8k | 32 | 32 | Pass | None |
| Fluid_Mechanics.html or bank | Quiz question 7.8w | = 32 | 32 | Pass | None |
| Fluid_Mechanics.html or bank | Quiz question 8.2w | = 9.81 kW | 9.81 | Pass | None |
| Fluid_Mechanics.html or bank | Quiz question 8.2w | = 0.70 | 0.700714 | Pass | None |
| Fluid_Mechanics.html or bank | Quiz question 8.6k | 1.2 | 1.2 | Pass | None |
| Fluid_Mechanics.html or bank | Quiz question 8.8k | 73% | 72.9 | Pass | None |
| Fluid_Mechanics.html or bank | Quiz question 9.9k | 8 | 8 | Pass | None |
| Fluid_Mechanics.html or bank | Quiz question 9.13k | 9 | 9 | Pass | None |
| Fluid_Mechanics.html or bank | Quiz question 9.14k | 3.4 | 3.375 | Pass | None |
| Fluid_Mechanics.html or bank | Quiz question 10.17w | 8.54 | 8.544 | Pass | None |
| Fluid_Mechanics.html or bank | Quiz question 10.20w | = 2.83 | 2.82843 | Pass | None |
| Fluid_Mechanics.html or bank | Flashcard 9.17 | 59.3% | 59.2593 | Pass | None |
| Fluid_Mechanics.html or bank | Flashcard 10.8 | 1.5 | 1.5 | Pass | None |
| Fluid_Mechanics.html or bank | Practice 4.2a | 4 | 4 | Pass | None |
| Fluid_Mechanics.html or bank | Practice 7.2a | 4 | 4 | Pass | None |
| Fluid_Mechanics.html or bank | Practice 9.1a | 8 | 8 | Pass | None |
| Fluid_Mechanics.html or bank | Practice 6.3a | 10 | 10 | Pass | None |
| Fluid_Mechanics.html or bank | Try it 3.4a | = 16 m | 16 | Pass | None |
| Fluid_Mechanics.html or bank | Quiz question 7.15k | 40 m | 40 | Pass | None |
| Fluid_Mechanics.html or bank | Try it 10.2s4 | = 0.657 m | 0.657155 | Pass | None |
| Fluid_Mechanics.html or bank | Try it 10.2s4 | 2.115 | 2.11468 | Pass | None |
| Fluid_Mechanics.html or bank | Try it 10.2s2 | = 2.115 m | 2.11468 | Pass | None |
| Fluid_Mechanics.html | Lab A, row 3, column 2 | 80 cm³ | 80 | Pass | None |
| Fluid_Mechanics.html | Lab A, row 4, column 2 | 2500 kg/m³ | 2500 | Pass | None |
| Fluid_Mechanics.html | Lab B, row 2, column 2 | 1.98 m/s | 1.98091 | Pass | None |
| Fluid_Mechanics.html | Lab B, row 4, column 2 | 0.49 m | 0.489898 | Pass | None |
| Fluid_Mechanics.html | Lab C, row 2, column 2 | 0.4 L/s | 0.4 | Pass | None |
| Fluid_Mechanics.html | Lab C, row 4, column 2 | 1.99 m/s | 1.98944 | Pass | None |
| Fluid_Mechanics.html | Lab C, row 5, column 2 | 31,700 | 31703.9 | Pass | None |
| Fluid_Mechanics.html | Lab D, row 1, column 1 | 1 | 1 | Pass | None |
| Fluid_Mechanics.html | Lab D, row 1, column 2 | 49,800 | 49800.4 | Pass | None |
| Fluid_Mechanics.html | Lab D, row 1, column 3 | 0.0235 | 0.0234592 | Pass | None |
| Fluid_Mechanics.html | Lab D, row 1, column 4 | 2.39 | 2.39135 | Pass | None |
| Fluid_Mechanics.html | Lab D, row 2, column 1 | 2 | 2 | Pass | None |
| Fluid_Mechanics.html | Lab D, row 2, column 2 | 99,600 | 99600.8 | Pass | None |
| Fluid_Mechanics.html | Lab D, row 2, column 3 | 0.0216 | 0.021622 | Pass | None |
| Fluid_Mechanics.html | Lab D, row 2, column 4 | 8.82 | 8.81629 | Pass | None |
| Fluid_Mechanics.html | Lab D, row 3, column 1 | 3 | 3 | Pass | None |
| Fluid_Mechanics.html | Lab D, row 3, column 2 | 149,400 | 149401 | Pass | None |
| Fluid_Mechanics.html | Lab D, row 3, column 3 | 0.0209 | 0.0208992 | Pass | None |
| Fluid_Mechanics.html | Lab D, row 3, column 4 | 19.2 | 19.1736 | Pass | None |
| Fluid_Mechanics.html | Lab E, row 1, column 1 | 50 µm | 50 | Pass | None |
| Fluid_Mechanics.html | Lab E, row 1, column 2 | 2.04 mm/s | 2.04239 | Pass | None |
| Fluid_Mechanics.html | Lab E, row 1, column 3 | 0.102 | 0.101712 | Pass | None |
| Fluid_Mechanics.html | Lab E, row 2, column 1 | 100 µm | 100 | Pass | None |
| Fluid_Mechanics.html | Lab E, row 2, column 2 | 8.17 mm/s | 8.16956 | Pass | None |
| Fluid_Mechanics.html | Lab E, row 2, column 3 | 0.81 | 0.813695 | Pass | None |

## 3. Planted errors

| File / Section | Item Checked | Published Value | Recalculated Value | Status (Pass / Fail) | Fix Required |
|---|---|---|---|---|---|
| checks_fields.py | 0.40 lost from the wind equation, answer kept (en) | must be caught | caught | Pass | None |
| checks_fields.py | Lab D row 1 head loss swapped with row 2 (en) | must be caught | caught | Pass | None |
| checks_fields.py | negative exponent changed (en) | must be caught | caught | Pass | None |
| checks_fields.py | formula slot pointed at another formula (en) | must be caught | caught | Pass | None |
| checks_fields.py | 0.40 lost from the wind equation, answer kept (fr) | must be caught | caught | Pass | None |
| checks_fields.py | Lab D row 1 head loss swapped with row 2 (fr) | must be caught | caught | Pass | None |
| checks_fields.py | negative exponent changed (fr) | must be caught | caught | Pass | None |
| checks_fields.py | formula slot pointed at another formula (fr) | must be caught | caught | Pass | None |
| checks_fields.py | 0.40 lost from the wind equation, answer kept (es) | must be caught | caught | Pass | None |
| checks_fields.py | Lab D row 1 head loss swapped with row 2 (es) | must be caught | caught | Pass | None |
| checks_fields.py | negative exponent changed (es) | must be caught | caught | Pass | None |
| checks_fields.py | formula slot pointed at another formula (es) | must be caught | caught | Pass | None |
| checks_fields.py | 0.40 lost from the wind equation, answer kept (ar) | must be caught | caught | Pass | None |
| checks_fields.py | Lab D row 1 head loss swapped with row 2 (ar) | must be caught | caught | Pass | None |
| checks_fields.py | negative exponent changed (ar) | must be caught | caught | Pass | None |
| checks_fields.py | formula slot pointed at another formula (ar) | must be caught | caught | Pass | None |
| checks_fields.py | 0.40 lost from the wind equation, answer kept (it) | must be caught | caught | Pass | None |
| checks_fields.py | Lab D row 1 head loss swapped with row 2 (it) | must be caught | caught | Pass | None |
| checks_fields.py | negative exponent changed (it) | must be caught | caught | Pass | None |
| checks_fields.py | formula slot pointed at another formula (it) | must be caught | caught | Pass | None |
| checks_fields.py | 0.40 lost from the wind equation, answer kept (he) | must be caught | caught | Pass | None |
| checks_fields.py | Lab D row 1 head loss swapped with row 2 (he) | must be caught | caught | Pass | None |
| checks_fields.py | negative exponent changed (he) | must be caught | caught | Pass | None |
| checks_fields.py | formula slot pointed at another formula (he) | must be caught | caught | Pass | None |
| checks_fields.py | answer changed, step left right (en) | must be caught | caught | Pass | None |
| checks_fields.py | pressure step left right, answer ten times too large (en) | must be caught | caught | Pass | None |
| checks_fields.py | minus sign of an exponent lost (fr) | must be caught | caught | Pass | None |
| checks_fields.py | Lab E rows swapped, first cell (he) | must be caught | caught | Pass | None |
| checks_fields.py | toolkit or lab formula slot repeated (en) | must be caught | caught | Pass | None |
| checks_fields.py | changed right answer (en) | must be caught | caught | Pass | None |
| checks_fields.py | exponent in an Arabic explanation (ar) | must be caught | caught | Pass | None |
| checks_fields.py | scope taken away from the Betz limit (en) | must be caught | caught | Pass | None |
| checks_fields.py | scope taken away from the Betz limit (it) | must be caught | caught | Pass | None |
