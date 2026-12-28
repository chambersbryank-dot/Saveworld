# Orbital Mechanics (AERO 340), English: verification

First-principles check by Claude, Dec 28 2026, under SCIENTIFIC_VERIFICATION_AGREEMENT.md. Made with `python3 scripts/courses/orbit_plus/checks.py --table`; the commit reviewed is the head of the pull request.

Result: 460 item-bound values, 140 printed steps, 69 formula slots, 48 lab cells, 2787 texts, 200 keys and 200 cards match the built page and banks; 24 second-route checks agree; 20 of 20 planted errors caught; 180 legacy checks pass

Not checked here: playing the ten films. Their IDs, titles and posters were confirmed by the film-posters workflow, run 52359351331. Lengths were read on YouTube; upload years were worked out from the ages it shows.

## 1. Corrections to inherited content

| Where | Was | Now | Why |
|---|---|---|---|
| Example 1.1, Lab A, Lab E, Exam 1.1 and 1.4 | √(3.986 × 10¹⁴/6.778 × 10⁶) and similar | √(3.986 × 10¹⁴/(6.778 × 10⁶)) | Read in order, the old line divides by 6.778 and then multiplies by 10⁶ |
| Banner formulas | S = 1/1/T₁-1/T₂; a = r₁+r₂/2 | S = 1/(1/T₁ − 1/T₂); a = (r₁ + r₂)/2 | Both were wrong without their brackets |
| Practice 1.4 | 7.67 km/s = 17,154 mph | 17,157 mph | 7.67 × 3600/1.609344 = 17,157.3 |
| Example 4.1, Lab C | 10.066 − 7.669 = 2.398; 3.075 − 1.618 = 1.456 | 10,066.1 − 7668.6 = 2397.5 m/s; 3074.7 − 1618.2 = 1456.5 m/s | The printed inputs gave 2.397 and 1.457 |
| Practice 9.2 | 1/(1 − 1/1.881) = 2.13 | 1/(1 − 1/1.8814) = 2.13 | 1.881 gives 2.14 |
| Unit 8, GEO view | "roughly 40%" of Earth | At most 42% (0.424), poles not seen | (1 − 6378/42,164)/2 |
| Unit 8, Lab F | 24.8° given as Landsat's track shift | 24.8° for a plane fixed in space; Landsat's own spacing is 360° × 16/233 = 24.7° | The sun-synchronous plane turns with the Sun |
| Unit 3, DART | 32 minutes only | 32 ± 2 minutes (Oct 2022), later revised by NASA to 33 | NASA's later analysis; the source is added |
| Units 4 and 10, FCC rule | Read as if it binds every satellite | Limited to the low-Earth-orbit operators the FCC regulates | Scope of FCC-22-74 |
| Unit 7 | "exactly" Landsat 9's inclination | The inclination NASA lists | A computed 98.21° against a listed 98.2° |
| Units 1, 2, 4 | Kepler's laws, constant h and phasing stated without conditions | Conditions added | They hold for two bodies with no other forces |
| Unit 9, gravity assist | "for free" | "with almost no propellant" | Aiming and correction burns still cost a little |
| Unit 10, debris | "almost seven times faster than a bullet" and a close copy of NASA's sentence | Reworded; the bullet comparison is dropped | Paraphrase; bullets differ widely in speed |

## 2. Every checked value (490 rows)

| File / Section | Item Checked | Published Value | Recalculated Value | Status (Pass / Fail) | Fix Required |
|---|---|---|---|---|---|
| Orbital_Mechanics.html / Unit 1 | Example 1.1 | = 6778 | 6778 | Pass | None |
| Orbital_Mechanics.html / Unit 1 | Example 1.1 | = 7669 | 7668.63 | Pass | None |
| Orbital_Mechanics.html / Unit 1 | Example 1.1 | = 5553 | 5553.46 | Pass | None |
| Orbital_Mechanics.html / Unit 1 | Example 1.1 | v = 7.67 | 7.66863 | Pass | None |
| Orbital_Mechanics.html / Unit 1 | Example 1.1 | T = 92.6 | 92.5576 | Pass | None |
| Orbital_Mechanics.html / Unit 1 | Example 1.2 | v_esc = 10.85 | 10.8451 | Pass | None |
| Orbital_Mechanics.html / Unit 1 | Example 1.2 | = 10.85 | 10.8451 | Pass | None |
| Orbital_Mechanics.html / Unit 1 | Example 1.3 | r = 42,164 | 42164.2 | Pass | None |
| Orbital_Mechanics.html / Unit 1 | Example 1.3 | altitude 35,786 | 35786.2 | Pass | None |
| Orbital_Mechanics.html / Unit 1 | Example 1.3 | (22,236 | 22236.5 | Pass | None |
| Orbital_Mechanics.html / Unit 1 | Example 1.3 | v = 3.07 | 3.07466 | Pass | None |
| Orbital_Mechanics.html / Unit 2 | Example 2.1 | a = 24,471 | 24471 | Pass | None |
| Orbital_Mechanics.html / Unit 2 | Example 2.1 | e = 0.723 | 0.723019 | Pass | None |
| Orbital_Mechanics.html / Unit 2 | Example 2.2 | ε = −8.14 | -8.14431 | Pass | None |
| Orbital_Mechanics.html / Unit 2 | Example 2.3 | v_p = 10.07 | 10.0661 | Pass | None |
| Orbital_Mechanics.html / Unit 2 | Example 2.3 | v_a = 1.62 | 1.61816 | Pass | None |
| Orbital_Mechanics.html / Unit 2 | Example 2.4 | r = 11,680 | 11680 | Pass | None |
| Orbital_Mechanics.html / Unit 3 | Example 3.1 | = 1.271 | 1.2708 | Pass | None |
| Orbital_Mechanics.html / Unit 3 | Example 3.1 | M = 1.271 | 1.2708 | Pass | None |
| Orbital_Mechanics.html / Unit 3 | Example 3.2 | E = 1.288 | 1.28809 | Pass | None |
| Orbital_Mechanics.html / Unit 3 | Example 3.3 | ν = 1.594 | 1.59377 | Pass | None |
| Orbital_Mechanics.html / Unit 3 | Example 3.3 | (91.3 | 91.3161 | Pass | None |
| Orbital_Mechanics.html / Unit 3 | Example 3.3 | tan(0.644 | 0.644046 | Pass | None |
| Orbital_Mechanics.html / Unit 3 | Example 3.4 | E = 1.214 | 1.21402 | Pass | None |
| Orbital_Mechanics.html / Unit 3 | Example 3.4 | = 0.537 | 0.536549 | Pass | None |
| Orbital_Mechanics.html / Unit 3 | Example 3.4 | = 1.649 × 10⁻⁴ | 0.000164927 | Pass | None |
| Orbital_Mechanics.html / Unit 3 | Example 3.4 | = 3253 | 3253.25 | Pass | None |
| Orbital_Mechanics.html / Unit 3 | Example 3.4 | t = 54.2 | 54.2209 | Pass | None |
| Orbital_Mechanics.html / Unit 4 | Example 4.1 | = 2397.5 | 2397.51 | Pass | None |
| Orbital_Mechanics.html / Unit 4 | Example 4.1 | = 1456.5 | 1456.5 | Pass | None |
| Orbital_Mechanics.html / Unit 4 | Example 4.1 | Δv = 3.85 | 3.85401 | Pass | None |
| Orbital_Mechanics.html / Unit 4 | Example 4.1 | Δv₁ = 10,066.1 | 10066.1 | Pass | None |
| Orbital_Mechanics.html / Unit 4 | Example 4.1 | − 7668.6 | 7668.63 | Pass | None |
| Orbital_Mechanics.html / Unit 4 | Example 4.1 | Δv₂ = 3074.7 | 3074.66 | Pass | None |
| Orbital_Mechanics.html / Unit 4 | Example 4.1 | − 1618.2 | 1618.16 | Pass | None |
| Orbital_Mechanics.html / Unit 4 | Example 4.2 | = 19,049 | 19048.5 | Pass | None |
| Orbital_Mechanics.html / Unit 4 | Example 4.2 | t = 5.29 | 5.29125 | Pass | None |
| Orbital_Mechanics.html / Unit 4 | Example 4.3 | Δv = 139 | 138.663 | Pass | None |
| Orbital_Mechanics.html / Unit 4 | Example 4.4 | period 5553.5 | 5553.5 | Pass | None |
| Orbital_Mechanics.html / Unit 4 | Example 4.4 | period 5553.5 | 5553.46 | Pass | None |
| Orbital_Mechanics.html / Unit 4 | Example 4.4 | = 5415 | 5414.62 | Pass | None |
| Orbital_Mechanics.html / Unit 4 | Example 4.4 | = 6665 | 6664.56 | Pass | None |
| Orbital_Mechanics.html / Unit 4 | Example 4.4 | altitude is 173 | 173.115 | Pass | None |
| Orbital_Mechanics.html / Unit 4 | Example 4.4 | A 173 | 173.115 | Pass | None |
| Orbital_Mechanics.html / Unit 4 | Example 4.4 | = 0.066 | 0.065547 | Pass | None |
| Orbital_Mechanics.html / Unit 4 | Example 4.4 | − 7.603 | 7.60308 | Pass | None |
| Orbital_Mechanics.html / Unit 4 | Example 4.4 | About 131 | 131.094 | Pass | None |
| Orbital_Mechanics.html / Unit 5 | Example 5.1 | Δv = 1.51 | 1.51384 | Pass | None |
| Orbital_Mechanics.html / Unit 5 | Example 5.2 | Δv = 1.82 | 1.82447 | Pass | None |
| Orbital_Mechanics.html / Unit 5 | Example 5.2 | saving 1.15 | 1.14637 | Pass | None |
| Orbital_Mechanics.html / Unit 5 | Example 5.2 | (1.51 | 1.51384 | Pass | None |
| Orbital_Mechanics.html / Unit 5 | Example 5.2 | 1.46) | 1.457 | Pass | None |
| Orbital_Mechanics.html / Unit 5 | Example 5.3 | Δv = 1.34 | 1.33673 | Pass | None |
| Orbital_Mechanics.html / Unit 5 | Example 5.4 | = 0.707 | 0.7068 | Pass | None |
| Orbital_Mechanics.html / Unit 5 | Example 5.4 | β = 45.0 | 44.9751 | Pass | None |
| Orbital_Mechanics.html / Unit 5 | Example 5.4 | solution, 135.0 | 135.025 | Pass | None |
| Orbital_Mechanics.html / Unit 6 | Example 6.1 | = 4078 | 4078.47 | Pass | None |
| Orbital_Mechanics.html / Unit 6 | Example 6.1 | Δv = 4.08 | 4.07847 | Pass | None |
| Orbital_Mechanics.html / Unit 6 | Example 6.2 | 15.5, so | 15.4663 | Pass | None |
| Orbital_Mechanics.html / Unit 6 | Example 6.2 | = 0.935 | 0.935343 | Pass | None |
| Orbital_Mechanics.html / Unit 6 | Example 6.2 | so 93.5 | 93.5343 | Pass | None |
| Orbital_Mechanics.html / Unit 6 | Example 6.3 | = 6464 | 6464.22 | Pass | None |
| Orbital_Mechanics.html / Unit 6 | Example 6.3 | Δv = 6.46 | 6.46422 | Pass | None |
| Orbital_Mechanics.html / Unit 6 | Example 6.4 | = 0.75 | 0.75 | Pass | None |
| Orbital_Mechanics.html / Unit 6 | Example 6.4 | = 4.981 | 4.981 | Pass | None |
| Orbital_Mechanics.html / Unit 6 | Example 6.4 | = 5.23 | 5.23005 | Pass | None |
| Orbital_Mechanics.html / Unit 6 | Example 6.4 | 5.23 | 5.23005 | Pass | None |
| Orbital_Mechanics.html / Unit 7 | Example 7.1 | i = 98.2 | 98.2084 | Pass | None |
| Orbital_Mechanics.html / Unit 7 | Example 7.1 | r = 7083 | 7083 | Pass | None |
| Orbital_Mechanics.html / Unit 7 | Example 7.1 | rate 0.9856 | 0.985647 | Pass | None |
| Orbital_Mechanics.html / Unit 7 | Example 7.1 | = 1.991 × 10⁻⁷ | 1.99106e-07 | Pass | None |
| Orbital_Mechanics.html / Unit 7 | Example 7.2 | +0.985 | 0.984647 | Pass | None |
| Orbital_Mechanics.html / Unit 7 | Example 7.2 | the 0.9856 | 0.985647 | Pass | None |
| Orbital_Mechanics.html / Unit 7 | Example 7.3 | −5.00 | -5.00234 | Pass | None |
| Orbital_Mechanics.html / Unit 7 | Example 7.4 | n = 1.131 × 10⁻³ | 0.0011314 | Pass | None |
| Orbital_Mechanics.html / Unit 7 | Example 7.4 | = 1.13 | 1.13165 | Pass | None |
| Orbital_Mechanics.html / Unit 7 | Example 7.4 | About 1.1 | 1.13165 | Pass | None |
| Orbital_Mechanics.html / Unit 8 | Example 8.1 | Δλ = 24.8 | 24.7852 | Pass | None |
| Orbital_Mechanics.html / Unit 8 | Example 8.1 | = 24.8 | 24.7852 | Pass | None |
| Orbital_Mechanics.html / Unit 8 | Example 8.1 | about 2760 | 2760 | Pass | None |
| Orbital_Mechanics.html / Unit 8 | Example 8.2 | About 233 | 233.022 | Pass | None |
| Orbital_Mechanics.html / Unit 8 | Example 8.2 | × 14.564 | 14.5639 | Pass | None |
| Orbital_Mechanics.html / Unit 8 | Example 8.3 | 8 days | 8 | Pass | None |
| Orbital_Mechanics.html / Unit 8 | Example 8.4 | = 0.424 | 0.424367 | Pass | None |
| Orbital_Mechanics.html / Unit 8 | Example 8.4 | 42 | 42.4367 | Pass | None |
| Orbital_Mechanics.html / Unit 9 | Example 9.1 | = 1.262 | 1.262 | Pass | None |
| Orbital_Mechanics.html / Unit 9 | Example 9.1 | = 1.888 × 10¹¹ | 1.88795e+11 | Pass | None |
| Orbital_Mechanics.html / Unit 9 | Example 9.1 | t = 259 | 258.933 | Pass | None |
| Orbital_Mechanics.html / Unit 9 | Example 9.2 | v∞ = 2.95 | 2.9459 | Pass | None |
| Orbital_Mechanics.html / Unit 9 | Example 9.2 | C₃ = 8.68 | 8.6783 | Pass | None |
| Orbital_Mechanics.html / Unit 9 | Example 9.2 | = 29.78 | 29.7831 | Pass | None |
| Orbital_Mechanics.html / Unit 9 | Example 9.3 | Δv = 3.57 | 3.56943 | Pass | None |
| Orbital_Mechanics.html / Unit 9 | Example 9.4 | = 24.13 | 24.1255 | Pass | None |
| Orbital_Mechanics.html / Unit 9 | Example 9.4 | = 21.48 | 21.4757 | Pass | None |
| Orbital_Mechanics.html / Unit 9 | Example 9.4 | = 2.65 | 2.64984 | Pass | None |
| Orbital_Mechanics.html / Unit 9 | Example 9.4 | v∞ = 2.65 | 2.64984 | Pass | None |
| Orbital_Mechanics.html / Unit 10 | Example 10.1 | 8.05 | 8.04672 | Pass | None |
| Orbital_Mechanics.html / Unit 10 | Example 10.2 | E = 50 | 50 | Pass | None |
| Orbital_Mechanics.html / Unit 10 | Example 10.3 | = 0.0448 | 0.0447552 | Pass | None |
| Orbital_Mechanics.html / Unit 10 | Example 10.3 | 4.48 | 4.47552 | Pass | None |
| Orbital_Mechanics.html / Unit 10 | Example 10.3 | = 26.3 | 26.3014 | Pass | None |
| Orbital_Mechanics.html / Unit 10 | Example 10.3 | 26.3 times | 26.3014 | Pass | None |
| Orbital_Mechanics.html / Unit 10 | Example 10.4 | about 5.44 | 5.44491 | Pass | None |
| Orbital_Mechanics.html / Unit 10 | Example 10.4 | about 5.44 | 5.43527 | Pass | None |
| Orbital_Mechanics.html / Unit 10 | Example 10.4 | About 10.9 | 10.8802 | Pass | None |
| Orbital_Mechanics.html / Unit 1 | Practice 1.1 | 98.9 | 98.8748 | Pass | None |
| Orbital_Mechanics.html / Unit 1 | Practice 1.2 | 7.50 | 7.50171 | Pass | None |
| Orbital_Mechanics.html / Unit 1 | Practice 1.3 | = 14.56 | 14.5639 | Pass | None |
| Orbital_Mechanics.html / Unit 1 | Practice 1.4 | 17,157 | 17157.3 | Pass | None |
| Orbital_Mechanics.html / Unit 2 | Practice 2.1 | = 6.82 × 10¹⁰ | 6.82283e+10 | Pass | None |
| Orbital_Mechanics.html / Unit 2 | Practice 2.1 | × 10,066 | 10066.1 | Pass | None |
| Orbital_Mechanics.html / Unit 2 | Practice 2.2 | 0 | 0 | Pass | None |
| Orbital_Mechanics.html / Unit 2 | Practice 2.4 | = 10.58 | 10.5825 | Pass | None |
| Orbital_Mechanics.html / Unit 3 | Practice 3.1 | 5.29 | 5.29 | Pass | None |
| Orbital_Mechanics.html / Unit 3 | Practice 3.4 | = 15.56 | 15.5579 | Pass | None |
| Orbital_Mechanics.html / Unit 4 | Practice 4.1 | first, 2.40 | 2.39751 | Pass | None |
| Orbital_Mechanics.html / Unit 4 | Practice 4.2 | 11.9 | 11.94 | Pass | None |
| Orbital_Mechanics.html / Unit 5 | Practice 5.1 | = 4.22 | 4.22198 | Pass | None |
| Orbital_Mechanics.html / Unit 5 | Practice 5.3 | = 1 | 1 | Pass | None |
| Orbital_Mechanics.html / Unit 6 | Practice 6.1 | 294 | 294.2 | Pass | None |
| Orbital_Mechanics.html / Unit 6 | Practice 6.2 | 4.41 | 4.41299 | Pass | None |
| Orbital_Mechanics.html / Unit 6 | Practice 6.3 | = 2.04 | 2.03924 | Pass | None |
| Orbital_Mechanics.html / Unit 7 | Practice 7.1 | > 90 | 90 | Pass | None |
| Orbital_Mechanics.html / Unit 7 | Practice 7.2 | = 0 | 6.12323e-17 | Pass | None |
| Orbital_Mechanics.html / Unit 8 | Practice 8.1 | = 216.6 | 216.622 | Pass | None |
| Orbital_Mechanics.html / Unit 8 | Practice 8.1 | about 217 | 217 | Pass | None |
| Orbital_Mechanics.html / Unit 8 | Practice 8.4 | 5.33 | 5.33333 | Pass | None |
| Orbital_Mechanics.html / Unit 9 | Practice 9.1 | = 1.88 | 1.88138 | Pass | None |
| Orbital_Mechanics.html / Unit 9 | Practice 9.2 | = 2.13 | 2.13458 | Pass | None |
| Orbital_Mechanics.html / Unit 10 | Practice 10.1 | 139 | 138.663 | Pass | None |
| Orbital_Mechanics.html / Unit 10 | Practice 10.2 | 5 years | 5 | Pass | None |
| Orbital_Mechanics.html / Unit 1 | Try it 1.1 | = 7585 | 7585.16 | Pass | None |
| Orbital_Mechanics.html / Unit 1 | Try it 1.1 | = 5739 | 5738.83 | Pass | None |
| Orbital_Mechanics.html / Unit 1 | Try it 1.1 | v = 7.59 | 7.58516 | Pass | None |
| Orbital_Mechanics.html / Unit 1 | Try it 1.1 | T = 95.6 | 95.6471 | Pass | None |
| Orbital_Mechanics.html / Unit 1 | Try it 1.2 | = 43,082 | 43082.1 | Pass | None |
| Orbital_Mechanics.html / Unit 1 | Try it 1.2 | = 26,562 | 26561.8 | Pass | None |
| Orbital_Mechanics.html / Unit 1 | Try it 1.2 | = 20,184 | 20183.8 | Pass | None |
| Orbital_Mechanics.html / Unit 1 | Try it 1.2 | About 20,180 | 20180 | Pass | None |
| Orbital_Mechanics.html / Unit 1 | Try it 1.3 | = 2376 | 2376.21 | Pass | None |
| Orbital_Mechanics.html / Unit 1 | Try it 1.3 | 2.38 | 2.37621 | Pass | None |
| Orbital_Mechanics.html / Unit 1 | Try it 1.3 | the 11.2 | 11.18 | Pass | None |
| Orbital_Mechanics.html / Unit 1 | Try it 1.4 | = 27.53 | 27.5272 | Pass | None |
| Orbital_Mechanics.html / Unit 1 | Try it 1.4 | = 27.45 | 27.4521 | Pass | None |
| Orbital_Mechanics.html / Unit 1 | Try it 1.4 | About 27.5 | 27.4521 | Pass | None |
| Orbital_Mechanics.html / Unit 2 | Try it 2.1 | a = 7628 | 7628 | Pass | None |
| Orbital_Mechanics.html / Unit 2 | Try it 2.1 | e = 0.0983 | 0.098322 | Pass | None |
| Orbital_Mechanics.html / Unit 2 | Try it 2.2 | = 7978 | 7978.15 | Pass | None |
| Orbital_Mechanics.html / Unit 2 | Try it 2.2 | = 6550 | 6549.74 | Pass | None |
| Orbital_Mechanics.html / Unit 2 | Try it 2.2 | = 6630 | 6630.21 | Pass | None |
| Orbital_Mechanics.html / Unit 2 | Try it 2.2 | v_p = 7.98 | 7.97815 | Pass | None |
| Orbital_Mechanics.html / Unit 2 | Try it 2.2 | v_a = 6.55 | 6.54974 | Pass | None |
| Orbital_Mechanics.html / Unit 2 | Try it 2.2 | T = 110.5 | 110.503 | Pass | None |
| Orbital_Mechanics.html / Unit 2 | Try it 2.3 | = 7554 | 7554.26 | Pass | None |
| Orbital_Mechanics.html / Unit 2 | Try it 2.3 | 7554 km, or | 7554.26 | Pass | None |
| Orbital_Mechanics.html / Unit 2 | Try it 2.3 | of 1176 | 1176.26 | Pass | None |
| Orbital_Mechanics.html / Unit 2 | Try it 2.4 | = 7.32 | 7.31709 | Pass | None |
| Orbital_Mechanics.html / Unit 2 | Try it 2.4 | = 3.83 | 3.82547 | Pass | None |
| Orbital_Mechanics.html / Unit 2 | Try it 2.4 | with 3.83 | 3.82547 | Pass | None |
| Orbital_Mechanics.html / Unit 2 | Try it 2.4 | about 0.7 | 0.654917 | Pass | None |
| Orbital_Mechanics.html / Unit 2 | Try it 2.4 | of 10.85 | 10.8451 | Pass | None |
| Orbital_Mechanics.html / Unit 3 | Try it 3.1 | = 8.823 × 10⁻⁴ | 0.000882335 | Pass | None |
| Orbital_Mechanics.html / Unit 3 | Try it 3.1 | = 1.059 | 1.0588 | Pass | None |
| Orbital_Mechanics.html / Unit 3 | Try it 3.1 | or 60.7 | 60.6649 | Pass | None |
| Orbital_Mechanics.html / Unit 3 | Try it 3.1 | n = 8.82 × 10⁻⁴ | 0.000882335 | Pass | None |
| Orbital_Mechanics.html / Unit 3 | Try it 3.2 | E = 2.0870, and | 2.08697 | Pass | None |
| Orbital_Mechanics.html / Unit 3 | Try it 3.2 | E = 2.0870 rad | 2.08697 | Pass | None |
| Orbital_Mechanics.html / Unit 3 | Try it 3.2 | = 2.0873 | 2.0873 | Pass | None |
| Orbital_Mechanics.html / Unit 3 | Try it 3.3 | ν = 2.172 rad. | 2.172 | Pass | None |
| Orbital_Mechanics.html / Unit 3 | Try it 3.3 | or 124.4 | 124.447 | Pass | None |
| Orbital_Mechanics.html / Unit 3 | Try it 3.3 | = 1.899 | 1.89854 | Pass | None |
| Orbital_Mechanics.html / Unit 3 | Try it 3.4 | E = 1.266 | 1.2661 | Pass | None |
| Orbital_Mechanics.html / Unit 3 | Try it 3.4 | = 0.980 | 0.979922 | Pass | None |
| Orbital_Mechanics.html / Unit 3 | Try it 3.4 | = 6.313 × 10⁻⁴ | 0.000631348 | Pass | None |
| Orbital_Mechanics.html / Unit 3 | Try it 3.4 | t = 1552 | 1552.11 | Pass | None |
| Orbital_Mechanics.html / Unit 3 | Try it 3.4 | = 2488 | 2488 | Pass | None |
| Orbital_Mechanics.html / Unit 3 | Try it 3.4 | or 25.9 | 25.8685 | Pass | None |
| Orbital_Mechanics.html / Unit 3 | Try it 3.4 | is 9952 | 9952.02 | Pass | None |
| Orbital_Mechanics.html / Unit 4 | Try it 4.1 | 7726 | 7725.84 | Pass | None |
| Orbital_Mechanics.html / Unit 4 | Try it 4.1 | and 7558 | 7557.94 | Pass | None |
| Orbital_Mechanics.html / Unit 4 | Try it 4.1 | 7810 | 7810.24 | Pass | None |
| Orbital_Mechanics.html / Unit 4 | Try it 4.1 | and 7474 | 7474.46 | Pass | None |
| Orbital_Mechanics.html / Unit 4 | Try it 4.1 | = 84.4 | 84.401 | Pass | None |
| Orbital_Mechanics.html / Unit 4 | Try it 4.1 | = 83.5 | 83.4788 | Pass | None |
| Orbital_Mechanics.html / Unit 4 | Try it 4.1 | About 168 | 167.88 | Pass | None |
| Orbital_Mechanics.html / Unit 4 | Try it 4.2 | = 2808 | 2807.51 | Pass | None |
| Orbital_Mechanics.html / Unit 4 | Try it 4.2 | 46.8 | 46.7919 | Pass | None |
| Orbital_Mechanics.html / Unit 4 | Try it 4.3 | finish 2 | 2 | Pass | None |
| Orbital_Mechanics.html / Unit 4 | Try it 4.3 | = 5523 | 5522.61 | Pass | None |
| Orbital_Mechanics.html / Unit 4 | Try it 4.3 | a = 6753 | 6752.87 | Pass | None |
| Orbital_Mechanics.html / Unit 4 | Try it 4.3 | = 350 | 349.746 | Pass | None |
| Orbital_Mechanics.html / Unit 4 | Try it 4.3 | burn: 14.3 | 14.2805 | Pass | None |
| Orbital_Mechanics.html / Unit 4 | Try it 4.3 | About 28.6 | 28.5611 | Pass | None |
| Orbital_Mechanics.html / Unit 4 | Try it 4.3 | and 7.7 | 7.67029 | Pass | None |
| Orbital_Mechanics.html / Unit 4 | Try it 4.3 | period 5553.5 | 5553.5 | Pass | None |
| Orbital_Mechanics.html / Unit 4 | Try it 4.3 | period 5553.5 | 5553.46 | Pass | None |
| Orbital_Mechanics.html / Unit 4 | Try it 4.4 | ratio is 20 | 20 | Pass | None |
| Orbital_Mechanics.html / Unit 4 | Try it 4.4 | Hohmann: 2868.5 | 2868.49 | Pass | None |
| Orbital_Mechanics.html / Unit 4 | Try it 4.4 | + 1166.6 | 1166.62 | Pass | None |
| Orbital_Mechanics.html / Unit 4 | Try it 4.4 | = 4035.1 | 4035.11 | Pass | None |
| Orbital_Mechanics.html / Unit 4 | Try it 4.4 | in 27.5 h | 27.5429 | Pass | None |
| Orbital_Mechanics.html / Unit 4 | Try it 4.4 | Bi-elliptic: 2994.7 | 2994.73 | Pass | None |
| Orbital_Mechanics.html / Unit 4 | Try it 4.4 | + 710.7 | 710.671 | Pass | None |
| Orbital_Mechanics.html / Unit 4 | Try it 4.4 | + 261.0 | 261.034 | Pass | None |
| Orbital_Mechanics.html / Unit 4 | Try it 4.4 | = 3966.4 | 3966.43 | Pass | None |
| Orbital_Mechanics.html / Unit 4 | Try it 4.4 | in 208 | 208.155 | Pass | None |
| Orbital_Mechanics.html / Unit 4 | Try it 4.4 | saves 69 | 68.6747 | Pass | None |
| Orbital_Mechanics.html / Unit 5 | Try it 5.1 | = 0.393 | 0.392654 | Pass | None |
| Orbital_Mechanics.html / Unit 5 | Try it 5.1 | 393 m/s, more | 392.654 | Pass | None |
| Orbital_Mechanics.html / Unit 5 | Try it 5.2 | = 1.495 | 1.4947 | Pass | None |
| Orbital_Mechanics.html / Unit 5 | Try it 5.2 | = 1.47 | 1.47 | Pass | None |
| Orbital_Mechanics.html / Unit 5 | Try it 5.2 | 1.49 | 1.4947 | Pass | None |
| Orbital_Mechanics.html / Unit 5 | Try it 5.2 | about 25 | 24.6995 | Pass | None |
| Orbital_Mechanics.html / Unit 5 | Try it 5.2 | cost 375 | 374.838 | Pass | None |
| Orbital_Mechanics.html / Unit 5 | Try it 5.3 | = 0.569 | 0.568947 | Pass | None |
| Orbital_Mechanics.html / Unit 5 | Try it 5.3 | β = 34.7 | 34.6768 | Pass | None |
| Orbital_Mechanics.html / Unit 5 | Try it 5.3 | 34.7° from | 34.6768 | Pass | None |
| Orbital_Mechanics.html / Unit 5 | Try it 5.3 | is 145.3 | 145.323 | Pass | None |
| Orbital_Mechanics.html / Unit 5 | Try it 5.4 | = 2.42 | 2.42113 | Pass | None |
| Orbital_Mechanics.html / Unit 5 | Try it 5.4 | = 1.78 | 1.77522 | Pass | None |
| Orbital_Mechanics.html / Unit 5 | Try it 5.4 | = 4.20 | 4.19635 | Pass | None |
| Orbital_Mechanics.html / Unit 5 | Try it 5.4 | 4.20 | 4.19635 | Pass | None |
| Orbital_Mechanics.html / Unit 5 | Try it 5.4 | about 25 | 25 | Pass | None |
| Orbital_Mechanics.html / Unit 6 | Try it 6.1 | = 1.638 | 1.63789 | Pass | None |
| Orbital_Mechanics.html / Unit 6 | Try it 6.1 | = 1221 | 1221.08 | Pass | None |
| Orbital_Mechanics.html / Unit 6 | Try it 6.1 | = 779 | 778.92 | Pass | None |
| Orbital_Mechanics.html / Unit 6 | Try it 6.1 | About 779 | 778.92 | Pass | None |
| Orbital_Mechanics.html / Unit 6 | Try it 6.1 | or 39 | 38.946 | Pass | None |
| Orbital_Mechanics.html / Unit 6 | Try it 6.2 | = 291 | 291.347 | Pass | None |
| Orbital_Mechanics.html / Unit 6 | Try it 6.2 | 291 | 291.347 | Pass | None |
| Orbital_Mechanics.html / Unit 6 | Try it 6.2 | about 17.5 | 17.4808 | Pass | None |
| Orbital_Mechanics.html / Unit 6 | Try it 6.3 | = 26,000 kg | 26000 | Pass | None |
| Orbital_Mechanics.html / Unit 6 | Try it 6.3 | = 8000 | 8000 | Pass | None |
| Orbital_Mechanics.html / Unit 6 | Try it 6.3 | = 3468 | 3467.6 | Pass | None |
| Orbital_Mechanics.html / Unit 6 | Try it 6.3 | payload: 6000 | 6000 | Pass | None |
| Orbital_Mechanics.html / Unit 6 | Try it 6.3 | then 1500 | 1500 | Pass | None |
| Orbital_Mechanics.html / Unit 6 | Try it 6.3 | = 4622 | 4622.27 | Pass | None |
| Orbital_Mechanics.html / Unit 6 | Try it 6.3 | 8.09 | 8.08986 | Pass | None |
| Orbital_Mechanics.html / Unit 6 | Try it 6.4 | = 1.0665 | 1.06655 | Pass | None |
| Orbital_Mechanics.html / Unit 6 | Try it 6.4 | = 46.8 | 46.797 | Pass | None |
| Orbital_Mechanics.html / Unit 6 | Try it 6.4 | About 47 | 46.797 | Pass | None |
| Orbital_Mechanics.html / Unit 6 | Try it 6.4 | or 6 | 6.23959 | Pass | None |
| Orbital_Mechanics.html / Unit 7 | Try it 7.1 | = 1.083 × 10⁻³ | 0.00108311 | Pass | None |
| Orbital_Mechanics.html / Unit 7 | Try it 7.1 | = 1.469 × 10⁻⁶ | 1.4694e-06 | Pass | None |
| Orbital_Mechanics.html / Unit 7 | Try it 7.1 | = −0.1355 | -0.135502 | Pass | None |
| Orbital_Mechanics.html / Unit 7 | Try it 7.1 | i = 97.8 | 97.7877 | Pass | None |
| Orbital_Mechanics.html / Unit 7 | Try it 7.2 | = 1.095 × 10⁻³ | 0.00109486 | Pass | None |
| Orbital_Mechanics.html / Unit 7 | Try it 7.2 | = −9.07 × 10⁻⁷ | -9.06844e-07 | Pass | None |
| Orbital_Mechanics.html / Unit 7 | Try it 7.2 | day: −4.49 | -4.4892 | Pass | None |
| Orbital_Mechanics.html / Unit 7 | Try it 7.2 | 4.49 | 4.4892 | Pass | None |
| Orbital_Mechanics.html / Unit 7 | Try it 7.3 | = 80.2 | 80.1925 | Pass | None |
| Orbital_Mechanics.html / Unit 7 | Try it 7.3 | About 80 | 80.1925 | Pass | None |
| Orbital_Mechanics.html / Unit 7 | Try it 7.4 | = 5553.5 | 5553.46 | Pass | None |
| Orbital_Mechanics.html / Unit 7 | Try it 7.4 | = 5541.2 | 5541.17 | Pass | None |
| Orbital_Mechanics.html / Unit 7 | Try it 7.4 | gets 12.3 | 12.2855 | Pass | None |
| Orbital_Mechanics.html / Unit 8 | Try it 8.1 | period 5739 | 5738.83 | Pass | None |
| Orbital_Mechanics.html / Unit 8 | Try it 8.1 | = 23.98 | 23.978 | Pass | None |
| Orbital_Mechanics.html / Unit 8 | Try it 8.1 | = 2669 | 2669.21 | Pass | None |
| Orbital_Mechanics.html / Unit 8 | Try it 8.1 | 24.0 | 23.978 | Pass | None |
| Orbital_Mechanics.html / Unit 8 | Try it 8.1 | about 2670 | 2670 | Pass | None |
| Orbital_Mechanics.html / Unit 8 | Try it 8.2 | = 6154.6 | 6154.58 | Pass | None |
| Orbital_Mechanics.html / Unit 8 | Try it 8.2 | = 7259 | 7258.69 | Pass | None |
| Orbital_Mechanics.html / Unit 8 | Try it 8.2 | = 881 | 880.687 | Pass | None |
| Orbital_Mechanics.html / Unit 8 | Try it 8.2 | About 881 | 880.687 | Pass | None |
| Orbital_Mechanics.html / Unit 8 | Try it 8.3 | = 138.2 | 138.19 | Pass | None |
| Orbital_Mechanics.html / Unit 8 | Try it 8.3 | = 216.6 | 216.622 | Pass | None |
| Orbital_Mechanics.html / Unit 8 | Try it 8.3 | 139 | 139 | Pass | None |
| Orbital_Mechanics.html / Unit 8 | Try it 8.3 | against 217 | 217 | Pass | None |
| Orbital_Mechanics.html / Unit 8 | Try it 8.4 | = 0.0498 | 0.049767 | Pass | None |
| Orbital_Mechanics.html / Unit 8 | Try it 8.4 | About 5 | 4.9767 | Pass | None |
| Orbital_Mechanics.html / Unit 9 | Try it 9.1 | a = 0.8615 | 0.8615 | Pass | None |
| Orbital_Mechanics.html / Unit 9 | Try it 9.1 | speed: 29.78 | 29.7831 | Pass | None |
| Orbital_Mechanics.html / Unit 9 | Try it 9.1 | AU: 27.28 | 27.2842 | Pass | None |
| Orbital_Mechanics.html / Unit 9 | Try it 9.1 | v∞ = 2.50 | 2.49889 | Pass | None |
| Orbital_Mechanics.html / Unit 9 | Try it 9.2 | = 11,208.3 | 11208.3 | Pass | None |
| Orbital_Mechanics.html / Unit 9 | Try it 9.2 | = 7725.8 | 7725.84 | Pass | None |
| Orbital_Mechanics.html / Unit 9 | Try it 9.2 | = 3482.5 | 3482.51 | Pass | None |
| Orbital_Mechanics.html / Unit 9 | Try it 9.2 | 3.48 | 3.48251 | Pass | None |
| Orbital_Mechanics.html / Unit 9 | Try it 9.2 | take 3.20 | 3.20015 | Pass | None |
| Orbital_Mechanics.html / Unit 9 | Try it 9.2 | only 0.28 | 0.282367 | Pass | None |
| Orbital_Mechanics.html / Unit 9 | Try it 9.3 | = 1.597 | 1.5974 | Pass | None |
| Orbital_Mechanics.html / Unit 9 | Try it 9.3 | every 1.60 | 1.5974 | Pass | None |
| Orbital_Mechanics.html / Unit 9 | Try it 9.3 | or 19 | 19.1688 | Pass | None |
| Orbital_Mechanics.html / Unit 9 | Try it 9.4 | = 0.00618 | 0.00618048 | Pass | None |
| Orbital_Mechanics.html / Unit 9 | Try it 9.4 | = 9.25 × 10⁵ | 924600 | Pass | None |
| Orbital_Mechanics.html / Unit 9 | Try it 9.4 | About 925,000 | 925000 | Pass | None |
| Orbital_Mechanics.html / Unit 10 | Try it 10.1 | = 2.81 × 10⁷ | 2.8125e+07 | Pass | None |
| Orbital_Mechanics.html / Unit 10 | Try it 10.1 | 28.1 | 28.125 | Pass | None |
| Orbital_Mechanics.html / Unit 10 | Try it 10.1 | = 6.7 | 6.72204 | Pass | None |
| Orbital_Mechanics.html / Unit 10 | Try it 10.1 | of 6.7 | 6.72204 | Pass | None |
| Orbital_Mechanics.html / Unit 10 | Try it 10.2 | Δv = 7585.16 | 7585.16 | Pass | None |
| Orbital_Mechanics.html / Unit 10 | Try it 10.2 | − 7486.23 | 7486.23 | Pass | None |
| Orbital_Mechanics.html / Unit 10 | Try it 10.2 | = 98.93 | 98.9276 | Pass | None |
| Orbital_Mechanics.html / Unit 10 | Try it 10.2 | About 99 | 98.9276 | Pass | None |
| Orbital_Mechanics.html / Unit 10 | Try it 10.3 | = 0.174 | 0.174289 | Pass | None |
| Orbital_Mechanics.html / Unit 10 | Try it 10.3 | = 0.0026 | 0.00260011 | Pass | None |
| Orbital_Mechanics.html / Unit 10 | Try it 10.3 | About 2.6 | 2.60011 | Pass | None |
| Orbital_Mechanics.html / Unit 10 | Try it 10.4 | = 43,200 | 43200 | Pass | None |
| Orbital_Mechanics.html / Unit 10 | Try it 10.4 | = 1296 | 1296 | Pass | None |
| Orbital_Mechanics.html / Unit 10 | Try it 10.4 | About 1.3 | 1.296 | Pass | None |
| Orbital_Mechanics.html / Midterm | Exam 1.1 | = 7350 | 7350.2 | Pass | None |
| Orbital_Mechanics.html / Midterm | Exam 1.1 | 7.35 | 7.3502 | Pass | None |
| Orbital_Mechanics.html / Midterm | Exam 1.2 | 105.1 | 105.116 | Pass | None |
| Orbital_Mechanics.html / Midterm | Exam 1.3 | 0.333 | 0.333333 | Pass | None |
| Orbital_Mechanics.html / Midterm | Exam 1.4 | 8.71 | 8.71343 | Pass | None |
| Orbital_Mechanics.html / Midterm | Exam 1.5 | 0.654 | 0.654291 | Pass | None |
| Orbital_Mechanics.html / Final | Exam 2.1 | = 5051 | 5050.62 | Pass | None |
| Orbital_Mechanics.html / Final | Exam 2.1 | 5.05 | 5.05062 | Pass | None |
| Orbital_Mechanics.html / Final | Exam 2.2 | +0.987 | 0.987199 | Pass | None |
| Orbital_Mechanics.html / Final | Exam 2.3 | 25.1 | 25.0684 | Pass | None |
| Orbital_Mechanics.html / Final | Exam 2.4 | a = 0.8615 | 0.8615 | Pass | None |
| Orbital_Mechanics.html / Final | Exam 2.4 | 146 | 146.043 | Pass | None |
| Orbital_Mechanics.html / Final | Exam 2.5 | 320 | 320 | Pass | None |
| Orbital_Mechanics.html / Final | Exam 2.6 | 1.092 | 1.092 | Pass | None |
| Orbital_Mechanics.html / Unit 1 | How this helps save the planet | orbit 22,236 | 22236 | Pass | None |
| Orbital_Mechanics.html / Unit 1 | How this helps save the planet | 22,236 | 22236.5 | Pass | None |
| Orbital_Mechanics.html / Unit 2 | How this helps save the planet | of 99 | 98.8748 | Pass | None |
| Orbital_Mechanics.html / Unit 4 | How this helps save the planet | about 139 | 138.663 | Pass | None |
| Orbital_Mechanics.html / Unit 7 | How this helps save the planet | and 98.2 | 98.2084 | Pass | None |
| Orbital_Mechanics.html / Unit 9 | How this helps save the planet | than 25 | 25 | Pass | None |
| Orbital_Mechanics.html / Unit 8 | Key concepts | = 24.7 | 24.721 | Pass | None |
| Orbital_Mechanics.html / Unit 8 | Key concepts | most 42 | 42.4367 | Pass | None |
| Orbital_Mechanics.html / Unit 9 | Key concepts | to 1.524 | 1.524 | Pass | None |
| Orbital_Mechanics.html / Unit 9 | Key concepts | about 2.1 | 2.13458 | Pass | None |
| Orbital_Mechanics.html / Unit 10 | Key concepts | carries 50 | 50 | Pass | None |
| Orbital_Mechanics.html / Unit 7 | Key concepts | about 0.9856 | 0.985647 | Pass | None |
| Orbital_Mechanics.html / Lab A | Lab A | = 7502 | 7501.71 | Pass | None |
| Orbital_Mechanics.html / Lab A | Lab A | = 23.93 | 23.9345 | Pass | None |
| Orbital_Mechanics.html / Lab B | Lab B | = 1.881 | 1.88138 | Pass | None |
| Orbital_Mechanics.html / Lab B | Lab B | = 11.87 | 11.8681 | Pass | None |
| Orbital_Mechanics.html / Lab C | Lab C | = 2397.5 | 2397.51 | Pass | None |
| Orbital_Mechanics.html / Lab C | Lab C | = 2.398 | 2.39751 | Pass | None |
| Orbital_Mechanics.html / Lab C | Lab C | = 2.98 | 2.97711 | Pass | None |
| Orbital_Mechanics.html / Lab D | Lab D | = 6.12 | 6.11771 | Pass | None |
| Orbital_Mechanics.html / Lab D | Lab D | = 6.46 | 6.46422 | Pass | None |
| Orbital_Mechanics.html / Lab D | Lab D | (6.46 | 6.46422 | Pass | None |
| Orbital_Mechanics.html / Lab D | Lab D | (11 | 11.1111 | Pass | None |
| Orbital_Mechanics.html / Lab E | Lab E | = 1.059 × 10⁻³ | 0.00105911 | Pass | None |
| Orbital_Mechanics.html / Lab E | Lab E | = 98.21 | 98.2084 | Pass | None |
| Orbital_Mechanics.html / Lab F | Lab F | × 5932 | 5932.49 | Pass | None |
| Orbital_Mechanics.html / Lab F | Lab F | = 24.8 | 24.7844 | Pass | None |
| Orbital_Mechanics.html / Lab F | Lab F | = 233 | 233.024 | Pass | None |
| Orbital_Mechanics.html / Lab F | Lab F | spacing 24.7 | 24.721 | Pass | None |
| Orbital_Mechanics.html / Constants | Constants table | day 86,164.1 | 86164.1 | Pass | None |
| assets/courses/orbit/u1.en.json / Unit 1 | Quiz 1.2 | 1/2 of the old value | 0.5 | Pass | None |
| assets/courses/orbit/u1.en.json / Unit 1 | Quiz 1.3 | 8 | 8 | Pass | None |
| assets/courses/orbit/u1.en.json / Unit 1 | Quiz 1.8 | 7.07 km/s | 7.07107 | Pass | None |
| assets/courses/orbit/u1.en.json / Unit 1 | Quiz 1.12 | 35,786 km | 35786.2 | Pass | None |
| assets/courses/orbit/u1.en.json / Unit 1 | Quiz 1.13 | 35,785 | 35785.4 | Pass | None |
| assets/courses/orbit/u1.en.json / Unit 1 | Quiz 1.14 | 300 km circular | 300 | Pass | None |
| assets/courses/orbit/u1.en.json / Unit 1 | Quiz 1.19 | 14.6 | 14.5602 | Pass | None |
| assets/courses/orbit/u2.en.json / Unit 2 | Quiz 2.3 | 8000 km | 8000 | Pass | None |
| assets/courses/orbit/u2.en.json / Unit 2 | Quiz 2.4 | 0.125 | 0.125 | Pass | None |
| assets/courses/orbit/u2.en.json / Unit 2 | Quiz 2.7 | 4.5 km/s | 4.5 | Pass | None |
| assets/courses/orbit/u2.en.json / Unit 2 | Quiz 2.14 | above 90° | 90 | Pass | None |
| assets/courses/orbit/u2.en.json / Unit 2 | Quiz 2.15 | 1/2 | 0.5 | Pass | None |
| assets/courses/orbit/u2.en.json / Unit 2 | Quiz 2.16 | 0° | 0 | Pass | None |
| assets/courses/orbit/u2.en.json / Unit 2 | Quiz 2.20 | 222 km | 222 | Pass | None |
| assets/courses/orbit/u3.en.json / Unit 3 | Quiz 3.5 | 1.371 rad | 1.3708 | Pass | None |
| assets/courses/orbit/u3.en.json / Unit 3 | Quiz 3.8 | 1.05 × 10⁻³ rad/s | 0.0010472 | Pass | None |
| assets/courses/orbit/u3.en.json / Unit 3 | Quiz 3.15 | 0.354 | 0.353553 | Pass | None |
| assets/courses/orbit/u3.en.json / Unit 3 | Quiz 3.17 | 500 s | 500 | Pass | None |
| assets/courses/orbit/u3.en.json / Unit 3 | Quiz 3.19 | 32 minutes | 32 | Pass | None |
| assets/courses/orbit/u4.en.json / Unit 4 | Quiz 4.5 | 8000 km | 8000 | Pass | None |
| assets/courses/orbit/u4.en.json / Unit 4 | Quiz 4.9 | 3 | 3 | Pass | None |
| assets/courses/orbit/u4.en.json / Unit 4 | Quiz 4.10 | 11.9 | 11.94 | Pass | None |
| assets/courses/orbit/u4.en.json / Unit 4 | Quiz 4.12 | the first, 2.40 km/s | 2.39751 | Pass | None |
| assets/courses/orbit/u4.en.json / Unit 4 | Quiz 4.17 | 167.9 m/s | 167.9 | Pass | None |
| assets/courses/orbit/u5.en.json / Unit 5 | Quiz 5.1 | 8 km/s | 8 | Pass | None |
| assets/courses/orbit/u5.en.json / Unit 5 | Quiz 5.8 | 35° | 35 | Pass | None |
| assets/courses/orbit/u5.en.json / Unit 5 | Quiz 5.9 | 10° | 10 | Pass | None |
| assets/courses/orbit/u5.en.json / Unit 5 | Quiz 5.11 | 90° | 90 | Pass | None |
| assets/courses/orbit/u5.en.json / Unit 5 | Quiz 5.12 | 1.82 km/s | 1.82447 | Pass | None |
| assets/courses/orbit/u5.en.json / Unit 5 | Quiz 5.13 | 1.34 km/s | 1.33673 | Pass | None |
| assets/courses/orbit/u5.en.json / Unit 5 | Quiz 5.14 | 1/2 | 0.5 | Pass | None |
| assets/courses/orbit/u5.en.json / Unit 5 | Quiz 5.19 | 10 years | 10 | Pass | None |
| assets/courses/orbit/u5.en.json / Unit 5 | Quiz 5.20 | 8 days | 8 | Pass | None |
| assets/courses/orbit/u6.en.json / Unit 6 | Quiz 6.3 | 2.94 km/s | 2.94199 | Pass | None |
| assets/courses/orbit/u6.en.json / Unit 6 | Quiz 6.5 | 5 | 5 | Pass | None |
| assets/courses/orbit/u6.en.json / Unit 6 | Quiz 6.6 | 80% | 80 | Pass | None |
| assets/courses/orbit/u6.en.json / Unit 6 | Quiz 6.11 | 9.3–10 km/s | 9.3 | Pass | None |
| assets/courses/orbit/u6.en.json / Unit 6 | Quiz 6.12 | 600 kN | 600 | Pass | None |
| assets/courses/orbit/u6.en.json / Unit 6 | Quiz 6.13 | 8.1 km/s | 8.1 | Pass | None |
| assets/courses/orbit/u6.en.json / Unit 6 | Quiz 6.20 | 6.26 | 6.25833 | Pass | None |
| assets/courses/orbit/u7.en.json / Unit 7 | Quiz 7.4 | 0 | 0 | Pass | None |
| assets/courses/orbit/u7.en.json / Unit 7 | Quiz 7.18 | 55 m/s | 55 | Pass | None |
| assets/courses/orbit/u7.en.json / Unit 7 | Quiz 7.20 | 360/365.2422 | 0.985647 | Pass | None |
| assets/courses/orbit/u8.en.json / Unit 8 | Quiz 8.3 | 22.6° | 22.5616 | Pass | None |
| assets/courses/orbit/u8.en.json / Unit 8 | Quiz 8.4 | 51.6° | 51.6 | Pass | None |
| assets/courses/orbit/u8.en.json / Unit 8 | Quiz 8.5 | 81.8° | 81.8 | Pass | None |
| assets/courses/orbit/u8.en.json / Unit 8 | Quiz 8.7 | 16 days | 16 | Pass | None |
| assets/courses/orbit/u8.en.json / Unit 8 | Quiz 8.8 | 14.56 | 14.5625 | Pass | None |
| assets/courses/orbit/u8.en.json / Unit 8 | Quiz 8.9 | 4 days | 4 | Pass | None |
| assets/courses/orbit/u8.en.json / Unit 8 | Quiz 8.13 | 42% | 42.4367 | Pass | None |
| assets/courses/orbit/u8.en.json / Unit 8 | Quiz 8.18 | 24.7° | 24.721 | Pass | None |
| assets/courses/orbit/u8.en.json / Unit 8 | Quiz 8.19 | 740 | 740 | Pass | None |
| assets/courses/orbit/u9.en.json / Unit 9 | Quiz 9.4 | 9 km²/s² | 9 | Pass | None |
| assets/courses/orbit/u9.en.json / Unit 9 | Quiz 9.5 | 259 days | 258.933 | Pass | None |
| assets/courses/orbit/u9.en.json / Unit 9 | Quiz 9.6 | 2.1 years | 2.13458 | Pass | None |
| assets/courses/orbit/u9.en.json / Unit 9 | Quiz 9.7 | 2 years | 2 | Pass | None |
| assets/courses/orbit/u9.en.json / Unit 9 | Quiz 9.9 | 8.5 MJ | 8.5 | Pass | None |
| assets/courses/orbit/u9.en.json / Unit 9 | Quiz 9.13 | 1.88 years | 1.88138 | Pass | None |
| assets/courses/orbit/u9.en.json / Unit 9 | Quiz 9.19 | 73 seconds | 73 | Pass | None |
| assets/courses/orbit/u10.en.json / Unit 10 | Quiz 10.1 | 4 | 4 | Pass | None |
| assets/courses/orbit/u10.en.json / Unit 10 | Quiz 10.2 | 100 kJ | 100 | Pass | None |
| assets/courses/orbit/u10.en.json / Unit 10 | Quiz 10.8 | 5 years | 5 | Pass | None |
| assets/courses/orbit/u10.en.json / Unit 10 | Quiz 10.12 | 139 m/s | 138.663 | Pass | None |
| assets/courses/orbit/u10.en.json / Unit 10 | Quiz 10.13 | 4.5% | 4.47552 | Pass | None |
| assets/courses/orbit/u10.en.json / Unit 10 | Quiz 10.16 | 8.05 | 8.04672 | Pass | None |
| assets/courses/orbit/u10.en.json / Unit 10 | Quiz 10.18 | 1979 | 1979 | Pass | None |
| assets/courses/orbit/u10.en.json / Unit 10 | Quiz 10.19 | 2 times as large | 2 | Pass | None |
| assets/courses/orbit/u1.en.json / Unit 1 | Quiz 1.4 | about 89 | 88.5454 | Pass | None |
| assets/courses/orbit/u6.en.json / Unit 6 | Quiz 6.17 | about 465 | 465.091 | Pass | None |
| assets/courses/orbit/u7.en.json / Unit 7 | Quiz 7.19 | 10 | 10 | Pass | None |
| assets/courses/orbit/u8.en.json / Unit 8 | Quiz 8.12 | drifts 5 | 5 | Pass | None |
| assets/courses/orbit/u9.en.json / Unit 9 | Quiz 9.14 | at 24.1 | 24.1255 | Pass | None |
| assets/courses/orbit/u10.en.json / Unit 10 | Quiz 10.6 | about 11 | 10.8802 | Pass | None |
| assets/courses/orbit/u10.en.json / Unit 10 | Quiz 10.17 | about 15 | 15.0087 | Pass | None |
| assets/courses/orbit/u5.en.json / Unit 5 | Quiz 5.13 | = 1.34 | 1.33673 | Pass | None |
| assets/courses/orbit/u8.en.json / Unit 8 | Quiz 8.18 | the 24.8 | 24.7864 | Pass | None |
| assets/courses/orbit/u1.en.json / Unit 1 | Flashcard 1.11 | 7.67 | 7.66863 | Pass | None |
| assets/courses/orbit/u1.en.json / Unit 1 | Flashcard 1.12 | and 98.9 | 98.8748 | Pass | None |
| assets/courses/orbit/u1.en.json / Unit 1 | Flashcard 1.13 | 42,164 | 42164.2 | Pass | None |
| assets/courses/orbit/u1.en.json / Unit 1 | Flashcard 1.14 | or 22,236 | 22236.5 | Pass | None |
| assets/courses/orbit/u2.en.json / Unit 2 | Flashcard 2.19 | e = 0.723 | 0.72302 | Pass | None |
| assets/courses/orbit/u2.en.json / Unit 2 | Flashcard 2.20 | and 1.62 | 1.61816 | Pass | None |
| assets/courses/orbit/u3.en.json / Unit 3 | Flashcard 3.12 | 1.288 | 1.28809 | Pass | None |
| assets/courses/orbit/u3.en.json / Unit 3 | Flashcard 3.13 | or 91.3 | 91.3161 | Pass | None |
| assets/courses/orbit/u4.en.json / Unit 4 | Flashcard 4.6 | 3.85 | 3.85401 | Pass | None |
| assets/courses/orbit/u4.en.json / Unit 4 | Flashcard 4.7 | 5.29 | 5.29125 | Pass | None |
| assets/courses/orbit/u4.en.json / Unit 4 | Flashcard 4.16 | 139 | 138.663 | Pass | None |
| assets/courses/orbit/u5.en.json / Unit 5 | Flashcard 5.7 | 45.0 | 44.9751 | Pass | None |
| assets/courses/orbit/u5.en.json / Unit 5 | Flashcard 5.9 | 1.51 | 1.51384 | Pass | None |
| assets/courses/orbit/u5.en.json / Unit 5 | Flashcard 5.10 | 1.82 | 1.82407 | Pass | None |
| assets/courses/orbit/u5.en.json / Unit 5 | Flashcard 5.11 | or 4.20 | 4.19635 | Pass | None |
| assets/courses/orbit/u5.en.json / Unit 5 | Flashcard 5.14 | 1.34 | 1.33673 | Pass | None |
| assets/courses/orbit/u6.en.json / Unit 6 | Flashcard 6.8 | 4.08 | 4.07847 | Pass | None |
| assets/courses/orbit/u6.en.json / Unit 6 | Flashcard 6.9 | 15.5 | 15.4663 | Pass | None |
| assets/courses/orbit/u6.en.json / Unit 6 | Flashcard 6.15 | About 465 | 465.091 | Pass | None |
| assets/courses/orbit/u7.en.json / Unit 7 | Flashcard 7.6 | 97.4 | 97.4018 | Pass | None |
| assets/courses/orbit/u7.en.json / Unit 7 | Flashcard 7.7 | 98.2 | 98.2084 | Pass | None |
| assets/courses/orbit/u7.en.json / Unit 7 | Flashcard 7.8 | 98.6 | 98.6031 | Pass | None |
| assets/courses/orbit/u7.en.json / Unit 7 | Flashcard 7.9 | −5.00 | -5.00234 | Pass | None |
| assets/courses/orbit/u7.en.json / Unit 7 | Flashcard 7.5 | or 0.9856 | 0.985647 | Pass | None |
| assets/courses/orbit/u7.en.json / Unit 7 | Flashcard 7.14 | 63.4 | 63.4349 | Pass | None |
| assets/courses/orbit/u8.en.json / Unit 8 | Flashcard 8.2 | 24.8 | 24.7852 | Pass | None |
| assets/courses/orbit/u8.en.json / Unit 8 | Flashcard 8.12 | About 5 | 4.9767 | Pass | None |
| assets/courses/orbit/u8.en.json / Unit 8 | Flashcard 8.13 | most 42 | 42.4367 | Pass | None |
| assets/courses/orbit/u9.en.json / Unit 9 | Flashcard 9.11 | 259 | 258.933 | Pass | None |
| assets/courses/orbit/u9.en.json / Unit 9 | Flashcard 9.12 | 2.95 | 2.9459 | Pass | None |
| assets/courses/orbit/u9.en.json / Unit 9 | Flashcard 9.13 | 2.65 | 2.64984 | Pass | None |
| assets/courses/orbit/u9.en.json / Unit 9 | Flashcard 9.14 | About 2.13 | 2.13458 | Pass | None |
| assets/courses/orbit/u9.en.json / Unit 9 | Flashcard 9.15 | 146 | 146.043 | Pass | None |
| assets/courses/orbit/u9.en.json / Unit 9 | Flashcard 9.18 | 29.78 | 29.7831 | Pass | None |
| assets/courses/orbit/u9.en.json / Unit 9 | Flashcard 9.19 | 3.57 | 3.56943 | Pass | None |
| assets/courses/orbit/u9.en.json / Unit 9 | Flashcard 9.9 | about 925,000 | 925000 | Pass | None |
| assets/courses/orbit/u10.en.json / Unit 10 | Flashcard 10.3 | 50 | 50 | Pass | None |
| assets/courses/orbit/u10.en.json / Unit 10 | Flashcard 10.6 | about 11 | 10.8802 | Pass | None |
| assets/courses/orbit/u10.en.json / Unit 10 | Flashcard 10.14 | About 26 | 26.3014 | Pass | None |
| assets/courses/orbit/u10.en.json / Unit 10 | Flashcard 10.20 | 8.05 | 8.04672 | Pass | None |
| Orbital_Mechanics.html / Lab A | Data table, 9 cells | 400 km, 7.67, 92.6 min; 705 km, 7.50, 98.9 min; GEO (35,786 km), 3.07, 23.93 h | the same, cell by cell | Pass | None |
| Orbital_Mechanics.html / Lab B | Data table, 9 cells | Earth, 1.000, 1.000; Mars, 1.524, 1.881; Jupiter, 5.203, 11.87 | the same, cell by cell | Pass | None |
| Orbital_Mechanics.html / Lab C | Data table, 10 cells | 400 km → GEO, 2.398, 1.456, 3.854, 5.29; 400 km → 20,200 km, 2.012, 1.404, 3.416, 2.98 | the same, cell by cell | Pass | None |
| Orbital_Mechanics.html / Lab D | Data table, 6 cells | 2, 2.04; 4, 4.08; 8, 6.12 | the same, cell by cell | Pass | None |
| Orbital_Mechanics.html / Lab E | Data table, 6 cells | 500, 97.40; 705, 98.21; 800, 98.60 | the same, cell by cell | Pass | None |
| Orbital_Mechanics.html / Lab F | Data table, 8 cells | Period, 98.87 min; Shift per orbit, 24.8°; Shift at equator, 2760 km; Orbits in 16 days, 233 | the same, cell by cell | Pass | None |
| Orbital_Mechanics.html / second method | 400 km circle flown for one period: back at the start (x) | 6.778e+06 | 6.778e+06 | Pass | None |
| Orbital_Mechanics.html / second method | 705 km circle flown for a quarter period: height above the start line | 7.083e+06 | 7.083e+06 | Pass | None |
| Orbital_Mechanics.html / second method | 400 km to GEO flown from the first burn: radius reached | 4.21642e+07 | 4.21642e+07 | Pass | None |
| Orbital_Mechanics.html / second method | and the speed on arrival | 1618.16 | 1618.16 | Pass | None |
| Orbital_Mechanics.html / second method | 500 × 2000 km ellipse flown to apogee: radius | 8.378e+06 | 8.378e+06 | Pass | None |
| Orbital_Mechanics.html / second method | true anomaly for e = 0.3, M = 1: angle flown | 1.59377 | 1.59377 | Pass | None |
| Orbital_Mechanics.html / second method | Try it 3.4: angle flown in 1552 s, in degrees | 90 | 90 | Pass | None |
| Orbital_Mechanics.html / second method | Example 3.4: time to 120° by adding equal-angle slices, r²/h | 3253.25 | 3253.25 | Pass | None |
| Orbital_Mechanics.html / second method | 11.5 km/s probe flown for 28 hours: speed squared less escape speed squared at the far point | 3825.4 | 3825.47 | Pass | None |
| Orbital_Mechanics.html / second method | Earth to Mars flown on the Sun-centered ellipse: distance reached, AU | 1.524 | 1.524 | Pass | None |
| Orbital_Mechanics.html / second method | and Mars’s speed less the arrival speed | 2649.84 | 2649.84 | Pass | None |
| Orbital_Mechanics.html / second method | Earth to Venus: distance reached, AU | 0.723 | 0.723 | Pass | None |
| Orbital_Mechanics.html / second method | Hohmann total against the bi-elliptic with its high point at r₂ | 4035.2 | 4035.11 | Pass | None |
| Orbital_Mechanics.html / second method | node rate at 400 km, 51.6°: J₂ force averaged around the orbit, °/day | -5.00234 | -5.00234 | Pass | None |
| Orbital_Mechanics.html / second method | node rate at 705 km, 98.2°, the same way | 0.984647 | 0.984647 | Pass | None |
| Orbital_Mechanics.html / second method | rocket equation: 300 s and ratio 4 by burning 200,000 small slices | 4078.47 | 4078.47 | Pass | None |
| Orbital_Mechanics.html / second method | 28.5° at 3.075 km/s: chord of the velocity circle | 1.51384 | 1.51384 | Pass | None |
| Orbital_Mechanics.html / second method | combined 28.5° burn by the law of cosines | 1.82447 | 1.82447 | Pass | None |
| Orbital_Mechanics.html / second method | share of Earth seen from GEO: rings of the sphere added up | 0.424367 | 0.424367 | Pass | None |
| Orbital_Mechanics.html / second method | Earth–Mars synodic period by letting both angles run | 2.13458 | 2.13458 | Pass | None |
| Orbital_Mechanics.html / second method | 10 mm/s burn at 400 km, flown for 12 h: gap along the orbit, m | 1296 | 1330.77 | Pass | None |
| Orbital_Mechanics.html / second method | DART: speed change that shortens the period to 683 min, mm/s | 2.6 | 2.72237 | Pass | None |
| Orbital_Mechanics.html / second method | escape speed at 400 km: energy adds to zero | 5.88079e+07 | 5.88079e+07 | Pass | None |
| Orbital_Mechanics.html / second method | speed at ν = 90° has the same angular momentum: 6778 × 10.066 = 11,680 × sideways speed | 5842.15 | 5842.15 | Pass | None |
