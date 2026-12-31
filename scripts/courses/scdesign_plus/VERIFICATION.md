# Spacecraft Design (AERO 430), English: verification

First-principles check by Claude, Dec 28 2026, under SCIENTIFIC_VERIFICATION_AGREEMENT.md. Made with `python3 scripts/courses/scdesign_plus/checks.py --table`; the commit reviewed is the head of the pull request.

Result: 441 item-bound values, 183 printed steps, 86 formula slots, 46 lab cells, 2833 texts, 200 keys and 200 cards match the built page and banks; 21 second-route checks agree; 21 of 21 planted errors caught; 171 legacy checks pass

Not checked here: playing the ten films. Their IDs, titles and posters were confirmed by the film-posters workflow, run 52395418922. Only the JPL film's length was read; the others show none. Years were worked out from the ages in search results.

## 1. Corrections to inherited content

| Where | Was | Now | Why |
|---|---|---|---|
| Practice 7.1 | 39.9 kg | 40.0 kg | 1000(1 − e^(−120/2942)) = 39.97; the old checker allowed 0.6% |
| Unit 9 and formula sheet, plain-text line | 20log₁₀(4π d)/λ | 20 log₁₀(4πd/λ) | Read as written, the old line divides by λ outside the logarithm. All 40 plain-text formula lines are now written out by hand |
| Unit 7 text and quiz | Europa Clipper "will swing by Earth again on Dec. 3, 2026" | Past tense, with NASA's flyby page as a source | The flyby has happened |
| Unit 4 text, Lab D | INR18650-MJ1 cells flown on the PACE ocean satellite; ICR18650 B3 cells on Europa Clipper | The cells and their Wh/kg only, with no mission named | NASA's survey says only "NASA's PACE mission", and NASA also has a CubeSat of that name. A 2022 JPL battery briefing names the MJ1, not the B3, for Europa Clipper |
| Unit 7 misconception | "Propellant scales linearly with Δv" / "Exponentially" | For the same dry mass, it follows e^(Δv/v_e) − 1 | For a fixed starting mass, propellant grows more slowly than Δv, so the old line needed its condition |
| Unit 5 concepts | "mirrors have low α/ε" | "second-surface mirrors" | A bare metal mirror has a high α/ε |
| Unit 5 concepts | (S/4σ)^¼ | (S/(4σ))^¼ | Missing bracket |
| Unit 2 concepts | (2/2π)·asin(R_E/a) | asin(R_E/a)/π, in radians | Same value, simpler, with its unit |
| Unit 2 misconception | "Only dawn–dusk versions avoid eclipse" | They avoid it for most of the year | Dawn–dusk orbits have an eclipse season |
| Unit 7 concepts | Gravity assists work "without propellant" | "with almost no propellant" | Aiming burns still cost a little |
| Unit 10 | Parallel pair stated without a condition | "that fail independently" added | The formula needs independent failures |
| Lab C | 1.44 × 5.2² = 39.0 | 500/(50.33 × 0.3 × 0.85) = 39.0 | The printed inputs gave 38.9 |
| Landsat 9 links | landsat.gsfc.nasa.gov overview page | science.nasa.gov/mission/landsat-9/ | NASA redirects the old address |

New worked examples (12) cover topics that the unit summaries name but no example worked.

## 2. Every checked value (468 rows)

| File / Section | Item Checked | Published Value | Recalculated Value | Status (Pass / Fail) | Fix Required |
|---|---|---|---|---|---|
| Spacecraft_Design.html / Unit 1 | Example 1.1 | 960 | 960 | Pass | None |
| Spacecraft_Design.html / Unit 1 | Example 1.2 | 85 | 85 | Pass | None |
| Spacecraft_Design.html / Unit 1 | Example 1.2 | = 1.85 | 1.85 | Pass | None |
| Spacecraft_Design.html / Unit 1 | Example 1.3 | = 6.8 | 6.8 | Pass | None |
| Spacecraft_Design.html / Unit 1 | Example 1.3 | = 7.4 | 7.4 | Pass | None |
| Spacecraft_Design.html / Unit 1 | Example 1.3 | + 5.4 | 5.4 | Pass | None |
| Spacecraft_Design.html / Unit 1 | Example 1.3 | = 3.2 | 3.2 | Pass | None |
| Spacecraft_Design.html / Unit 1 | Example 1.3 | wins, 7.4 | 7.4 | Pass | None |
| Spacecraft_Design.html / Unit 1 | Example 1.3 | to 6.8 | 6.8 | Pass | None |
| Spacecraft_Design.html / Unit 1 | Example 1.4 | = 0.25 | 0.25 | Pass | None |
| Spacecraft_Design.html / Unit 1 | Example 1.4 | = 0.136 | 0.136364 | Pass | None |
| Spacecraft_Design.html / Unit 1 | Example 1.4 | 25 | 25 | Pass | None |
| Spacecraft_Design.html / Unit 1 | Example 1.4 | then 13.6 | 13.6364 | Pass | None |
| Spacecraft_Design.html / Unit 2 | Example 2.1 | = 7083.1 | 7083.14 | Pass | None |
| Spacecraft_Design.html / Unit 2 | Example 2.1 | T = 98.9 | 98.8777 | Pass | None |
| Spacecraft_Design.html / Unit 2 | Example 2.2 | 86,400/5932.7 | 5932.66 | Pass | None |
| Spacecraft_Design.html / Unit 2 | Example 2.2 | 14.56 | 14.5635 | Pass | None |
| Spacecraft_Design.html / Unit 2 | Example 2.2 | 7.50 | 7.50164 | Pass | None |
| Spacecraft_Design.html / Unit 2 | Example 2.3 | = 1.121 | 1.12084 | Pass | None |
| Spacecraft_Design.html / Unit 2 | Example 2.3 | = 0.357 | 0.356776 | Pass | None |
| Spacecraft_Design.html / Unit 2 | Example 2.3 | About 35.3 | 35.2771 | Pass | None |
| Spacecraft_Design.html / Unit 2 | Example 2.4 | = 43,105 | 43105 | Pass | None |
| Spacecraft_Design.html / Unit 2 | Example 2.4 | = 0.070 | 0.0702935 | Pass | None |
| Spacecraft_Design.html / Unit 2 | Example 2.4 | about 7 | 7.02935 | Pass | None |
| Spacecraft_Design.html / Unit 3 | Example 3.1 | 408.3 | 408.3 | Pass | None |
| Spacecraft_Design.html / Unit 3 | Example 3.2 | 5.76 | 5.76278 | Pass | None |
| Spacecraft_Design.html / Unit 3 | Example 3.3 | 50.3 | 50.3328 | Pass | None |
| Spacecraft_Design.html / Unit 3 | Example 3.3 | m², 27 | 27.04 | Pass | None |
| Spacecraft_Design.html / Unit 3 | Example 3.4 | = 0.817 | 0.817073 | Pass | None |
| Spacecraft_Design.html / Unit 3 | Example 3.4 | = 2448 | 2447.76 | Pass | None |
| Spacecraft_Design.html / Unit 3 | Example 3.4 | About 2450 | 2450 | Pass | None |
| Spacecraft_Design.html / Unit 4 | Example 4.1 | × 35.28 | 35.2771 | Pass | None |
| Spacecraft_Design.html / Unit 4 | Example 4.1 | 294 | 293.976 | Pass | None |
| Spacecraft_Design.html / Unit 4 | Example 4.2 | 294 | 293.976 | Pass | None |
| Spacecraft_Design.html / Unit 4 | Example 4.2 | 980 | 979.921 | Pass | None |
| Spacecraft_Design.html / Unit 4 | Example 4.3 | 6.53 | 6.53281 | Pass | None |
| Spacecraft_Design.html / Unit 4 | Example 4.4 | (63.6 | 63.6005 | Pass | None |
| Spacecraft_Design.html / Unit 4 | Example 4.4 | × 35.3 | 35.2771 | Pass | None |
| Spacecraft_Design.html / Unit 4 | Example 4.4 | = 308 | 308.351 | Pass | None |
| Spacecraft_Design.html / Unit 4 | Example 4.4 | = 808 | 808.351 | Pass | None |
| Spacecraft_Design.html / Unit 4 | Example 4.4 | About 808 | 808.351 | Pass | None |
| Spacecraft_Design.html / Unit 4 | Example 4.4 | or 1.6 | 1.6167 | Pass | None |
| Spacecraft_Design.html / Unit 5 | Example 5.1 | T = 278.3 | 278.321 | Pass | None |
| Spacecraft_Design.html / Unit 5 | Example 5.1 | (5 | 5.1714 | Pass | None |
| Spacecraft_Design.html / Unit 5 | Example 5.2 | A = 1.47 | 1.46672 | Pass | None |
| Spacecraft_Design.html / Unit 5 | Example 5.3 | = 1.189 | 1.18921 | Pass | None |
| Spacecraft_Design.html / Unit 5 | Example 5.4 | = 340.9 | 340.897 | Pass | None |
| Spacecraft_Design.html / Unit 5 | Example 5.4 | = 204.2 | 204.15 | Pass | None |
| Spacecraft_Design.html / Unit 5 | Example 5.4 | = 3.66 | 3.6564 | Pass | None |
| Spacecraft_Design.html / Unit 5 | Example 5.4 | A = 3.66 | 3.6564 | Pass | None |
| Spacecraft_Design.html / Unit 5 | Example 5.4 | about 2.5 | 2.49291 | Pass | None |
| Spacecraft_Design.html / Unit 5 | Example 5.5 | = 1776 | 1776.12 | Pass | None |
| Spacecraft_Design.html / Unit 5 | Example 5.5 | = 41.8 | 41.7909 | Pass | None |
| Spacecraft_Design.html / Unit 5 | Example 5.5 | 1776 | 1776.12 | Pass | None |
| Spacecraft_Design.html / Unit 5 | Example 5.5 | and 42 | 41.7909 | Pass | None |
| Spacecraft_Design.html / Unit 6 | Example 6.1 | 58.8 | 58.8399 | Pass | None |
| Spacecraft_Design.html / Unit 6 | Example 6.2 | f = 15.9 | 15.9155 | Pass | None |
| Spacecraft_Design.html / Unit 6 | Example 6.3 | (31.8 | 31.831 | Pass | None |
| Spacecraft_Design.html / Unit 6 | Example 6.4 | = 14,710 | 14710 | Pass | None |
| Spacecraft_Design.html / Unit 6 | Example 6.4 | = 73.55 | 73.55 | Pass | None |
| Spacecraft_Design.html / Unit 6 | Example 6.4 | or 73.55 | 73.55 | Pass | None |
| Spacecraft_Design.html / Unit 6 | Example 6.4 | = 1.68 | 1.68039 | Pass | None |
| Spacecraft_Design.html / Unit 6 | Example 6.4 | MS = 1.68 | 1.68039 | Pass | None |
| Spacecraft_Design.html / Unit 7 | Example 7.1 | = 2942 | 2941.99 | Pass | None |
| Spacecraft_Design.html / Unit 7 | Example 7.1 | 33.4 | 33.4194 | Pass | None |
| Spacecraft_Design.html / Unit 7 | Example 7.2 | 150.9 | 150.905 | Pass | None |
| Spacecraft_Design.html / Unit 7 | Example 7.3 | 100 | 100 | Pass | None |
| Spacecraft_Design.html / Unit 7 | Example 7.3 | 120 | 120 | Pass | None |
| Spacecraft_Design.html / Unit 7 | Example 7.4 | = 2256 | 2255.53 | Pass | None |
| Spacecraft_Design.html / Unit 7 | Example 7.4 | = 198.8 | 198.826 | Pass | None |
| Spacecraft_Design.html / Unit 7 | Example 7.4 | = 15,691 | 15690.6 | Pass | None |
| Spacecraft_Design.html / Unit 7 | Example 7.4 | = 31.4 | 31.3638 | Pass | None |
| Spacecraft_Design.html / Unit 7 | Example 7.4 | 199 | 198.826 | Pass | None |
| Spacecraft_Design.html / Unit 7 | Example 7.4 | or 31 | 31.3638 | Pass | None |
| Spacecraft_Design.html / Unit 8 | Example 8.1 | 4.26 × 10⁻⁵ | 4.25532e-05 | Pass | None |
| Spacecraft_Design.html / Unit 8 | Example 8.1 | = 8.78 | 8.77723 | Pass | None |
| Spacecraft_Design.html / Unit 8 | Example 8.2 | × 0.0001745 | 0.000174533 | Pass | None |
| Spacecraft_Design.html / Unit 8 | Example 8.2 | 123 | 123.046 | Pass | None |
| Spacecraft_Design.html / Unit 8 | Example 8.3 | × 1483 | 1483.16 | Pass | None |
| Spacecraft_Design.html / Unit 8 | Example 8.3 | 0.0148 | 0.0148316 | Pass | None |
| Spacecraft_Design.html / Unit 8 | Example 8.4 | = 4.54 × 10⁻⁶ | 4.53667e-06 | Pass | None |
| Spacecraft_Design.html / Unit 8 | Example 8.4 | = 7.26 × 10⁻⁵ | 7.25867e-05 | Pass | None |
| Spacecraft_Design.html / Unit 8 | Example 8.4 | = 2.18 × 10⁻⁵ | 2.1776e-05 | Pass | None |
| Spacecraft_Design.html / Unit 8 | Example 8.4 | About 2.2 × 10⁻⁵ | 2.1776e-05 | Pass | None |
| Spacecraft_Design.html / Unit 9 | Example 9.1 | = 0.03659 | 0.0365854 | Pass | None |
| Spacecraft_Design.html / Unit 9 | Example 9.1 | L = 176.7 | 176.739 | Pass | None |
| Spacecraft_Design.html / Unit 9 | Example 9.2 | G = 45.6 | 45.6229 | Pass | None |
| Spacecraft_Design.html / Unit 9 | Example 9.3 | +6.0 | 6.0206 | Pass | None |
| Spacecraft_Design.html / Unit 9 | Example 9.3 | (182.8 | 182.759 | Pass | None |
| Spacecraft_Design.html / Unit 9 | Example 9.4 | = 10 | 10 | Pass | None |
| Spacecraft_Design.html / Unit 9 | Example 9.4 | adds 228.6 | 228.599 | Pass | None |
| Spacecraft_Design.html / Unit 9 | Example 9.4 | = 94.9 | 94.9 | Pass | None |
| Spacecraft_Design.html / Unit 9 | Example 9.4 | = 80 | 80 | Pass | None |
| Spacecraft_Design.html / Unit 9 | Example 9.4 | = 14.9 | 14.9 | Pass | None |
| Spacecraft_Design.html / Unit 9 | Example 9.4 | = 5.3 | 5.3 | Pass | None |
| Spacecraft_Design.html / Unit 9 | Example 9.5 | = 3.70 × 10⁷ | 3.7e+07 | Pass | None |
| Spacecraft_Design.html / Unit 9 | Example 9.5 | = 3.83 × 10¹¹ | 3.8332e+11 | Pass | None |
| Spacecraft_Design.html / Unit 9 | Example 9.5 | = 1277 | 1276.67 | Pass | None |
| Spacecraft_Design.html / Unit 9 | Example 9.5 | About 21 | 21.2956 | Pass | None |
| Spacecraft_Design.html / Unit 10 | Example 10.1 | = 43,800 | 43800 | Pass | None |
| Spacecraft_Design.html / Unit 10 | Example 10.1 | 0.438 | 0.438 | Pass | None |
| Spacecraft_Design.html / Unit 10 | Example 10.1 | R = 0.645 | 0.645326 | Pass | None |
| Spacecraft_Design.html / Unit 10 | Example 10.2 | − 0.355 | 0.354674 | Pass | None |
| Spacecraft_Design.html / Unit 10 | Example 10.2 | R = 0.874 | 0.874206 | Pass | None |
| Spacecraft_Design.html / Unit 10 | Example 10.3 | 100,000 | 100000 | Pass | None |
| Spacecraft_Design.html / Unit 10 | Example 10.3 | = 11.4 | 11.4155 | Pass | None |
| Spacecraft_Design.html / Unit 10 | Example 10.4 | = 0.857 | 0.85652 | Pass | None |
| Spacecraft_Design.html / Unit 10 | Example 10.4 | = 0.9936 | 0.9936 | Pass | None |
| Spacecraft_Design.html / Unit 10 | Example 10.4 | = 0.925 | 0.925042 | Pass | None |
| Spacecraft_Design.html / Unit 10 | Example 10.4 | 0.857 | 0.85652 | Pass | None |
| Spacecraft_Design.html / Unit 10 | Example 10.4 | to 0.925 | 0.925042 | Pass | None |
| Spacecraft_Design.html / Unit 1 | Practice 1.1 | 1500 | 1500 | Pass | None |
| Spacecraft_Design.html / Unit 1 | Practice 1.2 | A: 7.2 | 7.2 | Pass | None |
| Spacecraft_Design.html / Unit 1 | Practice 1.2 | B: 6.6 | 6.6 | Pass | None |
| Spacecraft_Design.html / Unit 2 | Practice 2.2 | 98.2 | 98.2 | Pass | None |
| Spacecraft_Design.html / Unit 3 | Practice 3.1 | 353.6 | 353.598 | Pass | None |
| Spacecraft_Design.html / Unit 3 | Practice 3.2 | 586 | 585.987 | Pass | None |
| Spacecraft_Design.html / Unit 3 | Practice 3.3 | 272.2 | 272.2 | Pass | None |
| Spacecraft_Design.html / Unit 3 | Practice 3.4 | 66.7 | 66.6667 | Pass | None |
| Spacecraft_Design.html / Unit 4 | Practice 4.1 | 35 | 35 | Pass | None |
| Spacecraft_Design.html / Unit 4 | Practice 4.2 | 3.77 | 3.76923 | Pass | None |
| Spacecraft_Design.html / Unit 4 | Practice 4.3 | About 14.6 | 14.56 | Pass | None |
| Spacecraft_Design.html / Unit 5 | Practice 5.1 | 331 | 330.982 | Pass | None |
| Spacecraft_Design.html / Unit 5 | Practice 5.2 | 2.27 | 2.27011 | Pass | None |
| Spacecraft_Design.html / Unit 6 | Practice 6.1 | 11.3 | 11.254 | Pass | None |
| Spacecraft_Design.html / Unit 6 | Practice 6.2 | 19.6 | 19.6133 | Pass | None |
| Spacecraft_Design.html / Unit 7 | Practice 7.1 | 40.0 | 39.968 | Pass | None |
| Spacecraft_Design.html / Unit 7 | Practice 7.2 | 2157 | 2157.46 | Pass | None |
| Spacecraft_Design.html / Unit 8 | Practice 8.1 | 4.39 | 4.38861 | Pass | None |
| Spacecraft_Design.html / Unit 8 | Practice 8.2 | 12.3 | 12.3046 | Pass | None |
| Spacecraft_Design.html / Unit 9 | Practice 9.1 | 3.66 | 3.65854 | Pass | None |
| Spacecraft_Design.html / Unit 9 | Practice 9.2 | +6.0 | 6.0206 | Pass | None |
| Spacecraft_Design.html / Unit 9 | Practice 9.3 | About 740 | 740 | Pass | None |
| Spacecraft_Design.html / Unit 9 | Practice 9.4 | 14 | 14 | Pass | None |
| Spacecraft_Design.html / Unit 10 | Practice 10.1 | 0.416 | 0.416445 | Pass | None |
| Spacecraft_Design.html / Unit 10 | Practice 10.2 | 0.855 | 0.855 | Pass | None |
| Spacecraft_Design.html / Unit 1 | Try it 1.1 | = 800 | 800 | Pass | None |
| Spacecraft_Design.html / Unit 1 | Try it 1.1 | = 0.1875 | 0.1875 | Pass | None |
| Spacecraft_Design.html / Unit 1 | Try it 1.1 | of 18.75 | 18.75 | Pass | None |
| Spacecraft_Design.html / Unit 1 | Try it 1.2 | = 7.0 | 7 | Pass | None |
| Spacecraft_Design.html / Unit 1 | Try it 1.2 | = 7.1 | 7.1 | Pass | None |
| Spacecraft_Design.html / Unit 1 | Try it 1.3 | = 500 | 500 | Pass | None |
| Spacecraft_Design.html / Unit 1 | Try it 1.3 | = 650 | 650 | Pass | None |
| Spacecraft_Design.html / Unit 1 | Try it 1.4 | least 400 | 400 | Pass | None |
| Spacecraft_Design.html / Unit 2 | Try it 2.1 | = 6928.1 | 6928.14 | Pass | None |
| Spacecraft_Design.html / Unit 2 | Try it 2.1 | = 5739 | 5738.99 | Pass | None |
| Spacecraft_Design.html / Unit 2 | Try it 2.1 | = 7.59 | 7.58509 | Pass | None |
| Spacecraft_Design.html / Unit 2 | Try it 2.1 | = 15.05 | 15.0549 | Pass | None |
| Spacecraft_Design.html / Unit 2 | Try it 2.1 | 95.6 | 95.6499 | Pass | None |
| Spacecraft_Design.html / Unit 2 | Try it 2.2 | = 1.170 | 1.16965 | Pass | None |
| Spacecraft_Design.html / Unit 2 | Try it 2.2 | = 0.372 | 0.372311 | Pass | None |
| Spacecraft_Design.html / Unit 2 | Try it 2.2 | = 35.6 | 35.6115 | Pass | None |
| Spacecraft_Design.html / Unit 2 | Try it 2.2 | × 95.65 | 95.6499 | Pass | None |
| Spacecraft_Design.html / Unit 2 | Try it 2.2 | About 35.6 | 35.6115 | Pass | None |
| Spacecraft_Design.html / Unit 2 | Try it 2.2 | or 37 | 37.2311 | Pass | None |
| Spacecraft_Design.html / Unit 2 | Try it 2.3 | = 0.15185 | 0.151853 | Pass | None |
| Spacecraft_Design.html / Unit 2 | Try it 2.3 | = 0.0483 | 0.0483362 | Pass | None |
| Spacecraft_Design.html / Unit 2 | Try it 2.3 | = 69.4 | 69.4108 | Pass | None |
| Spacecraft_Design.html / Unit 2 | Try it 2.3 | About 69 | 69.4108 | Pass | None |
| Spacecraft_Design.html / Unit 2 | Try it 2.4 | = 334.0 | 333.958 | Pass | None |
| Spacecraft_Design.html / Unit 2 | Try it 2.4 | = 22.2 | 22.1827 | Pass | None |
| Spacecraft_Design.html / Unit 2 | Try it 2.4 | About 334 | 333.958 | Pass | None |
| Spacecraft_Design.html / Unit 2 | Try it 2.4 | least 22 | 22 | Pass | None |
| Spacecraft_Design.html / Unit 3 | Try it 3.1 | = 17.5 | 17.5155 | Pass | None |
| Spacecraft_Design.html / Unit 3 | Try it 3.1 | 17.5 | 17.5155 | Pass | None |
| Spacecraft_Design.html / Unit 3 | Try it 3.2 | = 4.80 | 4.80231 | Pass | None |
| Spacecraft_Design.html / Unit 3 | Try it 3.2 | 4.80 | 4.80231 | Pass | None |
| Spacecraft_Design.html / Unit 3 | Try it 3.3 | = 444 | 444.444 | Pass | None |
| Spacecraft_Design.html / Unit 3 | Try it 3.3 | About 444 | 444.444 | Pass | None |
| Spacecraft_Design.html / Unit 3 | Try it 3.4 | = 13.3 | 13.3333 | Pass | None |
| Spacecraft_Design.html / Unit 3 | Try it 3.4 | = 33.6 | 33.6 | Pass | None |
| Spacecraft_Design.html / Unit 3 | Try it 3.4 | = 35.7 | 35.7143 | Pass | None |
| Spacecraft_Design.html / Unit 3 | Try it 3.4 | = 504 | 504 | Pass | None |
| Spacecraft_Design.html / Unit 3 | Try it 3.4 | giving 604.8 | 604.8 | Pass | None |
| Spacecraft_Design.html / Unit 4 | Try it 4.1 | = 198.3 | 198.333 | Pass | None |
| Spacecraft_Design.html / Unit 4 | Try it 4.1 | = 793 | 793.333 | Pass | None |
| Spacecraft_Design.html / Unit 4 | Try it 4.1 | = 4.96 | 4.95833 | Pass | None |
| Spacecraft_Design.html / Unit 4 | Try it 4.1 | A 793 | 793.333 | Pass | None |
| Spacecraft_Design.html / Unit 4 | Try it 4.1 | about 5.0 | 4.95833 | Pass | None |
| Spacecraft_Design.html / Unit 4 | Try it 4.2 | = 12.6 | 12.6 | Pass | None |
| Spacecraft_Design.html / Unit 4 | Try it 4.2 | = 7.8 | 7.77778 | Pass | None |
| Spacecraft_Design.html / Unit 4 | Try it 4.2 | give 28.8 | 28.8 | Pass | None |
| Spacecraft_Design.html / Unit 4 | Try it 4.2 | = 77.8 | 77.7778 | Pass | None |
| Spacecraft_Design.html / Unit 4 | Try it 4.2 | = 9.7 | 9.72222 | Pass | None |
| Spacecraft_Design.html / Unit 4 | Try it 4.2 | holding 1008 | 1008 | Pass | None |
| Spacecraft_Design.html / Unit 4 | Try it 4.3 | = 26,590 | 26590.2 | Pass | None |
| Spacecraft_Design.html / Unit 4 | Try it 4.3 | About 26,600 | 26600 | Pass | None |
| Spacecraft_Design.html / Unit 4 | Try it 4.4 | = 20,462 | 20461.5 | Pass | None |
| Spacecraft_Design.html / Unit 4 | Try it 4.4 | = 32,824 | 32823.5 | Pass | None |
| Spacecraft_Design.html / Unit 4 | Try it 4.4 | = 859 | 859.437 | Pass | None |
| Spacecraft_Design.html / Unit 4 | Try it 4.4 | About 859 | 859.437 | Pass | None |
| Spacecraft_Design.html / Unit 5 | Try it 5.1 | = 0.294 | 0.294118 | Pass | None |
| Spacecraft_Design.html / Unit 5 | Try it 5.1 | = 205 | 204.964 | Pass | None |
| Spacecraft_Design.html / Unit 5 | Try it 5.1 | 205 | 204.964 | Pass | None |
| Spacecraft_Design.html / Unit 5 | Try it 5.1 | or −68 | -68.1863 | Pass | None |
| Spacecraft_Design.html / Unit 5 | Try it 5.2 | √1.524 = 225 | 225.452 | Pass | None |
| Spacecraft_Design.html / Unit 5 | Try it 5.2 | 225 | 225.452 | Pass | None |
| Spacecraft_Design.html / Unit 5 | Try it 5.2 | about 53 | 52.8694 | Pass | None |
| Spacecraft_Design.html / Unit 5 | Try it 5.3 | = 405 | 405.368 | Pass | None |
| Spacecraft_Design.html / Unit 5 | Try it 5.3 | 405 | 405.368 | Pass | None |
| Spacecraft_Design.html / Unit 5 | Try it 5.3 | or 132 | 132.218 | Pass | None |
| Spacecraft_Design.html / Unit 5 | Try it 5.4 | = 10.4 | 10.4477 | Pass | None |
| Spacecraft_Design.html / Unit 5 | Try it 5.4 | = 5.4 | 5.44774 | Pass | None |
| Spacecraft_Design.html / Unit 5 | Try it 5.4 | About 5.4 | 5.44774 | Pass | None |
| Spacecraft_Design.html / Unit 6 | Try it 6.1 | = 39,227 | 39226.6 | Pass | None |
| Spacecraft_Design.html / Unit 6 | Try it 6.1 | = 9807 | 9806.65 | Pass | None |
| Spacecraft_Design.html / Unit 6 | Try it 6.1 | 39.2 | 39.2266 | Pass | None |
| Spacecraft_Design.html / Unit 6 | Try it 6.1 | and 9.8 | 9.80665 | Pass | None |
| Spacecraft_Design.html / Unit 6 | Try it 6.2 | = 219.9 | 219.911 | Pass | None |
| Spacecraft_Design.html / Unit 6 | Try it 6.2 | = 1.45 × 10⁷ | 1.45083e+07 | Pass | None |
| Spacecraft_Design.html / Unit 6 | Try it 6.2 | least 1.45 × 10⁷ | 1.45083e+07 | Pass | None |
| Spacecraft_Design.html / Unit 6 | Try it 6.3 | = 3.5 × 10⁷ | 3.5e+07 | Pass | None |
| Spacecraft_Design.html / Unit 6 | Try it 6.3 | = 1.4 × 10⁸ | 1.4e+08 | Pass | None |
| Spacecraft_Design.html / Unit 6 | Try it 6.3 | = 66.6 | 66.5793 | Pass | None |
| Spacecraft_Design.html / Unit 6 | Try it 6.3 | and 66.6 | 66.5793 | Pass | None |
| Spacecraft_Design.html / Unit 6 | Try it 6.4 | = 168 | 168 | Pass | None |
| Spacecraft_Design.html / Unit 6 | Try it 6.4 | = 0.643 | 0.642857 | Pass | None |
| Spacecraft_Design.html / Unit 6 | Try it 6.4 | MS = 0.64 | 0.642857 | Pass | None |
| Spacecraft_Design.html / Unit 7 | Try it 7.1 | = 2206 | 2206.5 | Pass | None |
| Spacecraft_Design.html / Unit 7 | Try it 7.1 | = 94.0 | 94.0062 | Pass | None |
| Spacecraft_Design.html / Unit 7 | Try it 7.1 | About 94 | 94.0062 | Pass | None |
| Spacecraft_Design.html / Unit 7 | Try it 7.2 | = 105 | 105 | Pass | None |
| Spacecraft_Design.html / Unit 7 | Try it 7.2 | = 205 | 205 | Pass | None |
| Spacecraft_Design.html / Unit 7 | Try it 7.2 | = 256 | 256.25 | Pass | None |
| Spacecraft_Design.html / Unit 7 | Try it 7.2 | About 256 | 256.25 | Pass | None |
| Spacecraft_Design.html / Unit 7 | Try it 7.3 | = 2157 | 2157.46 | Pass | None |
| Spacecraft_Design.html / Unit 7 | Try it 7.3 | = 60.8 | 60.7776 | Pass | None |
| Spacecraft_Design.html / Unit 7 | Try it 7.3 | = 4.05 | 4.05184 | Pass | None |
| Spacecraft_Design.html / Unit 7 | Try it 7.3 | About 4 | 4.05184 | Pass | None |
| Spacecraft_Design.html / Unit 7 | Try it 7.4 | = 3.0 × 10⁶ | 3e+06 | Pass | None |
| Spacecraft_Design.html / Unit 7 | Try it 7.4 | = 34.7 | 34.7222 | Pass | None |
| Spacecraft_Design.html / Unit 7 | Try it 7.4 | = 15,691 | 15690.6 | Pass | None |
| Spacecraft_Design.html / Unit 7 | Try it 7.4 | = 15.3 | 15.2957 | Pass | None |
| Spacecraft_Design.html / Unit 7 | Try it 7.4 | About 35 | 34.7222 | Pass | None |
| Spacecraft_Design.html / Unit 7 | Try it 7.4 | and 15 | 15.2957 | Pass | None |
| Spacecraft_Design.html / Unit 8 | Try it 8.1 | = 1.667 × 10⁻⁵ | 1.66667e-05 | Pass | None |
| Spacecraft_Design.html / Unit 8 | Try it 8.1 | = 3.44 | 3.43775 | Pass | None |
| Spacecraft_Design.html / Unit 8 | Try it 8.1 | 1.67 × 10⁻⁵ | 1.66667e-05 | Pass | None |
| Spacecraft_Design.html / Unit 8 | Try it 8.1 | or 3.44 | 3.43775 | Pass | None |
| Spacecraft_Design.html / Unit 8 | Try it 8.2 | = 11.6 | 11.5758 | Pass | None |
| Spacecraft_Design.html / Unit 8 | Try it 8.2 | = 39.6 | 39.648 | Pass | None |
| Spacecraft_Design.html / Unit 8 | Try it 8.2 | about 40 | 39.5655 | Pass | None |
| Spacecraft_Design.html / Unit 8 | Try it 8.3 | = 200,000 | 200000 | Pass | None |
| Spacecraft_Design.html / Unit 8 | Try it 8.3 | = 2.31 | 2.31481 | Pass | None |
| Spacecraft_Design.html / Unit 8 | Try it 8.3 | About 2.3 | 2.31481 | Pass | None |
| Spacecraft_Design.html / Unit 8 | Try it 8.4 | = 0.5236 | 0.523599 | Pass | None |
| Spacecraft_Design.html / Unit 8 | Try it 8.4 | = 1.454 × 10⁻⁴ | 0.000145444 | Pass | None |
| Spacecraft_Design.html / Unit 8 | Try it 8.4 | = 0.0291 | 0.0290888 | Pass | None |
| Spacecraft_Design.html / Unit 8 | Try it 8.4 | = 1.75 | 1.74533 | Pass | None |
| Spacecraft_Design.html / Unit 8 | Try it 8.4 | 0.029 | 0.0290888 | Pass | None |
| Spacecraft_Design.html / Unit 8 | Try it 8.4 | and 1.75 | 1.74533 | Pass | None |
| Spacecraft_Design.html / Unit 9 | Try it 9.1 | = 0.1364 | 0.136364 | Pass | None |
| Spacecraft_Design.html / Unit 9 | Try it 9.1 | = 190.4 | 190.364 | Pass | None |
| Spacecraft_Design.html / Unit 9 | Try it 9.1 | 190.4 | 190.364 | Pass | None |
| Spacecraft_Design.html / Unit 9 | Try it 9.2 | = 134.8 | 134.84 | Pass | None |
| Spacecraft_Design.html / Unit 9 | Try it 9.2 | = 1.57 | 1.57028 | Pass | None |
| Spacecraft_Design.html / Unit 9 | Try it 9.2 | About 1.6 | 1.57028 | Pass | None |
| Spacecraft_Design.html / Unit 9 | Try it 9.2 | × 0.03659 | 0.0365854 | Pass | None |
| Spacecraft_Design.html / Unit 9 | Try it 9.3 | = 9.6 × 10¹¹ | 9.6e+11 | Pass | None |
| Spacecraft_Design.html / Unit 9 | Try it 9.3 | = 4364 | 4363.64 | Pass | None |
| Spacecraft_Design.html / Unit 9 | Try it 9.3 | = 9.09 | 9.09091 | Pass | None |
| Spacecraft_Design.html / Unit 9 | Try it 9.3 | 10 | 10 | Pass | None |
| Spacecraft_Design.html / Unit 9 | Try it 9.4 | = 6.99 | 6.9897 | Pass | None |
| Spacecraft_Design.html / Unit 9 | Try it 9.4 | = 96.3 | 96.2897 | Pass | None |
| Spacecraft_Design.html / Unit 9 | Try it 9.4 | = 81.8 | 81.7609 | Pass | None |
| Spacecraft_Design.html / Unit 9 | Try it 9.4 | = 14.5 | 14.5288 | Pass | None |
| Spacecraft_Design.html / Unit 9 | Try it 9.4 | 14.5 | 14.5288 | Pass | None |
| Spacecraft_Design.html / Unit 9 | Try it 9.4 | margin is 4.9 | 4.92879 | Pass | None |
| Spacecraft_Design.html / Unit 10 | Try it 10.1 | = 61,320 | 61320 | Pass | None |
| Spacecraft_Design.html / Unit 10 | Try it 10.1 | = 0.2453 | 0.24528 | Pass | None |
| Spacecraft_Design.html / Unit 10 | Try it 10.1 | = 0.782 | 0.782485 | Pass | None |
| Spacecraft_Design.html / Unit 10 | Try it 10.1 | R = 0.782 | 0.782485 | Pass | None |
| Spacecraft_Design.html / Unit 10 | Try it 10.1 | about 78 | 78.2485 | Pass | None |
| Spacecraft_Design.html / Unit 10 | Try it 10.2 | = 0.01 | 0.01 | Pass | None |
| Spacecraft_Design.html / Unit 10 | Try it 10.2 | = 0.10 | 0.1 | Pass | None |
| Spacecraft_Design.html / Unit 10 | Try it 10.2 | R = 0.90 | 0.9 | Pass | None |
| Spacecraft_Design.html / Unit 10 | Try it 10.2 | only 0.90 | 0.9 | Pass | None |
| Spacecraft_Design.html / Unit 10 | Try it 10.3 | = 0.135375 | 0.135375 | Pass | None |
| Spacecraft_Design.html / Unit 10 | Try it 10.3 | = 0.857375 | 0.857375 | Pass | None |
| Spacecraft_Design.html / Unit 10 | Try it 10.3 | = 0.99275 | 0.99275 | Pass | None |
| Spacecraft_Design.html / Unit 10 | Try it 10.3 | R = 0.993 | 0.99275 | Pass | None |
| Spacecraft_Design.html / Unit 10 | Try it 10.4 | = 0.99 | 0.99 | Pass | None |
| Spacecraft_Design.html / Unit 10 | Try it 10.4 | = 0.9975 | 0.9975 | Pass | None |
| Spacecraft_Design.html / Unit 10 | Try it 10.4 | = 0.958 | 0.957899 | Pass | None |
| Spacecraft_Design.html / Unit 10 | Try it 10.4 | R = 0.958 | 0.957899 | Pass | None |
| Spacecraft_Design.html / Midterm | Exam 1.1 | 650 | 650 | Pass | None |
| Spacecraft_Design.html / Midterm | Exam 1.2 | = 6928.1 | 6928.14 | Pass | None |
| Spacecraft_Design.html / Midterm | Exam 1.2 | 95.6 | 95.6499 | Pass | None |
| Spacecraft_Design.html / Midterm | Exam 1.3 | 2.88 | 2.88139 | Pass | None |
| Spacecraft_Design.html / Midterm | Exam 1.4 | 933 | 933.333 | Pass | None |
| Spacecraft_Design.html / Midterm | Exam 1.5 | 0.73 | 0.725742 | Pass | None |
| Spacecraft_Design.html / Final | Exam 2.1 | 15.9 | 15.9155 | Pass | None |
| Spacecraft_Design.html / Final | Exam 2.2 | /2255.5 | 2255.53 | Pass | None |
| Spacecraft_Design.html / Final | Exam 2.2 | 67.9 | 67.8827 | Pass | None |
| Spacecraft_Design.html / Final | Exam 2.3 | × 8.727 × 10⁻⁵ | 8.72665e-05 | Pass | None |
| Spacecraft_Design.html / Final | Exam 2.3 | 52.4 | 52.3599 | Pass | None |
| Spacecraft_Design.html / Final | Exam 2.4 | 174.2 | 174.24 | Pass | None |
| Spacecraft_Design.html / Final | Exam 2.5 | 0.1226 | 0.12264 | Pass | None |
| Spacecraft_Design.html / Final | Exam 2.5 | 0.885 | 0.884582 | Pass | None |
| Spacecraft_Design.html / Final | Exam 2.6 | 0.987 | 0.986775 | Pass | None |
| Spacecraft_Design.html / Unit 5 | Key concepts | ≈ 278 | 278.321 | Pass | None |
| Spacecraft_Design.html / Unit 3 | Key concepts | about 1361 | 1361 | Pass | None |
| Spacecraft_Design.html / Unit 2 | How this helps save the planet | a 99-minute | 98.8777 | Pass | None |
| Spacecraft_Design.html / Unit 2 | How this helps save the planet | about 14.5 | 14.5455 | Pass | None |
| Spacecraft_Design.html / Unit 3 | How this helps save the planet | about 27 | 27.04 | Pass | None |
| Spacecraft_Design.html / Unit 3 | How this helps save the planet | about 30 | 30.48 | Pass | None |
| Spacecraft_Design.html / Unit 9 | How this helps save the planet | (3 | 3.048 | Pass | None |
| Spacecraft_Design.html / Unit 10 | How this helps save the planet | spent 42 | 42 | Pass | None |
| Spacecraft_Design.html / Unit 1 | How this helps save the planet | collects 740 | 740 | Pass | None |
| Spacecraft_Design.html / Lab A | Lab A | = 960 | 960 | Pass | None |
| Spacecraft_Design.html / Lab A | Lab A | = 600 | 600 | Pass | None |
| Spacecraft_Design.html / Lab B | Lab B | (6778.1 | 6778.14 | Pass | None |
| Spacecraft_Design.html / Lab B | Lab B | = 92.6 | 92.5604 | Pass | None |
| Spacecraft_Design.html / Lab B | Lab B | = 35.3 | 35.2771 | Pass | None |
| Spacecraft_Design.html / Lab C | Lab C | = 1.44 | 1.44069 | Pass | None |
| Spacecraft_Design.html / Lab C | Lab C | = 39.0 | 38.9564 | Pass | None |
| Spacecraft_Design.html / Lab D | Lab D | × 0.588 | 0.587952 | Pass | None |
| Spacecraft_Design.html / Lab D | Lab D | = 588 | 587.952 | Pass | None |
| Spacecraft_Design.html / Lab D | Lab D | = 10.45 | 10.4533 | Pass | None |
| Spacecraft_Design.html / Lab E | Lab E | = 234.0 | 234.039 | Pass | None |
| Spacecraft_Design.html / Lab E | Lab E | = 0.99 | 0.989326 | Pass | None |
| Spacecraft_Design.html / Lab F | Lab F | = 0.03659 | 0.0365854 | Pass | None |
| Spacecraft_Design.html / Lab F | Lab F | = 170.7 | 170.718 | Pass | None |
| Spacecraft_Design.html / Constants | Constants table | 398,600.4418 | 398600 | Pass | None |
| Spacecraft_Design.html / Constants | Constants table | 6378.137 | 6378.14 | Pass | None |
| Spacecraft_Design.html / Constants | Constants table | 1361 | 1361 | Pass | None |
| Spacecraft_Design.html / Constants | Constants table | 5.670374419 × 10⁻⁸ | 5.67037e-08 | Pass | None |
| Spacecraft_Design.html / Constants | Constants table | 9.80665 | 9.80665 | Pass | None |
| assets/courses/scdesign/u1.en.json / Unit 1 | Quiz 1.2 | 300 kg | 300 | Pass | None |
| assets/courses/scdesign/u1.en.json / Unit 1 | Quiz 1.3 | 85% | 85 | Pass | None |
| assets/courses/scdesign/u1.en.json / Unit 1 | Quiz 1.5 | 1 | 1 | Pass | None |
| assets/courses/scdesign/u1.en.json / Unit 1 | Quiz 1.6 | 6.9 | 6.9 | Pass | None |
| assets/courses/scdesign/u1.en.json / Unit 1 | Quiz 1.9 | 20% | 20 | Pass | None |
| assets/courses/scdesign/u1.en.json / Unit 1 | Quiz 1.12 | 20% | 20 | Pass | None |
| assets/courses/scdesign/u1.en.json / Unit 1 | Quiz 1.14 | 5 years | 5 | Pass | None |
| assets/courses/scdesign/u1.en.json / Unit 1 | Quiz 1.18 | 650 W | 650 | Pass | None |
| assets/courses/scdesign/u1.en.json / Unit 1 | Quiz 1.19 | 800 kg | 800 | Pass | None |
| assets/courses/scdesign/u2.en.json / Unit 2 | Quiz 2.2 | 15 | 15 | Pass | None |
| assets/courses/scdesign/u2.en.json / Unit 2 | Quiz 2.6 | 36 min | 36 | Pass | None |
| assets/courses/scdesign/u2.en.json / Unit 2 | Quiz 2.15 | 8 days | 8 | Pass | None |
| assets/courses/scdesign/u2.en.json / Unit 2 | Quiz 2.17 | 705 km | 705 | Pass | None |
| assets/courses/scdesign/u2.en.json / Unit 2 | Quiz 2.19 | 200 | 200 | Pass | None |
| assets/courses/scdesign/u3.en.json / Unit 3 | Quiz 3.1 | 1361 W | 1361 | Pass | None |
| assets/courses/scdesign/u3.en.json / Unit 3 | Quiz 3.2 | 340 W | 340.25 | Pass | None |
| assets/courses/scdesign/u3.en.json / Unit 3 | Quiz 3.4 | 50% | 50 | Pass | None |
| assets/courses/scdesign/u3.en.json / Unit 3 | Quiz 3.7 | 30% | 30 | Pass | None |
| assets/courses/scdesign/u3.en.json / Unit 3 | Quiz 3.9 | 86% | 85.8734 | Pass | None |
| assets/courses/scdesign/u3.en.json / Unit 3 | Quiz 3.11 | 50 kg | 50 | Pass | None |
| assets/courses/scdesign/u3.en.json / Unit 3 | Quiz 3.13 | 43% | 43.0556 | Pass | None |
| assets/courses/scdesign/u3.en.json / Unit 3 | Quiz 3.18 | 340 W | 340 | Pass | None |
| assets/courses/scdesign/u3.en.json / Unit 3 | Quiz 3.20 | More than 30 m | 30 | Pass | None |
| assets/courses/scdesign/u3.en.json / Unit 3 | Quiz 3.3 | one quarter | 0.25 | Pass | None |
| assets/courses/scdesign/u4.en.json / Unit 4 | Quiz 4.1 | 30 Wh | 30 | Pass | None |
| assets/courses/scdesign/u4.en.json / Unit 4 | Quiz 4.3 | 1000 Wh | 1000 | Pass | None |
| assets/courses/scdesign/u4.en.json / Unit 4 | Quiz 4.5 | 6 kg | 6 | Pass | None |
| assets/courses/scdesign/u4.en.json / Unit 4 | Quiz 4.6 | 3.6 V | 3.6 | Pass | None |
| assets/courses/scdesign/u4.en.json / Unit 4 | Quiz 4.8 | 20 Ah | 20 | Pass | None |
| assets/courses/scdesign/u4.en.json / Unit 4 | Quiz 4.11 | 340 W | 340 | Pass | None |
| assets/courses/scdesign/u4.en.json / Unit 4 | Quiz 4.15 | 28.8 V | 28.8 | Pass | None |
| assets/courses/scdesign/u4.en.json / Unit 4 | Quiz 4.17 | 300 Wh | 300 | Pass | None |
| assets/courses/scdesign/u4.en.json / Unit 4 | Quiz 4.20 | 5475 | 5475 | Pass | None |
| assets/courses/scdesign/u5.en.json / Unit 5 | Quiz 5.1 | 16 | 16 | Pass | None |
| assets/courses/scdesign/u5.en.json / Unit 5 | Quiz 5.5 | 278 K | 278.321 | Pass | None |
| assets/courses/scdesign/u5.en.json / Unit 5 | Quiz 5.18 | 3.0 m² | 3 | Pass | None |
| assets/courses/scdesign/u6.en.json / Unit 6 | Quiz 6.1 | 19.6 kN | 19.6133 | Pass | None |
| assets/courses/scdesign/u6.en.json / Unit 6 | Quiz 6.3 | 1.41 | 1.41421 | Pass | None |
| assets/courses/scdesign/u6.en.json / Unit 6 | Quiz 6.7 | has 25% more strength than required | 25 | Pass | None |
| assets/courses/scdesign/u6.en.json / Unit 6 | Quiz 6.11 | 70 MPa | 70 | Pass | None |
| assets/courses/scdesign/u6.en.json / Unit 6 | Quiz 6.4 | half | 0.5 | Pass | None |
| assets/courses/scdesign/u6.en.json / Unit 6 | Quiz 6.15 | 47.7 Hz | 47.7465 | Pass | None |
| assets/courses/scdesign/u6.en.json / Unit 6 | Quiz 6.19 | 6 times its weight on Earth | 6 | Pass | None |
| assets/courses/scdesign/u7.en.json / Unit 7 | Quiz 7.2 | 2942 m/s | 2941.99 | Pass | None |
| assets/courses/scdesign/u7.en.json / Unit 7 | Quiz 7.4 | 316 m/s | 316.082 | Pass | None |
| assets/courses/scdesign/u7.en.json / Unit 7 | Quiz 7.11 | 110 m/s | 110 | Pass | None |
| assets/courses/scdesign/u7.en.json / Unit 7 | Quiz 7.14 | 151 m/s | 150.905 | Pass | None |
| assets/courses/scdesign/u7.en.json / Unit 7 | Quiz 7.16 | 10⁻⁴ m/s² | 0.0001 | Pass | None |
| assets/courses/scdesign/u7.en.json / Unit 7 | Quiz 7.19 | 60 m/s | 60 | Pass | None |
| assets/courses/scdesign/u7.en.json / Unit 7 | Quiz 7.20 | 49 | 49 | Pass | None |
| assets/courses/scdesign/u8.en.json / Unit 8 | Quiz 8.2 | 87 m | 87.2665 | Pass | None |
| assets/courses/scdesign/u8.en.json / Unit 8 | Quiz 8.3 | 3600 | 3600 | Pass | None |
| assets/courses/scdesign/u8.en.json / Unit 8 | Quiz 8.10 | 0.1 N·m·s | 0.1 | Pass | None |
| assets/courses/scdesign/u8.en.json / Unit 8 | Quiz 8.14 | 7″ | 7 | Pass | None |
| assets/courses/scdesign/u8.en.json / Unit 8 | Quiz 8.15 | 8.8 arcseconds | 8.77723 | Pass | None |
| assets/courses/scdesign/u8.en.json / Unit 8 | Quiz 8.17 | 3 | 3 | Pass | None |
| assets/courses/scdesign/u9.en.json / Unit 9 | Quiz 9.1 | 6 dB | 6.0206 | Pass | None |
| assets/courses/scdesign/u9.en.json / Unit 9 | Quiz 9.2 | 100 | 100 | Pass | None |
| assets/courses/scdesign/u9.en.json / Unit 9 | Quiz 9.3 | 20 dBW | 20 | Pass | None |
| assets/courses/scdesign/u9.en.json / Unit 9 | Quiz 9.4 | 10 cm | 10 | Pass | None |
| assets/courses/scdesign/u9.en.json / Unit 9 | Quiz 9.5 | 6 dB | 6.0206 | Pass | None |
| assets/courses/scdesign/u9.en.json / Unit 9 | Quiz 9.7 | the signal is 4 dB stronger than needed | 4 | Pass | None |
| assets/courses/scdesign/u9.en.json / Unit 9 | Quiz 9.9 | 6 dB | 6.0206 | Pass | None |
| assets/courses/scdesign/u9.en.json / Unit 9 | Quiz 9.10 | 300 s | 300 | Pass | None |
| assets/courses/scdesign/u9.en.json / Unit 9 | Quiz 9.11 | 8 | 8 | Pass | None |
| assets/courses/scdesign/u9.en.json / Unit 9 | Quiz 9.15 | +12 dB | 12.0412 | Pass | None |
| assets/courses/scdesign/u9.en.json / Unit 9 | Quiz 9.18 | 3 m | 3 | Pass | None |
| assets/courses/scdesign/u9.en.json / Unit 9 | Quiz 9.19 | 518 Mb | 518 | Pass | None |
| assets/courses/scdesign/u10.en.json / Unit 10 | Quiz 10.2 | 0.905 | 0.904837 | Pass | None |
| assets/courses/scdesign/u10.en.json / Unit 10 | Quiz 10.3 | 0.72 | 0.72 | Pass | None |
| assets/courses/scdesign/u10.en.json / Unit 10 | Quiz 10.4 | 0.96 | 0.96 | Pass | None |
| assets/courses/scdesign/u10.en.json / Unit 10 | Quiz 10.6 | 50,000 h | 50000 | Pass | None |
| assets/courses/scdesign/u10.en.json / Unit 10 | Quiz 10.7 | 37% | 36.7879 | Pass | None |
| assets/courses/scdesign/u10.en.json / Unit 10 | Quiz 10.16 | 0.05 | 0.05 | Pass | None |
| assets/courses/scdesign/u10.en.json / Unit 10 | Quiz 10.17 | The 0.80 part | 0.8 | Pass | None |
| assets/courses/scdesign/u10.en.json / Unit 10 | Quiz 10.18 | 0.81 | 0.81 | Pass | None |
| assets/courses/scdesign/u10.en.json / Unit 10 | Quiz 10.20 | 42 days | 42 | Pass | None |
| assets/courses/scdesign/u2.en.json / Unit 2 | Quiz 2.7 | About 69 | 69.4108 | Pass | None |
| assets/courses/scdesign/u2.en.json / Unit 2 | Quiz 2.8 | from 0.390 | 0.3901 | Pass | None |
| assets/courses/scdesign/u3.en.json / Unit 3 | Quiz 3.5 | about 27 | 27.04 | Pass | None |
| assets/courses/scdesign/u3.en.json / Unit 3 | Quiz 3.9 | = 0.859 | 0.858734 | Pass | None |
| assets/courses/scdesign/u6.en.json / Unit 6 | Quiz 6.1 | = 19,613 | 19613.3 | Pass | None |
| assets/courses/scdesign/u9.en.json / Unit 9 | Quiz 9.1 | = 6.02 | 6.0206 | Pass | None |
| assets/courses/scdesign/u9.en.json / Unit 9 | Quiz 9.15 | = 12.04 | 12.0412 | Pass | None |
| assets/courses/scdesign/u10.en.json / Unit 10 | Quiz 10.7 | = 0.368 | 0.367879 | Pass | None |
| assets/courses/scdesign/u10.en.json / Unit 10 | Quiz 10.20 | and 65 | 65 | Pass | None |
| assets/courses/scdesign/u8.en.json / Unit 8 | Quiz 8.2 | × 0.0001745 | 0.000174533 | Pass | None |
| assets/courses/scdesign/u1.en.json / Unit 1 | Flashcard 1.15 | 960 | 960 | Pass | None |
| assets/courses/scdesign/u2.en.json / Unit 2 | Flashcard 2.5 | 98.9 | 98.8777 | Pass | None |
| assets/courses/scdesign/u2.en.json / Unit 2 | Flashcard 2.6 | About 35.3 | 35.2771 | Pass | None |
| assets/courses/scdesign/u2.en.json / Unit 2 | Flashcard 2.7 | About 69 | 69.4108 | Pass | None |
| assets/courses/scdesign/u2.en.json / Unit 2 | Flashcard 2.20 | or 233 | 233 | Pass | None |
| assets/courses/scdesign/u3.en.json / Unit 3 | Flashcard 3.4 | 408 | 408.3 | Pass | None |
| assets/courses/scdesign/u3.en.json / Unit 3 | Flashcard 3.5 | About 50 | 50.3328 | Pass | None |
| assets/courses/scdesign/u3.en.json / Unit 3 | Flashcard 3.6 | About 586 | 585.987 | Pass | None |
| assets/courses/scdesign/u3.en.json / Unit 3 | Flashcard 3.7 | = 0.866 | 0.866025 | Pass | None |
| assets/courses/scdesign/u3.en.json / Unit 3 | Flashcard 3.12 | = 0.817 | 0.817073 | Pass | None |
| assets/courses/scdesign/u4.en.json / Unit 4 | Flashcard 4.7 | 294 | 293.976 | Pass | None |
| assets/courses/scdesign/u4.en.json / Unit 4 | Flashcard 4.8 | A 980 | 980 | Pass | None |
| assets/courses/scdesign/u5.en.json / Unit 5 | Flashcard 5.5 | About 278 | 278.321 | Pass | None |
| assets/courses/scdesign/u5.en.json / Unit 5 | Flashcard 5.10 | of 1.189 | 1.18921 | Pass | None |
| assets/courses/scdesign/u5.en.json / Unit 5 | Flashcard 5.18 | of 1.47 | 1.46672 | Pass | None |
| assets/courses/scdesign/u6.en.json / Unit 6 | Flashcard 6.17 | 58.8 | 58.8399 | Pass | None |
| assets/courses/scdesign/u7.en.json / Unit 7 | Flashcard 7.16 | 33.4 | 33.4194 | Pass | None |
| assets/courses/scdesign/u8.en.json / Unit 8 | Flashcard 8.3 | by 206,265 | 206265 | Pass | None |
| assets/courses/scdesign/u8.en.json / Unit 8 | Flashcard 8.14 | 8.78 | 8.77723 | Pass | None |
| assets/courses/scdesign/u8.en.json / Unit 8 | Flashcard 8.15 | 123 | 123.046 | Pass | None |
| assets/courses/scdesign/u9.en.json / Unit 9 | Flashcard 9.8 | 6 | 6.0206 | Pass | None |
| assets/courses/scdesign/u9.en.json / Unit 9 | Flashcard 9.10 | 176.7 | 176.739 | Pass | None |
| assets/courses/scdesign/u9.en.json / Unit 9 | Flashcard 9.11 | 45.6 | 45.6229 | Pass | None |
| assets/courses/scdesign/u9.en.json / Unit 9 | Flashcard 9.15 | −228.6 | -228.599 | Pass | None |
| assets/courses/scdesign/u10.en.json / Unit 10 | Flashcard 10.5 | About 37 | 36.7879 | Pass | None |
| assets/courses/scdesign/u10.en.json / Unit 10 | Flashcard 10.10 | 0.645 | 0.645326 | Pass | None |
| Spacecraft_Design.html / Lab A | Data table, 6 cells | Dry mass, 800 kg, 960 kg; Power, 500 W, 600 W | the same, cell by cell | Pass | None |
| Spacecraft_Design.html / Lab B | Data table, 9 cells | 400, 92.6, 36.1; 705, 98.9, 35.3; 1000, 105.1, 34.9 | the same, cell by cell | Pass | None |
| Spacecraft_Design.html / Lab C | Data table, 6 cells | 1, 1.44; 1.524, 3.35; 5.2, 39.0 | the same, cell by cell | Pass | None |
| Spacecraft_Design.html / Lab D | Data table, 9 cells | 300, 588, 3.92; 500, 980, 6.53; 800, 1568, 10.45 | the same, cell by cell | Pass | None |
| Spacecraft_Design.html / Lab E | Data table, 10 cells | α/ε = 0.5, 234.0 K; α/ε = 1, 278.3 K; α/ε = 2, 331.0 K; Radiator at 250 K, 2.66 m²; Radiator at 320 K, 0.99 m² | the same, cell by cell | Pass | None |
| Spacecraft_Design.html / Lab F | Data table, 6 cells | 1000, 170.7; 2000, 176.7; 4000, 182.8 | the same, cell by cell | Pass | None |
| Spacecraft_Design.html / second method | eclipse share at 400 km, counted around the orbit | 0.3901 | 0.3901 | Pass | None |
| Spacecraft_Design.html / second method | eclipse share at 550 km, counted around the orbit | 0.372311 | 0.37231 | Pass | None |
| Spacecraft_Design.html / second method | eclipse share at 705 km, counted around the orbit | 0.356776 | 0.35678 | Pass | None |
| Spacecraft_Design.html / second method | eclipse share at 35786 km, counted around the orbit | 0.048336 | 0.04834 | Pass | None |
| Spacecraft_Design.html / second method | 705 km orbit flown once round, seconds | 5932.7 | 5932.66 | Pass | None |
| Spacecraft_Design.html / second method | 550 km orbit flown once round, seconds | 5739 | 5738.99 | Pass | None |
| Spacecraft_Design.html / second method | black sphere near Earth, warmed step by step, K | 278.3 | 278.321 | Pass | None |
| Spacecraft_Design.html / second method | white sphere (0.25 and 0.85) | 204.964 | 204.964 | Pass | None |
| Spacecraft_Design.html / second method | black sphere at Mars | 225.45 | 225.452 | Pass | None |
| Spacecraft_Design.html / second method | 100 m/s from 1000 kg: propellant by 200,000 small burns, kg | 33.4 | 33.4194 | Pass | None |
| Spacecraft_Design.html / second method | 50 kg burned slice by slice: Δv, m/s | 150.9 | 150.905 | Pass | None |
| Spacecraft_Design.html / second method | 100 kg on 10⁶ N/m: frequency from the motion, Hz | 15.9 | 15.9155 | Pass | None |
| Spacecraft_Design.html / second method | 800 kg on four struts, Hz | 66.6 | 66.5779 | Pass | None |
| Spacecraft_Design.html / second method | dish gain from its collecting area: 4πA/λ² × 0.55, dBi | 45.6 | 45.6229 | Pass | None |
| Spacecraft_Design.html / second method | path loss from the power spread over a sphere, 2000 km, dB | 176.7 | 176.739 | Pass | None |
| Spacecraft_Design.html / second method | link of Example 9.4 in watts, then to decibels: E_b/N₀ | 14.9 | 14.8605 | Pass | None |
| Spacecraft_Design.html / second method | 2 of 3 wheels: every working pattern listed | 0.99275 | 0.99275 | Pass | None |
| Spacecraft_Design.html / second method | 5-year reliability: 43,800 hours, one at a time | 0.645 | 0.645324 | Pass | None |
| Spacecraft_Design.html / second method | battery balance over one orbit of Example 4.4: watt-minutes in less watt-minutes out | 17638.6 | 17638.6 | Pass | None |
| Spacecraft_Design.html / second method | 30° turn in 120 s: angle from the printed 1.454 × 10⁻⁴ rad/s² | 30 | 29.9909 | Pass | None |
| Spacecraft_Design.html / second method | 10 m² array: sunlight force from photon momentum (E/c), N | 7.26e-05 | 7.25867e-05 | Pass | None |
