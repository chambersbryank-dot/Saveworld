# Probability & Statistics (MATH 350), English: verification

First-principles check by Claude, Dec 28 2026, under SCIENTIFIC_VERIFICATION_AGREEMENT.md. Made with `python3 scripts/courses/probstat_plus/checks.py --table`; the commit reviewed is the head of the pull request.

Result: | Probability_Statistics.html / Final | Exam 2.6 | 0.779 | 0.778801 | Pass | None |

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

## 2. Every checked value (287 rows)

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
