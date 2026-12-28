# Propulsion (AERO 410): verification record, English, Dec 28, 2026

Result of `scripts/courses/prop_plus/checks.py`: 380 item-bound values, 161 printed steps, 112 formula slots, 151 table cells, 2369 texts, 260 keys and 260 cards match the built page and banks; 17 second-route checks agree; 21 of 21 planted errors caught.

Constants: γ = 1.4, c_p = 1005 J/(kg·K), R = 287 J/(kg·K), g₀ = 9.80665 m/s², 1 lbf = 4.44822 N, R_u = 8314 J/(kmol·K). Values marked "sample" or "textbook" in the course are not from a named engine or fuel.

## Inherited content: what was wrong or weak, and what changed
Every number in the examples, practice answers, labs, exams, design exercise and NASA atmosphere table was recomputed.

| Where | Before | Now |
|---|---|---|
| Lab B, data table and sample calculation | T₂ = 825 K at π = 40 | 826 K (288 × 40^(2/7) = 826.3) |
| Plain-text line under the formulas | Brackets lost, so some were wrong: `1/M[…]`, `gL/Dln (Wᵢ)/(W_f)` | All rewritten and checked against the formula above them |
| Unit 11 (compressor maps, turbine cooling) | Listed MIT 16.50 lecture titles in place of teaching; an example and two practice questions asked for lecture numbers | Stage work, corrected flow, maps, surge and the three cooling methods are explained; new examples 11.3 to 11.5 |
| Unit 13 | One objective and one question asked what MIT 16.522 covers | Decibels, how sources add, noise reduction and shaft vibration |
| Unit 12, Example 12.3 | Reused "the unit 8 sample gas", though Unit 8 comes later in the reading order | The example gives its own data and shows both calculations |
| Unit 12, two source dates | "The 1967 Lewis report", "A 1974 NASA motor-analysis report" | 1968 and 1972, as NASA's NTRS records give them |
| Unit 4 | Hotter turbine inlet "gives more … efficiency" | True for real engines with losses; the ideal cycle's efficiency depends only on π (Unit 2) |
| Unit 6 | Range grows with η₀ × LHV | L/D added, as in the equation shown |
| Unit 7, planet text | "Reusing proven engines is one way NASA builds Earth-observing … capability" (not in the source) | A statement about reusing one engine design |
| Old quiz banks | About a third of the questions pasted a lesson sentence and asked "true or false?" | 260 new questions, five right answers in each position in every unit |
| Old flashcards | "Power-limited" appeared twice | 260 cards, no repeats |
| OpenStax credits | "CC BY" | CC BY-NC-SA 4.0, with the access line |

**Not changed:** the published unit numbers (reading order 1–4, 11, 5–7, 12, 8–10, 13). Formula Help, Student Questions, Learn Rocket Propulsion and the five translated pages quote them.

**For the translation pass:** the five translated pages still hold the errors above, including 825 K in Lab B.

## Every number, item by item

| File / Section | Item Checked | Published Value | Recalculated Value | Status (Pass / Fail) | Fix Required |
|---|---|---|---|---|---|
| Propulsion.html / Unit 1 | Example 1.1 | F = 35 | 35 | Pass | None |
| Propulsion.html / Unit 1 | Example 1.2 | ηp = 0.588 | 0.588235 | Pass | None |
| Propulsion.html / Unit 1 | Example 1.3 | = 8.75 | 8.75 | Pass | None |
| Propulsion.html / Unit 1 | Example 1.3 | = 14.875 | 14.875 | Pass | None |
| Propulsion.html / Unit 1 | Example 1.3 | = 0.588 | 0.588235 | Pass | None |
| Propulsion.html / Unit 1 | Practice 1.1 | 350 | 350 | Pass | None |
| Propulsion.html / Unit 1 | Practice 1.2 | 0.909 | 0.909091 | Pass | None |
| Propulsion.html / Unit 2 | Example 2.1 | 48.2 | 48.2053 | Pass | None |
| Propulsion.html / Unit 2 | Example 2.1 | and 62.2 | 62.1588 | Pass | None |
| Propulsion.html / Unit 2 | Example 2.2 | × 2.643 | 2.64262 | Pass | None |
| Propulsion.html / Unit 2 | Example 2.2 | T₂ = 761 | 761.074 | Pass | None |
| Propulsion.html / Unit 2 | Example 2.3 | wc = 475 | 475.44 | Pass | None |
| Propulsion.html / Unit 2 | Practice 2.1 | 57.5 | 57.5109 | Pass | None |
| Propulsion.html / Unit 2 | Practice 2.2 | 65.1 | 65.1447 | Pass | None |
| Propulsion.html / Unit 2 | Practice 2.3 | 0.40 | 0.4 | Pass | None |
| Propulsion.html / Unit 3 | Example 3.1 | T₀/T = 1.128 | 1.128 | Pass | None |
| Propulsion.html / Unit 3 | Example 3.1 | p₀/p = 1.524 | 1.52434 | Pass | None |
| Propulsion.html / Unit 3 | Example 3.2 | A/A* = 1.6875 | 1.6875 | Pass | None |
| Propulsion.html / Unit 3 | Example 3.3 | Ve = 601 | 600.938 | Pass | None |
| Propulsion.html / Unit 3 | Practice 3.1 | = 0.528 | 0.528282 | Pass | None |
| Propulsion.html / Unit 3 | Practice 3.2 | 0.833 | 0.833333 | Pass | None |
| Propulsion.html / Unit 3 | Practice 3.3 | 1.176 | 1.17617 | Pass | None |
| Propulsion.html / Unit 3 | Practice 3.4 | 4.235 | 4.23457 | Pass | None |
| Propulsion.html / Unit 4 | Example 4.1 | = 473 | 473.074 | Pass | None |
| Propulsion.html / Unit 4 | Example 4.1 | T₅ = 1127 | 1126.93 | Pass | None |
| Propulsion.html / Unit 4 | Example 4.2 | 559 | 559.341 | Pass | None |
| Propulsion.html / Unit 4 | Example 4.3 | 20 | 20 | Pass | None |
| Propulsion.html / Unit 4 | Practice 4.1 | = 557 | 556.558 | Pass | None |
| Propulsion.html / Unit 4 | Practice 4.1 | 559,341 | 559341 | Pass | None |
| Propulsion.html / Unit 11 | Example 11.1 | = 1.112 | 1.11197 | Pass | None |
| Propulsion.html / Unit 11 | Example 11.1 | 105.4 | 105.45 | Pass | None |
| Propulsion.html / Unit 11 | Example 11.2 | 3.375 | 3.375 | Pass | None |
| Propulsion.html / Unit 11 | Example 11.3 | 25 | 25 | Pass | None |
| Propulsion.html / Unit 11 | Example 11.3 | and 24.9 | 24.8756 | Pass | None |
| Propulsion.html / Unit 11 | Example 11.4 | = 21.9 | 21.8905 | Pass | None |
| Propulsion.html / Unit 11 | Example 11.4 | π = 1.29 | 1.29228 | Pass | None |
| Propulsion.html / Unit 11 | Example 11.5 | 1200 | 1200 | Pass | None |
| Propulsion.html / Unit 11 | Practice 11.1 | 100 | 100 | Pass | None |
| Propulsion.html / Unit 11 | Practice 11.5 | = 1060 | 1060 | Pass | None |
| Propulsion.html / Unit 5 | Example 5.1 | = 1100 | 1100 | Pass | None |
| Propulsion.html / Unit 5 | Example 5.1 | F = 70 | 70 | Pass | None |
| Propulsion.html / Unit 5 | Example 5.2 | 20 | 20 | Pass | None |
| Propulsion.html / Unit 5 | Example 5.2 | by 3.5 | 3.5 | Pass | None |
| Propulsion.html / Unit 5 | Example 5.3 | ηp = 0.909 | 0.909091 | Pass | None |
| Propulsion.html / Unit 5 | Practice 5.1 | 0.714 | 0.714286 | Pass | None |
| Propulsion.html / Unit 5 | Practice 5.2 | 3.5 | 3.5 | Pass | None |
| Propulsion.html / Unit 6 | Example 6.1 | η₀ = 0.339 | 0.339147 | Pass | None |
| Propulsion.html / Unit 6 | Example 6.2 | TSFC = 17.14 | 17.1429 | Pass | None |
| Propulsion.html / Unit 6 | Example 6.3 | = 4320 | 4320 | Pass | None |
| Propulsion.html / Unit 6 | Example 6.3 | 13,651 | 13651.2 | Pass | None |
| Propulsion.html / Unit 6 | Practice 6.1 | 3.792 | 3.792 | Pass | None |
| Propulsion.html / Unit 6 | Practice 6.2 | 0.424 | 0.423934 | Pass | None |
| Propulsion.html / Unit 6 | Practice 6.3 | 432 | 432 | Pass | None |
| Propulsion.html / Unit 7 | Example 7.1 | 2.184 | 2.18408 | Pass | None |
| Propulsion.html / Unit 7 | Example 7.1 | 469,856 | 469856 | Pass | None |
| Propulsion.html / Unit 7 | Example 7.2 | Veq = 4433 | 4432.61 | Pass | None |
| Propulsion.html / Unit 7 | Example 7.3 | ṁ = 492.7 | 492.73 | Pass | None |
| Propulsion.html / Unit 7 | Practice 7.1 | 1.964 | 1.964 | Pass | None |
| Propulsion.html / Unit 7 | Practice 7.2 | 2.049 | 2.04857 | Pass | None |
| Propulsion.html / Unit 7 | Practice 7.3 | 20,000 | 20000 | Pass | None |
| Propulsion.html / Unit 7 | Practice 7.4 | 2942 | 2941.99 | Pass | None |
| Propulsion.html / Unit 12 | Example 12.1 | r = 0.792 | 0.792447 | Pass | None |
| Propulsion.html / Unit 12 | Example 12.2 | t = 1.26 | 1.26191 | Pass | None |
| Propulsion.html / Unit 12 | Example 12.3 | = 639.5 | 639.538 | Pass | None |
| Propulsion.html / Unit 12 | Example 12.3 | 4286 | 4285.62 | Pass | None |
| Propulsion.html / Unit 12 | Example 12.3 | and 3673 | 3673.08 | Pass | None |
| Propulsion.html / Unit 12 | Example 12.3 | by 14 | 14.2929 | Pass | None |
| Propulsion.html / Unit 12 | Example 12.4 | S = 120,000 | 120000 | Pass | None |
| Propulsion.html / Unit 12 | Example 12.5 | 87,200 | 87155.7 | Pass | None |
| Propulsion.html / Unit 12 | Practice 12.1 | 0.05 | 0.05 | Pass | None |
| Propulsion.html / Unit 8 | Example 8.1 | Ve = 4286 | 4285.62 | Pass | None |
| Propulsion.html / Unit 8 | Example 8.1 | Isp = 437 | 437.012 | Pass | None |
| Propulsion.html / Unit 8 | Example 8.2 | Ve = 3794 | 3793.81 | Pass | None |
| Propulsion.html / Unit 8 | Example 8.2 | Isp = 387 | 386.861 | Pass | None |
| Propulsion.html / Unit 8 | Example 8.3 | 530,937 | 530937 | Pass | None |
| Propulsion.html / Unit 8 | Practice 8.1 | 521,540 | 521540 | Pass | None |
| Propulsion.html / Unit 8 | Practice 8.1 | about 522,000 | 522000 | Pass | None |
| Propulsion.html / Unit 8 | Practice 8.2 | 387 | 386.861 | Pass | None |
| Propulsion.html / Unit 9 | Example 9.1 | Ve = 17,652 | 17652 | Pass | None |
| Propulsion.html / Unit 9 | Example 9.2 | F = 0.255 | 0.254929 | Pass | None |
| Propulsion.html / Unit 9 | Example 9.3 | 1860 | 1859.82 | Pass | None |
| Propulsion.html / Unit 9 | Example 9.3 | 310 | 309.97 | Pass | None |
| Propulsion.html / Unit 9 | Practice 9.1 | = 2.718 | 2.71828 | Pass | None |
| Propulsion.html / Unit 9 | Practice 9.2 | 0.51 | 0.509858 | Pass | None |
| Propulsion.html / Unit 9 | Example 9.4 | = 7,620 | 7620 | Pass | None |
| Propulsion.html / Unit 9 | Example 9.4 | = 9.815 | 9.81456 | Pass | None |
| Propulsion.html / Unit 9 | Example 9.4 | = 3,435 | 3435.1 | Pass | None |
| Propulsion.html / Unit 9 | Example 9.4 | = 2.218 | 2.21828 | Pass | None |
| Propulsion.html / Unit 9 | Example 9.4 | MR = e^2.218 = 9.19 | 9.1915 | Pass | None |
| Propulsion.html / Unit 9 | Example 9.4 | = 0.891 | 0.891204 | Pass | None |
| Propulsion.html / Unit 9 | Example 9.4 | about 89 | 89.1204 | Pass | None |
| Propulsion.html / Unit 10 | Example 10.1 | 172 | 172 | Pass | None |
| Propulsion.html / Unit 10 | Example 10.2 | 2.79 | 2.7907 | Pass | None |
| Propulsion.html / Unit 10 | Example 10.3 | About 48.2 | 48.16 | Pass | None |
| Propulsion.html / Unit 10 | Practice 10.1 | 172 | 172 | Pass | None |
| Propulsion.html / Unit 10 | Practice 10.2 | 358 | 358.333 | Pass | None |
| Propulsion.html / Unit 13 | Example 13.1 | 256 | 256 | Pass | None |
| Propulsion.html / Unit 13 | Example 13.1 | or 24.1 | 24.0824 | Pass | None |
| Propulsion.html / Unit 13 | Example 13.2 | f = 50.3 | 50.3292 | Pass | None |
| Propulsion.html / Unit 13 | Example 13.3 | 0.156 | 0.156356 | Pass | None |
| Propulsion.html / Unit 13 | Example 13.3 | and 0.0938 | 0.0938139 | Pass | None |
| Propulsion.html / Unit 13 | Practice 13.1 | = 2.14 | 2.14359 | Pass | None |
| Propulsion.html / Unit 13 | Practice 13.3 | 1800 | 1800 | Pass | None |
| Propulsion.html / Unit 13 | Practice 13.4 | 93.0 | 93.0103 | Pass | None |
| Propulsion.html / Unit 13 | Practice 13.4 | = 3.0 | 3.0103 | Pass | None |
| Propulsion.html / Midterm | Exam 1 | 24 | 24 | Pass | None |
| Propulsion.html / Midterm | Exam 1 | ; 0.571 | 0.571429 | Pass | None |
| Propulsion.html / Midterm | Exam 2 | 60.1 | 60.1353 | Pass | None |
| Propulsion.html / Midterm | Exam 3 | 1.8 | 1.8 | Pass | None |
| Propulsion.html / Midterm | Exam 4 | 678 | 677.822 | Pass | None |
| Propulsion.html / Midterm | Exam 5 | 24 | 24 | Pass | None |
| Propulsion.html / Final | Exam 1 | 0.310 | 0.310078 | Pass | None |
| Propulsion.html / Final | Exam 1 | ; 18 | 18 | Pass | None |
| Propulsion.html / Final | Exam 2 | 10,238 | 10238.4 | Pass | None |
| Propulsion.html / Final | Exam 3 | 3432 | 3432.33 | Pass | None |
| Propulsion.html / Final | Exam 4 | 5524 | 5523.59 | Pass | None |
| Propulsion.html / Final | Exam 5 | 0.08 | 0.08 | Pass | None |
| Propulsion.html / Final | Exam 6 | 179 | 179.167 | Pass | None |
| Propulsion.html / Final | Exam 7 | 0.792 | 0.792447 | Pass | None |
| Propulsion.html / Final | Exam 8 | 120,000 | 120000 | Pass | None |
| Propulsion.html / Final | Exam 9 | 24.1 | 24.0824 | Pass | None |
| Propulsion.html / Unit 1 | Try it 1.1 | = 91.8 | 91.8 | Pass | None |
| Propulsion.html / Unit 1 | Try it 1.1 | = 27,036 | 27036 | Pass | None |
| Propulsion.html / Unit 1 | Try it 1.1 | = 4000 | 4000 | Pass | None |
| Propulsion.html / Unit 1 | Try it 1.1 | = 31,036 | 31036 | Pass | None |
| Propulsion.html / Unit 1 | Try it 1.1 | 31.0 | 31.036 | Pass | None |
| Propulsion.html / Unit 1 | Try it 1.1 | give 26.1 | 26.1 | Pass | None |
| Propulsion.html / Unit 1 | Try it 1.1 | about 16 | 15.9041 | Pass | None |
| Propulsion.html / Unit 1 | Try it 1.2 | = 600 | 600 | Pass | None |
| Propulsion.html / Unit 1 | Try it 1.2 | = 100 | 100 | Pass | None |
| Propulsion.html / Unit 1 | Try it 1.2 | but 91 | 90.566 | Pass | None |
| Propulsion.html / Unit 1 | Try it 1.2 | against 62 | 61.5385 | Pass | None |
| Propulsion.html / Unit 1 | Try it 1.3 | 20 | 20 | Pass | None |
| Propulsion.html / Unit 1 | Try it 1.3 | kN, 4.0 | 4 | Pass | None |
| Propulsion.html / Unit 1 | Try it 1.4 | 375 | 375 | Pass | None |
| Propulsion.html / Unit 2 | Try it 2.1 | 53.9 | 53.871 | Pass | None |
| Propulsion.html / Unit 2 | Try it 2.1 | and 624 | 624.336 | Pass | None |
| Propulsion.html / Unit 2 | Try it 2.2 | 631 | 631.181 | Pass | None |
| Propulsion.html / Unit 2 | Try it 2.2 | and 413 | 413.237 | Pass | None |
| Propulsion.html / Unit 2 | Try it 2.3 | 826 | 826.289 | Pass | None |
| Propulsion.html / Unit 2 | Try it 2.3 | in, 475 | 475.207 | Pass | None |
| Propulsion.html / Unit 2 | Try it 2.3 | and 57.5 | 57.5109 | Pass | None |
| Propulsion.html / Unit 2 | Try it 2.4 | About 18 | 17.96 | Pass | None |
| Propulsion.html / Unit 3 | Try it 3.1 | 251 | 250.786 | Pass | None |
| Propulsion.html / Unit 3 | Try it 3.1 | m/s, 248 | 247.956 | Pass | None |
| Propulsion.html / Unit 3 | Try it 3.1 | and 36.3 | 36.2944 | Pass | None |
| Propulsion.html / Unit 3 | Try it 3.1 | by 60 | 60.3819 | Pass | None |
| Propulsion.html / Unit 3 | Try it 3.2 | 33.7 | 33.682 | Pass | None |
| Propulsion.html / Unit 3 | Try it 3.3 | of 95.1 | 95.0907 | Pass | None |
| Propulsion.html / Unit 3 | Try it 3.4 | A/A* = 2.64 | 2.63672 | Pass | None |
| Propulsion.html / Unit 3 | Try it 3.4 | p₀/p = 17.1 | 17.0859 | Pass | None |
| Propulsion.html / Unit 3 | Try it 3.4 | Ve = 1158 | 1157.58 | Pass | None |
| Propulsion.html / Unit 4 | Try it 4.1 | 1002 | 1002.49 | Pass | None |
| Propulsion.html / Unit 4 | Try it 4.1 | and 947 | 947.208 | Pass | None |
| Propulsion.html / Unit 4 | Try it 4.2 | 638 | 638.322 | Pass | None |
| Propulsion.html / Unit 4 | Try it 4.2 | K, 1050 | 1049.68 | Pass | None |
| Propulsion.html / Unit 4 | Try it 4.2 | and 389 | 388.687 | Pass | None |
| Propulsion.html / Unit 4 | Try it 4.2 | still 3.8 | 3.83699 | Pass | None |
| Propulsion.html / Unit 4 | Try it 4.3 | 820 | 820.395 | Pass | None |
| Propulsion.html / Unit 4 | Try it 4.3 | and 41 | 41.0198 | Pass | None |
| Propulsion.html / Unit 4 | Try it 4.4 | 1.38 | 1.3784 | Pass | None |
| Propulsion.html / Unit 4 | Try it 4.4 | same 38 | 37.8405 | Pass | None |
| Propulsion.html / Unit 11 | Try it 11.1 | 118 | 117.974 | Pass | None |
| Propulsion.html / Unit 11 | Try it 11.2 | 13 | 13 | Pass | None |
| Propulsion.html / Unit 11 | Try it 11.3 | 39 | 39 | Pass | None |
| Propulsion.html / Unit 11 | Try it 11.3 | kJ/kg, 38.8 | 38.806 | Pass | None |
| Propulsion.html / Unit 11 | Try it 11.3 | of 1.48 | 1.48022 | Pass | None |
| Propulsion.html / Unit 11 | Try it 11.4 | 1190 | 1190 | Pass | None |
| Propulsion.html / Unit 5 | Try it 5.1 | 52.2 | 52.2 | Pass | None |
| Propulsion.html / Unit 5 | Try it 5.1 | with 72 | 72.4138 | Pass | None |
| Propulsion.html / Unit 5 | Try it 5.2 | About 12 | 12.0476 | Pass | None |
| Propulsion.html / Unit 5 | Try it 5.3 | 3.17 | 3.17047 | Pass | None |
| Propulsion.html / Unit 5 | Try it 5.3 | then 4.48 | 4.48372 | Pass | None |
| Propulsion.html / Unit 5 | Try it 5.4 | 4240 | 4244.13 | Pass | None |
| Propulsion.html / Unit 6 | Try it 6.1 | 33.5 | 33.4884 | Pass | None |
| Propulsion.html / Unit 6 | Try it 6.1 | and 16.7 | 16.6667 | Pass | None |
| Propulsion.html / Unit 6 | Try it 6.2 | 4770 | 4766 | Pass | None |
| Propulsion.html / Unit 6 | Try it 6.2 | for 12,000 | 12000 | Pass | None |
| Propulsion.html / Unit 6 | Try it 6.3 | 3.16 | 3.15635 | Pass | None |
| Propulsion.html / Unit 6 | Try it 6.3 | = 167.3 | 167.316 | Pass | None |
| Propulsion.html / Unit 6 | Try it 6.4 | About 51 | 50.56 | Pass | None |
| Propulsion.html / Unit 7 | Try it 7.1 | 785 | 784.532 | Pass | None |
| Propulsion.html / Unit 7 | Try it 7.2 | 60,000 | 60000 | Pass | None |
| Propulsion.html / Unit 7 | Try it 7.2 | from 24.5 | 24.4732 | Pass | None |
| Propulsion.html / Unit 7 | Try it 7.3 | 2.18 | 2.184 | Pass | None |
| Propulsion.html / Unit 7 | Try it 7.3 | and 445 | 445.412 | Pass | None |
| Propulsion.html / Unit 7 | Try it 7.3 | vacuum, 1.76 | 1.75843 | Pass | None |
| Propulsion.html / Unit 7 | Try it 7.3 | and 359 | 358.621 | Pass | None |
| Propulsion.html / Unit 7 | Try it 7.4 | 1.52 | 1.51734 | Pass | None |
| Propulsion.html / Unit 7 | Try it 7.4 | and 5.07 | 5.07335 | Pass | None |
| Propulsion.html / Unit 12 | Try it 12.1 | 9.0 | 8.99984 | Pass | None |
| Propulsion.html / Unit 12 | Try it 12.1 | A 40 | 40 | Pass | None |
| Propulsion.html / Unit 12 | Try it 12.1 | only 12.5 | 12.498 | Pass | None |
| Propulsion.html / Unit 12 | Try it 12.2 | 30 | 30 | Pass | None |
| Propulsion.html / Unit 12 | Try it 12.2 | at 168 | 168 | Pass | None |
| Propulsion.html / Unit 12 | Try it 12.3 | 16 | 15.7927 | Pass | None |
| Propulsion.html / Unit 12 | Try it 12.3 | against 61 | 61.051 | Pass | None |
| Propulsion.html / Unit 12 | Try it 12.4 | 750 | 750 | Pass | None |
| Propulsion.html / Unit 12 | Try it 12.4 | must be 14 | 14 | Pass | None |
| Propulsion.html / Unit 8 | Try it 8.1 | 2850 | 2853.45 | Pass | None |
| Propulsion.html / Unit 8 | Try it 8.1 | and 291 | 290.971 | Pass | None |
| Propulsion.html / Unit 8 | Try it 8.1 | = 1.33 | 1.33012 | Pass | None |
| Propulsion.html / Unit 8 | Try it 8.2 | 217 | 216.732 | Pass | None |
| Propulsion.html / Unit 8 | Try it 8.2 | and 900 | 900 | Pass | None |
| Propulsion.html / Unit 8 | Try it 8.3 | of 28.4 | 28.3553 | Pass | None |
| Propulsion.html / Unit 8 | Try it 8.3 | and 32.4 | 32.3713 | Pass | None |
| Propulsion.html / Unit 8 | Try it 8.4 | about 8.7 | 8.67 | Pass | None |
| Propulsion.html / Unit 9 | Try it 9.1 | 2.88 | 2.87544 | Pass | None |
| Propulsion.html / Unit 9 | Try it 9.2 | 7.77 | 7.76881 | Pass | None |
| Propulsion.html / Unit 9 | Try it 9.2 | of 3.75 | 3.75 | Pass | None |
| Propulsion.html / Unit 9 | Try it 9.3 | 456 | 455.967 | Pass | None |
| Propulsion.html / Unit 9 | Try it 9.3 | against 98 | 97.7592 | Pass | None |
| Propulsion.html / Unit 9 | Try it 9.3 | The 358 | 358.208 | Pass | None |
| Propulsion.html / Unit 9 | Try it 9.4 | 0.187 | 0.186948 | Pass | None |
| Propulsion.html / Unit 9 | Try it 9.4 | of 19 | 19.0634 | Pass | None |
| Propulsion.html / Unit 9 | Try it 9.4 | about 107 | 106.836 | Pass | None |
| Propulsion.html / Unit 10 | Try it 10.1 | 420 | 421.245 | Pass | None |
| Propulsion.html / Unit 10 | Try it 10.2 | 5.05 | 5.04695 | Pass | None |
| Propulsion.html / Unit 10 | Try it 10.2 | against 1.24 | 1.24378 | Pass | None |
| Propulsion.html / Unit 10 | Try it 10.2 | but 4 | 4.05775 | Pass | None |
| Propulsion.html / Unit 10 | Try it 10.3 | 24 | 24 | Pass | None |
| Propulsion.html / Unit 10 | Try it 10.4 | 4000 | 4000 | Pass | None |
| Propulsion.html / Unit 13 | Try it 13.1 | About 9.4 | 9.44794 | Pass | None |
| Propulsion.html / Unit 13 | Try it 13.1 | or 11 | 11.3555 | Pass | None |
| Propulsion.html / Unit 13 | Try it 13.2 | 71.0 | 70.9732 | Pass | None |
| Propulsion.html / Unit 13 | Try it 13.3 | 6370 | 6366.2 | Pass | None |
| Propulsion.html / Unit 13 | Try it 13.4 | 0.221 | 0.220939 | Pass | None |
| Propulsion.html / Unit 13 | Try it 13.4 | about 237 | 236.992 | Pass | None |
| assets/courses/prop/u1.en.json / Unit 1 | Quiz 1.2 | 15 kN | 15 | Pass | None |
| assets/courses/prop/u1.en.json / Unit 1 | Quiz 1.5 | 0.50 | 0.5 | Pass | None |
| assets/courses/prop/u1.en.json / Unit 1 | Quiz 1.6 | 14.9 MW | 14.875 | Pass | None |
| assets/courses/prop/u1.en.json / Unit 1 | Quiz 1.10 | 4 MW | 4 | Pass | None |
| assets/courses/prop/u1.en.json / Unit 1 | Quiz 1.13 | 2 | 2 | Pass | None |
| assets/courses/prop/u1.en.json / Unit 1 | Quiz 1.20 | 1 m/s | 1 | Pass | None |
| assets/courses/prop/u2.en.json / Unit 2 | Quiz 2.2 | 0.286 | 0.285714 | Pass | None |
| assets/courses/prop/u2.en.json / Unit 2 | Quiz 2.3 | 62% | 62.1588 | Pass | None |
| assets/courses/prop/u2.en.json / Unit 2 | Quiz 2.6 | 761 K | 761.074 | Pass | None |
| assets/courses/prop/u2.en.json / Unit 2 | Quiz 2.9 | 0.40 | 0.4 | Pass | None |
| assets/courses/prop/u2.en.json / Unit 2 | Quiz 2.17 | 0 | 0 | Pass | None |
| assets/courses/prop/u2.en.json / Unit 2 | Quiz 2.19 | 40 MJ | 40 | Pass | None |
| assets/courses/prop/u3.en.json / Unit 3 | Quiz 3.1 | 1 | 1 | Pass | None |
| assets/courses/prop/u3.en.json / Unit 3 | Quiz 3.2 | 1.8 | 1.8 | Pass | None |
| assets/courses/prop/u3.en.json / Unit 3 | Quiz 3.5 | 52.8% | 52.8282 | Pass | None |
| assets/courses/prop/u3.en.json / Unit 3 | Quiz 3.7 | M = 1 | 1 | Pass | None |
| assets/courses/prop/u3.en.json / Unit 3 | Quiz 3.8 | 1.69 | 1.6875 | Pass | None |
| assets/courses/prop/u3.en.json / Unit 3 | Quiz 3.12 | keeps 95% of the stagnation pressure | 95 | Pass | None |
| assets/courses/prop/u3.en.json / Unit 3 | Quiz 3.13 | 0.833 | 0.833333 | Pass | None |
| assets/courses/prop/u3.en.json / Unit 3 | Quiz 3.17 | 22% | 22.3936 | Pass | None |
| assets/courses/prop/u3.en.json / Unit 3 | Quiz 3.19 | 1.524 | 1.52434 | Pass | None |
| assets/courses/prop/u4.en.json / Unit 4 | Quiz 4.4 | 500 kJ/kg | 500 | Pass | None |
| assets/courses/prop/u4.en.json / Unit 4 | Quiz 4.5 | 540 kJ/kg | 540 | Pass | None |
| assets/courses/prop/u4.en.json / Unit 4 | Quiz 4.11 | 0.018 kg | 0.017802 | Pass | None |
| assets/courses/prop/u4.en.json / Unit 4 | Quiz 4.16 | 0.867 | 0.866667 | Pass | None |
| assets/courses/prop/u4.en.json / Unit 4 | Quiz 4.19 | 20 kN | 20 | Pass | None |
| assets/courses/prop/u11.en.json / Unit 11 | Quiz 11.6 | 3.84 | 3.8416 | Pass | None |
| assets/courses/prop/u11.en.json / Unit 11 | Quiz 11.10 | 25 kJ/kg | 25 | Pass | None |
| assets/courses/prop/u11.en.json / Unit 11 | Quiz 11.20 | 3.375 | 3.375 | Pass | None |
| assets/courses/prop/u5.en.json / Unit 5 | Quiz 5.2 | 360 kg/s | 360 | Pass | None |
| assets/courses/prop/u5.en.json / Unit 5 | Quiz 5.7 | 0.909 | 0.909091 | Pass | None |
| assets/courses/prop/u5.en.json / Unit 5 | Quiz 5.11 | 45 kN | 45 | Pass | None |
| assets/courses/prop/u5.en.json / Unit 5 | Quiz 5.12 | 5 kN | 5 | Pass | None |
| assets/courses/prop/u5.en.json / Unit 5 | Quiz 5.18 | 360 m/s | 360 | Pass | None |
| assets/courses/prop/u6.en.json / Unit 6 | Quiz 6.2 | 43 MW | 43 | Pass | None |
| assets/courses/prop/u6.en.json / Unit 6 | Quiz 6.4 | 3160 kg | 3160 | Pass | None |
| assets/courses/prop/u6.en.json / Unit 6 | Quiz 6.6 | falls by 10% | 10 | Pass | None |
| assets/courses/prop/u6.en.json / Unit 6 | Quiz 6.13 | 50 g | 50 | Pass | None |
| assets/courses/prop/u6.en.json / Unit 6 | Quiz 6.16 | 4320 kg | 4320 | Pass | None |
| assets/courses/prop/u6.en.json / Unit 6 | Quiz 6.17 | 0.45 | 0.45 | Pass | None |
| assets/courses/prop/u7.en.json / Unit 7 | Quiz 7.3 | 3.92 km/s | 3.92266 | Pass | None |
| assets/courses/prop/u7.en.json / Unit 7 | Quiz 7.6 | 30,000 N·s | 30000 | Pass | None |
| assets/courses/prop/u7.en.json / Unit 7 | Quiz 7.7 | above 1 | 1 | Pass | None |
| assets/courses/prop/u7.en.json / Unit 7 | Quiz 7.12 | 4 | 4 | Pass | None |
| assets/courses/prop/u7.en.json / Unit 7 | Quiz 7.14 | 4.448 N | 4.44822 | Pass | None |
| assets/courses/prop/u7.en.json / Unit 7 | Quiz 7.16 | 340 kg/s | 339.905 | Pass | None |
| assets/courses/prop/u7.en.json / Unit 7 | Quiz 7.20 | 1.964 million lbf | 1.964 | Pass | None |
| assets/courses/prop/u12.en.json / Unit 12 | Quiz 12.8 | 12 s | 12 | Pass | None |
| assets/courses/prop/u12.en.json / Unit 12 | Quiz 12.13 | 35 kN | 34.8782 | Pass | None |
| assets/courses/prop/u12.en.json / Unit 12 | Quiz 12.19 | 120,000 psi | 120000 | Pass | None |
| assets/courses/prop/u8.en.json / Unit 8 | Quiz 8.10 | 1.41 | 1.41421 | Pass | None |
| assets/courses/prop/u8.en.json / Unit 8 | Quiz 8.18 | 4286 m/s | 4285.62 | Pass | None |
| assets/courses/prop/u9.en.json / Unit 9 | Quiz 9.3 | 63% | 63.2121 | Pass | None |
| assets/courses/prop/u9.en.json / Unit 9 | Quiz 9.9 | 0.06 N | 0.06 | Pass | None |
| assets/courses/prop/u9.en.json / Unit 9 | Quiz 9.12 | 4.8 km/s | 4.82831 | Pass | None |
| assets/courses/prop/u9.en.json / Unit 9 | Quiz 9.16 | 89% | 89.1398 | Pass | None |
| assets/courses/prop/u10.en.json / Unit 10 | Quiz 10.2 | 172 | 172 | Pass | None |
| assets/courses/prop/u10.en.json / Unit 10 | Quiz 10.3 | 2.8 | 2.7907 | Pass | None |
| assets/courses/prop/u10.en.json / Unit 10 | Quiz 10.10 | 172,000 kg | 172000 | Pass | None |
| assets/courses/prop/u10.en.json / Unit 10 | Quiz 10.11 | 48.2 MJ/kg | 48.16 | Pass | None |
| assets/courses/prop/u10.en.json / Unit 10 | Quiz 10.15 | 3.6 MJ | 3.6 | Pass | None |
| assets/courses/prop/u10.en.json / Unit 10 | Quiz 10.18 | 35% | 35 | Pass | None |
| assets/courses/prop/u13.en.json / Unit 13 | Quiz 13.2 | 20 dB | 20 | Pass | None |
| assets/courses/prop/u13.en.json / Unit 13 | Quiz 13.3 | 3 dB | 3.0103 | Pass | None |
| assets/courses/prop/u13.en.json / Unit 13 | Quiz 13.5 | 6 dB | 6.0206 | Pass | None |
| assets/courses/prop/u13.en.json / Unit 13 | Quiz 13.7 | 2 | 2 | Pass | None |
| assets/courses/prop/u13.en.json / Unit 13 | Quiz 13.9 | 6000 rpm | 6000 | Pass | None |
| assets/courses/prop/u13.en.json / Unit 13 | Quiz 13.13 | 60% | 60 | Pass | None |
| assets/courses/prop/u13.en.json / Unit 13 | Quiz 13.14 | 2.14 | 2.14359 | Pass | None |
| assets/courses/prop/u6.en.json / Unit 6 | Quiz 6.3 | 20 | 19.8 | Pass | None |
| assets/courses/prop/u8.en.json / Unit 8 | Quiz 8.15 | 512,000 | 512143 | Pass | None |
| assets/courses/prop/u13.en.json / Unit 13 | Quiz 13.1 | 1/256 | 256 | Pass | None |
| assets/courses/prop/u9.en.json / Unit 9 | Quiz 9.2 | 2 | 2 | Pass | None |
| assets/courses/prop/u1.en.json / Unit 1 | Flashcard 1.13 | 35 | 35 | Pass | None |
| assets/courses/prop/u1.en.json / Unit 1 | Flashcard 1.13 | 0.588 | 0.588235 | Pass | None |
| assets/courses/prop/u2.en.json / Unit 2 | Flashcard 2.4 | 0.2857 | 0.285714 | Pass | None |
| assets/courses/prop/u2.en.json / Unit 2 | Flashcard 2.8 | 48.2 | 48.2053 | Pass | None |
| assets/courses/prop/u2.en.json / Unit 2 | Flashcard 2.8 | %, 57.5 | 57.5109 | Pass | None |
| assets/courses/prop/u2.en.json / Unit 2 | Flashcard 2.8 | %, 62.2 | 62.1588 | Pass | None |
| assets/courses/prop/u2.en.json / Unit 2 | Flashcard 2.8 | and 65.1 | 65.1447 | Pass | None |
| assets/courses/prop/u2.en.json / Unit 2 | Flashcard 2.9 | 761 | 761.074 | Pass | None |
| assets/courses/prop/u2.en.json / Unit 2 | Flashcard 2.10 | 475 | 475.44 | Pass | None |
| assets/courses/prop/u3.en.json / Unit 3 | Flashcard 3.4 | 0.528 | 0.528282 | Pass | None |
| assets/courses/prop/u3.en.json / Unit 3 | Flashcard 3.5 | 0.833 | 0.833333 | Pass | None |
| assets/courses/prop/u3.en.json / Unit 3 | Flashcard 3.9 | About 0.0404 | 0.0404184 | Pass | None |
| assets/courses/prop/u3.en.json / Unit 3 | Flashcard 3.11 | 1.176 | 1.17617 | Pass | None |
| assets/courses/prop/u3.en.json / Unit 3 | Flashcard 3.11 | 1.688 | 1.6875 | Pass | None |
| assets/courses/prop/u3.en.json / Unit 3 | Flashcard 3.11 | and 4.235 | 4.23457 | Pass | None |
| assets/courses/prop/u3.en.json / Unit 3 | Flashcard 3.20 | 518 | 518.4 | Pass | None |
| assets/courses/prop/u4.en.json / Unit 4 | Flashcard 4.13 | T₅ = 1127 | 1127.36 | Pass | None |
| assets/courses/prop/u4.en.json / Unit 4 | Flashcard 4.14 | 559 | 558.824 | Pass | None |
| assets/courses/prop/u11.en.json / Unit 11 | Flashcard 11.17 | 3.375 | 3.375 | Pass | None |
| assets/courses/prop/u11.en.json / Unit 11 | Flashcard 11.20 | 105.4 | 105.45 | Pass | None |
| assets/courses/prop/u5.en.json / Unit 5 | Flashcard 5.5 | 70 | 70 | Pass | None |
| assets/courses/prop/u5.en.json / Unit 5 | Flashcard 5.5 | kN, 3.5 | 3.5 | Pass | None |
| assets/courses/prop/u5.en.json / Unit 5 | Flashcard 5.19 | 0.909 | 0.909091 | Pass | None |
| assets/courses/prop/u6.en.json / Unit 6 | Flashcard 6.7 | About 1.24 | 1.23821 | Pass | None |
| assets/courses/prop/u6.en.json / Unit 6 | Flashcard 6.10 | η₀ = 0.339 | 0.339147 | Pass | None |
| assets/courses/prop/u6.en.json / Unit 6 | Flashcard 6.10 | TSFC = 17.14 | 17.1429 | Pass | None |
| assets/courses/prop/u6.en.json / Unit 6 | Flashcard 6.11 | 13,651 | 13651.2 | Pass | None |
| assets/courses/prop/u6.en.json / Unit 6 | Flashcard 6.19 | 10 | 10 | Pass | None |
| assets/courses/prop/u7.en.json / Unit 7 | Flashcard 7.9 | 4433 | 4432.61 | Pass | None |
| assets/courses/prop/u7.en.json / Unit 7 | Flashcard 7.11 | or 2.184 | 2.18408 | Pass | None |
| assets/courses/prop/u7.en.json / Unit 7 | Flashcard 7.12 | 469,900 | 469856 | Pass | None |
| assets/courses/prop/u7.en.json / Unit 7 | Flashcard 7.13 | About 493 | 492.73 | Pass | None |
| assets/courses/prop/u7.en.json / Unit 7 | Flashcard 7.19 | 4.44822 | 4.44822 | Pass | None |
| assets/courses/prop/u12.en.json / Unit 12 | Flashcard 12.18 | 87,200 | 87155.7 | Pass | None |
| assets/courses/prop/u8.en.json / Unit 8 | Flashcard 8.15 | 4286 | 4285.62 | Pass | None |
| assets/courses/prop/u8.en.json / Unit 8 | Flashcard 8.15 | and 437 | 437.012 | Pass | None |
| assets/courses/prop/u8.en.json / Unit 8 | Flashcard 8.16 | 3794 | 3793.81 | Pass | None |
| assets/courses/prop/u8.en.json / Unit 8 | Flashcard 8.16 | and 387 | 386.861 | Pass | None |
| assets/courses/prop/u8.en.json / Unit 8 | Flashcard 8.18 | 522,000 | 521541 | Pass | None |
| assets/courses/prop/u9.en.json / Unit 9 | Flashcard 9.8 | 17,652 | 17652 | Pass | None |
| assets/courses/prop/u9.en.json / Unit 9 | Flashcard 9.9 | 0.255 | 0.254929 | Pass | None |
| assets/courses/prop/u9.en.json / Unit 9 | Flashcard 9.10 | 310 | 309.97 | Pass | None |
| assets/courses/prop/u9.en.json / Unit 9 | Flashcard 9.10 | 1860 | 1859.82 | Pass | None |
| assets/courses/prop/u9.en.json / Unit 9 | Flashcard 9.17 | ratio 9.2 | 9.20796 | Pass | None |
| assets/courses/prop/u9.en.json / Unit 9 | Flashcard 9.17 | about 89 | 89.1398 | Pass | None |
| assets/courses/prop/u10.en.json / Unit 10 | Flashcard 10.13 | 358 | 358.333 | Pass | None |
| assets/courses/prop/u10.en.json / Unit 10 | Flashcard 10.14 | 172,000 | 172000 | Pass | None |
| assets/courses/prop/u10.en.json / Unit 10 | Flashcard 10.18 | 3.6 | 3.6 | Pass | None |
| assets/courses/prop/u13.en.json / Unit 13 | Flashcard 13.4 | 256 | 256 | Pass | None |
| assets/courses/prop/u13.en.json / Unit 13 | Flashcard 13.4 | +24.1 | 24.0824 | Pass | None |
| assets/courses/prop/u13.en.json / Unit 13 | Flashcard 13.5 | +3 | 3.0103 | Pass | None |
| assets/courses/prop/u13.en.json / Unit 13 | Flashcard 13.6 | −6 | -6.0206 | Pass | None |
| assets/courses/prop/u13.en.json / Unit 13 | Flashcard 13.9 | 60 | 60 | Pass | None |
| assets/courses/prop/u13.en.json / Unit 13 | Flashcard 13.10 | 50.3 | 50.3292 | Pass | None |
| assets/courses/prop/u13.en.json / Unit 13 | Flashcard 13.18 | 0.156 | 0.156356 | Pass | None |
| assets/courses/prop/u13.en.json / Unit 13 | Flashcard 13.18 | and 0.0938 | 0.0938139 | Pass | None |
| Propulsion.html / Unit 3 | Key concepts | T*/T₀ = 0.833 | 0.833333 | Pass | None |
| Propulsion.html / Unit 3 | Key concepts | p*/p₀ = 0.528 | 0.528282 | Pass | None |
| Propulsion.html / Unit 11 | Key concepts | = 3.375 | 3.375 | Pass | None |
| Propulsion.html / Unit 10 | Key concepts | by 35 | 35 | Pass | None |
| Propulsion.html / Unit 13 | Key concepts | 2⁸ = 256 | 256 | Pass | None |
| Propulsion.html / Unit 13 | Key concepts | which is 24.1 | 24.0824 | Pass | None |
| Propulsion.html / Unit 13 | Key concepts | 100 is 20 | 20 | Pass | None |
| Propulsion.html / Unit 13 | Key concepts | adds 3 | 3.0103 | Pass | None |
| Propulsion.html / Unit 13 | Key concepts | about 6 | 6.0206 | Pass | None |
| Propulsion.html / Unit 5 | How this helps save the planet | makes 20 | 20 | Pass | None |
| Propulsion.html / Unit 5 | How this helps save the planet | and 70 | 70 | Pass | None |
| Propulsion.html / Unit 6 | How this helps save the planet | about 13.7 | 13.6512 | Pass | None |
| Propulsion.html / Unit 13 | How this helps save the planet | 1/256 | 256 | Pass | None |
| Propulsion.html / Design exercise | Design exercise | = 6.667 | 6.66667 | Pass | None |
| Propulsion.html / Design exercise | Design exercise | = 1.897 | 1.89712 | Pass | None |
| Propulsion.html / Design exercise | Design exercise | 410 | 409.581 | Pass | None |
| Propulsion.html / Design exercise | Design exercise | → 92.5 | 92.4986 | Pass | None |
| Propulsion.html / Design exercise | Design exercise | 350 s → 89.1 | 89.1398 | Pass | None |
| Propulsion.html / Design exercise | Design exercise | 452 s → 82.1 | 82.0769 | Pass | None |
| Propulsion.html / Design exercise | Design exercise | ≈ 337 | 337.457 | Pass | None |
| Propulsion.html / Unit 3 | Atmosphere notes | about 22 | 22.3936 | Pass | None |
| Propulsion.html / Unit 3 | Atmosphere notes | and 22.72 | 22.7181 | Pass | None |
| Propulsion.html / Units and dimensions | Units and dimensions | = 36.576 | 36.576 | Pass | None |
| Propulsion.html / Lab A | Data table, 12 cells | 300, 5, 0.909; 450, 20, 0.714; 600, 35, 0.588; 900, 65, 0.435 | the same, cell by cell | Pass | None |
| Propulsion.html / Lab B | Data table, 12 cells | 10, 0.482, 556; 20, 0.575, 678; 30, 0.622, 761; 40, 0.651, 826 | the same, cell by cell | Pass | None |
| Propulsion.html / Lab C | Data table, 12 cells | 0.8, 1.524, 1.038; 1.0, 1.893, 1.000; 2.0, 7.824, 1.688; 3.0, 36.73, 4.235 | the same, cell by cell | Pass | None |
| Propulsion.html / Lab D | Data table, 12 cells | 0, 20, 1.0; 5, 45, 2.25; 10, 70, 3.5; 12, 80, 4.0 | the same, cell by cell | Pass | None |
| Propulsion.html / Lab E | Data table, 6 cells | 0.01, 3794, 387; 0.001, 4286, 437 | the same, cell by cell | Pass | None |
| Propulsion.html / Lab F | Data table, 12 cells | Jet fuel, 43, 1000; Liquid hydrogen, 120, 358; Battery, 0.25, 172,000; SAF (+12%), 48.16, 893 | the same, cell by cell | Pass | None |
| Propulsion.html / Unit 3 | Data table, 85 cells | 0, 15.04, 288.14, 101.40, 1.2266; 1, 8.55, 281.65, 89.96, 1.1133; 2, 2.06, 275.16, 79.58, 1.0081; 3, −4.43, 268.67, 70.20, 0.9107; 4, −10.92, 262.18, 61.73, 0.8207; 5, −17.41, 255.69, 54.11, 0.7377; 6, −23.90, 249.20, 47.27, 0.6612; 7, −30.39, 242.71, 41.15, 0.5910; 8, −36.88, 236.22, 35.69, 0.5266; 9, −43.37, 229.73, 30.83, 0.4677; 10, −49.86, 223.24, 26.52, 0.4140; 11, −56.35, 216.75, 22.71, 0.3652; 12, −56.46, 216.64, 19.42, 0.3124; 13, −56.46, 216.64, 16.60, 0.2670; 14, −56.46, 216.64, 14.18, 0.2282; 15, −56.46, 216.64, 12.12, 0.1951; 16, −56.46, 216.64, 10.36, 0.1667 | the same, cell by cell | Pass | None |
| Propulsion.html / second method | Compressor exit at π = 30, by small steps (K) | 761.074 | 761.056 | Pass | None |
| Propulsion.html / second method | Lab B at π = 40, by small steps (K) | 826.274 | 826.251 | Pass | None |
| Propulsion.html / second method | Brayton efficiency at π = 20 from heat in and heat out | 0.575109 | 0.575109 | Pass | None |
| Propulsion.html / second method | Example 3.3 exit speed from V dV = −dp/ρ (m/s) | 600.9 | 600.938 | Pass | None |
| Propulsion.html / second method | Example 8.1 exit speed from V dV = −dp/ρ (m/s) | 4285.62 | 4285.62 | Pass | None |
| Propulsion.html / second method | Example 12.3 at γ = 1.4 (m/s) | 3673.08 | 3673.08 | Pass | None |
| Propulsion.html / second method | A/A* at M = 2, γ = 1.4, from equal mass flow | 1.6875 | 1.6875 | Pass | None |
| Propulsion.html / second method | A/A* at M = 3, γ = 1.4, from equal mass flow | 4.23457 | 4.23457 | Pass | None |
| Propulsion.html / second method | A/A* at M = 4, γ = 1.2, from equal mass flow | 28.3553 | 28.3553 | Pass | None |
| Propulsion.html / second method | Example 9.3 Δv, throwing the propellant out in small pieces (m/s) | 1859.82 | 1859.82 | Pass | None |
| Propulsion.html / second method | Exam: Δv at mass ratio 5 in small pieces (m/s) | 5523.59 | 5523.59 | Pass | None |
| Propulsion.html / second method | Try it 9.2 in small pieces (m/s) | 7768.81 | 7768.81 | Pass | None |
| Propulsion.html / second method | Try it 6.2 range, burning the fuel in small pieces (m) | 4.766e+06 | 4.766e+06 | Pass | None |
| Propulsion.html / second method | Try it 13.3 frequency from a stepped swing (Hz) | 106.103 | 106.103 | Pass | None |
| Propulsion.html / second method | Example 12.4 hoop stress from pressure added around half the case (psi) | 120000 | 120000 | Pass | None |
| Propulsion.html / second method | Example 5.1 thrust from the total momentum balance (N) | 70000 | 70000 | Pass | None |
| Propulsion.html / second method | Example 1.2 efficiency from the short formula | 0.588235 | 0.588235 | Pass | None |

