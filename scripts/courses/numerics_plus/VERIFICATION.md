# Numerical Methods (MATH 340), English: verification

First-principles check by Claude, Dec 28 2026, under SCIENTIFIC_VERIFICATION_AGREEMENT.md. Made with `python3 scripts/courses/numerics_plus/checks.py --table`; the commit reviewed is the head of the pull request.

Result: 462 item-bound values, 164 printed steps, 78 formula slots, 47 lab cells, 2813 texts, 200 keys and 200 cards match the built page and banks; 28 second-route checks agree; 19 of 19 planted errors caught; 172 legacy checks pass

Not checked here: playing the ten films. Their IDs, titles and posters were confirmed by the film-posters workflow, run 52345992579. Lengths were read on YouTube; the exact upload days of eight films come from the review of #921.

## 1. Corrections to inherited content

| File / Section | Item Checked | Published Value (before) | Recalculated Value / Correction | Status (Pass / Fail) | Fix Required |
|---|---|---|---|---|---|
| Unit 1, Example 1.2 | √(10⁸ + 1) − √(10⁸) | 4.99999999875 × 10⁻⁵ | 4.9999999875 × 10⁻⁵ (one 9 too many). The old check allowed 0.6% and passed it | Fail, fixed | Done (English); translations later |
| Unit 1, Practice 1.2 | Which term is added | "Add the 0.1³/6 term", answer 1.71 × 10⁻⁴ | That answer belongs to 0.1²/2. The question now says "Add the next term, 0.1²/2". Found in the review of #921 | Fail, fixed | Done (English); translations later |
| Final exam 4 | Largest explicit heat step | 0.5 × 0.005²/2 × 10⁻⁵ | Brackets were missing: 0.5 × 0.005²/(2 × 10⁻⁵) = 0.625 s. Practice 10.1 had the same fault | Fail, fixed | Done |
| Unit 5 and Lab C | Mauna Loa monthly means | 426.07 ppm (September 2026), 424.37 ppm (September 2025) | The cited NOAA page now shows November: 429.18 ppm (2026) and 426.46 ppm (2025), read Dec 28 2026 | Fail, fixed | Done |
| Banner | Euler formula | "yₙ₊₁ = yₙ+hf(tₙ", cut off | yₙ₊₁ = yₙ + h f(tₙ, yₙ); four others rewritten so that they read correctly as plain text | Fail, fixed | Done |
| Unit 3, practice 2 | Elimination flops for n = 3 | "18" | 2n³/3 is the leading term for large n; factoring a 3 × 3 matrix takes 13 flops | Fail, fixed | Done |
| Unit 2, Example 2.3 | Newton for √2, third step | "already 6 correct digits" | 1.414216 against 1.414214: the error is 2.1 × 10⁻⁶ | Fail, fixed | Done |
| Unit 3, planet section | MODFLOW domains | "Each domain is a large sparse linear system" | Not on the USGS page. Reworded | Fail, fixed | Done |
| Unit 6, planet section | Central difference on 3-hourly data | "far more accurate" | True only when the field changes smoothly over the step. Condition added | Fail, fixed | Done |
| Unit 7, planet section | Monthly mean of hourly averages | Called the trapezoidal idea | Adding hourly averages is a composite sum with one value per hour | Fail, fixed | Done |
| Unit 8, planet section | 40,000 s for each 24-hour forecast | "of computer time" | NOAA's page does not say which time. The 2.16 ratio now says "read as elapsed time" | Fail, fixed | Done |
| Unit 9 | Stability and CFL limits | Stated without scope | r ≤ ½ is for one space dimension; cΔt/Δx ≤ 1 is for many explicit wave schemes; Crank–Nicolson can still oscillate | Fail, fixed | Done |
| Lab A, procedure | Epsilon test in a spreadsheet | "test whether 1 + value > 1" | Some spreadsheets round when they compare. A test that avoids this was added | Fail, fixed | Done |
| Units 2, 5, 8, 9 and 10 | Topics named in the unit summaries | Fixed-point iteration, Lagrange form, systems of ODEs, the 5-point stencil and parallel computing had no worked example | Examples 2.4, 5.4, 8.4, 9.4 and 10.4 added; Heun's method defined in Unit 8 | Fail, fixed | Done |

## 2. Every checked value (496 rows)

| File / Section | Item Checked | Published Value | Recalculated Value | Status (Pass / Fail) | Fix Required |
|---|---|---|---|---|---|
| Numerical_Methods.html / Unit 1 | Example 1.1 | = 0.001264 | 0.00126449 | Pass | None |
| Numerical_Methods.html / Unit 1 | Example 1.1 | = 4.02 × 10⁻⁴ | 0.000402499 | Pass | None |
| Numerical_Methods.html / Unit 1 | Example 1.1 | error = 4.02 × 10⁻⁴ | 0.000402499 | Pass | None |
| Numerical_Methods.html / Unit 1 | Example 1.2 | 5.0 × 10⁻⁵ | 5e-05 | Pass | None |
| Numerical_Methods.html / Unit 1 | Example 1.2 | 4.9999999875 × 10⁻⁵ | 5e-05 | Pass | None |
| Numerical_Methods.html / Unit 1 | Example 1.3 | = 0.005 | 0.005 | Pass | None |
| Numerical_Methods.html / Unit 1 | Example 1.3 | Error = 0.00517 | 0.00517092 | Pass | None |
| Numerical_Methods.html / Unit 2 | Example 2.1 | Midpoints 1.5 | 1.5 | Pass | None |
| Numerical_Methods.html / Unit 2 | Example 2.1 | 1.75 and | 1.75 | Pass | None |
| Numerical_Methods.html / Unit 2 | Example 2.1 | and 1.625 | 1.625 | Pass | None |
| Numerical_Methods.html / Unit 2 | Example 2.1 | x = 1.5214 | 1.52138 | Pass | None |
| Numerical_Methods.html / Unit 2 | Example 2.1 | f(1.5) = −0.125 | -0.125 | Pass | None |
| Numerical_Methods.html / Unit 2 | Example 2.1 | f(1.75) = 1.609 | 1.60938 | Pass | None |
| Numerical_Methods.html / Unit 2 | Example 2.1 | f(1) = −2 | -2 | Pass | None |
| Numerical_Methods.html / Unit 2 | Example 2.1 | f(2) = 4 | 4 | Pass | None |
| Numerical_Methods.html / Unit 2 | Example 2.2 | = 19.93 | 19.9316 | Pass | None |
| Numerical_Methods.html / Unit 2 | Example 2.2 | 20 | 20 | Pass | None |
| Numerical_Methods.html / Unit 2 | Example 2.3 | x₁ = 1.5 | 1.5 | Pass | None |
| Numerical_Methods.html / Unit 2 | Example 2.3 | x₂ = 1.41667 | 1.41667 | Pass | None |
| Numerical_Methods.html / Unit 2 | Example 2.3 | x₃ = 1.414216, within | 1.41422 | Pass | None |
| Numerical_Methods.html / Unit 2 | Example 2.4 | cos 1 = 0.5403 | 0.540302 | Pass | None |
| Numerical_Methods.html / Unit 2 | Example 2.4 | = 0.8576 | 0.857553 | Pass | None |
| Numerical_Methods.html / Unit 2 | Example 2.4 | = 0.6543 (rad | 0.65429 | Pass | None |
| Numerical_Methods.html / Unit 2 | Example 2.4 | x₃ = 0.6543. The | 0.65429 | Pass | None |
| Numerical_Methods.html / Unit 2 | Example 2.4 | = 0.6736 | 0.673612 | Pass | None |
| Numerical_Methods.html / Unit 2 | Example 2.4 | about 0.674 | 0.673612 | Pass | None |
| Numerical_Methods.html / Unit 2 | Example 2.4 | root 0.7391 | 0.739085 | Pass | None |
| Numerical_Methods.html / Unit 3 | Example 3.1 | x = 2 | 2 | Pass | None |
| Numerical_Methods.html / Unit 3 | Example 3.1 | y = 3 | 3 | Pass | None |
| Numerical_Methods.html / Unit 3 | Example 3.1 | z = −1 | -1 | Pass | None |
| Numerical_Methods.html / Unit 3 | Example 3.2 | About 6.67 × 10⁸ | 6.66667e+08 | Pass | None |
| Numerical_Methods.html / Unit 3 | Example 3.3 | value: 2.00005 | 2.00005 | Pass | None |
| Numerical_Methods.html / Unit 3 | Example 3.3 | 4.99988 × 10⁻⁵ | 4.99988e-05 | Pass | None |
| Numerical_Methods.html / Unit 3 | Example 3.3 | κ ≈ 40,002 | 40002 | Pass | None |
| Numerical_Methods.html / Unit 4 | Example 4.1 | y = 2/3 = 0.6667 | 0.666667 | Pass | None |
| Numerical_Methods.html / Unit 4 | Example 4.1 | x = 0.0833 | 0.0833333 | Pass | None |
| Numerical_Methods.html / Unit 4 | Example 4.1 | y = 0.5833 | 0.583333 | Pass | None |
| Numerical_Methods.html / Unit 4 | Example 4.1 | exact 0.0909 | 0.0909091 | Pass | None |
| Numerical_Methods.html / Unit 4 | Example 4.1 | 0.6364 | 0.636364 | Pass | None |
| Numerical_Methods.html / Unit 4 | Example 4.2 | = 0.5833 | 0.583333 | Pass | None |
| Numerical_Methods.html / Unit 4 | Example 4.2 | x = 0.1042 | 0.104167 | Pass | None |
| Numerical_Methods.html / Unit 4 | Example 4.2 | y = 0.6319 | 0.631944 | Pass | None |
| Numerical_Methods.html / Unit 4 | Example 4.3 | ρ_J = 0.289 | 0.288675 | Pass | None |
| Numerical_Methods.html / Unit 4 | Example 4.3 | ρ_GS = 0.0833 | 0.0833333 | Pass | None |
| Numerical_Methods.html / Unit 5 | Example 5.1 | = 402.155 | 402.155 | Pass | None |
| Numerical_Methods.html / Unit 5 | Example 5.1 | 402.16 | 402.155 | Pass | None |
| Numerical_Methods.html / Unit 5 | Example 5.1 | 24.11 | 24.11 | Pass | None |
| Numerical_Methods.html / Unit 5 | Example 5.1 | 401.01 | 401.01 | Pass | None |
| Numerical_Methods.html / Unit 5 | Example 5.2 | Slope 1.613 | 1.61318 | Pass | None |
| Numerical_Methods.html / Unit 5 | Example 5.2 | 415.0 | 415.007 | Pass | None |
| Numerical_Methods.html / Unit 5 | Example 5.3 | 316.84 | 316.84 | Pass | None |
| Numerical_Methods.html / Unit 5 | Example 5.3 | 0.810 | 0.810393 | Pass | None |
| Numerical_Methods.html / Unit 5 | Example 5.3 | 0.01338 | 0.0133798 | Pass | None |
| Numerical_Methods.html / Unit 5 | Example 5.3 | 426.0 | 426.045 | Pass | None |
| Numerical_Methods.html / Unit 5 | Example 5.3 | 427.35 | 427.35 | Pass | None |
| Numerical_Methods.html / Unit 5 | Example 5.4 | p(1.5) = 2.875 | 2.875 | Pass | None |
| Numerical_Methods.html / Unit 5 | Example 5.4 | are −0.125 | -0.125 | Pass | None |
| Numerical_Methods.html / Unit 5 | Example 5.4 | 2.25 | 2.25 | Pass | None |
| Numerical_Methods.html / Unit 5 | Example 5.4 | 0.75 | 0.75 | Pass | None |
| Numerical_Methods.html / Unit 6 | Example 6.1 | 0.4974 | 0.497364 | Pass | None |
| Numerical_Methods.html / Unit 6 | Example 6.1 | 0.5403 | 0.540302 | Pass | None |
| Numerical_Methods.html / Unit 6 | Example 6.1 | error −0.0429 | -0.0429386 | Pass | None |
| Numerical_Methods.html / Unit 6 | Example 6.2 | 0.5394 | 0.539402 | Pass | None |
| Numerical_Methods.html / Unit 6 | Example 6.2 | error −0.00090 | -0.000900054 | Pass | None |
| Numerical_Methods.html / Unit 6 | Example 6.2 | about 47.7 | 47.7067 | Pass | None |
| Numerical_Methods.html / Unit 6 | Example 6.3 | h ≈ 1.49 × 10⁻⁸ | 1.49012e-08 | Pass | None |
| Numerical_Methods.html / Unit 7 | Example 7.1 | 1.284025 | 1.28403 | Pass | None |
| Numerical_Methods.html / Unit 7 | Example 7.1 | 1.648721 | 1.64872 | Pass | None |
| Numerical_Methods.html / Unit 7 | Example 7.1 | 2.117000 | 2.117 | Pass | None |
| Numerical_Methods.html / Unit 7 | Example 7.1 | 2.718282 | 2.71828 | Pass | None |
| Numerical_Methods.html / Unit 7 | Example 7.1 | T₄ = 1.72722 | 1.72722 | Pass | None |
| Numerical_Methods.html / Unit 7 | Example 7.1 | 1.71828 | 1.71828 | Pass | None |
| Numerical_Methods.html / Unit 7 | Example 7.1 | error 0.00894 | 0.00894008 | Pass | None |
| Numerical_Methods.html / Unit 7 | Example 7.2 | S₄ = 1.718319 | 1.71832 | Pass | None |
| Numerical_Methods.html / Unit 7 | Example 7.2 | 3.70 × 10⁻⁵ | 3.70135e-05 | Pass | None |
| Numerical_Methods.html / Unit 7 | Example 7.3 | 1.717896 | 1.7179 | Pass | None |
| Numerical_Methods.html / Unit 7 | Example 7.3 | −3.85 × 10⁻⁴ | -0.00038545 | Pass | None |
| Numerical_Methods.html / Unit 8 | Example 8.1 | 0.34868 | 0.348678 | Pass | None |
| Numerical_Methods.html / Unit 8 | Example 8.1 | 0.36788 | 0.367879 | Pass | None |
| Numerical_Methods.html / Unit 8 | Example 8.1 | error −0.0192 | -0.019201 | Pass | None |
| Numerical_Methods.html / Unit 8 | Example 8.2 | k₂ = −0.95 | -0.95 | Pass | None |
| Numerical_Methods.html / Unit 8 | Example 8.2 | k₃ = −0.9525 | -0.9525 | Pass | None |
| Numerical_Methods.html / Unit 8 | Example 8.2 | k₄ = −0.90475 | -0.90475 | Pass | None |
| Numerical_Methods.html / Unit 8 | Example 8.2 | 0.9048375 | 0.904837 | Pass | None |
| Numerical_Methods.html / Unit 8 | Example 8.2 | 0.9048374 | 0.904837 | Pass | None |
| Numerical_Methods.html / Unit 8 | Example 8.3 | 44.41 | 44.4075 | Pass | None |
| Numerical_Methods.html / Unit 8 | Example 8.3 | 45.75 | 45.7516 | Pass | None |
| Numerical_Methods.html / Unit 8 | Example 8.4 | y(0.2) ≈ 0.99 | 0.99 | Pass | None |
| Numerical_Methods.html / Unit 8 | Example 8.4 | = −0.2 | -0.2 | Pass | None |
| Numerical_Methods.html / Unit 8 | Example 8.4 | 0.98007 | 0.980067 | Pass | None |
| Numerical_Methods.html / Unit 9 | Example 9.1 | Δt ≤ 0.5 | 0.5 | Pass | None |
| Numerical_Methods.html / Unit 9 | Example 9.2 | = 2.086 | 2.08642 | Pass | None |
| Numerical_Methods.html / Unit 9 | Example 9.2 | About 2.09 | 2.08642 | Pass | None |
| Numerical_Methods.html / Unit 9 | Example 9.3 | = 3.014 | 3.01372 | Pass | None |
| Numerical_Methods.html / Unit 9 | Example 9.3 | About 3.01 | 3.01372 | Pass | None |
| Numerical_Methods.html / Unit 9 | Example 9.4 | a = 37.5 | 37.5 | Pass | None |
| Numerical_Methods.html / Unit 9 | Example 9.4 | b = 12.5 | 12.5 | Pass | None |
| Numerical_Methods.html / Unit 10 | Example 10.1 | To 0.0081 | 0.00813062 | Pass | None |
| Numerical_Methods.html / Unit 10 | Example 10.1 | 0.81 | 0.813062 | Pass | None |
| Numerical_Methods.html / Unit 10 | Example 10.2 | x₅ = 2.017 | 2.01696 | Pass | None |
| Numerical_Methods.html / Unit 10 | Example 10.3 | λ ≈ 2.99997 | 2.99997 | Pass | None |
| Numerical_Methods.html / Unit 10 | Example 10.4 | About 16.8 | 16.8067 | Pass | None |
| Numerical_Methods.html / Unit 10 | Example 10.4 | more than 20 | 20 | Pass | None |
| Numerical_Methods.html / Unit 1 | Practice 1.1 | About 16 | 15.6536 | Pass | None |
| Numerical_Methods.html / Unit 1 | Practice 1.1 | 2.22 × 10⁻¹⁶ | 2.22045e-16 | Pass | None |
| Numerical_Methods.html / Unit 1 | Practice 1.2 | 1.71 × 10⁻⁴ | 0.000170918 | Pass | None |
| Numerical_Methods.html / Unit 1 | Practice 1.3 | 5.55 × 10⁻¹⁷ | 5.55112e-17 | Pass | None |
| Numerical_Methods.html / Unit 1 | Practice 1.4 | 1.19 × 10⁻⁷ | 1.19209e-07 | Pass | None |
| Numerical_Methods.html / Unit 2 | Practice 2.1 | 1.52174 | 1.52174 | Pass | None |
| Numerical_Methods.html / Unit 2 | Practice 2.2 | 1.3333 | 1.33333 | Pass | None |
| Numerical_Methods.html / Unit 2 | Practice 2.2 | 1.4000 | 1.4 | Pass | None |
| Numerical_Methods.html / Unit 2 | Practice 2.2 | 1.4146 | 1.41463 | Pass | None |
| Numerical_Methods.html / Unit 2 | Practice 2.3 | 1.618 | 1.61803 | Pass | None |
| Numerical_Methods.html / Unit 3 | Practice 3.1 | 8 | 8.0015 | Pass | None |
| Numerical_Methods.html / Unit 3 | Practice 3.2 | 18. | 18 | Pass | None |
| Numerical_Methods.html / Unit 3 | Practice 3.2 | takes 13 | 13 | Pass | None |
| Numerical_Methods.html / Unit 3 | Practice 3.4 | about 8 | 8 | Pass | None |
| Numerical_Methods.html / Unit 4 | Practice 4.1 | 4 > | 4 | Pass | None |
| Numerical_Methods.html / Unit 4 | Practice 4.1 | 3 > | 3 | Pass | None |
| Numerical_Methods.html / Unit 4 | Practice 4.2 | About 6 | 6 | Pass | None |
| Numerical_Methods.html / Unit 4 | Practice 4.2 | 3.35 × 10⁻⁷ | 3.34898e-07 | Pass | None |
| Numerical_Methods.html / Unit 4 | Practice 4.3 | x = 0.0920 | 0.0920139 | Pass | None |
| Numerical_Methods.html / Unit 4 | Practice 4.3 | y = 0.6360 | 0.635995 | Pass | None |
| Numerical_Methods.html / Unit 5 | Practice 5.1 | 2.41 | 2.411 | Pass | None |
| Numerical_Methods.html / Unit 5 | Practice 5.2 | 2.04 | 2.039 | Pass | None |
| Numerical_Methods.html / Unit 6 | Practice 6.3 | = 6.06 × 10⁻⁶ | 6.05545e-06 | Pass | None |
| Numerical_Methods.html / Unit 6 | Practice 6.4 | ε/h = 0.2 | 0.222045 | Pass | None |
| Numerical_Methods.html / Unit 7 | Practice 7.1 | 0.00224 | 0.00223676 | Pass | None |
| Numerical_Methods.html / Unit 7 | Practice 7.2 | 1.718284 | 1.71828 | Pass | None |
| Numerical_Methods.html / Unit 7 | Practice 7.2 | T₄ = 1.727222 | 1.72722 | Pass | None |
| Numerical_Methods.html / Unit 7 | Practice 7.2 | T₈ = 1.720519 | 1.72052 | Pass | None |
| Numerical_Methods.html / Unit 7 | Practice 7.3 | 1.718861 | 1.71886 | Pass | None |
| Numerical_Methods.html / Unit 8 | Practice 8.1 | = 0.35849 | 0.358486 | Pass | None |
| Numerical_Methods.html / Unit 8 | Practice 8.2 | h < 0.04 | 0.04 | Pass | None |
| Numerical_Methods.html / Unit 8 | Practice 8.3 | 0.905 | 0.905 | Pass | None |
| Numerical_Methods.html / Unit 9 | Practice 9.2 | About 3.02 | 3.01775 | Pass | None |
| Numerical_Methods.html / Unit 9 | Practice 9.3 | 3.83 × 10⁸ | 3.83254e+08 | Pass | None |
| Numerical_Methods.html / Unit 9 | Practice 9.4 | 8.0 × 10⁸ | 7.9963e+08 | Pass | None |
| Numerical_Methods.html / Unit 10 | Practice 10.1 | 6.67 × 10¹¹ | 6.66667e+11 | Pass | None |
| Numerical_Methods.html / Unit 10 | Practice 10.1 | 4.6 × 10⁻⁵ | 4.5977e-05 | Pass | None |
| Numerical_Methods.html / Unit 10 | Practice 10.2 | 29 | 29 | Pass | None |
| Numerical_Methods.html / Unit 10 | Practice 10.3 | 49 | 49 | Pass | None |
| Numerical_Methods.html / Unit 1 | Try it 1.1 | 0.00335 m/s² and | 0.00335 | Pass | None |
| Numerical_Methods.html / Unit 1 | Try it 1.1 | 3.42 × 10⁻⁴, or | 0.000341605 | Pass | None |
| Numerical_Methods.html / Unit 1 | Try it 1.1 | about 0.034 | 0.0341605 | Pass | None |
| Numerical_Methods.html / Unit 1 | Try it 1.2 | = 199.990 | 199.99 | Pass | None |
| Numerical_Methods.html / Unit 1 | Try it 1.2 | gives 0.0100003 | 0.0100003 | Pass | None |
| Numerical_Methods.html / Unit 1 | Try it 1.2 | = 0.0100003 | 0.0100003 | Pass | None |
| Numerical_Methods.html / Unit 1 | Try it 1.3 | ≈ 0.9553375 | 0.955337 | Pass | None |
| Numerical_Methods.html / Unit 1 | Try it 1.3 | = 1.01 × 10⁻⁶ | 1.0125e-06 | Pass | None |
| Numerical_Methods.html / Unit 1 | Try it 1.3 | cos 0.3 = 0.9553365 | 0.955336 | Pass | None |
| Numerical_Methods.html / Unit 1 | Try it 1.3 | true error is 1.01 × 10⁻⁶ | 1.01087e-06 | Pass | None |
| Numerical_Methods.html / Unit 1 | Try it 1.3 | error of 1.01 × 10⁻⁶ | 1.01087e-06 | Pass | None |
| Numerical_Methods.html / Unit 1 | Try it 1.4 | = 2.76 × 10⁻⁶ | 2.75573e-06 | Pass | None |
| Numerical_Methods.html / Unit 1 | Try it 1.4 | = 2.76 × 10⁻⁷ | 2.75573e-07 | Pass | None |
| Numerical_Methods.html / Unit 1 | Try it 1.4 | terms is 3.03 × 10⁻⁷ | 3.02886e-07 | Pass | None |
| Numerical_Methods.html / Unit 1 | Try it 1.4 | 10 terms. | 10 | Pass | None |
| Numerical_Methods.html / Unit 1 | Try it 1.4 | then 3.03 × 10⁻⁷ | 3.02886e-07 | Pass | None |
| Numerical_Methods.html / Unit 2 | Try it 2.1 | x₁ = 2 − (8 − 10)/12 = 2.1667 | 2.16667 | Pass | None |
| Numerical_Methods.html / Unit 2 | Try it 2.1 | = 0.1713 | 0.171296 | Pass | None |
| Numerical_Methods.html / Unit 2 | Try it 2.1 | 14.083 | 14.0833 | Pass | None |
| Numerical_Methods.html / Unit 2 | Try it 2.1 | x₂ = 2.1545. The | 2.1545 | Pass | None |
| Numerical_Methods.html / Unit 2 | Try it 2.1 | 2.15443 | 2.15443 | Pass | None |
| Numerical_Methods.html / Unit 2 | Try it 2.1 | only 7 × 10⁻⁵ | 6.8926e-05 | Pass | None |
| Numerical_Methods.html / Unit 2 | Try it 2.2 | 15 | 15 | Pass | None |
| Numerical_Methods.html / Unit 2 | Try it 2.2 | = 14.29 | 14.2877 | Pass | None |
| Numerical_Methods.html / Unit 2 | Try it 2.3 | 0.37758 | 0.377583 | Pass | None |
| Numerical_Methods.html / Unit 2 | Try it 2.3 | −0.45970 | -0.459698 | Pass | None |
| Numerical_Methods.html / Unit 2 | Try it 2.3 | f(x₂) = 0.02270 | 0.0226984 | Pass | None |
| Numerical_Methods.html / Unit 2 | Try it 2.3 | x₂ = 0.7255 | 0.725482 | Pass | None |
| Numerical_Methods.html / Unit 2 | Try it 2.3 | x₃ = 0.7384. The | 0.738399 | Pass | None |
| Numerical_Methods.html / Unit 2 | Try it 2.3 | root is 0.7391 | 0.739085 | Pass | None |
| Numerical_Methods.html / Unit 2 | Try it 2.4 | = 34.97 | 34.967 | Pass | None |
| Numerical_Methods.html / Unit 2 | Try it 2.4 | = 19.93 | 19.9316 | Pass | None |
| Numerical_Methods.html / Unit 2 | Try it 2.4 | About 35 | 35 | Pass | None |
| Numerical_Methods.html / Unit 2 | Try it 2.4 | against 20 | 20 | Pass | None |
| Numerical_Methods.html / Unit 3 | Try it 3.1 | x = (1, 1, 1 | 1 | Pass | None |
| Numerical_Methods.html / Unit 3 | Try it 3.2 | = 0.5 | 0.5 | Pass | None |
| Numerical_Methods.html / Unit 3 | Try it 3.2 | = 5.7 | 5.69897 | Pass | None |
| Numerical_Methods.html / Unit 3 | Try it 3.2 | up to 50 | 50 | Pass | None |
| Numerical_Methods.html / Unit 3 | Try it 3.2 | about 6 | 5.69897 | Pass | None |
| Numerical_Methods.html / Unit 3 | Try it 3.3 | = 6.67 × 10⁸ | 6.66667e+08 | Pass | None |
| Numerical_Methods.html / Unit 3 | Try it 3.3 | = 1.0 × 10⁸ | 1e+08 | Pass | None |
| Numerical_Methods.html / Unit 3 | Try it 3.3 | about 7.67 × 10⁸ | 7.66667e+08 | Pass | None |
| Numerical_Methods.html / Unit 3 | Try it 3.3 | about 3.34 × 10¹⁰ | 3.34333e+10 | Pass | None |
| Numerical_Methods.html / Unit 3 | Try it 3.3 | about 44 | 43.6087 | Pass | None |
| Numerical_Methods.html / Unit 3 | Try it 3.4 | x = 0 | 0 | Pass | None |
| Numerical_Methods.html / Unit 3 | Try it 3.4 | x = 1.00 | 1 | Pass | None |
| Numerical_Methods.html / Unit 3 | Try it 3.4 | y = 1.00. The | 1 | Pass | None |
| Numerical_Methods.html / Unit 3 | Try it 3.4 | x = 1.0001 | 1.0001 | Pass | None |
| Numerical_Methods.html / Unit 3 | Try it 3.4 | y = 0.9999 | 0.9999 | Pass | None |
| Numerical_Methods.html / Unit 4 | Try it 4.1 | x = 0.95 | 0.95 | Pass | None |
| Numerical_Methods.html / Unit 4 | Try it 4.1 | y = 1.9 and the | 1.9 | Pass | None |
| Numerical_Methods.html / Unit 4 | Try it 4.1 | (0.35 | 0.35 | Pass | None |
| Numerical_Methods.html / Unit 4 | Try it 4.1 | 0.45) | 0.45 | Pass | None |
| Numerical_Methods.html / Unit 4 | Try it 4.2 | x = 1.02 | 1.02 | Pass | None |
| Numerical_Methods.html / Unit 4 | Try it 4.2 | y = 1.995, much | 1.995 | Pass | None |
| Numerical_Methods.html / Unit 4 | Try it 4.2 | = −0.095 | -0.095 | Pass | None |
| Numerical_Methods.html / Unit 4 | Try it 4.2 | residual is 0 | 0 | Pass | None |
| Numerical_Methods.html / Unit 4 | Try it 4.3 | ρ_J = 0.224 | 0.223607 | Pass | None |
| Numerical_Methods.html / Unit 4 | Try it 4.3 | ρ_GS = 0.05 | 0.05 | Pass | None |
| Numerical_Methods.html / Unit 4 | Try it 4.3 | = 12.3 | 12.2979 | Pass | None |
| Numerical_Methods.html / Unit 4 | Try it 4.3 | = 6.15 | 6.14897 | Pass | None |
| Numerical_Methods.html / Unit 4 | Try it 4.3 | about 13 | 13 | Pass | None |
| Numerical_Methods.html / Unit 4 | Try it 4.3 | about 7 | 7 | Pass | None |
| Numerical_Methods.html / Unit 4 | Try it 4.4 | about 4.47 | 4.47214 | Pass | None |
| Numerical_Methods.html / Unit 4 | Try it 4.4 | = 0.224 | 0.223607 | Pass | None |
| Numerical_Methods.html / Unit 5 | Try it 5.1 | p(2) = 10, while | 10 | Pass | None |
| Numerical_Methods.html / Unit 5 | Try it 5.1 | = 8. | 8 | Pass | None |
| Numerical_Methods.html / Unit 5 | Try it 5.2 | y = 1.1 | 1.1 | Pass | None |
| Numerical_Methods.html / Unit 5 | Try it 5.2 | = 1.6 | 1.6 | Pass | None |
| Numerical_Methods.html / Unit 5 | Try it 5.2 | residuals of 0.20 | 0.2 | Pass | None |
| Numerical_Methods.html / Unit 5 | Try it 5.3 | gives 423.1 | 423.073 | Pass | None |
| Numerical_Methods.html / Unit 5 | Try it 5.3 | quadratic 439.1 | 439.129 | Pass | None |
| Numerical_Methods.html / Unit 5 | Try it 5.3 | rounding: 16.06 | 16.0557 | Pass | None |
| Numerical_Methods.html / Unit 5 | Try it 5.3 | 16 ppm apart | 16.0557 | Pass | None |
| Numerical_Methods.html / Unit 5 | Try it 5.3 | 424.61 | 424.61 | Pass | None |
| Numerical_Methods.html / Unit 5 | Try it 5.4 | 2.3026 | 2.30259 | Pass | None |
| Numerical_Methods.html / Unit 5 | Try it 5.4 | 1.8083 | 1.80829 | Pass | None |
| Numerical_Methods.html / Unit 5 | Try it 5.4 | 1.3083 | 1.30833 | Pass | None |
| Numerical_Methods.html / Unit 5 | Try it 5.4 | k = 0.497 per hour and | 0.497126 | Pass | None |
| Numerical_Methods.html / Unit 5 | Try it 5.4 | C = 10.0 | 10.0094 | Pass | None |
| Numerical_Methods.html / Unit 5 | Try it 5.4 | = 2.3035 | 2.30353 | Pass | None |
| Numerical_Methods.html / Unit 6 | Try it 6.1 | v = 16.8 m/s and | 16.8 | Pass | None |
| Numerical_Methods.html / Unit 6 | Try it 6.1 | a = 2.4 m/s². | 2.4 | Pass | None |
| Numerical_Methods.html / Unit 6 | Try it 6.2 | = 0.501677 | 0.501677 | Pass | None |
| Numerical_Methods.html / Unit 6 | Try it 6.2 | = 0.500417 | 0.500417 | Pass | None |
| Numerical_Methods.html / Unit 6 | Try it 6.2 | 0.499997. The | 0.499997 | Pass | None |
| Numerical_Methods.html / Unit 6 | Try it 6.2 | 4.2 × 10⁻⁴ | 0.000417293 | Pass | None |
| Numerical_Methods.html / Unit 6 | Try it 6.2 | about 3 × 10⁻⁶ | 2.52251e-06 | Pass | None |
| Numerical_Methods.html / Unit 6 | Try it 6.3 | Up to 0.2 | 0.2 | Pass | None |
| Numerical_Methods.html / Unit 6 | Try it 6.3 | up to 1.6 | 1.6 | Pass | None |
| Numerical_Methods.html / Unit 6 | Try it 6.3 | of 2.4 | 2.4 | Pass | None |
| Numerical_Methods.html / Unit 6 | Try it 6.4 | 18.0 m/s, against | 18 | Pass | None |
| Numerical_Methods.html / Unit 6 | Try it 6.4 | against 17.4 | 17.4 | Pass | None |
| Numerical_Methods.html / Unit 7 | Try it 7.1 | 66 m with | 66 | Pass | None |
| Numerical_Methods.html / Unit 7 | Try it 7.1 | 66.7 m with | 66.6667 | Pass | None |
| Numerical_Methods.html / Unit 7 | Try it 7.2 | 3.764706 | 3.76471 | Pass | None |
| Numerical_Methods.html / Unit 7 | Try it 7.2 | 2.56 | 2.56 | Pass | None |
| Numerical_Methods.html / Unit 7 | Try it 7.2 | 3.141569, with | 3.14157 | Pass | None |
| Numerical_Methods.html / Unit 7 | Try it 7.2 | −2.4 × 10⁻⁵ | -2.40261e-05 | Pass | None |
| Numerical_Methods.html / Unit 7 | Try it 7.3 | = 37.8 | 37.8206 | Pass | None |
| Numerical_Methods.html / Unit 7 | Try it 7.3 | n = 38 | 38 | Pass | None |
| Numerical_Methods.html / Unit 7 | Try it 7.3 | 3.70 × 10⁻⁵ | 3.70135e-05 | Pass | None |
| Numerical_Methods.html / Unit 7 | Try it 7.4 | 4.000. The | 4 | Pass | None |
| Numerical_Methods.html / Unit 7 | Try it 7.4 | = 0.42265 | 0.42265 | Pass | None |
| Numerical_Methods.html / Unit 7 | Try it 7.4 | = 1.57735 | 1.57735 | Pass | None |
| Numerical_Methods.html / Unit 8 | Try it 8.1 | 0.6724, with | 0.6724 | Pass | None |
| Numerical_Methods.html / Unit 8 | Try it 8.1 | error of 0.0021 | 0.00207995 | Pass | None |
| Numerical_Methods.html / Unit 8 | Try it 8.1 | = 0.6703 | 0.67032 | Pass | None |
| Numerical_Methods.html / Unit 8 | Try it 8.1 | = 0.64 | 0.64 | Pass | None |
| Numerical_Methods.html / Unit 8 | Try it 8.1 | error of −0.030 | -0.03032 | Pass | None |
| Numerical_Methods.html / Unit 8 | Try it 8.2 | y(0.5) = 0.60677 | 0.606771 | Pass | None |
| Numerical_Methods.html / Unit 8 | Try it 8.2 | 0.60653 | 0.606531 | Pass | None |
| Numerical_Methods.html / Unit 8 | Try it 8.2 | 2.4 × 10⁻⁴ | 0.000240174 | Pass | None |
| Numerical_Methods.html / Unit 8 | Try it 8.3 | h < 0.01. At | 0.01 | Pass | None |
| Numerical_Methods.html / Unit 8 | Try it 8.3 | by −9 | -9 | Pass | None |
| Numerical_Methods.html / Unit 8 | Try it 8.3 | by 0.0909 | 0.0909091 | Pass | None |
| Numerical_Methods.html / Unit 8 | Try it 8.4 | gives 8.58 | 8.58375 | Pass | None |
| Numerical_Methods.html / Unit 8 | Try it 8.4 | = 8.584 | 8.58375 | Pass | None |
| Numerical_Methods.html / Unit 8 | Try it 8.4 | value is 7.72 | 7.71987 | Pass | None |
| Numerical_Methods.html / Unit 8 | Try it 8.4 | = 7.720 | 7.71987 | Pass | None |
| Numerical_Methods.html / Unit 8 | Try it 8.4 | about 11 | 11.1904 | Pass | None |
| Numerical_Methods.html / Unit 9 | Try it 9.1 | Δt ≤ 0.129 | 0.128866 | Pass | None |
| Numerical_Methods.html / Unit 9 | Try it 9.1 | = 465.6 | 465.6 | Pass | None |
| Numerical_Methods.html / Unit 9 | Try it 9.1 | least 466 | 466 | Pass | None |
| Numerical_Methods.html / Unit 9 | Try it 9.2 | 65 °C with | 65 | Pass | None |
| Numerical_Methods.html / Unit 9 | Try it 9.2 | 30 °C with | 30 | Pass | None |
| Numerical_Methods.html / Unit 9 | Try it 9.3 | About 38 | 38.2353 | Pass | None |
| Numerical_Methods.html / Unit 9 | Try it 9.3 | = 38.2 | 38.2353 | Pass | None |
| Numerical_Methods.html / Unit 9 | Try it 9.3 | and 26 | 26 | Pass | None |
| Numerical_Methods.html / Unit 9 | Try it 9.3 | = 26.5 | 26.4706 | Pass | None |
| Numerical_Methods.html / Unit 9 | Try it 9.4 | gives −20 | -20 | Pass | None |
| Numerical_Methods.html / Unit 9 | Try it 9.4 | gives 45.5 | 45.4545 | Pass | None |
| Numerical_Methods.html / Unit 10 | Try it 10.1 | 20 | 20 | Pass | None |
| Numerical_Methods.html / Unit 10 | Try it 10.1 | = 19.14 | 19.1399 | Pass | None |
| Numerical_Methods.html / Unit 10 | Try it 10.2 | = 0.916667 | 0.916667 | Pass | None |
| Numerical_Methods.html / Unit 10 | Try it 10.2 | 0.081019 | 0.0810185 | Pass | None |
| Numerical_Methods.html / Unit 10 | Try it 10.2 | = 10.0833 | 10.0833 | Pass | None |
| Numerical_Methods.html / Unit 10 | Try it 10.2 | x₂ = 0.90863 | 0.908632 | Pass | None |
| Numerical_Methods.html / Unit 10 | Try it 10.2 | = 0.90856 | 0.90856 | Pass | None |
| Numerical_Methods.html / Unit 10 | Try it 10.3 | x₂₀ = 2.635. It | 2.63527 | Pass | None |
| Numerical_Methods.html / Unit 10 | Try it 10.4 | speedup of 28.3 | 28.3186 | Pass | None |
| Numerical_Methods.html / Unit 10 | Try it 10.4 | about 44 | 44.2478 | Pass | None |
| Numerical_Methods.html / Unit 10 | Try it 10.4 | = 0.44 | 0.442478 | Pass | None |
| Numerical_Methods.html / Midterm | Exam 1.1 | = 0.001593 | 0.00159265 | Pass | None |
| Numerical_Methods.html / Midterm | Exam 1.1 | 5.07 × 10⁻⁴ | 0.000506957 | Pass | None |
| Numerical_Methods.html / Midterm | Exam 1.2 | x₁ = 2.25 | 2.25 | Pass | None |
| Numerical_Methods.html / Midterm | Exam 1.2 | x₂ = 2.23611 | 2.23611 | Pass | None |
| Numerical_Methods.html / Midterm | Exam 1.3 | = 11.97 | 11.9658 | Pass | None |
| Numerical_Methods.html / Midterm | Exam 1.3 | 12 | 12 | Pass | None |
| Numerical_Methods.html / Midterm | Exam 1.4 | 125 | 125 | Pass | None |
| Numerical_Methods.html / Midterm | Exam 1.5 | 422.09 | 422.094 | Pass | None |
| Numerical_Methods.html / Midterm | Exam 1.5 | 421.08 | 421.08 | Pass | None |
| Numerical_Methods.html / Final | Exam 2.1 | 3 ( | 3 | Pass | None |
| Numerical_Methods.html / Final | Exam 2.1 | 2.667 | 2.66667 | Pass | None |
| Numerical_Methods.html / Final | Exam 2.2 | 2.667 | 2.66667 | Pass | None |
| Numerical_Methods.html / Final | Exam 2.3 | 0.64 ( | 0.64 | Pass | None |
| Numerical_Methods.html / Final | Exam 2.3 | = 0.670 | 0.67032 | Pass | None |
| Numerical_Methods.html / Final | Exam 2.4 | 0.625 | 0.625 | Pass | None |
| Numerical_Methods.html / Final | Exam 2.5 | 1.0000167 | 1.00002 | Pass | None |
| Numerical_Methods.html / Final | Exam 2.6 | 6.6 × 10⁻⁵ | 6.6107e-05 | Pass | None |
| Numerical_Methods.html / Lab A | Lab A | 2.22 × 10⁻¹⁶ | 2.22045e-16 | Pass | None |
| Numerical_Methods.html / Lab A | Lab A | = 2.70833 | 2.70833 | Pass | None |
| Numerical_Methods.html / Lab B | Lab B | = 0.750364 | 0.750364 | Pass | None |
| Numerical_Methods.html / Lab B | Lab B | 0.7390851 | 0.739085 | Pass | None |
| Numerical_Methods.html / Lab B | Lab B | needs 20 | 20 | Pass | None |
| Numerical_Methods.html / Lab C | Lab C | by 12.3 | 12.343 | Pass | None |
| Numerical_Methods.html / Lab C | Lab C | within 1.3 | 1.30473 | Pass | None |
| Numerical_Methods.html / Lab D | Lab D | 4.03 | 4.03134 | Pass | None |
| Numerical_Methods.html / Lab D | Lab D | 16.9 | 16.9401 | Pass | None |
| Numerical_Methods.html / Lab D | Lab D | = 1.89612 | 1.89612 | Pass | None |
| Numerical_Methods.html / Lab D | Lab D | = 2.00456 | 2.00456 | Pass | None |
| Numerical_Methods.html / Lab E | Lab E | = 17.4 | 17.3957 | Pass | None |
| Numerical_Methods.html / Lab E | Lab E | about 17 | 17.3957 | Pass | None |
| Numerical_Methods.html / Lab E | Lab E | = −0.0192 | -0.019201 | Pass | None |
| Numerical_Methods.html / Lab F | Lab F | = 50 | 50 | Pass | None |
| Numerical_Methods.html / Lab F | Lab F | = −20 | -20 | Pass | None |
| assets/courses/numerics/u1.en.json / Unit 1 | Quiz 1.1 | 0.02 | 0.02 | Pass | None |
| assets/courses/numerics/u1.en.json / Unit 1 | Quiz 1.2 | 2⁻⁵² | 2.22045e-16 | Pass | None |
| assets/courses/numerics/u1.en.json / Unit 1 | Quiz 1.3 | 7 | 7 | Pass | None |
| assets/courses/numerics/u1.en.json / Unit 1 | Quiz 1.9 | 5 × 10⁻⁵ | 5e-05 | Pass | None |
| assets/courses/numerics/u1.en.json / Unit 1 | Quiz 1.10 | 4 to 5 | 4.5 | Pass | None |
| assets/courses/numerics/u1.en.json / Unit 1 | Quiz 1.13 | 1/2 | 0.5 | Pass | None |
| assets/courses/numerics/u1.en.json / Unit 1 | Quiz 1.14 | Exactly 1 | 1 | Pass | None |
| assets/courses/numerics/u1.en.json / Unit 1 | Quiz 1.17 | 0.004 m | 0.004 | Pass | None |
| assets/courses/numerics/u1.en.json / Unit 1 | Quiz 1.18 | 4 | 4 | Pass | None |
| assets/courses/numerics/u1.en.json / Unit 1 | Quiz 1.20 | 2²⁹ | 5.36871e+08 | Pass | None |
| assets/courses/numerics/u2.en.json / Unit 2 | Quiz 2.2 | 1/2 | 0.5 | Pass | None |
| assets/courses/numerics/u2.en.json / Unit 2 | Quiz 2.3 | 10 | 10 | Pass | None |
| assets/courses/numerics/u2.en.json / Unit 2 | Quiz 2.5 | 3.125 | 3.125 | Pass | None |
| assets/courses/numerics/u2.en.json / Unit 2 | Quiz 2.6 | 10⁻¹² | 1e-12 | Pass | None |
| assets/courses/numerics/u2.en.json / Unit 2 | Quiz 2.8 | 1.618 | 1.61803 | Pass | None |
| assets/courses/numerics/u2.en.json / Unit 2 | Quiz 2.11 | 1/8 | 0.125 | Pass | None |
| assets/courses/numerics/u2.en.json / Unit 2 | Quiz 2.15 | 1.75 | 1.75 | Pass | None |
| assets/courses/numerics/u2.en.json / Unit 2 | Quiz 2.17 | 3 | 3 | Pass | None |
| assets/courses/numerics/u2.en.json / Unit 2 | Quiz 2.19 | About −0.25 | -0.249636 | Pass | None |
| assets/courses/numerics/u2.en.json / Unit 2 | Quiz 2.20 | 0.5 | 0.5 | Pass | None |
| assets/courses/numerics/u3.en.json / Unit 3 | Quiz 3.2 | 8 | 8.0015 | Pass | None |
| assets/courses/numerics/u3.en.json / Unit 3 | Quiz 3.3 | 27 | 27.0068 | Pass | None |
| assets/courses/numerics/u3.en.json / Unit 3 | Quiz 3.6 | 2n² | 2 | Pass | None |
| assets/courses/numerics/u3.en.json / Unit 3 | Quiz 3.8 | 10 | 10 | Pass | None |
| assets/courses/numerics/u3.en.json / Unit 3 | Quiz 3.9 | 1 | 1 | Pass | None |
| assets/courses/numerics/u3.en.json / Unit 3 | Quiz 3.11 | 10⁻² | 0.01 | Pass | None |
| assets/courses/numerics/u3.en.json / Unit 3 | Quiz 3.13 | 3 | 3 | Pass | None |
| assets/courses/numerics/u3.en.json / Unit 3 | Quiz 3.14 | 1 | 1 | Pass | None |
| assets/courses/numerics/u3.en.json / Unit 3 | Quiz 3.15 | 8 s | 8.0015 | Pass | None |
| assets/courses/numerics/u3.en.json / Unit 3 | Quiz 3.18 | 1.8 × 10⁷ | 1.8e+07 | Pass | None |
| assets/courses/numerics/u4.en.json / Unit 4 | Quiz 4.4 | [[5, 2], [1, 3]] | 5 | Pass | None |
| assets/courses/numerics/u4.en.json / Unit 4 | Quiz 4.6 | 10,000 | 10000 | Pass | None |
| assets/courses/numerics/u4.en.json / Unit 4 | Quiz 4.7 | 0.09 | 0.09 | Pass | None |
| assets/courses/numerics/u4.en.json / Unit 4 | Quiz 4.10 | x = 3, y = 3 | 3 | Pass | None |
| assets/courses/numerics/u4.en.json / Unit 4 | Quiz 4.11 | x = 3, y = 2 | 3 | Pass | None |
| assets/courses/numerics/u4.en.json / Unit 4 | Quiz 4.13 | 5 million | 5e+06 | Pass | None |
| assets/courses/numerics/u4.en.json / Unit 4 | Quiz 4.17 | 10 | 10 | Pass | None |
| assets/courses/numerics/u4.en.json / Unit 4 | Quiz 4.19 | 300 million | 3e+08 | Pass | None |
| assets/courses/numerics/u5.en.json / Unit 5 | Quiz 5.3 | 22.5 °C | 22.5 | Pass | None |
| assets/courses/numerics/u5.en.json / Unit 5 | Quiz 5.4 | 4 | 4 | Pass | None |
| assets/courses/numerics/u5.en.json / Unit 5 | Quiz 5.11 | 1 | 1 | Pass | None |
| assets/courses/numerics/u5.en.json / Unit 5 | Quiz 5.13 | 2.41 ppm per year | 2.411 | Pass | None |
| assets/courses/numerics/u5.en.json / Unit 5 | Quiz 5.15 | 3 | 3 | Pass | None |
| assets/courses/numerics/u5.en.json / Unit 5 | Quiz 5.18 | 1 at xi and 0 at the other points | 1 | Pass | None |
| assets/courses/numerics/u6.en.json / Unit 6 | Quiz 6.2 | 1/2 | 0.5 | Pass | None |
| assets/courses/numerics/u6.en.json / Unit 6 | Quiz 6.3 | 1/100 | 0.01 | Pass | None |
| assets/courses/numerics/u6.en.json / Unit 6 | Quiz 6.4 | 4 | 4 | Pass | None |
| assets/courses/numerics/u6.en.json / Unit 6 | Quiz 6.5 | 2 | 2 | Pass | None |
| assets/courses/numerics/u6.en.json / Unit 6 | Quiz 6.7 | 10⁻⁸ | 1e-08 | Pass | None |
| assets/courses/numerics/u6.en.json / Unit 6 | Quiz 6.8 | 6 × 10⁻⁶ | 6.05545e-06 | Pass | None |
| assets/courses/numerics/u6.en.json / Unit 6 | Quiz 6.11 | 2.00 | 2 | Pass | None |
| assets/courses/numerics/u6.en.json / Unit 6 | Quiz 6.14 | −0.30 m/h | -0.3 | Pass | None |
| assets/courses/numerics/u6.en.json / Unit 6 | Quiz 6.15 | 4 | 4 | Pass | None |
| assets/courses/numerics/u6.en.json / Unit 6 | Quiz 6.16 | 2 | 2 | Pass | None |
| assets/courses/numerics/u6.en.json / Unit 6 | Quiz 6.18 | 6 hours | 6 | Pass | None |
| assets/courses/numerics/u6.en.json / Unit 6 | Quiz 6.19 | −2 hPa per hour | -2 | Pass | None |
| assets/courses/numerics/u6.en.json / Unit 6 | Quiz 6.20 | 48 | 47.7067 | Pass | None |
| assets/courses/numerics/u7.en.json / Unit 7 | Quiz 7.2 | 16 | 16 | Pass | None |
| assets/courses/numerics/u7.en.json / Unit 7 | Quiz 7.3 | 9 | 9 | Pass | None |
| assets/courses/numerics/u7.en.json / Unit 7 | Quiz 7.5 | 8/3 | 2.66667 | Pass | None |
| assets/courses/numerics/u7.en.json / Unit 7 | Quiz 7.6 | 12 | 12 | Pass | None |
| assets/courses/numerics/u7.en.json / Unit 7 | Quiz 7.7 | 4.2 | 4.2 | Pass | None |
| assets/courses/numerics/u7.en.json / Unit 7 | Quiz 7.9 | ±1/√3 | 0.57735 | Pass | None |
| assets/courses/numerics/u7.en.json / Unit 7 | Quiz 7.10 | 5 | 5 | Pass | None |
| assets/courses/numerics/u7.en.json / Unit 7 | Quiz 7.13 | 6 kWh | 6 | Pass | None |
| assets/courses/numerics/u7.en.json / Unit 7 | Quiz 7.14 | 3 | 3 | Pass | None |
| assets/courses/numerics/u7.en.json / Unit 7 | Quiz 7.17 | 4 | 4 | Pass | None |
| assets/courses/numerics/u7.en.json / Unit 7 | Quiz 7.18 | 0.003 | 0.003 | Pass | None |
| assets/courses/numerics/u8.en.json / Unit 8 | Quiz 8.2 | 2 | 2 | Pass | None |
| assets/courses/numerics/u8.en.json / Unit 8 | Quiz 8.3 | 16 | 16 | Pass | None |
| assets/courses/numerics/u8.en.json / Unit 8 | Quiz 8.4 | 4 | 4 | Pass | None |
| assets/courses/numerics/u8.en.json / Unit 8 | Quiz 8.5 | 1 | 1 | Pass | None |
| assets/courses/numerics/u8.en.json / Unit 8 | Quiz 8.6 | 1.4 | 1.4 | Pass | None |
| assets/courses/numerics/u8.en.json / Unit 8 | Quiz 8.7 | 0.2 | 0.2 | Pass | None |
| assets/courses/numerics/u8.en.json / Unit 8 | Quiz 8.12 | 0.5 | 0.5 | Pass | None |
| assets/courses/numerics/u8.en.json / Unit 8 | Quiz 8.14 | 1, 2, 2, 1, divided by 6 | 1 | Pass | None |
| assets/courses/numerics/u8.en.json / Unit 8 | Quiz 8.17 | 4 | 4 | Pass | None |
| assets/courses/numerics/u8.en.json / Unit 8 | Quiz 8.18 | 83 °C | 83 | Pass | None |
| assets/courses/numerics/u8.en.json / Unit 8 | Quiz 8.19 | 4 | 4 | Pass | None |
| assets/courses/numerics/u9.en.json / Unit 9 | Quiz 9.2 | r ≤ ½ | 0.5 | Pass | None |
| assets/courses/numerics/u9.en.json / Unit 9 | Quiz 9.3 | 0.2 | 0.2 | Pass | None |
| assets/courses/numerics/u9.en.json / Unit 9 | Quiz 9.4 | 1/9 as large | 0.111111 | Pass | None |
| assets/courses/numerics/u9.en.json / Unit 9 | Quiz 9.5 | 25 °C | 25 | Pass | None |
| assets/courses/numerics/u9.en.json / Unit 9 | Quiz 9.8 | 5 s | 5 | Pass | None |
| assets/courses/numerics/u9.en.json / Unit 9 | Quiz 9.11 | 8 | 8 | Pass | None |
| assets/courses/numerics/u9.en.json / Unit 9 | Quiz 9.12 | 4 | 4 | Pass | None |
| assets/courses/numerics/u9.en.json / Unit 9 | Quiz 9.15 | 40 | 40 | Pass | None |
| assets/courses/numerics/u9.en.json / Unit 9 | Quiz 9.18 | 9 | 9 | Pass | None |
| assets/courses/numerics/u10.en.json / Unit 10 | Quiz 10.2 | About 61.8% | 61.8034 | Pass | None |
| assets/courses/numerics/u10.en.json / Unit 10 | Quiz 10.4 | 2 | 2 | Pass | None |
| assets/courses/numerics/u10.en.json / Unit 10 | Quiz 10.9 | 1/5 | 0.2 | Pass | None |
| assets/courses/numerics/u10.en.json / Unit 10 | Quiz 10.10 | 7 | 7 | Pass | None |
| assets/courses/numerics/u10.en.json / Unit 10 | Quiz 10.11 | 3 | 3 | Pass | None |
| assets/courses/numerics/u10.en.json / Unit 10 | Quiz 10.12 | 3 s | 3 | Pass | None |
| assets/courses/numerics/u10.en.json / Unit 10 | Quiz 10.14 | 10 | 10 | Pass | None |
| assets/courses/numerics/u10.en.json / Unit 10 | Quiz 10.15 | 1.33 | 1.33333 | Pass | None |
| assets/courses/numerics/u10.en.json / Unit 10 | Quiz 10.18 | 10¹⁵ operations per second | 1e+15 | Pass | None |
| assets/courses/numerics/u1.en.json / Unit 1 | Quiz 1.2 | 2.22 × 10⁻¹⁶ | 2.22045e-16 | Pass | None |
| assets/courses/numerics/u1.en.json / Unit 1 | Quiz 1.3 | 1.19 × 10⁻⁷ | 1.19209e-07 | Pass | None |
| assets/courses/numerics/u1.en.json / Unit 1 | Quiz 1.12 | 5.55 × 10⁻¹⁷ | 5.55112e-17 | Pass | None |
| assets/courses/numerics/u1.en.json / Unit 1 | Quiz 1.20 | 540 million | 540 | Pass | None |
| assets/courses/numerics/u2.en.json / Unit 2 | Quiz 2.17 | 1.414216 | 1.41422 | Pass | None |
| assets/courses/numerics/u2.en.json / Unit 2 | Quiz 2.19 | x₁ = 0.750364 | 0.750364 | Pass | None |
| assets/courses/numerics/u4.en.json / Unit 4 | Quiz 4.17 | 1/1024 | 1024 | Pass | None |
| assets/courses/numerics/u5.en.json / Unit 5 | Quiz 5.20 | 402.16 | 402.155 | Pass | None |
| assets/courses/numerics/u6.en.json / Unit 6 | Quiz 6.20 | −0.0429 | -0.0429386 | Pass | None |
| assets/courses/numerics/u8.en.json / Unit 8 | Quiz 8.15 | About 1 | 1 | Pass | None |
| assets/courses/numerics/u9.en.json / Unit 9 | Quiz 9.19 | about 3 | 3.01372 | Pass | None |
| assets/courses/numerics/u1.en.json / Unit 1 | Flashcard 1.3 | 2.22 × 10⁻¹⁶ | 2.22045e-16 | Pass | None |
| assets/courses/numerics/u1.en.json / Unit 1 | Flashcard 1.4 | 1.19 × 10⁻⁷ | 1.19209e-07 | Pass | None |
| assets/courses/numerics/u1.en.json / Unit 1 | Flashcard 1.14 | 5.55 × 10⁻¹⁷ | 5.55112e-17 | Pass | None |
| assets/courses/numerics/u1.en.json / Unit 1 | Flashcard 1.18 | 0.00517 | 0.00517092 | Pass | None |
| assets/courses/numerics/u1.en.json / Unit 1 | Flashcard 1.19 | 4.02 × 10⁻⁴ | 0.000402499 | Pass | None |
| assets/courses/numerics/u2.en.json / Unit 2 | Flashcard 2.12 | 20 | 20 | Pass | None |
| assets/courses/numerics/u2.en.json / Unit 2 | Flashcard 2.14 | 1.5214 | 1.52138 | Pass | None |
| assets/courses/numerics/u2.en.json / Unit 2 | Flashcard 2.15 | 0.7391 | 0.739085 | Pass | None |
| assets/courses/numerics/u2.en.json / Unit 2 | Flashcard 2.16 | 1.414216 | 1.41422 | Pass | None |
| assets/courses/numerics/u3.en.json / Unit 3 | Flashcard 3.15 | 40,002 | 40002 | Pass | None |
| assets/courses/numerics/u3.en.json / Unit 3 | Flashcard 3.18 | 6.67 × 10⁸ | 6.66667e+08 | Pass | None |
| assets/courses/numerics/u4.en.json / Unit 4 | Flashcard 4.18 | About 3.0 | 3.01775 | Pass | None |
| assets/courses/numerics/u4.en.json / Unit 4 | Flashcard 4.19 | About 383 | 383.254 | Pass | None |
| assets/courses/numerics/u4.en.json / Unit 4 | Flashcard 4.20 | 1.5 × 10¹⁷ | 1.46689e+17 | Pass | None |
| assets/courses/numerics/u4.en.json / Unit 4 | Flashcard 4.15 | About 6 | 6 | Pass | None |
| assets/courses/numerics/u5.en.json / Unit 5 | Flashcard 5.11 | 1.613 | 1.61318 | Pass | None |
| assets/courses/numerics/u5.en.json / Unit 5 | Flashcard 5.12 | 415.0 | 415.007 | Pass | None |
| assets/courses/numerics/u5.en.json / Unit 5 | Flashcard 5.13 | 426.0 | 426.045 | Pass | None |
| assets/courses/numerics/u5.en.json / Unit 5 | Flashcard 5.14 | 316.91 | 316.91 | Pass | None |
| assets/courses/numerics/u5.en.json / Unit 5 | Flashcard 5.15 | 427.35 | 427.35 | Pass | None |
| assets/courses/numerics/u6.en.json / Unit 6 | Flashcard 6.7 | 1.49 × 10⁻⁸ | 1.49012e-08 | Pass | None |
| assets/courses/numerics/u6.en.json / Unit 6 | Flashcard 6.8 | 6.06 × 10⁻⁶ | 6.05545e-06 | Pass | None |
| assets/courses/numerics/u6.en.json / Unit 6 | Flashcard 6.17 | 0.4974 | 0.497364 | Pass | None |
| assets/courses/numerics/u6.en.json / Unit 6 | Flashcard 6.18 | 0.5394 | 0.539402 | Pass | None |
| assets/courses/numerics/u7.en.json / Unit 7 | Flashcard 7.12 | 1.72722 | 1.72722 | Pass | None |
| assets/courses/numerics/u7.en.json / Unit 7 | Flashcard 7.13 | 1.718319 | 1.71832 | Pass | None |
| assets/courses/numerics/u7.en.json / Unit 7 | Flashcard 7.14 | 1.71828 | 1.71828 | Pass | None |
| assets/courses/numerics/u8.en.json / Unit 8 | Flashcard 8.13 | 0.34868 | 0.348678 | Pass | None |
| assets/courses/numerics/u8.en.json / Unit 8 | Flashcard 8.20 | h < 0.04 | 0.04 | Pass | None |
| assets/courses/numerics/u9.en.json / Unit 9 | Flashcard 9.11 | 2.09 | 2.08642 | Pass | None |
| assets/courses/numerics/u9.en.json / Unit 9 | Flashcard 9.12 | 3.01 | 3.01372 | Pass | None |
| assets/courses/numerics/u9.en.json / Unit 9 | Flashcard 9.19 | About 6.3 | 6.2963 | Pass | None |
| assets/courses/numerics/u10.en.json / Unit 10 | Flashcard 10.1 | 0.618 | 0.618034 | Pass | None |
| assets/courses/numerics/u10.en.json / Unit 10 | Flashcard 10.2 | 0.0081 | 0.00813062 | Pass | None |
| assets/courses/numerics/u10.en.json / Unit 10 | Flashcard 10.17 | 29 | 29 | Pass | None |
| assets/courses/numerics/u10.en.json / Unit 10 | Flashcard 10.18 | 49 | 49 | Pass | None |
| Numerical_Methods.html / Lab A | Data table, 8 cells | Machine epsilon (double), 2.22 × 10⁻¹⁶; e, 5 terms, 2.70833; e, 10 terms, 2.7182815; e, 2.7182818 | the same, cell by cell | Pass | None |
| Numerical_Methods.html / Lab B | Data table, 8 cells | 1, 0.750364; 2, 0.739113; 3, 0.739085133; 4, 0.739085133 | the same, cell by cell | Pass | None |
| Numerical_Methods.html / Lab C | Data table, 9 cells | Line, slope 1.613 ppm/yr, 415.0; Quadratic, 0.01338 ppm/yr², 426.0; NOAA 2025, —, 427.35 | the same, cell by cell | Pass | None |
| Numerical_Methods.html / Lab D | Data table, 6 cells | Trapezoidal, 1.89612, −0.10388; Simpson, 2.00456, +0.00456 | the same, cell by cell | Pass | None |
| Numerical_Methods.html / Lab E | Data table, 10 cells | Euler, 0.2, −0.0402; Euler, 0.1, −0.0192; Euler, 0.05, −0.00939; RK4, 0.2, 5.80 × 10⁻⁶; RK4, 0.1, 3.33 × 10⁻⁷ | the same, cell by cell | Pass | None |
| Numerical_Methods.html / Lab F | Data table, 6 cells | r = 0.25, 50.0, 16.7; r = 0.6, −20.0, 290.5 | the same, cell by cell | Pass | None |
| Numerical_Methods.html / second method | √2 after three Newton steps against the 50-digit root | 1.41421 | 1.41422 | Pass | None |
| Numerical_Methods.html / second method | root of x³ − x − 2: bisection against Cardano’s formula | 1.52138 | 1.52138 | Pass | None |
| Numerical_Methods.html / second method | small root of x² − 400x + 4: product of the roots | 4 | 4 | Pass | None |
| Numerical_Methods.html / second method | cos 0.3 from its series in 50 digits against the library | 0.955336 | 0.955336 | Pass | None |
| Numerical_Methods.html / second method | order of the secant method, from the errors of x² − 2 | 1.61803 | 1.66662 | Pass | None |
| Numerical_Methods.html / second method | κ of [[1, 1], [1, 1.0001]]: largest stretch of A times that of its inverse | 40002 | 40002 | Pass | None |
| Numerical_Methods.html / second method | flops of LU counted one by one, n = 1000, against 2n³/3 | 6.66667e+08 | 6.66166e+08 | Pass | None |
| Numerical_Methods.html / second method | Jacobi spectral radius of [[4, 1], [1, 3]]: decay of the error against √(1/12) | 0.288675 | 0.288675 | Pass | None |
| Numerical_Methods.html / second method | Gauss–Seidel for [[5, 1], [1, 4]]: decay of the error against 1/20 | 0.05 | 0.05 | Pass | None |
| Numerical_Methods.html / second method | CO₂ slope from sums of deviations | 1.61318 | 1.61318 | Pass | None |
| Numerical_Methods.html / second method | CO₂ intercept by search for the least sum of squares | 310.15 | 310.15 | Pass | None |
| Numerical_Methods.html / second method | quadratic 2025 value from orthogonal polynomials on seven points | 426.045 | 426.045 | Pass | None |
| Numerical_Methods.html / second method | best forward step: the h with the least error for f = eˣ at 0, by search (power of ten) | -8 | -8 | Pass | None |
| Numerical_Methods.html / second method | Simpson n = 8 against one Romberg step | 1.71828 | 1.71828 | Pass | None |
| Numerical_Methods.html / second method | Gauss points from integrating x² exactly: x² = 1/3 | 0.666667 | 0.666667 | Pass | None |
| Numerical_Methods.html / second method | distance check: Simpson equals the integral of the fitted parabolas (m) | 66.6667 | 66.6667 | Pass | None |
| Numerical_Methods.html / second method | π from Simpson with 200 intervals | 3.14159 | 3.14159 | Pass | None |
| Numerical_Methods.html / second method | RK4 step against the Taylor sum to h⁴ (h = 0.5) | 0.606771 | 0.606771 | Pass | None |
| Numerical_Methods.html / second method | falling object by 10⁵ tiny Euler steps (m/s) | 7.71987 | 7.71988 | Pass | None |
| Numerical_Methods.html / second method | explicit heat limit found by running the rod: largest r that does not grow | 0.53 | 0.53 | Pass | None |
| Numerical_Methods.html / second method | plate: average of the top and bottom rows is 25 °C by symmetry | 25 | 25 | Pass | None |
| Numerical_Methods.html / second method | minimum of x⁴ − 3x by golden-section search | 0.90856 | 0.90856 | Pass | None |
| Numerical_Methods.html / second method | eigenvalue of [[2, 1], [1, 2]] from its characteristic equation | 3 | 3 | Pass | None |
| Numerical_Methods.html / second method | Amdahl: time on 100 processors, 5 s serial + 95 s shared | 16.8067 | 16.8067 | Pass | None |
| Numerical_Methods.html / second method | hours of computing per forecast day, 40,000 s | 11.1 | 11.1111 | Pass | None |
| Numerical_Methods.html / second method | times faster than real time | 2.16 | 2.16 | Pass | None |
| Numerical_Methods.html / second method | entries in a full matrix for 383 million unknowns | 1.5e+17 | 1.46884e+17 | Pass | None |
| Numerical_Methods.html / second method | CO₂ rise, November 2025 to November 2026 (ppm) | 2.72 | 2.72 | Pass | None |
