# Probability & Statistics (MATH 350), English: verification

First-principles check by Claude, Dec 28 2026, under SCIENTIFIC_VERIFICATION_AGREEMENT.md. Made with `python3 scripts/courses/probstat_plus/checks.py --table`; the commit reviewed is the head of the pull request.

Result: 457 item-bound values, 151 printed steps, 73 formula slots, 42 lab cells, 2770 texts, 200 keys and 200 cards match the built page and banks; 29 second-route checks agree; 20 of 20 planted errors caught; 172 legacy checks pass

Not checked here: playing the ten films. Their IDs, titles and posters were confirmed by the film-posters workflow, run 52352056589. Lengths were read on YouTube; upload years were worked out from the ages it shows.

## 1. Corrections to inherited content

| Where | Before | Now | Why |
|---|---|---|---|
| Unit 3, How this helps | "the chance an earthquake is followed by a larger one nearby within a week is about 5%" | Removed; the USGS magnitude 7 figures (51% and 46%) are given | The statement is not on the USGS page cited |
| Unit 8, How this helps | Every strong El Niño season since 1950 was below normal | Almost all were; 1965 was near normal | The NOAA page contradicts itself and names 1965 as near normal |
| Units 7, 8, 10 | 2026 outlook in the present tense | Past tense, dated August 6, 2026 | The season has ended; no outcome is claimed |
| Lab A | CO₂ of 426.07 ppm in September 2026 | 429.18 ppm in November 2026 | Current month on the NOAA page |
| Lab C | Range 0.232 to 0.288 | 0.233 to 0.288 | 0.26030 − 2 × 0.013876 = 0.23255; the old value came from rounded inputs |
| Lab E | b₀ = 310.15, b₁ = 1.613 in the residual step | 310.150 and 1.6132, with Sxy = 4516.9 | The printed inputs did not give the printed 7.27 |
| Example 7.1 | Margin 0.700 | 0.70 | The full-precision value is 0.7006 |
| Example 6.3 | About 384 runs | 385 runs | A sample size is rounded up; Unit 7 already said 385 |
| Example 8.1 | "reject H₀" only | Assumptions stated, p = 0.034, "moderate evidence" | Five yearly values; independence and normality are assumed |
| Example 8.3 | "strong evidence the high-activity era is real" | Weaker than it looks, with the reasons | 1995 was chosen after seeing the data, and neighbouring seasons are not fully independent |
| Unit 4, How this helps | Storm center "outside the cone about one time in three" | At any one forecast time, outside its circle | The two-thirds applies to each circle, not to the whole track |
| Unit 2, How this helps | 26% for "a 30-year home in that zone" | A home exactly at the edge of the zone; lower homes face more | The 1% chance applies at the edge |
| Unit 3, How this helps | "yearly rate of about 4%" | About 4% for the Bay region and 3% for the Los Angeles region | One figure was given for two regions |
| Units 2, 5, 6, 7, 10 and the formula sheet | Formulas without their conditions | Independent trials or parts, constant rate, finite standard deviation, large n, roughly normal data | Each result holds only under its condition |
| Unit 10 | Risk is reduced "only if failures are independent" | Redundancy lowers probability, but far less under a common cause; risk as expected yearly loss | The old sentence applied independence to warnings too |
| Units 6 and glossary | "Sample means become normal" | Means of large independent samples are approximately normal | Overstated |
| Banner | z = x-x̄/s | z = (x − x̄)/s | Brackets were missing, so the formula was wrong |
| Reading links | "Free MIT lectures" for 18.05 | Readings and problem sets | The MIT 18.05 (Spring 2022) page has no lecture videos |
| USGS flood link | Old address | Current address | The old one redirects |
| New Examples 1.4, 2.4, 5.4, 10.4, 10.5 | Named in the unit summaries, never worked | Quartiles and outliers, counting, normal areas, Weibull life, risk | Coverage |

## 2. Every checked value (492 rows)

| File / Section | Item Checked | Published Value | Recalculated Value | Status (Pass / Fail) | Fix Required |
|---|---|---|---|---|---|
| Probability_Statistics.html / Unit 1 | Example 1.1 | Sum = 13.14 | 13.14 | Pass | None |
| Probability_Statistics.html / Unit 1 | Example 1.1 | Mean 2.628 | 2.628 | Pass | None |
| Probability_Statistics.html / Unit 1 | Example 1.1 | median 2.55 | 2.55 | Pass | None |
| Probability_Statistics.html / Unit 1 | Example 1.1 | divide by 5 | 5 | Pass | None |
| Probability_Statistics.html / Unit 1 | Example 1.2 | Range 1.41 | 1.41 | Pass | None |
| Probability_Statistics.html / Unit 1 | Example 1.2 | s = 0.564 | 0.564243 | Pass | None |
| Probability_Statistics.html / Unit 1 | Example 1.3 | z = 1.60 | 1.5986 | Pass | None |
| Probability_Statistics.html / Unit 1 | Example 1.4 | median is 13 | 13 | Pass | None |
| Probability_Statistics.html / Unit 1 | Example 1.4 | Q1 = 12 | 12 | Pass | None |
| Probability_Statistics.html / Unit 1 | Example 1.4 | Q3 = 15.5 | 15.5 | Pass | None |
| Probability_Statistics.html / Unit 1 | Example 1.4 | = 3.5 | 3.5 | Pass | None |
| Probability_Statistics.html / Unit 1 | Example 1.4 | = 6.75 | 6.75 | Pass | None |
| Probability_Statistics.html / Unit 1 | Example 1.4 | = 20.75 | 20.75 | Pass | None |
| Probability_Statistics.html / Unit 1 | Example 1.4 | above 20.75 | 20.75 | Pass | None |
| Probability_Statistics.html / Unit 2 | Example 2.1 | = 0.740 | 0.7397 | Pass | None |
| Probability_Statistics.html / Unit 2 | Example 2.1 | 26.0 | 26.03 | Pass | None |
| Probability_Statistics.html / Unit 2 | Example 2.2 | 63.4 | 63.3968 | Pass | None |
| Probability_Statistics.html / Unit 2 | Example 2.3 | 45.5 | 45.4516 | Pass | None |
| Probability_Statistics.html / Unit 2 | Example 2.4 | 56 | 56 | Pass | None |
| Probability_Statistics.html / Unit 2 | Example 2.4 | and 336 | 336 | Pass | None |
| Probability_Statistics.html / Unit 3 | Example 3.1 | = 0.068 | 0.068 | Pass | None |
| Probability_Statistics.html / Unit 3 | Example 3.1 | 27.9 | 27.9412 | Pass | None |
| Probability_Statistics.html / Unit 3 | Example 3.2 | λ = 0.0424 | 0.0424322 | Pass | None |
| Probability_Statistics.html / Unit 3 | Example 3.3 | 4.15 | 4.15445 | Pass | None |
| Probability_Statistics.html / Unit 4 | Example 4.1 | E = 6 | 6 | Pass | None |
| Probability_Statistics.html / Unit 4 | Example 4.1 | = 2.60 | 2.60123 | Pass | None |
| Probability_Statistics.html / Unit 4 | Example 4.2 | 27.3 | 27.3129 | Pass | None |
| Probability_Statistics.html / Unit 4 | Example 4.2 | × 0.0878 | 0.0877915 | Pass | None |
| Probability_Statistics.html / Unit 4 | Example 4.2 | × 0.0370 | 0.037037 | Pass | None |
| Probability_Statistics.html / Unit 4 | Example 4.2 | = 84 | 84 | Pass | None |
| Probability_Statistics.html / Unit 4 | Example 4.3 | = 36.8 | 36.7879 | Pass | None |
| Probability_Statistics.html / Unit 4 | Example 4.3 | = 26.4 | 26.4241 | Pass | None |
| Probability_Statistics.html / Unit 5 | Example 5.1 | 0.8413 | 0.841345 | Pass | None |
| Probability_Statistics.html / Unit 5 | Example 5.1 | 68.3 | 68.2689 | Pass | None |
| Probability_Statistics.html / Unit 5 | Example 5.2 | Mean 23.6 | 23.567 | Pass | None |
| Probability_Statistics.html / Unit 5 | Example 5.2 | median 16.3 | 16.3354 | Pass | None |
| Probability_Statistics.html / Unit 5 | Example 5.3 | 5 | 5 | Pass | None |
| Probability_Statistics.html / Unit 5 | Example 5.3 | and 500 | 500 | Pass | None |
| Probability_Statistics.html / Unit 5 | Example 5.4 | = 0.1056 | 0.10565 | Pass | None |
| Probability_Statistics.html / Unit 5 | Example 5.4 | About 10.6 | 10.565 | Pass | None |
| Probability_Statistics.html / Unit 5 | Example 5.4 | = −1.25 | -1.25 | Pass | None |
| Probability_Statistics.html / Unit 6 | Example 6.1 | SE = 2 | 2 | Pass | None |
| Probability_Statistics.html / Unit 6 | Example 6.2 | SE = 0.342 | 0.341565 | Pass | None |
| Probability_Statistics.html / Unit 6 | Example 6.2 | σ = 1.708 | 1.70783 | Pass | None |
| Probability_Statistics.html / Unit 6 | Example 6.3 | 385 | 385 | Pass | None |
| Probability_Statistics.html / Unit 6 | Example 6.3 | = 384.2 | 384.16 | Pass | None |
| Probability_Statistics.html / Unit 7 | Example 7.1 | = 0.70 | 0.7006 | Pass | None |
| Probability_Statistics.html / Unit 7 | Example 7.1 | ± 0.70 | 0.7006 | Pass | None |
| Probability_Statistics.html / Unit 7 | Example 7.1 | from 1.93 | 1.9274 | Pass | None |
| Probability_Statistics.html / Unit 7 | Example 7.1 | to 3.33 | 3.3286 | Pass | None |
| Probability_Statistics.html / Unit 7 | Example 7.1 | t = 2.776 | 2.77645 | Pass | None |
| Probability_Statistics.html / Unit 7 | Example 7.2 | = 0.710 | 0.709677 | Pass | None |
| Probability_Statistics.html / Unit 7 | Example 7.2 | = 0.0815 | 0.0815249 | Pass | None |
| Probability_Statistics.html / Unit 7 | Example 7.2 | = 0.160 | 0.159789 | Pass | None |
| Probability_Statistics.html / Unit 7 | Example 7.2 | from 0.55 | 0.549889 | Pass | None |
| Probability_Statistics.html / Unit 7 | Example 7.2 | to 0.87 | 0.869466 | Pass | None |
| Probability_Statistics.html / Unit 7 | Example 7.3 | (384.2 | 384.16 | Pass | None |
| Probability_Statistics.html / Unit 7 | Example 7.3 | About 385 | 385 | Pass | None |
| Probability_Statistics.html / Unit 8 | Example 8.1 | = 2.49 | 2.48873 | Pass | None |
| Probability_Statistics.html / Unit 8 | Example 8.1 | t = 2.49 | 2.48873 | Pass | None |
| Probability_Statistics.html / Unit 8 | Example 8.1 | is 0.034 | 0.0337879 | Pass | None |
| Probability_Statistics.html / Unit 8 | Example 8.1 | cutoff of 2.132 | 2.13185 | Pass | None |
| Probability_Statistics.html / Unit 8 | Example 8.2 | About 10.3 | 10.3333 | Pass | None |
| Probability_Statistics.html / Unit 8 | Example 8.2 | reports 22 | 22 | Pass | None |
| Probability_Statistics.html / Unit 8 | Example 8.3 | 2.06 × 10⁻⁵ | 2.06115e-05 | Pass | None |
| Probability_Statistics.html / Unit 9 | Example 9.1 | x̄ = 30 | 30 | Pass | None |
| Probability_Statistics.html / Unit 9 | Example 9.1 | ȳ = 358.55 | 358.546 | Pass | None |
| Probability_Statistics.html / Unit 9 | Example 9.1 | ŷ = 310.15 | 310.15 | Pass | None |
| Probability_Statistics.html / Unit 9 | Example 9.1 | + 1.613 | 1.61318 | Pass | None |
| Probability_Statistics.html / Unit 9 | Example 9.2 | r = 0.990 | 0.989584 | Pass | None |
| Probability_Statistics.html / Unit 9 | Example 9.2 | R² = 0.979 | 0.979277 | Pass | None |
| Probability_Statistics.html / Unit 9 | Example 9.3 | R² = 0.979 | 0.979277 | Pass | None |
| Probability_Statistics.html / Unit 10 | Example 10.1 | R = 0.9703 | 0.970299 | Pass | None |
| Probability_Statistics.html / Unit 10 | Example 10.2 | R = 0.99 | 0.99 | Pass | None |
| Probability_Statistics.html / Unit 10 | Example 10.3 | R = 0.980 | 0.980199 | Pass | None |
| Probability_Statistics.html / Unit 10 | Example 10.4 | = 0.04 | 0.04 | Pass | None |
| Probability_Statistics.html / Unit 10 | Example 10.4 | R = 0.961 | 0.960789 | Pass | None |
| Probability_Statistics.html / Unit 10 | Example 10.5 | $800 | 800 | Pass | None |
| Probability_Statistics.html / Unit 10 | Example 10.5 | saving of $200 | 200 | Pass | None |
| Probability_Statistics.html / Unit 1 | Practice 1.1 | (2.628 | 2.628 | Pass | None |
| Probability_Statistics.html / Unit 1 | Practice 1.1 | vs 2.55 | 2.55 | Pass | None |
| Probability_Statistics.html / Unit 2 | Practice 2.1 | = 11.3 | 11.3293 | Pass | None |
| Probability_Statistics.html / Unit 2 | Practice 2.2 | = 84 | 84 | Pass | None |
| Probability_Statistics.html / Unit 2 | Practice 2.3 | same 1 | 1 | Pass | None |
| Probability_Statistics.html / Unit 3 | Practice 3.1 | = 34.6 | 34.5787 | Pass | None |
| Probability_Statistics.html / Unit 3 | Practice 3.1 | 0.424 | 0.424322 | Pass | None |
| Probability_Statistics.html / Unit 3 | Practice 3.2 | = 0.0305 | 0.030543 | Pass | None |
| Probability_Statistics.html / Unit 3 | Practice 3.3 | (2 | 2 | Pass | None |
| Probability_Statistics.html / Unit 4 | Practice 4.1 | = 1.414 | 1.41421 | Pass | None |
| Probability_Statistics.html / Unit 4 | Practice 4.2 | = 100 | 100 | Pass | None |
| Probability_Statistics.html / Unit 4 | Practice 4.3 | = 63.2 | 63.2121 | Pass | None |
| Probability_Statistics.html / Unit 4 | Practice 4.3 | binomial 63.4 | 63.3968 | Pass | None |
| Probability_Statistics.html / Unit 5 | Practice 5.1 | 0.0668 | 0.0668072 | Pass | None |
| Probability_Statistics.html / Unit 5 | Practice 5.2 | 95.4 | 95.45 | Pass | None |
| Probability_Statistics.html / Unit 5 | Practice 5.3 | 0.975 | 0.975002 | Pass | None |
| Probability_Statistics.html / Unit 6 | Practice 6.1 | 0.171 | 0.170783 | Pass | None |
| Probability_Statistics.html / Unit 6 | Practice 6.4 | = 3.92 | 3.92 | Pass | None |
| Probability_Statistics.html / Unit 7 | Practice 7.3 | range in 7 | 7 | Pass | None |
| Probability_Statistics.html / Unit 7 | Practice 7.4 | (0.080 | 0.0798944 | Pass | None |
| Probability_Statistics.html / Unit 8 | Practice 8.1 | z = 4.45 | 4.445 | Pass | None |
| Probability_Statistics.html / Unit 9 | Practice 9.2 | 415.0 | 415.007 | Pass | None |
| Probability_Statistics.html / Unit 9 | Practice 9.2 | 427.35 | 427.35 | Pass | None |
| Probability_Statistics.html / Unit 10 | Practice 10.1 | = 0.999 | 0.999 | Pass | None |
| Probability_Statistics.html / Unit 10 | Practice 10.2 | = 0.891 | 0.891 | Pass | None |
| Probability_Statistics.html / Unit 10 | Practice 10.3 | = 0.916 | 0.916127 | Pass | None |
| Probability_Statistics.html / Unit 10 | Practice 10.4 | 0.9975 | 0.9975 | Pass | None |
| Probability_Statistics.html / Unit 1 | Try it 1.1 | Sum = 14.0 | 14 | Pass | None |
| Probability_Statistics.html / Unit 1 | Try it 1.1 | Mean 2.80 | 2.8 | Pass | None |
| Probability_Statistics.html / Unit 1 | Try it 1.1 | median 2.3 | 2.3 | Pass | None |
| Probability_Statistics.html / Unit 1 | Try it 1.1 | mean 2.25 | 2.25 | Pass | None |
| Probability_Statistics.html / Unit 1 | Try it 1.2 | = 11 | 11 | Pass | None |
| Probability_Statistics.html / Unit 1 | Try it 1.2 | add to 20 | 20 | Pass | None |
| Probability_Statistics.html / Unit 1 | Try it 1.2 | = 2.582 | 2.58199 | Pass | None |
| Probability_Statistics.html / Unit 1 | Try it 1.2 | s = 2.58 | 2.58199 | Pass | None |
| Probability_Statistics.html / Unit 1 | Try it 1.2 | given 2.24 | 2.23607 | Pass | None |
| Probability_Statistics.html / Unit 1 | Try it 1.3 | = 2.125 | 2.125 | Pass | None |
| Probability_Statistics.html / Unit 1 | Try it 1.3 | about 2.1 | 2.125 | Pass | None |
| Probability_Statistics.html / Unit 1 | Try it 1.4 | = 5.5 | 5.5 | Pass | None |
| Probability_Statistics.html / Unit 1 | Try it 1.4 | = 9.5 | 9.5 | Pass | None |
| Probability_Statistics.html / Unit 1 | Try it 1.4 | = 4.0 | 4 | Pass | None |
| Probability_Statistics.html / Unit 1 | Try it 1.4 | = −0.5 | -0.5 | Pass | None |
| Probability_Statistics.html / Unit 1 | Try it 1.4 | = 15.5 | 15.5 | Pass | None |
| Probability_Statistics.html / Unit 1 | Try it 1.4 | above 15.5 | 15.5 | Pass | None |
| Probability_Statistics.html / Unit 2 | Try it 2.1 | = 0.44 | 0.44 | Pass | None |
| Probability_Statistics.html / Unit 2 | Try it 2.1 | 0.8 = 0.44 | 0.44 | Pass | None |
| Probability_Statistics.html / Unit 2 | Try it 2.2 | = 0.544 | 0.543794 | Pass | None |
| Probability_Statistics.html / Unit 2 | Try it 2.2 | = 0.456 | 0.456206 | Pass | None |
| Probability_Statistics.html / Unit 2 | Try it 2.2 | About 45.6 | 45.6206 | Pass | None |
| Probability_Statistics.html / Unit 2 | Try it 2.3 | = 148.3 | 148.284 | Pass | None |
| Probability_Statistics.html / Unit 2 | Try it 2.3 | 149 | 149 | Pass | None |
| Probability_Statistics.html / Unit 2 | Try it 2.4 |  = 0.4927 | 0.492703 | Pass | None |
| Probability_Statistics.html / Unit 2 | Try it 2.4 | = 0.5073 | 0.507297 | Pass | None |
| Probability_Statistics.html / Unit 2 | Try it 2.4 | About 50.7 | 50.7297 | Pass | None |
| Probability_Statistics.html / Unit 2 | Try it 2.4 | = 253 | 253 | Pass | None |
| Probability_Statistics.html / Unit 3 | Try it 3.1 | = 44 | 44 | Pass | None |
| Probability_Statistics.html / Unit 3 | Try it 3.1 | = 0.545 | 0.545455 | Pass | None |
| Probability_Statistics.html / Unit 3 | Try it 3.1 | About 0.545 | 0.545455 | Pass | None |
| Probability_Statistics.html / Unit 3 | Try it 3.1 | from 0.30 | 0.3 | Pass | None |
| Probability_Statistics.html / Unit 3 | Try it 3.2 | = 0.032 | 0.032 | Pass | None |
| Probability_Statistics.html / Unit 3 | Try it 3.2 | = 0.625 | 0.625 | Pass | None |
| Probability_Statistics.html / Unit 3 | Try it 3.2 | 3.2 | 3.2 | Pass | None |
| Probability_Statistics.html / Unit 3 | Try it 3.2 | but 62.5 | 62.5 | Pass | None |
| Probability_Statistics.html / Unit 3 | Try it 3.3 | 0.95 × 0.2794 | 0.279412 | Pass | None |
| Probability_Statistics.html / Unit 3 | Try it 3.3 | 0.05 × 0.7206 | 0.720588 | Pass | None |
| Probability_Statistics.html / Unit 3 | Try it 3.3 | = 0.3015 | 0.301471 | Pass | None |
| Probability_Statistics.html / Unit 3 | Try it 3.3 | = 0.880 | 0.880488 | Pass | None |
| Probability_Statistics.html / Unit 3 | Try it 3.3 | About 88 | 88.0488 | Pass | None |
| Probability_Statistics.html / Unit 3 | Try it 3.4 | = 0.02378 | 0.0237783 | Pass | None |
| Probability_Statistics.html / Unit 3 | Try it 3.4 | = 0.695 | 0.695449 | Pass | None |
| Probability_Statistics.html / Unit 3 | Try it 3.4 | λ = 0.0238 | 0.0237783 | Pass | None |
| Probability_Statistics.html / Unit 3 | Try it 3.4 | about 69.5 | 69.5449 | Pass | None |
| Probability_Statistics.html / Unit 4 | Try it 4.1 | Mean 0.75 | 0.75 | Pass | None |
| Probability_Statistics.html / Unit 4 | Try it 4.1 | = 1.35 | 1.35 | Pass | None |
| Probability_Statistics.html / Unit 4 | Try it 4.1 | = 0.7875 | 0.7875 | Pass | None |
| Probability_Statistics.html / Unit 4 | Try it 4.1 | deviation 0.887 | 0.887412 | Pass | None |
| Probability_Statistics.html / Unit 4 | Try it 4.2 | = 0.1488 | 0.148803 | Pass | None |
| Probability_Statistics.html / Unit 4 | Try it 4.2 | = 0.4305 | 0.430467 | Pass | None |
| Probability_Statistics.html / Unit 4 | Try it 4.2 | = 0.3826 | 0.382638 | Pass | None |
| Probability_Statistics.html / Unit 4 | Try it 4.2 | = 0.1869 | 0.186895 | Pass | None |
| Probability_Statistics.html / Unit 4 | Try it 4.2 | 14.9 | 14.8803 | Pass | None |
| Probability_Statistics.html / Unit 4 | Try it 4.2 | and 18.7 | 18.6895 | Pass | None |
| Probability_Statistics.html / Unit 4 | Try it 4.3 | = 0.224 | 0.224042 | Pass | None |
| Probability_Statistics.html / Unit 4 | Try it 4.3 | = 0.4232 | 0.42319 | Pass | None |
| Probability_Statistics.html / Unit 4 | Try it 4.3 | = 0.5768 | 0.57681 | Pass | None |
| Probability_Statistics.html / Unit 4 | Try it 4.3 | 22.4 | 22.4042 | Pass | None |
| Probability_Statistics.html / Unit 4 | Try it 4.3 | and 57.7 | 57.681 | Pass | None |
| Probability_Statistics.html / Unit 4 | Try it 4.4 | Mean wait = 1/0.04 = 25 | 25 | Pass | None |
| Probability_Statistics.html / Unit 4 | Try it 4.4 | = 0.0369 | 0.036864 | Pass | None |
| Probability_Statistics.html / Unit 4 | Try it 4.4 | = 0.360 | 0.360397 | Pass | None |
| Probability_Statistics.html / Unit 4 | Try it 4.4 | 3.69 | 3.6864 | Pass | None |
| Probability_Statistics.html / Unit 4 | Try it 4.4 | and 36.0 | 36.0397 | Pass | None |
| Probability_Statistics.html / Unit 5 | Try it 5.1 | = 6 | 6 | Pass | None |
| Probability_Statistics.html / Unit 5 | Try it 5.1 | = 0.25 | 0.25 | Pass | None |
| Probability_Statistics.html / Unit 5 | Try it 5.1 | a 25 | 25 | Pass | None |
| Probability_Statistics.html / Unit 5 | Try it 5.2 | = 0.8944 | 0.89435 | Pass | None |
| Probability_Statistics.html / Unit 5 | Try it 5.2 | − 0.1056 | 0.10565 | Pass | None |
| Probability_Statistics.html / Unit 5 | Try it 5.2 | About 78.9 | 78.87 | Pass | None |
| Probability_Statistics.html / Unit 5 | Try it 5.3 | = 0.95 | 0.950015 | Pass | None |
| Probability_Statistics.html / Unit 5 | Try it 5.3 | = 413.2 | 413.159 | Pass | None |
| Probability_Statistics.html / Unit 5 | Try it 5.3 | About 413 | 413.159 | Pass | None |
| Probability_Statistics.html / Unit 5 | Try it 5.4 | = 0.368 | 0.367879 | Pass | None |
| Probability_Statistics.html / Unit 5 | Try it 5.4 | = 0.239 | 0.238651 | Pass | None |
| Probability_Statistics.html / Unit 5 | Try it 5.4 | = 346.6 | 346.574 | Pass | None |
| Probability_Statistics.html / Unit 5 | Try it 5.4 | 36.8 | 36.7879 | Pass | None |
| Probability_Statistics.html / Unit 5 | Try it 5.4 | 23.9 | 23.8651 | Pass | None |
| Probability_Statistics.html / Unit 5 | Try it 5.4 | about 347 | 346.574 | Pass | None |
| Probability_Statistics.html / Unit 6 | Try it 6.1 | SE = 2.0 | 2 | Pass | None |
| Probability_Statistics.html / Unit 6 | Try it 6.1 | and 144 | 144 | Pass | None |
| Probability_Statistics.html / Unit 6 | Try it 6.2 | = 0.1587 | 0.158655 | Pass | None |
| Probability_Statistics.html / Unit 6 | Try it 6.2 | About 15.9 | 15.8655 | Pass | None |
| Probability_Statistics.html / Unit 6 | Try it 6.3 | 0.124 | 0.124 | Pass | None |
| Probability_Statistics.html / Unit 6 | Try it 6.3 | = 0.0033 | 0.00329582 | Pass | None |
| Probability_Statistics.html / Unit 6 | Try it 6.3 | error of 0.0033 | 0.00329582 | Pass | None |
| Probability_Statistics.html / Unit 6 | Try it 6.4 | = 5 | 5 | Pass | None |
| Probability_Statistics.html / Unit 6 | Try it 6.4 | = 0.0287 | 0.0287166 | Pass | None |
| Probability_Statistics.html / Unit 6 | Try it 6.4 | About 2.9 | 2.87166 | Pass | None |
| Probability_Statistics.html / Unit 6 | Try it 6.4 | is 0.0284 | 0.028444 | Pass | None |
| Probability_Statistics.html / Unit 7 | Try it 7.1 | = 0.379 | 0.379473 | Pass | None |
| Probability_Statistics.html / Unit 7 | Try it 7.1 | t = 2.262 | 2.26216 | Pass | None |
| Probability_Statistics.html / Unit 7 | Try it 7.1 | = 0.858 | 0.858428 | Pass | None |
| Probability_Statistics.html / Unit 7 | Try it 7.1 | ± 0.86 | 0.858428 | Pass | None |
| Probability_Statistics.html / Unit 7 | Try it 7.1 | or 23.4 | 23.4416 | Pass | None |
| Probability_Statistics.html / Unit 7 | Try it 7.1 | to 25.2 | 25.1584 | Pass | None |
| Probability_Statistics.html / Unit 7 | Try it 7.2 | = 0.02828 | 0.0282843 | Pass | None |
| Probability_Statistics.html / Unit 7 | Try it 7.2 | = 0.0554 | 0.0554372 | Pass | None |
| Probability_Statistics.html / Unit 7 | Try it 7.2 | ± 0.055 | 0.0554372 | Pass | None |
| Probability_Statistics.html / Unit 7 | Try it 7.2 | or 34.5 | 34.4563 | Pass | None |
| Probability_Statistics.html / Unit 7 | Try it 7.2 | to 45.5 | 45.5437 | Pass | None |
| Probability_Statistics.html / Unit 7 | Try it 7.3 | = 138.3 | 138.298 | Pass | None |
| Probability_Statistics.html / Unit 7 | Try it 7.3 | 139 | 139 | Pass | None |
| Probability_Statistics.html / Unit 7 | Try it 7.4 | = 896.4 | 896.373 | Pass | None |
| Probability_Statistics.html / Unit 7 | Try it 7.4 | 897 | 897 | Pass | None |
| Probability_Statistics.html / Unit 7 | Try it 7.4 | = 1067.1 | 1067.11 | Pass | None |
| Probability_Statistics.html / Unit 7 | Try it 7.4 | or 1068 | 1068 | Pass | None |
| Probability_Statistics.html / Unit 8 | Try it 8.1 | = −1.845 | -1.84466 | Pass | None |
| Probability_Statistics.html / Unit 8 | Try it 8.1 | below 2.262 | 2.26216 | Pass | None |
| Probability_Statistics.html / Unit 8 | Try it 8.1 | interval, 23.4 | 23.4416 | Pass | None |
| Probability_Statistics.html / Unit 8 | Try it 8.1 | to 25.2 | 25.1584 | Pass | None |
| Probability_Statistics.html / Unit 8 | Try it 8.2 | = 0.05 | 0.05 | Pass | None |
| Probability_Statistics.html / Unit 8 | Try it 8.2 | = 1.60 | 1.6 | Pass | None |
| Probability_Statistics.html / Unit 8 | Try it 8.2 | 2 × 0.0548 | 0.0547993 | Pass | None |
| Probability_Statistics.html / Unit 8 | Try it 8.2 | = 0.110 | 0.109599 | Pass | None |
| Probability_Statistics.html / Unit 8 | Try it 8.2 | about 0.11 | 0.109599 | Pass | None |
| Probability_Statistics.html / Unit 8 | Try it 8.2 | far from 50 | 50 | Pass | None |
| Probability_Statistics.html / Unit 8 | Try it 8.3 | = 0.358 | 0.358486 | Pass | None |
| Probability_Statistics.html / Unit 8 | Try it 8.3 | = 0.642 | 0.641514 | Pass | None |
| Probability_Statistics.html / Unit 8 | Try it 8.3 | = 1 | 1 | Pass | None |
| Probability_Statistics.html / Unit 8 | Try it 8.3 | About 64 | 64.1514 | Pass | None |
| Probability_Statistics.html / Unit 8 | Try it 8.4 | = 53.29 | 53.2897 | Pass | None |
| Probability_Statistics.html / Unit 8 | Try it 8.4 | = −0.855 | -0.855146 | Pass | None |
| Probability_Statistics.html / Unit 8 | Try it 8.4 | = 0.804 | 0.803765 | Pass | None |
| Probability_Statistics.html / Unit 8 | Try it 8.4 | about 0.80 | 0.803765 | Pass | None |
| Probability_Statistics.html / Unit 9 | Try it 9.1 | = 7 | 7 | Pass | None |
| Probability_Statistics.html / Unit 9 | Try it 9.1 | = 5 | 5 | Pass | None |
| Probability_Statistics.html / Unit 9 | Try it 9.1 | = 1.4 | 1.4 | Pass | None |
| Probability_Statistics.html / Unit 9 | Try it 9.1 | = 0.5 | 0.5 | Pass | None |
| Probability_Statistics.html / Unit 9 | Try it 9.1 | ŷ = 0.5 | 0.5 | Pass | None |
| Probability_Statistics.html / Unit 9 | Try it 9.1 | + 1.4 | 1.4 | Pass | None |
| Probability_Statistics.html / Unit 9 | Try it 9.2 | = 10 | 10 | Pass | None |
| Probability_Statistics.html / Unit 9 | Try it 9.2 | = 0.990 | 0.989949 | Pass | None |
| Probability_Statistics.html / Unit 9 | Try it 9.2 | = 0.98 | 0.98 | Pass | None |
| Probability_Statistics.html / Unit 9 | Try it 9.2 | r = 0.990 | 0.989949 | Pass | None |
| Probability_Statistics.html / Unit 9 | Try it 9.2 | accounts for 98 | 98 | Pass | None |
| Probability_Statistics.html / Unit 9 | Try it 9.3 | values: 1.9 | 1.9 | Pass | None |
| Probability_Statistics.html / Unit 9 | Try it 9.3 | 1.9, 3.3 | 3.3 | Pass | None |
| Probability_Statistics.html / Unit 9 | Try it 9.3 | 3.3, 4.7 | 4.7 | Pass | None |
| Probability_Statistics.html / Unit 9 | Try it 9.3 | and 6.1 | 6.1 | Pass | None |
| Probability_Statistics.html / Unit 9 | Try it 9.3 | Residuals: 0.1 | 0.1 | Pass | None |
| Probability_Statistics.html / Unit 9 | Try it 9.3 | 0.1, −0.3 | -0.3 | Pass | None |
| Probability_Statistics.html / Unit 9 | Try it 9.3 | −0.3, 0.3 | 0.3 | Pass | None |
| Probability_Statistics.html / Unit 9 | Try it 9.3 | and −0.1 | -0.1 | Pass | None |
| Probability_Statistics.html / Unit 9 | Try it 9.3 | up to 0 | 0 | Pass | None |
| Probability_Statistics.html / Unit 9 | Try it 9.3 | = 0.20 | 0.2 | Pass | None |
| Probability_Statistics.html / Unit 9 | Try it 9.3 | R² = 0.98 | 0.98 | Pass | None |
| Probability_Statistics.html / Unit 9 | Try it 9.4 | = 391.34 | 391.34 | Pass | None |
| Probability_Statistics.html / Unit 9 | Try it 9.4 | = 2.225 | 2.225 | Pass | None |
| Probability_Statistics.html / Unit 9 | Try it 9.4 | = 369.09 | 369.09 | Pass | None |
| Probability_Statistics.html / Unit 9 | Try it 9.4 | = 424.7 | 424.715 | Pass | None |
| Probability_Statistics.html / Unit 9 | Try it 9.4 | Slope 2.225 | 2.225 | Pass | None |
| Probability_Statistics.html / Unit 9 | Try it 9.4 | estimate of 424.7 | 424.715 | Pass | None |
| Probability_Statistics.html / Unit 9 | Try it 9.4 | about 2.6 | 2.635 | Pass | None |
| Probability_Statistics.html / Unit 9 | Try it 9.4 | the 1.613 | 1.61318 | Pass | None |
| Probability_Statistics.html / Unit 9 | Try it 9.4 | /200 | 200 | Pass | None |
| Probability_Statistics.html / Unit 10 | Try it 10.1 | = 0.922 | 0.92169 | Pass | None |
| Probability_Statistics.html / Unit 10 | Try it 10.1 | R = 0.922 | 0.92169 | Pass | None |
| Probability_Statistics.html / Unit 10 | Try it 10.2 | 4 | 4 | Pass | None |
| Probability_Statistics.html / Unit 10 | Try it 10.3 | = 0.10536 | 0.105361 | Pass | None |
| Probability_Statistics.html / Unit 10 | Try it 10.3 | = 3246 | 3245.93 | Pass | None |
| Probability_Statistics.html / Unit 10 | Try it 10.3 | About 3250 | 3250 | Pass | None |
| Probability_Statistics.html / Unit 10 | Try it 10.4 | = 0.99 | 0.99 | Pass | None |
| Probability_Statistics.html / Unit 10 | Try it 10.4 | = 0.960 | 0.9603 | Pass | None |
| Probability_Statistics.html / Unit 10 | Try it 10.4 | to 0.960 | 0.9603 | Pass | None |
| Probability_Statistics.html / Unit 10 | Try it 10.4 | 0.99 | 0.99 | Pass | None |
| Probability_Statistics.html / Midterm | Exam 1.1 | Mean 8 | 8 | Pass | None |
| Probability_Statistics.html / Midterm | Exam 1.1 | median 8 | 8 | Pass | None |
| Probability_Statistics.html / Midterm | Exam 1.1 | s = 3.16 | 3.16228 | Pass | None |
| Probability_Statistics.html / Midterm | Exam 1.2 | 33.5 | 33.5167 | Pass | None |
| Probability_Statistics.html / Midterm | Exam 1.3 | 8.33 | 8.33333 | Pass | None |
| Probability_Statistics.html / Midterm | Exam 1.4 | 0.328 | 0.32768 | Pass | None |
| Probability_Statistics.html / Midterm | Exam 1.5 | 0.135 | 0.135335 | Pass | None |
| Probability_Statistics.html / Final | Exam 2.1 | 0.025 | 0.0249979 | Pass | None |
| Probability_Statistics.html / Final | Exam 2.2 | 1 | 1 | Pass | None |
| Probability_Statistics.html / Final | Exam 2.3 | 2.131 | 2.13145 | Pass | None |
| Probability_Statistics.html / Final | Exam 2.3 | ± 2.13 | 2.13145 | Pass | None |
| Probability_Statistics.html / Final | Exam 2.4 | t = 2.0 | 2 | Pass | None |
| Probability_Statistics.html / Final | Exam 2.4 | below 2.131 | 2.13145 | Pass | None |
| Probability_Statistics.html / Final | Exam 2.5 | 0.815 | 0.814506 | Pass | None |
| Probability_Statistics.html / Final | Exam 2.6 | 0.779 | 0.778801 | Pass | None |
| Probability_Statistics.html / Constants | Constants table | Φ(1) = 0.8413 | 0.841345 | Pass | None |
| Probability_Statistics.html / Constants | Constants table | Φ(1.96) = 0.975 | 0.975002 | Pass | None |
| Probability_Statistics.html / Constants | Constants table | Φ(−2) = 0.9545 | 0.9545 | Pass | None |
| Probability_Statistics.html / Constants | Constants table | t₀.₉₇₅ = 2.776 | 2.77645 | Pass | None |
| Probability_Statistics.html / Constants | Constants table | 2.718281828 | 2.71828 | Pass | None |
| Probability_Statistics.html / Unit 1 | How this helps save the planet | average 2.628 | 2.628 | Pass | None |
| Probability_Statistics.html / Unit 1 | How this helps save the planet | deviation of 0.564 | 0.564243 | Pass | None |
| Probability_Statistics.html / Unit 1 | How this helps save the planet | from 414.21 | 414.21 | Pass | None |
| Probability_Statistics.html / Unit 1 | How this helps save the planet | to 427.35 | 427.35 | Pass | None |
| Probability_Statistics.html / Unit 2 | How this helps save the planet | about a 26 | 26.03 | Pass | None |
| Probability_Statistics.html / Unit 3 | How this helps save the planet | are about 4 | 4.15445 | Pass | None |
| Probability_Statistics.html / Unit 3 | How this helps save the planet | region and 3 | 3.00813 | Pass | None |
| Probability_Statistics.html / Unit 8 | How this helps save the planet | (71 | 70.9677 | Pass | None |
| Probability_Statistics.html / Unit 8 | How this helps save the planet | (16 | 16.129 | Pass | None |
| Probability_Statistics.html / Unit 8 | How this helps save the planet | (13 | 12.9032 | Pass | None |
| Probability_Statistics.html / Unit 8 | How this helps save the planet | of 31 | 31 | Pass | None |
| Probability_Statistics.html / Lab A | Lab A | 1.2735 | 1.27348 | Pass | None |
| Probability_Statistics.html / Lab A | Lab A | = 0.564 | 0.564243 | Pass | None |
| Probability_Statistics.html / Lab B | Lab B | = 1.732 | 1.73205 | Pass | None |
| Probability_Statistics.html / Lab B | Lab B | = 924 | 924 | Pass | None |
| Probability_Statistics.html / Lab B | Lab B | = 0.2256 | 0.225586 | Pass | None |
| Probability_Statistics.html / Lab C | Lab C | = 0.0139 | 0.013876 | Pass | None |
| Probability_Statistics.html / Lab C | Lab C | − 0.0278 | 0.027752 | Pass | None |
| Probability_Statistics.html / Lab C | Lab C | = 0.2325 | 0.232548 | Pass | None |
| Probability_Statistics.html / Lab C | Lab C | = 0.2881 | 0.288052 | Pass | None |
| Probability_Statistics.html / Lab D | Lab D | = 1.708 | 1.70783 | Pass | None |
| Probability_Statistics.html / Lab D | Lab D | = 0.342 | 0.341565 | Pass | None |
| Probability_Statistics.html / Lab E | Lab E | 4516.9 | 4516.9 | Pass | None |
| Probability_Statistics.html / Lab E | Lab E | /2800 | 2800 | Pass | None |
| Probability_Statistics.html / Lab E | Lab E | = 1.6132 | 1.61318 | Pass | None |
| Probability_Statistics.html / Lab E | Lab E | (310.150 | 310.15 | Pass | None |
| Probability_Statistics.html / Lab E | Lab E | = 7.27 | 7.26893 | Pass | None |
| Probability_Statistics.html / Lab F | Lab F | = 0.9703 | 0.970299 | Pass | None |
| Probability_Statistics.html / Lab F | Lab F | = 0.891 | 0.891 | Pass | None |
| assets/courses/probstat/u1.en.json / Unit 1 | Quiz 1.1 | 6 | 6 | Pass | None |
| assets/courses/probstat/u1.en.json / Unit 1 | Quiz 1.2 | 4 | 4 | Pass | None |
| assets/courses/probstat/u1.en.json / Unit 1 | Quiz 1.7 | 32 | 32 | Pass | None |
| assets/courses/probstat/u1.en.json / Unit 1 | Quiz 1.14 | 13.14 ppm | 13.14 | Pass | None |
| assets/courses/probstat/u1.en.json / Unit 1 | Quiz 1.20 | 5 and 4 | 5 | Pass | None |
| assets/courses/probstat/u2.en.json / Unit 2 | Quiz 2.1 | 0.65 | 0.65 | Pass | None |
| assets/courses/probstat/u2.en.json / Unit 2 | Quiz 2.4 | 0.2 | 0.2 | Pass | None |
| assets/courses/probstat/u2.en.json / Unit 2 | Quiz 2.5 | 0.8 | 0.8 | Pass | None |
| assets/courses/probstat/u2.en.json / Unit 2 | Quiz 2.7 | 2% | 2 | Pass | None |
| assets/courses/probstat/u2.en.json / Unit 2 | Quiz 2.8 | 1% | 1 | Pass | None |
| assets/courses/probstat/u2.en.json / Unit 2 | Quiz 2.11 | 210 | 210 | Pass | None |
| assets/courses/probstat/u2.en.json / Unit 2 | Quiz 2.12 | 120 | 120 | Pass | None |
| assets/courses/probstat/u2.en.json / Unit 2 | Quiz 2.15 | 1/6 | 0.166667 | Pass | None |
| assets/courses/probstat/u2.en.json / Unit 2 | Quiz 2.16 | 1 | 1 | Pass | None |
| assets/courses/probstat/u2.en.json / Unit 2 | Quiz 2.18 | 0.9604 | 0.9604 | Pass | None |
| assets/courses/probstat/u2.en.json / Unit 2 | Quiz 2.20 | 0.2% | 0.2 | Pass | None |
| assets/courses/probstat/u3.en.json / Unit 3 | Quiz 3.1 | 0.3 | 0.3 | Pass | None |
| assets/courses/probstat/u3.en.json / Unit 3 | Quiz 3.7 | 0.90 | 0.9 | Pass | None |
| assets/courses/probstat/u3.en.json / Unit 3 | Quiz 3.8 | 0.083 | 0.0833333 | Pass | None |
| assets/courses/probstat/u3.en.json / Unit 3 | Quiz 3.14 | 39.3% | 39.3469 | Pass | None |
| assets/courses/probstat/u3.en.json / Unit 3 | Quiz 3.15 | −ln(0.4)/30 | 0.030543 | Pass | None |
| assets/courses/probstat/u3.en.json / Unit 3 | Quiz 3.17 | 60% | 60 | Pass | None |
| assets/courses/probstat/u3.en.json / Unit 3 | Quiz 3.18 | 1/2 | 0.5 | Pass | None |
| assets/courses/probstat/u3.en.json / Unit 3 | Quiz 3.19 | 4/52 × 3/51 | 0.00452489 | Pass | None |
| assets/courses/probstat/u4.en.json / Unit 4 | Quiz 4.1 | 0.3 | 0.3 | Pass | None |
| assets/courses/probstat/u4.en.json / Unit 4 | Quiz 4.3 | 3.5 | 3.5 | Pass | None |
| assets/courses/probstat/u4.en.json / Unit 4 | Quiz 4.4 | 6 | 6 | Pass | None |
| assets/courses/probstat/u4.en.json / Unit 4 | Quiz 4.5 | 4.2 | 4.2 | Pass | None |
| assets/courses/probstat/u4.en.json / Unit 4 | Quiz 4.7 | 3 | 3 | Pass | None |
| assets/courses/probstat/u4.en.json / Unit 4 | Quiz 4.8 | 0.135 | 0.135335 | Pass | None |
| assets/courses/probstat/u4.en.json / Unit 4 | Quiz 4.9 | 1 | 1 | Pass | None |
| assets/courses/probstat/u4.en.json / Unit 4 | Quiz 4.13 | 20 years | 20 | Pass | None |
| assets/courses/probstat/u4.en.json / Unit 4 | Quiz 4.17 | 9 Var(X) | 9 | Pass | None |
| assets/courses/probstat/u4.en.json / Unit 4 | Quiz 4.18 | 3/8 | 0.375 | Pass | None |
| assets/courses/probstat/u4.en.json / Unit 4 | Quiz 4.19 | 2.6% | 2.60123 | Pass | None |
| assets/courses/probstat/u5.en.json / Unit 5 | Quiz 5.1 | 0 | 0 | Pass | None |
| assets/courses/probstat/u5.en.json / Unit 5 | Quiz 5.2 | 1 | 1 | Pass | None |
| assets/courses/probstat/u5.en.json / Unit 5 | Quiz 5.5 | 0.25 | 0.25 | Pass | None |
| assets/courses/probstat/u5.en.json / Unit 5 | Quiz 5.6 | 6 | 6 | Pass | None |
| assets/courses/probstat/u5.en.json / Unit 5 | Quiz 5.7 | 2 | 2 | Pass | None |
| assets/courses/probstat/u5.en.json / Unit 5 | Quiz 5.8 | 2.3% | 2.27501 | Pass | None |
| assets/courses/probstat/u5.en.json / Unit 5 | Quiz 5.9 | 0.1587 | 0.158655 | Pass | None |
| assets/courses/probstat/u5.en.json / Unit 5 | Quiz 5.10 | 68% | 68.2689 | Pass | None |
| assets/courses/probstat/u5.en.json / Unit 5 | Quiz 5.11 | 5 days | 5 | Pass | None |
| assets/courses/probstat/u5.en.json / Unit 5 | Quiz 5.12 | 0.135 | 0.135335 | Pass | None |
| assets/courses/probstat/u5.en.json / Unit 5 | Quiz 5.16 | 25 years | 25 | Pass | None |
| assets/courses/probstat/u5.en.json / Unit 5 | Quiz 5.17 | 0.1% | 0.1 | Pass | None |
| assets/courses/probstat/u5.en.json / Unit 5 | Quiz 5.19 | 2 hours | 2 | Pass | None |
| assets/courses/probstat/u6.en.json / Unit 6 | Quiz 6.3 | 2 | 2 | Pass | None |
| assets/courses/probstat/u6.en.json / Unit 6 | Quiz 6.4 | 9 | 9 | Pass | None |
| assets/courses/probstat/u6.en.json / Unit 6 | Quiz 6.9 | 0.004 | 0.004 | Pass | None |
| assets/courses/probstat/u6.en.json / Unit 6 | Quiz 6.12 | 0.854 | 0.853913 | Pass | None |
| assets/courses/probstat/u6.en.json / Unit 6 | Quiz 6.13 | 29% | 29.2893 | Pass | None |
| assets/courses/probstat/u6.en.json / Unit 6 | Quiz 6.16 | 0.03 | 0.03 | Pass | None |
| assets/courses/probstat/u6.en.json / Unit 6 | Quiz 6.17 | 2500 | 2500 | Pass | None |
| assets/courses/probstat/u6.en.json / Unit 6 | Quiz 6.19 | 1 | 1 | Pass | None |
| assets/courses/probstat/u7.en.json / Unit 7 | Quiz 7.2 | 37 to 43 | 37 | Pass | None |
| assets/courses/probstat/u7.en.json / Unit 7 | Quiz 7.5 | 14 | 14 | Pass | None |
| assets/courses/probstat/u7.en.json / Unit 7 | Quiz 7.6 | falls toward 1.96 | 1.95996 | Pass | None |
| assets/courses/probstat/u7.en.json / Unit 7 | Quiz 7.7 | 2.48 | 2.48333 | Pass | None |
| assets/courses/probstat/u7.en.json / Unit 7 | Quiz 7.11 | 0.5 | 0.5 | Pass | None |
| assets/courses/probstat/u7.en.json / Unit 7 | Quiz 7.12 | 385 | 385 | Pass | None |
| assets/courses/probstat/u7.en.json / Unit 7 | Quiz 7.14 | 3 times in 10 | 3 | Pass | None |
| assets/courses/probstat/u7.en.json / Unit 7 | Quiz 7.15 | 10 | 10 | Pass | None |
| assets/courses/probstat/u7.en.json / Unit 7 | Quiz 7.16 | 2.63 | 2.63 | Pass | None |
| assets/courses/probstat/u7.en.json / Unit 7 | Quiz 7.19 | 1.645 | 1.64485 | Pass | None |
| assets/courses/probstat/u8.en.json / Unit 8 | Quiz 8.2 | data this extreme have a 3% chance if H₀ is true | 3 | Pass | None |
| assets/courses/probstat/u8.en.json / Unit 8 | Quiz 8.6 | 0.8 | 0.8 | Pass | None |
| assets/courses/probstat/u8.en.json / Unit 8 | Quiz 8.9 | 2.0 | 2 | Pass | None |
| assets/courses/probstat/u8.en.json / Unit 8 | Quiz 8.11 | 0.05 | 0.05 | Pass | None |
| assets/courses/probstat/u8.en.json / Unit 8 | Quiz 8.12 | 5 | 5 | Pass | None |
| assets/courses/probstat/u8.en.json / Unit 8 | Quiz 8.15 | 10.3 | 10.3333 | Pass | None |
| assets/courses/probstat/u9.en.json / Unit 9 | Quiz 9.4 | 3 | 3 | Pass | None |
| assets/courses/probstat/u9.en.json / Unit 9 | Quiz 9.5 | 4 | 4 | Pass | None |
| assets/courses/probstat/u9.en.json / Unit 9 | Quiz 9.7 | 0.64 | 0.64 | Pass | None |
| assets/courses/probstat/u9.en.json / Unit 9 | Quiz 9.8 | 3 below the line | 3 | Pass | None |
| assets/courses/probstat/u9.en.json / Unit 9 | Quiz 9.11 | 0 | 0 | Pass | None |
| assets/courses/probstat/u9.en.json / Unit 9 | Quiz 9.15 | too low by about 12 ppm | 12.343 | Pass | None |
| assets/courses/probstat/u10.en.json / Unit 10 | Quiz 10.1 | 0.72 | 0.72 | Pass | None |
| assets/courses/probstat/u10.en.json / Unit 10 | Quiz 10.2 | 0.98 | 0.98 | Pass | None |
| assets/courses/probstat/u10.en.json / Unit 10 | Quiz 10.4 | 5000 h | 5000 | Pass | None |
| assets/courses/probstat/u10.en.json / Unit 10 | Quiz 10.5 | 37% | 36.7879 | Pass | None |
| assets/courses/probstat/u10.en.json / Unit 10 | Quiz 10.6 | 0.905 | 0.904837 | Pass | None |
| assets/courses/probstat/u10.en.json / Unit 10 | Quiz 10.12 | $1,000 | 1000 | Pass | None |
| assets/courses/probstat/u10.en.json / Unit 10 | Quiz 10.13 | 0.992 | 0.992 | Pass | None |
| assets/courses/probstat/u10.en.json / Unit 10 | Quiz 10.14 | 0.904 | 0.904382 | Pass | None |
| assets/courses/probstat/u10.en.json / Unit 10 | Quiz 10.18 | 5% | 5 | Pass | None |
| assets/courses/probstat/u2.en.json / Unit 2 | Quiz 2.6 | 0.5 = 0.3 | 0.3 | Pass | None |
| assets/courses/probstat/u2.en.json / Unit 2 | Quiz 2.14 | Both are 36 | 36 | Pass | None |
| assets/courses/probstat/u3.en.json / Unit 3 | Quiz 3.16 | gives 4.24 | 4.24322 | Pass | None |
| assets/courses/probstat/u3.en.json / Unit 3 | Quiz 3.19 | about 0.0045 | 0.00452489 | Pass | None |
| assets/courses/probstat/u5.en.json / Unit 5 | Quiz 5.8 | About 4.6 | 4.55003 | Pass | None |
| assets/courses/probstat/u5.en.json / Unit 5 | Quiz 5.10 | It is 68.3 | 68.2689 | Pass | None |
| assets/courses/probstat/u5.en.json / Unit 5 | Quiz 5.15 | is 0.693 | 0.693147 | Pass | None |
| assets/courses/probstat/u8.en.json / Unit 8 | Quiz 8.11 | 0.05 | 0.0499958 | Pass | None |
| assets/courses/probstat/u9.en.json / Unit 9 | Quiz 9.14 | 1960 | 1960 | Pass | None |
| assets/courses/probstat/u9.en.json / Unit 9 | Quiz 9.15 | predicts 415.0 | 415.007 | Pass | None |
| assets/courses/probstat/u1.en.json / Unit 1 | Flashcard 1.17 | 5 | 5 | Pass | None |
| assets/courses/probstat/u1.en.json / Unit 1 | Flashcard 1.18 | 6.5 | 6.5 | Pass | None |
| assets/courses/probstat/u1.en.json / Unit 1 | Flashcard 1.19 | 2.628 | 2.628 | Pass | None |
| assets/courses/probstat/u2.en.json / Unit 2 | Flashcard 2.11 | 56 | 56 | Pass | None |
| assets/courses/probstat/u2.en.json / Unit 2 | Flashcard 2.12 | 336 | 336 | Pass | None |
| assets/courses/probstat/u2.en.json / Unit 2 | Flashcard 2.13 | About 26 | 26.03 | Pass | None |
| assets/courses/probstat/u2.en.json / Unit 2 | Flashcard 2.14 | About 63.4 | 63.3968 | Pass | None |
| assets/courses/probstat/u2.en.json / Unit 2 | Flashcard 2.15 | About 50.7 | 50.7297 | Pass | None |
| assets/courses/probstat/u2.en.json / Unit 2 | Flashcard 2.16 | 10 | 10 | Pass | None |
| assets/courses/probstat/u3.en.json / Unit 3 | Flashcard 3.16 | 0.0424 | 0.0424322 | Pass | None |
| assets/courses/probstat/u3.en.json / Unit 3 | Flashcard 3.17 | 0.0305 | 0.030543 | Pass | None |
| assets/courses/probstat/u3.en.json / Unit 3 | Flashcard 3.18 | 27.9 | 27.9412 | Pass | None |
| assets/courses/probstat/u4.en.json / Unit 4 | Flashcard 4.19 | 3.5 | 3.5 | Pass | None |
| assets/courses/probstat/u5.en.json / Unit 5 | Flashcard 5.9 | 0.8413 | 0.841345 | Pass | None |
| assets/courses/probstat/u5.en.json / Unit 5 | Flashcard 5.10 | 0.95 | 0.950015 | Pass | None |
| assets/courses/probstat/u5.en.json / Unit 5 | Flashcard 5.13 | 0.693 | 0.693147 | Pass | None |
| assets/courses/probstat/u5.en.json / Unit 5 | Flashcard 5.16 | 23.6 | 23.567 | Pass | None |
| assets/courses/probstat/u5.en.json / Unit 5 | Flashcard 5.17 | = 0.368 | 0.367879 | Pass | None |
| assets/courses/probstat/u6.en.json / Unit 6 | Flashcard 6.14 | 100 | 100 | Pass | None |
| assets/courses/probstat/u6.en.json / Unit 6 | Flashcard 6.16 | = 1.708 | 1.70783 | Pass | None |
| assets/courses/probstat/u6.en.json / Unit 6 | Flashcard 6.19 | 0.171 | 0.170783 | Pass | None |
| assets/courses/probstat/u7.en.json / Unit 7 | Flashcard 7.5 | 1.96 | 1.95996 | Pass | None |
| assets/courses/probstat/u7.en.json / Unit 7 | Flashcard 7.6 | 1.645 | 1.64485 | Pass | None |
| assets/courses/probstat/u7.en.json / Unit 7 | Flashcard 7.7 | 2.576 | 2.57583 | Pass | None |
| assets/courses/probstat/u7.en.json / Unit 7 | Flashcard 7.8 | 2.776 | 2.77645 | Pass | None |
| assets/courses/probstat/u7.en.json / Unit 7 | Flashcard 7.9 | 2.262 | 2.26216 | Pass | None |
| assets/courses/probstat/u7.en.json / Unit 7 | Flashcard 7.17 | 2.63 ± 0.70 | 0.7006 | Pass | None |
| assets/courses/probstat/u7.en.json / Unit 7 | Flashcard 7.19 | 385 | 385 | Pass | None |
| assets/courses/probstat/u8.en.json / Unit 8 | Flashcard 8.15 | About 64 | 64.1514 | Pass | None |
| assets/courses/probstat/u8.en.json / Unit 8 | Flashcard 8.18 | 2.49 | 2.48873 | Pass | None |
| assets/courses/probstat/u8.en.json / Unit 8 | Flashcard 8.19 | or 71 | 70.9677 | Pass | None |
| assets/courses/probstat/u9.en.json / Unit 9 | Flashcard 9.16 | 1.613 | 1.61318 | Pass | None |
| assets/courses/probstat/u9.en.json / Unit 9 | Flashcard 9.17 | 2.225 | 2.225 | Pass | None |
| assets/courses/probstat/u10.en.json / Unit 10 | Flashcard 10.6 | 36.8 | 36.7879 | Pass | None |
| assets/courses/probstat/u10.en.json / Unit 10 | Flashcard 10.9 | which 63.2 | 63.2121 | Pass | None |
| assets/courses/probstat/u10.en.json / Unit 10 | Flashcard 10.14 | 0.9703 | 0.970299 | Pass | None |
| assets/courses/probstat/u10.en.json / Unit 10 | Flashcard 10.15 | 0.99 | 0.99 | Pass | None |
| assets/courses/probstat/u10.en.json / Unit 10 | Flashcard 10.16 | 0.999 | 0.999 | Pass | None |
| Probability_Statistics.html / Lab A | Data table, 8 cells | Mean, 2.628; Median, 2.55; Range, 1.41; Standard deviation, 0.564 | the same, cell by cell | Pass | None |
| Probability_Statistics.html / Lab B | Data table, 6 cells | Mean bin, 6; Standard deviation, 1.732; P(bin 6), 0.2256 | the same, cell by cell | Pass | None |
| Probability_Statistics.html / Lab C | Data table, 6 cells | Exact probability, 0.260; Monte Carlo SE, N = 1000, 0.0139; Expected range (±2 SE), 0.233 to 0.288 | the same, cell by cell | Pass | None |
| Probability_Statistics.html / Lab D | Data table, 6 cells | 1, 1.708; 25, 0.342; 100, 0.171 | the same, cell by cell | Pass | None |
| Probability_Statistics.html / Lab E | Data table, 8 cells | Slope, 1.613 ppm/yr; Intercept, 310.15 ppm; r, 0.990; Residuals 1960 / 2000 / 2020, +6.76 / −4.97 / +7.27 ppm | the same, cell by cell | Pass | None |
| Probability_Statistics.html / Lab F | Data table, 8 cells | Three parts in series (0.99 each), 0.9703; Two redundant units (0.9 each), 0.99; 0.9 part + redundant 0.9 pair, 0.891; 1000 h at MTBF 50,000 h, 0.980 | the same, cell by cell | Pass | None |
| Probability_Statistics.html / second method | Φ(1): area under the density against the error function | 0.841345 | 0.841345 | Pass | None |
| Probability_Statistics.html / second method | Φ(1.25): area under the density against the error function | 0.89435 | 0.89435 | Pass | None |
| Probability_Statistics.html / second method | Φ(1.645): area under the density against the error function | 0.950015 | 0.950015 | Pass | None |
| Probability_Statistics.html / second method | Φ(1.9): area under the density against the error function | 0.971283 | 0.971283 | Pass | None |
| Probability_Statistics.html / second method | Φ(1.96): area under the density against the error function | 0.975002 | 0.975002 | Pass | None |
| Probability_Statistics.html / second method | t value for 4 degrees of freedom: integrated against its closed form | 0.975 | 0.975 | Pass | None |
| Probability_Statistics.html / second method | variance of the CO₂ increases from sums of squares | 0.564243 | 0.564243 | Pass | None |
| Probability_Statistics.html / second method | mean CO₂ increase from the end points only | 2.628 | 2.628 | Pass | None |
| Probability_Statistics.html / second method | 22 or more of 31: binomial formula against trial-by-trial build | 2.06115e-05 | 2.06115e-05 | Pass | None |
| Probability_Statistics.html / second method | exactly 6 of 9 inside: count all 2⁹ patterns | 0.273129 | 0.273129 | Pass | None |
| Probability_Statistics.html / second method | 30-year flood chance by adding the year of the first flood | 0.2603 | 0.2603 | Pass | None |
| Probability_Statistics.html / second method | birthday match: exp of summed logarithms | 0.507297 | 0.507297 | Pass | None |
| Probability_Statistics.html / second method | fault given a flag, by counting 100,000 units | 0.279412 | 0.279412 | Pass | None |
| Probability_Statistics.html / second method | fault given two flags, by counting | 0.880488 | 0.880488 | Pass | None |
| Probability_Statistics.html / second method | Bay Area rate from many tiny steps: chance in 30 years | 0.72 | 0.720001 | Pass | None |
| Probability_Statistics.html / second method | mean wait by integrating e^(−λt) | 23.567 | 23.567 | Pass | None |
| Probability_Statistics.html / second method | Poisson P(more than 2), mean 3, as the limit of a binomial | 0.57681 | 0.57681 | Pass | None |
| Probability_Statistics.html / second method | 60 or more heads: whole-number count | 0.028444 | 0.028444 | Pass | None |
| Probability_Statistics.html / second method | CO₂ slope from sums of deviations | 1.61318 | 1.61318 | Pass | None |
| Probability_Statistics.html / second method | CO₂ correlation from Sxy/√(Sxx Syy) | 0.989584 | 0.989584 | Pass | None |
| Probability_Statistics.html / second method | CO₂ intercept by search for the least sum of squares | 310.15 | 310.15 | Pass | None |
| Probability_Statistics.html / second method | four-point fit: residuals carry no slope | 1 | 1 | Pass | None |
| Probability_Statistics.html / second method | z test for 22 of 31 from counts | 4.445 | 4.445 | Pass | None |
| Probability_Statistics.html / second method | one-sided p for t = 2.49 from the closed form for 4 degrees of freedom | 0.0337879 | 0.0337879 | Pass | None |
| Probability_Statistics.html / second method | power: chance above the cutoff by integrating the N(55, 2) density | 0.803765 | 0.803765 | Pass | None |
| Probability_Statistics.html / second method | part and redundant pair: all eight working patterns | 0.891 | 0.891 | Pass | None |
| Probability_Statistics.html / second method | Weibull: survival at the B10 life | 0.9 | 0.9 | Pass | None |
| Probability_Statistics.html / second method | share failed by η for any shape | 0.632121 | 0.632121 | Pass | None |
| Probability_Statistics.html / second method | σ of a die from E[X²] − μ² | 1.70783 | 1.70783 | Pass | None |
