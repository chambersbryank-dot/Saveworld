# Flight Dynamics & Controls (AERO 420): verification record, English, Dec 28, 2026

Result of `scripts/courses/fdc_plus/checks.py`: 261 item-bound values, 49 lab cells, 200 keys and 46 formula lines match the built page and banks; 23 second-route checks agree; 17 of 17 planted errors caught.

## What was wrong, and what changed
Every number in the examples, Try it problems, practice answers, labs, exams and quiz answers was recomputed. All the published values were right. What needed fixing was wording, notation and the quizzes.

| Where | Before | Now |
|---|---|---|
| Unit 1, roadmap check | "the cg must lie between the lightest and heaviest positions" (wrong: weight does not matter here) | between the most forward and the most aft mass |
| Unit 9, Example 9.1 | "Stable for K < 60" | Stable for −6 < K < 60, with both Routh conditions shown |
| Final exam, question 4 | "Max K … K < 6" | 0 < K < 6 |
| Final exam, question 1 | "Step response" | Unit-step response |
| Plain-text line under 46 formulas | Letters, bars and brackets lost, such as `SM=_np-x_cg c` and `T=2θ/α` for 2√(θ/α) | All rewritten, and checked formula by formula |
| Subscripts in the text, quizzes and flashcards | Shown as `C_mα`, `ω_n` | Real subscripts |
| Quizzes | The right answer was first in all 166 multiple-choice questions; 34 were true/false; several were fragments such as "Example cg…" | 79 of 200 questions replaced; five right answers in each position in every unit |
| Quizzes | Five questions leaned on the one before ("At that limit…"), but the quiz app shuffles them | Each question stands on its own, and the checker now looks for this |
| Flashcards | Eight repeated another card | Replaced |
| Units 2, 4 and 8, Go Deeper | The NPTEL course link was dead (404) | The live course page on nptel.ac.in |
| Toolkit, three lines | Named units of the calculus courses, such as "the Jacobian in Unit 6" | Name the units of this course |

**For the translation pass:** the five translated pages and their question banks still have all of the above.

## Every number, item by item

| File / Section | Item Checked | Published Value | Recalculated Value | Status (Pass / Fail) | Fix Required |
|---|---|---|---|---|---|
| Flight_Dynamics_Controls.html / Unit 1 | Example 1.1 | 12,000 | 12000 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 1 | Example 1.2 | = 8000 | 8000 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 1 | Example 1.2 | xcg = 4.44 | 4.44444 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 1 | Example 1.4 | = 6300 | 6300 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 1 | Example 1.4 | 6300 | 6300 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 1 | Try it 1.1 | 3.90 | 3.9 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 1 | Try it 1.1 | = 3.90 | 3.9 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 1 | Practice 1.1 | 2000 | 2000 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 1 | Practice 1.3 | = 5.0 | 5 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 2 | Example 2.1 | SM = 0.10 | 0.1 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 2 | Example 2.1 | (10 | 10 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 2 | Example 2.2 | Cmα = −0.55 | -0.55 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 2 | Example 2.3 | −0.275 | -0.275 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 2 | Example 2.4 | = 36000 | 36000 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 2 | Example 2.4 | M = −720 | -720 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 2 | Try it 2.1 | SM = 0.12 | 0.12 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 2 | Try it 2.1 | Cmα = −0.624 | -0.624 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 2 | Practice 2.1 | 0 | 0 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 3 | Example 3.1 | δe = 0.01875 | 0.01875 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 3 | Example 3.1 | = 1.07 | 1.0743 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 3 | Example 3.2 | α = 0.0909 | 0.0909091 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 3 | Example 3.2 | = 5.21 | 5.20871 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 3 | Example 3.3 | CL = 0.50 | 0.5 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 3 | Example 3.4 | = 9.6 | 9.6 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 3 | Example 3.4 | = 2083 | 2083.33 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 3 | Example 3.4 | 45.6 | 45.6435 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 3 | Try it 3.1 | δe = 0.0100 | 0.01 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 3 | Try it 3.1 | = 0.573 | 0.572958 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 3 | Practice 3.1 | −0.00417 | -0.00416667 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 3 | Practice 3.1 | (−0.24 | -0.238732 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 4 | Example 4.1 | = 0.510 | 0.509858 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 4 | Example 4.1 | φ = 27.0 | 27.0151 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 4 | Example 4.2 | n = 1.122 | 1.12248 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 4 | Example 4.3 | τ = 0.25 | 0.25 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 4 | Example 4.3 | p = 0.05 | 0.05 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 4 | Example 4.4 | × 0.865 | 0.864665 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 4 | Example 4.4 | p = 0.0432 | 0.0432332 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 4 | Try it 4.1 | R = 714 | 713.59 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 4 | Try it 4.1 | n = 1.22 | 1.22077 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 4 | Practice 4.1 | 2.0 | 2 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 4 | Practice 4.2 | 1020 | 1019.72 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 5 | Example 5.1 | ωn = 4 | 4 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 5 | Example 5.1 | ζ = 0.35 | 0.35 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 5 | Example 5.2 | ω = 0.1387 | 0.138687 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 5 | Example 5.2 | T = 45.3 | 45.3048 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 5 | Example 5.3 | ωd = 3.75 | 3.747 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 5 | Example 5.4 | 2.24 | 2.23607 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 5 | Example 5.4 | ωn = 3 | 3 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 5 | Example 5.4 | ζ = 0.667 | 0.666667 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 5 | Try it 5.1 | ωn = 3 | 3 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 5 | Try it 5.1 | ζ = 0.20 | 0.2 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 5 | Try it 5.1 | ωd = 2.94 | 2.93939 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 5 | Practice 5.1 | 90.6 | 90.6096 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 5 | Practice 5.2 | 0.5 | 0.5 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 6 | Example 6.1 | Pole −2 | -2 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 6 | Example 6.1 | τ = 0.5 | 0.5 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 6 | Example 6.1 | gain 2.5 | 2.5 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 6 | Example 6.2 | y(0.5) = 1.580 | 1.5803 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 6 | Example 6.2 | y(1) = 2.162 | 2.16166 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 6 | Example 6.3 | T(0) = 0.714 | 0.714286 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 6 | Example 6.4 | y(t) = 2 | 2 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 6 | Try it 6.1 | y(0.5) = 1.73 | 1.72933 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 6 | Practice 6.1 | = 2 | 2 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 6 | Practice 6.2 | 63.2 | 63.2121 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 6 | Practice 6.4 | 6 | 6 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 7 | Example 7.1 | 30.9 | 30.919 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 7 | Example 7.2 | tp = 0.838 | 0.838429 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 7 | Example 7.2 | ts = 2.86 | 2.85714 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 7 | Example 7.3 | 4.6 | 4.59879 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 7 | Example 7.4 | ζ = 0.690 | 0.690107 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 7 | Try it 7.1 | Mp = 25.4 | 25.3827 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 7 | Try it 7.1 | tp = 0.571 | 0.571293 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 7 | Try it 7.1 | ts = 1.67 | 1.66667 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 7 | Practice 7.1 | 44.4 | 44.4344 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 7 | Practice 7.2 | −1.4 | -1.4 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 7 | Practice 7.2 | ± 3.75 | 3.747 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 8 | Example 8.1 | ωn = 4 | 4 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 8 | Example 8.1 | ζ = 0.25 | 0.25 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 8 | Example 8.1 | (44 | 44.4344 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 8 | Example 8.2 | K = 2.04 | 2.04082 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 8 | Example 8.2 | = 1.429 | 1.42857 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 8 | Example 8.3 | Kd = 3.6 | 3.6 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 8 | Example 8.4 | K = 40 | 40 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 8 | Example 8.4 | ζ = 0.158 | 0.158114 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 8 | Try it 8.1 | ωn = 4.47 | 4.47214 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 8 | Try it 8.1 | ζ = 0.447 | 0.447214 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 8 | Try it 8.1 | Mp = 20.8 | 20.788 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 8 | Try it 8.1 | e = 0.2 | 0.2 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 8 | Practice 8.1 | 0.125 | 0.125 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 9 | Example 9.1 | < 60 | 60 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 9 | Example 9.1 | for −6 | -6 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 9 | Example 9.2 | = 3.317 | 3.31662 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 9 | Example 9.3 | ωc = 3.758 | 3.75826 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 9 | Example 9.3 | PM = 28.0 | 28.0202 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 9 | Example 9.3 | ζ ≈ 0.28 | 0.280202 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 9 | Example 9.3 | exact 0.25 | 0.25 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 9 | Example 9.4 | ωc = 1.572 | 1.5723 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 9 | Example 9.4 | PM = 51.8 | 51.8273 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 9 | Example 9.4 | ζ ≈ 0.52 | 0.518273 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 9 | Example 9.4 | = 0.5 | 0.5 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 9 | Try it 9.1 | < 120 | 120 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 9 | Try it 9.1 | ω = 3.87 | 3.87298 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 9 | Practice 9.2 | 2 | 2 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 10 | Example 10.1 | t = 112.1 | 112.1 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 10 | Example 10.2 | 0.0280 | 0.028025 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 10 | Example 10.2 | (1.61 | 1.60571 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 10 | Example 10.3 | 60 | 60 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 10 | Example 10.4 | = 0.108 | 0.108 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 10 | Example 10.4 | About 231 | 231 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 10 | Example 10.4 | about 14 | 14 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 10 | Try it 10.1 | t = 64.7 | 64.7209 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 10 | Try it 10.1 | ωmax = 0.0162 | 0.0161802 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 10 | Try it 10.1 | (0.93 | 0.927058 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 10 | Practice 10.1 | 79.3 | 79.2665 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 10 | Practice 10.2 | 120 | 120 | Pass | None |
| Flight_Dynamics_Controls.html / Midterm | Exam 1 | 5.0 | 5 | Pass | None |
| Flight_Dynamics_Controls.html / Midterm | Exam 2 | SM = 0.12 | 0.12 | Pass | None |
| Flight_Dynamics_Controls.html / Midterm | Exam 2 | Cmα = −0.60 | -0.6 | Pass | None |
| Flight_Dynamics_Controls.html / Midterm | Exam 3 | δe = 0.01 | 0.01 | Pass | None |
| Flight_Dynamics_Controls.html / Midterm | Exam 3 | (0.57 | 0.572958 | Pass | None |
| Flight_Dynamics_Controls.html / Midterm | Exam 4 | 23.5 | 23.5128 | Pass | None |
| Flight_Dynamics_Controls.html / Midterm | Exam 4 | /14,710 | 14710 | Pass | None |
| Flight_Dynamics_Controls.html / Midterm | Exam 5 | ωn = 5 | 5 | Pass | None |
| Flight_Dynamics_Controls.html / Midterm | Exam 5 | ζ = 0.3 | 0.3 | Pass | None |
| Flight_Dynamics_Controls.html / Final | Exam 1 | 0.632 | 0.632121 | Pass | None |
| Flight_Dynamics_Controls.html / Final | Exam 2 | 37.2 | 37.2326 | Pass | None |
| Flight_Dynamics_Controls.html / Final | Exam 2 | ; 2.67 | 2.66667 | Pass | None |
| Flight_Dynamics_Controls.html / Final | Exam 3 | K = 16 | 16 | Pass | None |
| Flight_Dynamics_Controls.html / Final | Exam 4 | < 6 | 6 | Pass | None |
| Flight_Dynamics_Controls.html / Final | Exam 4 | Answer: 0 | 0 | Pass | None |
| Flight_Dynamics_Controls.html / Final | Exam 5 | 64.7 | 64.7209 | Pass | None |
| Flight_Dynamics_Controls.html / Final | Exam 6 | 20 | 20 | Pass | None |
| assets/courses/fdc/u1.en.json / Unit 1 | Quiz 1.3 | 4.44 m | 4.44444 | Pass | None |
| assets/courses/fdc/u1.en.json / Unit 1 | Quiz 1.5 | 3.0 m | 3 | Pass | None |
| assets/courses/fdc/u1.en.json / Unit 1 | Quiz 1.6 | 7500 N·m | 7500 | Pass | None |
| assets/courses/fdc/u1.en.json / Unit 1 | Quiz 1.11 | 3.90 m | 3.90476 | Pass | None |
| assets/courses/fdc/u1.en.json / Unit 1 | Quiz 1.12 | 20 N | 20 | Pass | None |
| assets/courses/fdc/u1.en.json / Unit 1 | Quiz 1.13 | 300 N·m | 300 | Pass | None |
| assets/courses/fdc/u1.en.json / Unit 1 | Quiz 1.17 | 17.2° | 17.1887 | Pass | None |
| assets/courses/fdc/u1.en.json / Unit 1 | Quiz 1.18 | 0.175 rad | 0.174533 | Pass | None |
| assets/courses/fdc/u1.en.json / Unit 1 | Quiz 1.20 | 5.0 m | 5 | Pass | None |
| assets/courses/fdc/u2.en.json / Unit 2 | Quiz 2.2 | 0.10 | 0.1 | Pass | None |
| assets/courses/fdc/u2.en.json / Unit 2 | Quiz 2.5 | 0.12 | 0.12 | Pass | None |
| assets/courses/fdc/u2.en.json / Unit 2 | Quiz 2.6 | −0.40 | -0.4 | Pass | None |
| assets/courses/fdc/u2.en.json / Unit 2 | Quiz 2.7 | 0.10 | 0.1 | Pass | None |
| assets/courses/fdc/u2.en.json / Unit 2 | Quiz 2.9 | 0.15 | 0.15 | Pass | None |
| assets/courses/fdc/u2.en.json / Unit 2 | Quiz 2.10 | 1080 N·m | 1080 | Pass | None |
| assets/courses/fdc/u2.en.json / Unit 2 | Quiz 2.11 | 980 Pa | 980 | Pass | None |
| assets/courses/fdc/u2.en.json / Unit 2 | Quiz 2.13 | −0.010 | -0.01 | Pass | None |
| assets/courses/fdc/u2.en.json / Unit 2 | Quiz 2.14 | 0.07 | 0.07 | Pass | None |
| assets/courses/fdc/u2.en.json / Unit 2 | Quiz 2.18 | −0.550 | -0.550039 | Pass | None |
| assets/courses/fdc/u3.en.json / Unit 3 | Quiz 3.2 | 1.07° | 1.0743 | Pass | None |
| assets/courses/fdc/u3.en.json / Unit 3 | Quiz 3.5 | 0.030 rad | 0.03 | Pass | None |
| assets/courses/fdc/u3.en.json / Unit 3 | Quiz 3.6 | 0.10 rad | 0.1 | Pass | None |
| assets/courses/fdc/u3.en.json / Unit 3 | Quiz 3.7 | 0.50 | 0.5 | Pass | None |
| assets/courses/fdc/u3.en.json / Unit 3 | Quiz 3.8 | 12000 N | 12000 | Pass | None |
| assets/courses/fdc/u3.en.json / Unit 3 | Quiz 3.9 | 0.40 | 0.4 | Pass | None |
| assets/courses/fdc/u3.en.json / Unit 3 | Quiz 3.12 | 10500 N | 10500 | Pass | None |
| assets/courses/fdc/u3.en.json / Unit 3 | Quiz 3.14 | 1.15° | 1.14592 | Pass | None |
| assets/courses/fdc/u3.en.json / Unit 3 | Quiz 3.15 | −0.012 | -0.012 | Pass | None |
| assets/courses/fdc/u4.en.json / Unit 4 | Quiz 4.2 | 27.0° | 27.0151 | Pass | None |
| assets/courses/fdc/u4.en.json / Unit 4 | Quiz 4.3 | 2 | 2 | Pass | None |
| assets/courses/fdc/u4.en.json / Unit 4 | Quiz 4.5 | 33.1° | 33.1292 | Pass | None |
| assets/courses/fdc/u4.en.json / Unit 4 | Quiz 4.6 | 1.41 | 1.41421 | Pass | None |
| assets/courses/fdc/u4.en.json / Unit 4 | Quiz 4.7 | 1.15 | 1.1547 | Pass | None |
| assets/courses/fdc/u4.en.json / Unit 4 | Quiz 4.8 | 0.20 s | 0.2 | Pass | None |
| assets/courses/fdc/u4.en.json / Unit 4 | Quiz 4.9 | 0.025 rad/s | 0.025 | Pass | None |
| assets/courses/fdc/u4.en.json / Unit 4 | Quiz 4.12 | 636 m | 635.832 | Pass | None |
| assets/courses/fdc/u4.en.json / Unit 4 | Quiz 4.13 | 48.2° | 48.1897 | Pass | None |
| assets/courses/fdc/u4.en.json / Unit 4 | Quiz 4.16 | 0.25 s | 0.25 | Pass | None |
| assets/courses/fdc/u4.en.json / Unit 4 | Quiz 4.17 | 28.6° | 28.6479 | Pass | None |
| assets/courses/fdc/u4.en.json / Unit 4 | Quiz 4.18 | 0.050 rad/s | 0.05 | Pass | None |
| assets/courses/fdc/u4.en.json / Unit 4 | Quiz 4.19 | 20000 N | 20000 | Pass | None |
| assets/courses/fdc/u5.en.json / Unit 5 | Quiz 5.1 | 0.35 | 0.35 | Pass | None |
| assets/courses/fdc/u5.en.json / Unit 5 | Quiz 5.2 | 45 s | 45.3048 | Pass | None |
| assets/courses/fdc/u5.en.json / Unit 5 | Quiz 5.5 | 5 rad/s, 0.30 | 0.3 | Pass | None |
| assets/courses/fdc/u5.en.json / Unit 5 | Quiz 5.6 | 1.0 | 1 | Pass | None |
| assets/courses/fdc/u5.en.json / Unit 5 | Quiz 5.7 | 22.7 s | 22.6524 | Pass | None |
| assets/courses/fdc/u5.en.json / Unit 5 | Quiz 5.8 | 4.77 rad/s | 4.7697 | Pass | None |
| assets/courses/fdc/u5.en.json / Unit 5 | Quiz 5.10 | ωn = 2, ζ = 0.5 | 0.5 | Pass | None |
| assets/courses/fdc/u5.en.json / Unit 5 | Quiz 5.11 | 2 | 2 | Pass | None |
| assets/courses/fdc/u5.en.json / Unit 5 | Quiz 5.12 | 50 s | 50 | Pass | None |
| assets/courses/fdc/u5.en.json / Unit 5 | Quiz 5.14 | 3.61 rad/s | 3.60555 | Pass | None |
| assets/courses/fdc/u5.en.json / Unit 5 | Quiz 5.15 | 1.39 s | 1.38629 | Pass | None |
| assets/courses/fdc/u5.en.json / Unit 5 | Quiz 5.16 | 4 | 4 | Pass | None |
| assets/courses/fdc/u5.en.json / Unit 5 | Quiz 5.19 | 68.0 s | 67.9572 | Pass | None |
| assets/courses/fdc/u6.en.json / Unit 6 | Quiz 6.1 | 2.5 | 2.5 | Pass | None |
| assets/courses/fdc/u6.en.json / Unit 6 | Quiz 6.2 | 63% of its final value | 63.2121 | Pass | None |
| assets/courses/fdc/u6.en.json / Unit 6 | Quiz 6.5 | 2.0 | 2 | Pass | None |
| assets/courses/fdc/u6.en.json / Unit 6 | Quiz 6.6 | 0.5 s | 0.5 | Pass | None |
| assets/courses/fdc/u6.en.json / Unit 6 | Quiz 6.7 | 2.53 | 2.52848 | Pass | None |
| assets/courses/fdc/u6.en.json / Unit 6 | Quiz 6.8 | 2 | 2 | Pass | None |
| assets/courses/fdc/u6.en.json / Unit 6 | Quiz 6.9 | 0.8 | 0.8 | Pass | None |
| assets/courses/fdc/u6.en.json / Unit 6 | Quiz 6.10 | s = −5 | -5 | Pass | None |
| assets/courses/fdc/u6.en.json / Unit 6 | Quiz 6.15 | s = −4 | -4 | Pass | None |
| assets/courses/fdc/u6.en.json / Unit 6 | Quiz 6.17 | 1.2 s | 1.2 | Pass | None |
| assets/courses/fdc/u6.en.json / Unit 6 | Quiz 6.19 | 1.67 | 1.66667 | Pass | None |
| assets/courses/fdc/u6.en.json / Unit 6 | Quiz 6.20 | decays slowly, τ = 10 s | 10 | Pass | None |
| assets/courses/fdc/u7.en.json / Unit 7 | Quiz 7.1 | 31% | 30.919 | Pass | None |
| assets/courses/fdc/u7.en.json / Unit 7 | Quiz 7.5 | 16.3% | 16.3034 | Pass | None |
| assets/courses/fdc/u7.en.json / Unit 7 | Quiz 7.6 | 0.363 s | 0.36276 | Pass | None |
| assets/courses/fdc/u7.en.json / Unit 7 | Quiz 7.7 | 0.8 s | 0.8 | Pass | None |
| assets/courses/fdc/u7.en.json / Unit 7 | Quiz 7.8 | −6 ± 8j | 8 | Pass | None |
| assets/courses/fdc/u7.en.json / Unit 7 | Quiz 7.9 | ωn = 5, ζ = 0.6 | 0.6 | Pass | None |
| assets/courses/fdc/u7.en.json / Unit 7 | Quiz 7.10 | 9.5% | 9.47802 | Pass | None |
| assets/courses/fdc/u7.en.json / Unit 7 | Quiz 7.13 | 0.59 | 0.591155 | Pass | None |
| assets/courses/fdc/u7.en.json / Unit 7 | Quiz 7.14 | 4 rad/s | 4 | Pass | None |
| assets/courses/fdc/u7.en.json / Unit 7 | Quiz 7.15 | 1.68 s | 1.67686 | Pass | None |
| assets/courses/fdc/u7.en.json / Unit 7 | Quiz 7.16 | ζ = 1 | 1 | Pass | None |
| assets/courses/fdc/u7.en.json / Unit 7 | Quiz 7.17 | 0.10 | 0.0995037 | Pass | None |
| assets/courses/fdc/u7.en.json / Unit 7 | Quiz 7.19 | 1.5% | 1.51646 | Pass | None |
| assets/courses/fdc/u8.en.json / Unit 8 | Quiz 8.1 | 0.25 | 0.25 | Pass | None |
| assets/courses/fdc/u8.en.json / Unit 8 | Quiz 8.3 | 3.6 | 3.6 | Pass | None |
| assets/courses/fdc/u8.en.json / Unit 8 | Quiz 8.4 | 0.125 | 0.125 | Pass | None |
| assets/courses/fdc/u8.en.json / Unit 8 | Quiz 8.5 | ωn = 5, ζ = 0.2 | 0.2 | Pass | None |
| assets/courses/fdc/u8.en.json / Unit 8 | Quiz 8.6 | 4 | 4 | Pass | None |
| assets/courses/fdc/u8.en.json / Unit 8 | Quiz 8.7 | 0.5 | 0.5 | Pass | None |
| assets/courses/fdc/u8.en.json / Unit 8 | Quiz 8.8 | 4 | 4 | Pass | None |
| assets/courses/fdc/u8.en.json / Unit 8 | Quiz 8.9 | 1 | 1 | Pass | None |
| assets/courses/fdc/u8.en.json / Unit 8 | Quiz 8.10 | 0.333 | 0.333333 | Pass | None |
| assets/courses/fdc/u8.en.json / Unit 8 | Quiz 8.13 | 0.048 | 0.047619 | Pass | None |
| assets/courses/fdc/u8.en.json / Unit 8 | Quiz 8.17 | 0.1 | 0.1 | Pass | None |
| assets/courses/fdc/u8.en.json / Unit 8 | Quiz 8.18 | 4 s | 4 | Pass | None |
| assets/courses/fdc/u8.en.json / Unit 8 | Quiz 8.19 | 8 | 8 | Pass | None |
| assets/courses/fdc/u9.en.json / Unit 9 | Quiz 9.1 | 60 | 60 | Pass | None |
| assets/courses/fdc/u9.en.json / Unit 9 | Quiz 9.2 | 3.32 rad/s | 3.31662 | Pass | None |
| assets/courses/fdc/u9.en.json / Unit 9 | Quiz 9.3 | 28° | 28.0202 | Pass | None |
| assets/courses/fdc/u9.en.json / Unit 9 | Quiz 9.4 | 0.6 | 0.6 | Pass | None |
| assets/courses/fdc/u9.en.json / Unit 9 | Quiz 9.5 | 0 < K < 6 | 6 | Pass | None |
| assets/courses/fdc/u9.en.json / Unit 9 | Quiz 9.6 | 1.41 rad/s | 1.41421 | Pass | None |
| assets/courses/fdc/u9.en.json / Unit 9 | Quiz 9.7 | 3 | 3 | Pass | None |
| assets/courses/fdc/u9.en.json / Unit 9 | Quiz 9.8 | 2 | 2 | Pass | None |
| assets/courses/fdc/u9.en.json / Unit 9 | Quiz 9.12 | 0.45 | 0.45 | Pass | None |
| assets/courses/fdc/u9.en.json / Unit 9 | Quiz 9.13 | 6.0 dB | 6.0206 | Pass | None |
| assets/courses/fdc/u9.en.json / Unit 9 | Quiz 9.14 | −45° | -45 | Pass | None |
| assets/courses/fdc/u9.en.json / Unit 9 | Quiz 9.20 | s = −1 | -1 | Pass | None |
| assets/courses/fdc/u10.en.json / Unit 10 | Quiz 10.1 | 112 s | 112.1 | Pass | None |
| assets/courses/fdc/u10.en.json / Unit 10 | Quiz 10.3 | 60 N·m·s | 60 | Pass | None |
| assets/courses/fdc/u10.en.json / Unit 10 | Quiz 10.5 | 4 × 10⁻⁴ rad/s² | 0.0004 | Pass | None |
| assets/courses/fdc/u10.en.json / Unit 10 | Quiz 10.6 | 102 s | 102.333 | Pass | None |
| assets/courses/fdc/u10.en.json / Unit 10 | Quiz 10.7 | 0.0205 rad/s | 0.0204665 | Pass | None |
| assets/courses/fdc/u10.en.json / Unit 10 | Quiz 10.8 | 25 N·m·s | 25 | Pass | None |
| assets/courses/fdc/u10.en.json / Unit 10 | Quiz 10.9 | 31.4 N·m·s | 31.4159 | Pass | None |
| assets/courses/fdc/u10.en.json / Unit 10 | Quiz 10.10 | 29 days | 28.9352 | Pass | None |
| assets/courses/fdc/u10.en.json / Unit 10 | Quiz 10.11 | 1.41 | 1.41421 | Pass | None |
| assets/courses/fdc/u10.en.json / Unit 10 | Quiz 10.15 | 0.067°/s | 0.0666667 | Pass | None |
| assets/courses/fdc/u10.en.json / Unit 10 | Quiz 10.18 | 3 N·m·s | 3 | Pass | None |
| assets/courses/fdc/u10.en.json / Unit 10 | Quiz 10.19 | 3.6° | 3.6 | Pass | None |
| assets/courses/fdc/u10.en.json / Unit 10 | Quiz 10.20 | 443 N·m·s/rad | 442.719 | Pass | None |
| assets/courses/fdc/u7.en.json / Unit 7 | Quiz 7.3 | 0.7 | 0.7 | Pass | None |
| assets/courses/fdc/u9.en.json / Unit 9 | Quiz 9.15 | 0.707 | 0.707107 | Pass | None |
| assets/courses/fdc/u9.en.json / Unit 9 | Quiz 9.15 | (−3 | -3.0103 | Pass | None |
| assets/courses/fdc/u9.en.json / Unit 9 | Quiz 9.16 | −20 | -20 | Pass | None |
| assets/courses/fdc/u10.en.json / Unit 10 | Quiz 10.14 | 0.01 | 0.01 | Pass | None |
| assets/courses/fdc/u7.en.json / Unit 7 | Flashcard 7.4 | About 4.6 | 4.59879 | Pass | None |
| assets/courses/fdc/u7.en.json / Unit 7 | Flashcard 7.5 | About 16 | 16.3034 | Pass | None |
| assets/courses/fdc/u2.en.json / Unit 2 | Flashcard 2.16 | 57.3 | 57.2958 | Pass | None |
| assets/courses/fdc/u2.en.json / Unit 2 | Flashcard 2.8 | Falls by 0.05 | 0.05 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 6 | Key concepts | reaches 63.2 | 63.2121 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 6 | Key concepts | about 98 | 98.1684 | Pass | None |
| Flight_Dynamics_Controls.html / Unit 7 | Key concepts | about 4.6 | 4.59879 | Pass | None |
| Flight_Dynamics_Controls.html / Lab A | Data table, 6 cells | Base, 1800, 4.44; +200 kg at 10 m, 2000, 5.00 | the same, cell by cell | Pass | None |
| Flight_Dynamics_Controls.html / Lab B | Data table, 12 cells | 0.20, 0.15, −0.825, 0.0606; 0.25, 0.10, −0.55, 0.0909; 0.30, 0.05, −0.275, 0.182 | the same, cell by cell | Pass | None |
| Flight_Dynamics_Controls.html / Lab C | Data table, 8 cells | ωn, 6.32 rad/s; ζ, 0.158; Damped period, 1.006 s; Overshoot, 60.5% | the same, cell by cell | Pass | None |
| Flight_Dynamics_Controls.html / Lab D | Data table, 8 cells | First order y(0.5), 1.580; Second order peak, 1.309; Peak time, 0.838 s; Settling (2%), 2.86 s | the same, cell by cell | Pass | None |
| Flight_Dynamics_Controls.html / Lab E | Data table, 9 cells | Kp = 16, 44.4%, 4.0; Kp = 2.04, 4.6%, 4.0; Kp = 16, Kd = 3.6, 4.6%, 1.43 | the same, cell by cell | Pass | None |
| Flight_Dynamics_Controls.html / Lab F | Data table, 6 cells | 30°, 64.7; 90°, 112.1; 180°, 158.5 | the same, cell by cell | Pass | None |
| Flight_Dynamics_Controls.html / second method | Q6.11 transform of e^(−3t), by integration | 0.27027 | 0.27027 | Pass | None |
| Flight_Dynamics_Controls.html / second method | Q6.12 transform of a step, by integration | 1.42857 | 1.42857 | Pass | None |
| Flight_Dynamics_Controls.html / second method | Q6.18 inverse of 1/(s(s + 1)), by integration | 0.840336 | 0.840336 | Pass | None |
| Flight_Dynamics_Controls.html / second method | Q6.4 closed loop: Y = G(R − HY) repeated until it settles | 0.422535 | 0.422535 | Pass | None |
| Flight_Dynamics_Controls.html / second method | Q5.20 roots of s² + 14s + 100: damping | 0.7 | 0.7 | Pass | None |
| Flight_Dynamics_Controls.html / second method | Q5.20 natural frequency | 10 | 10 | Pass | None |
| Flight_Dynamics_Controls.html / second method | Q8.16 PD loop: damping | 0.7 | 0.7 | Pass | None |
| Flight_Dynamics_Controls.html / second method | Q6.13 2ẏ + y = 3u: final value | 3 | 3 | Pass | None |
| Flight_Dynamics_Controls.html / second method | Q9.19 root locus on (−2, 0): real poles at K = 0.5 | 0 | 0 | Pass | None |
| Flight_Dynamics_Controls.html / second method | Example 7.1 overshoot, stepped through time (%) | 30.919 | 30.919 | Pass | None |
| Flight_Dynamics_Controls.html / second method | Example 7.2 peak time, stepped through time (s) | 0.8384 | 0.8384 | Pass | None |
| Flight_Dynamics_Controls.html / second method | Example 6.2 y(1), stepped through time | 2.1617 | 2.16166 | Pass | None |
| Flight_Dynamics_Controls.html / second method | Lab E: overshoot of K_p = 16, K_d = 0, stepped (%) | 44.4344 | 44.4344 | Pass | None |
| Flight_Dynamics_Controls.html / second method | Lab E: overshoot of K_p = 16, K_d = 3.6, stepped (%) | 4.59879 | 4.59879 | Pass | None |
| Flight_Dynamics_Controls.html / second method | Lab E: overshoot of K_p = 2.04, K_d = 0, stepped (%) | 4.59879 | 4.59879 | Pass | None |
| Flight_Dynamics_Controls.html / second method | Example 10.1: angle turned in 112.1 s (degrees) | 90 | 89.9973 | Pass | None |
| Flight_Dynamics_Controls.html / second method | Example 10.2: fastest rate on the way (rad/s) | 0.02803 | 0.0280241 | Pass | None |
| Flight_Dynamics_Controls.html / second method | Example 4.4 roll rate after 0.50 s, stepped (rad/s) | 0.0432 | 0.0432332 | Pass | None |
| Flight_Dynamics_Controls.html / second method | Example 8.4 ramp error at K = 40, stepped for 60 s | 0.05 | 0.05 | Pass | None |
| Flight_Dynamics_Controls.html / second method | Practice 8.1 ramp error at K = 16, stepped for 60 s | 0.125 | 0.125 | Pass | None |
| Flight_Dynamics_Controls.html / second method | Example 9.2: swing at K = 60, stepped (rad/s) | 3.31662 | 3.31664 | Pass | None |
| Flight_Dynamics_Controls.html / second method | Example 5.2: phugoid period from speed and flight-path angle, stepped (s) | 45.3048 | 45.305 | Pass | None |
| Flight_Dynamics_Controls.html / second method | Example 4.1: width of a half turn flown at 27.0° of bank (m) | 4000 | 3999.68 | Pass | None |

