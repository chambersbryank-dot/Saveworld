# Avionics & Systems Engineering (AERO 450), English: verification

First-principles check by Claude, Dec 28 2026, under SCIENTIFIC_VERIFICATION_AGREEMENT.md. Made with `python3 scripts/courses/avionics_plus/checks.py --table`; the commit reviewed is the head of the pull request.

Result: 488 item-bound values, 213 printed steps, 82 formula slots, 50 lab cells, 2911 texts, 200 keys and 200 cards match the built page and banks; 18 second-route checks agree; 26 of 26 planted errors caught; 175 legacy checks pass

Not checked here: playing the ten films. Their IDs, titles and posters were confirmed by the film-posters workflow, run 52414720621. No lengths were read, so none is shown.

## 1. Corrections to inherited content

| Where | Was | Now | Why |
|---|---|---|---|
| Unit 1 concepts | Landsat 9 "with Landsat 8, it observes the same place every 8 days" | Together with Landsat 8 | The 8 days needs both satellites |
| Unit 1 concepts | A claim about what MIT 16.842 students prepare, with no source | What a preliminary and a critical design review check | Unsourced claim removed |
| Unit 2 text | Clear interfaces are "how missions such as Landsat 9 reach orbit on schedule" | Landsat 9 brings together instruments and a spacecraft from different teams | No source says the interfaces kept the schedule |
| Unit 3 concepts | 2-of-3 voting beats one unit until R = 0.5 | Adds "with a perfect voter" | Missing condition |
| Units 3 and 9, Hubble | Written as if today, with no date | Dated June 2024, and in step with the NASA article | The state of the gyros changes |
| Lab B | 3(0.607)² − 2(0.607)³ = 0.657 | 3(0.6065)² − 2(0.6065)³ = 0.657 | With 0.607 the line gives 0.658 |
| Unit 5 concepts | 6.02N + 1.76 dB with no condition | For a sine wave that fills the converter’s range | Missing condition |
| Unit 6 concepts | Accelerometer bias error grows with t² | Only for times much shorter than 84 minutes; then gravity makes the error swing | Missing condition (Schuler period, recomputed as 84.4 min) |
| Unit 6 concepts | Cameras and lidar give a position "that does not drift" | Matched to a map, they give a position whose error does not grow with time | A camera alone can drift |
| Unit 6 misconception | "Drift grows linearly" called a myth | "Position drift always grows linearly" | Angle drift from a gyro bias is linear |
| Unit 6, Dragonfly | "Recent" test | Dated October 2026 | NASA blog of Oct 23, 2026 |
| Unit 8 concepts | ADS-B In lets "other aircraft and the ground" receive | Ground stations receive ADS-B Out; ADS-B In is the equipment on aircraft | FAA wording |
| Unit 9 concepts | Rate-monotonic bound with no conditions | Independent tasks that can interrupt each other and must finish before their next period | Missing conditions |
| Landsat 9 link | landsat.gsfc.nasa.gov | science.nasa.gov/mission/landsat-9/ | NASA moved the page |
| Practice 3.2, 4.1, 4.2, 5.3, 6.1 | Borrowed values from an earlier item ("Same 32-bit word…") | Each states its own values | Clearer on their own; answers unchanged |

New worked examples (23) cover topics that the unit summaries name but no example worked. Plain-text formula lines are written out by hand.

## 2. Every checked value (512 rows)

| File / Section | Item Checked | Published Value | Recalculated Value | Status (Pass / Fail) | Fix Required |
|---|---|---|---|---|---|
| Avionics_Systems_Engineering.html / Unit 1 | Example 1.1 | 85 | 85 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 1 | Example 1.2 | 15 | 15 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 1 | Example 1.3 | = 2.1 | 2.1 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 1 | Example 1.3 | + 5.6 | 5.6 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 1 | Example 1.3 | = 7.7 | 7.7 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 1 | Example 1.3 | = 2.7 | 2.7 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 1 | Example 1.3 | + 4.2 | 4.2 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 1 | Example 1.3 | = 6.9 | 6.9 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 1 | Example 1.3 | A, 7.7 | 7.7 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 1 | Example 1.3 | to 6.9 | 6.9 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 1 | Example 1.4 | = 0.333 | 0.333333 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 1 | Example 1.4 | = 0.143 | 0.142857 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 1 | Example 1.4 | 33.3 | 33.3333 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 1 | Example 1.4 | then 14.3 | 14.2857 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 1 | Example 1.5 | = 4.12 | 4.12311 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 1 | Example 1.5 | = 0.214 | 0.213592 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 1 | Example 1.5 | = 7.0 | 7 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 1 | Example 1.5 | 1σ: 4.12 | 4.12311 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 1 | Example 1.5 | margin of 21 | 21.2678 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 1 | Example 1.5 | sum of 7.0 | 7 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 2 | Example 2.1 | 28 | 28 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 2 | Example 2.2 | 66 | 66 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 2 | Example 2.3 | 70 | 70 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 2 | Example 2.4 | = 45 | 45 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 2 | Example 2.4 | bus: 10 | 10 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 2 | Example 2.4 | 45 | 45 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 2 | Example 2.4 | against 10 | 10 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 2 | Example 2.5 | = 56 | 56 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 2 | Example 2.5 | = 0.25 | 0.25 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 2 | Example 2.5 | 25 | 25 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 3 | Example 3.1 | 0.905 | 0.904837 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 3 | Example 3.2 | 0.991 | 0.990944 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 3 | Example 3.3 | 0.975 | 0.974556 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 3 | Example 3.4 | = 0.998 | 0.998004 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 3 | Example 3.4 | = 17.5 | 17.485 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 3 | Example 3.4 | 0.998 | 0.998004 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 3 | Example 3.4 | about 17.5 | 17.485 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 3 | Example 3.5 | = 0.941 | 0.941094 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 3 | Example 3.5 | = 0.9996 | 0.9996 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 3 | Example 3.5 | = 0.960 | 0.959916 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 3 | Example 3.5 | from 0.941 | 0.941094 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 3 | Example 3.5 | to 0.960 | 0.959916 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 3 | Example 3.6 | = 0.2916 | 0.2916 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 3 | Example 3.6 | = 0.6561 | 0.6561 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 3 | Example 3.6 | = 0.9477 | 0.9477 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 3 | Example 3.6 | 0.948 | 0.9477 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 3 | Example 3.6 | = 0.729 | 0.729 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 4 | Example 4.1 | 160 | 160 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 4 | Example 4.2 | 2.998 × 10⁻³ | 0.002998 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 4 | Example 4.3 | 2 × 10⁻⁶ | 2e-06 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 4 | Example 4.4 | = 1.0 × 10⁻⁴ | 0.0001 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 4 | Example 4.4 | = 1.10 × 10⁻⁴ | 0.000109999 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 4 | Example 4.4 | About 1.1 × 10⁻⁴ | 0.000109999 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 4 | Example 4.4 | about 91 | 90.9099 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 4 | Example 4.5 | = 9.03 × 10⁻⁷ | 9.025e-07 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 4 | Example 4.5 | = 5.0 × 10⁻⁵ | 5e-05 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 4 | Example 4.5 | = 5.09 × 10⁻⁵ | 5.09025e-05 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 4 | Example 4.5 | 5.1 × 10⁻⁵ | 5.09025e-05 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 4 | Example 4.5 | about 51 | 50.9025 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 5 | Example 5.1 | 2.44 | 2.44141 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 5 | Example 5.2 | 74.0 | 74 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 5 | Example 5.3 | 0.32 | 0.32 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 5 | Example 5.4 | = 34 | 34 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 5 | Example 5.4 | = 680 | 680 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 5 | Example 5.4 | = 6.8 × 10⁻⁴ | 0.00068 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 5 | Example 5.4 | = 512 | 512 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 5 | Example 5.4 | = 0.753 | 0.752941 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 5 | Example 5.4 | 0.68 | 0.68 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 5 | Example 5.4 | about 75 | 75.2941 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 5 | Example 5.5 | = 3.70 × 10⁷ | 3.7e+07 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 5 | Example 5.5 | = 5.18 × 10⁸ | 5.18e+08 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 5 | Example 5.5 | = 64.8 | 64.75 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 5 | Example 5.5 | About 65 | 64.75 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 5 | Example 5.6 | = 800 | 800 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 5 | Example 5.6 | = 100 | 100 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 5 | Example 5.6 | than 800 | 800 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 5 | Example 5.6 | false 100 | 100 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 6 | Example 6.1 | 17.7 | 17.652 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 6 | Example 6.2 | 1765 | 1765.2 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 6 | Example 6.2 | 1765 m, 100 | 100 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 6 | Example 6.3 | 300 | 299.792 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 6 | Example 6.4 | = 0.30 | 0.3 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 6 | Example 6.4 | = 10.0 | 10 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 6 | Example 6.4 | = 1.00 × 10⁻⁶ | 1.00069e-06 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 6 | Example 6.4 | 10.0 | 10 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 6 | Example 6.4 | error of 1.0 | 1.00069 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 6 | Example 6.5 | = 299.8 | 299.792 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 6 | Example 6.5 | = 0.150 | 0.149896 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 6 | Example 6.5 | 299.8 | 299.792 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 6 | Example 6.5 | and 15 | 14.9896 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 7 | Example 7.1 | = 5.76 | 5.76 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 7 | Example 7.1 | 2.4 | 2.4 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 7 | Example 7.2 | 0.64 | 0.64 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 7 | Example 7.3 | = 103.2 | 103.2 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 7 | Example 7.3 | 103.2 | 103.2 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 7 | Example 7.3 | variance 5.76 | 5.76 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 7 | Example 7.4 | = 9.76 | 9.76 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 7 | Example 7.4 | = 0.520 | 0.520256 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 7 | Example 7.4 | = 4.68 | 4.6848 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 7 | Example 7.4 | K = 0.520 | 0.520256 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 7 | Example 7.4 | P = 4.68 | 4.6823 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 7 | Example 7.5 | = 8.325 | 8.32456 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 7 | Example 7.5 | = 0.481 | 0.480506 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 7 | Example 7.5 | = 4.325 | 4.32456 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 7 | Example 7.5 | about 4.32 | 4.32456 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 7 | Example 7.5 | σ = 2.08 | 2.07956 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 7 | Example 7.5 | gain of 0.48 | 0.480506 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 8 | Example 8.1 | 425 | 425.029 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 8 | Example 8.2 | = 0.2750 | 0.275039 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 8 | Example 8.2 | 139.2 | 139.217 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 8 | Example 8.3 | About 1833 | 1833.33 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 8 | Example 8.4 | = 51.0 | 50.9691 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 8 | Example 8.4 | = −85.2 | -85.2 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 8 | Example 8.4 | = 7.8 | 7.8 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 8 | Example 8.4 | with 7.8 | 7.75219 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 8 | Example 8.4 | use up 6 | 6.0206 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 8 | Example 8.5 | = 120 | 120 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 8 | Example 8.5 | = 1200 | 1200 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 8 | Example 8.5 | = 0.144 | 0.144 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 8 | Example 8.5 | About 14 | 14.4 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 9 | Example 9.1 | 0.45 | 0.45 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 9 | Example 9.2 | 0.780 | 0.779763 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 9 | Example 9.2 | so 0.45 | 0.45 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 9 | Example 9.3 | About 14.3 | 14.2857 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 9 | Example 9.3 | to 50 | 50 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 9 | Example 9.4 | = 0.867 | 0.866667 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 9 | Example 9.4 | the 0.780 | 0.779763 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 9 | Example 9.4 | = 14 | 14 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 9 | Example 9.4 | 14 | 14 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 9 | Example 9.5 | = 0.500 | 0.5 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 9 | Example 9.5 | = 125 | 125 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 9 | Example 9.5 | 125 | 125 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 10 | Example 10.1 | 2034 | 2034 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 10 | Example 10.2 | 2 | 2 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 10 | Example 10.3 | 2037 | 2037 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 10 | Example 10.4 | = 18 | 18 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 10 | Example 10.4 | = 0.85 | 0.85 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 10 | Example 10.4 | 18 | 18 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 10 | Example 10.4 | and 85 | 85 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 10 | Example 10.4 | other 36 | 36 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 10 | Example 10.5 | = 44.9 | 44.8906 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 10 | Example 10.5 | 45 | 45 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 10 | Example 10.6 | = 60 | 60 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 10 | Example 10.6 | = 360 | 360 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 10 | Example 10.6 | 6 | 6 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 1 | Practice 1.1 | 2. | 2 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 1 | Practice 1.2 | 520 | 520 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 2 | Practice 2.1 | 56 | 56 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 2 | Practice 2.2 | 6 | 6 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 3 | Practice 3.1 | 100,000 | 100000 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 3 | Practice 3.2 | 0.607 | 0.606531 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 3 | Practice 3.2 | , 0.845 | 0.845182 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 3 | Practice 3.2 | , 0.657 | 0.657378 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 3 | Practice 3.3 | 0.998 | 0.998004 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 4 | Practice 4.1 | 64 | 64 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 4 | Practice 4.2 | 3 × 10⁻³ | 0.003 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 5 | Practice 5.1 | 16,384 | 16384 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 5 | Practice 5.2 | 49.9 | 49.92 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 5 | Practice 5.3 | 0.032 | 0.032 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 5 | Practice 5.4 | 0.153 | 0.152588 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 6 | Practice 6.1 | 0.49 | 0.490333 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 6 | Practice 6.2 | 0.1 | 0.1 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 6 | Practice 6.4 | 10 | 10.0069 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 7 | Practice 7.1 | σ = 1.41 | 1.41421 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 7 | Practice 7.2 | 1 | 1 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 7 | Practice 7.3 | Near 0 | 1e-09 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 8 | Practice 8.1 | 6.02 | 6.0206 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 8 | Practice 8.2 | 0.275 | 0.275039 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 8 | Practice 8.3 | About 68 | 68.1818 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 9 | Practice 9.1 | 0.828 | 0.828427 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 9 | Practice 9.2 | 0.757 | 0.756828 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 9 | Practice 9.3 | 0.55 | 0.55 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 10 | Practice 10.3 | 2024 | 2024 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 1 | Try it 1.1 | = 50 | 50 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 1 | Try it 1.1 | = 0.087 | 0.0869565 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 1 | Try it 1.1 | 8.7 | 8.69565 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 1 | Try it 1.1 | grew by 15 | 15 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 1 | Try it 1.2 | = 6.8 | 6.8 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 1 | Try it 1.2 | = 7.1 | 7.1 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 1 | Try it 1.2 | = 7.0 | 7 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 1 | Try it 1.2 | = 6.8 | 6.8 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 1 | Try it 1.2 | first, 7.1 | 7.1 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 1 | Try it 1.2 | to 6.8 | 6.8 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 1 | Try it 1.2 | wins, 7.0 | 7 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 1 | Try it 1.3 | = 45 | 45 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 1 | Try it 1.3 | = 0.333 | 0.333333 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 1 | Try it 1.3 | Yes: 45 | 45 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 1 | Try it 1.3 | margin of 33 | 33.3333 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 2 | Try it 2.1 | = 66 | 66 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 2 | Try it 2.1 | = 78 | 78 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 2 | Try it 2.1 | = 12 | 12 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 2 | Try it 2.1 | 12 | 12 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 2 | Try it 2.2 | = 32,000 | 32000 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 2 | Try it 2.2 | = 8000 | 8000 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 2 | Try it 2.2 | = 4800 | 4800 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 2 | Try it 2.2 | = 44,800 | 44800 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 2 | Try it 2.2 | = 0.448 | 0.448 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 2 | Try it 2.2 | 44.8 | 44.8 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 2 | Try it 2.2 | or 44.8 | 44.8 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 2 | Try it 2.3 | = 600 | 600 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 2 | Try it 2.3 | = 180 | 180 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 2 | Try it 2.3 | to 67 | 67 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 2 | Try it 2.4 | = 30 | 30 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 2 | Try it 2.4 | = 5 | 5 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 2 | Try it 2.4 | = 0.167 | 0.166667 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 2 | Try it 2.4 | About 17 | 16.6667 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 3 | Try it 3.1 | or 26,280 | 26280 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 3 | Try it 3.1 | = 0.526 | 0.5256 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 3 | Try it 3.1 | = 0.591 | 0.591201 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 3 | Try it 3.1 | = 0.833 | 0.832883 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 3 | Try it 3.1 | 0.591 | 0.591201 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 3 | Try it 3.1 | and 0.833 | 0.832883 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 3 | Try it 3.2 | = 1.005 × 10⁻⁵ | 1.00503e-05 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 3 | Try it 3.2 | = 99,499 | 99499.2 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 3 | Try it 3.2 | near 99,500 | 99500 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 3 | Try it 3.3 | = 0.352 | 0.352 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 3 | Try it 3.3 | No: 0.352 | 0.352 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 3 | Try it 3.4 | = 5000 | 4999.5 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 3 | Try it 3.4 | About 5000 | 4999.5 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 3 | Try it 3.4 | or 7 | 6.84863 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 4 | Try it 4.1 | = 108 | 108 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 4 | Try it 4.1 | = 90 | 90 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 4 | Try it 4.1 | = 140 | 140 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 4 | Try it 4.1 | C (140 | 140 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 4 | Try it 4.1 | A (108 | 108 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 4 | Try it 4.1 | B (90 | 90 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 4 | Try it 4.2 | = 0.0347 | 0.034651 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 4 | Try it 4.2 | = 0.035 | 0.035 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 4 | Try it 4.2 | 0.0347 | 0.034651 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 4 | Try it 4.2 | against 0.035 | 0.035 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 4 | Try it 4.3 | = 1.0 × 10⁻⁶ | 1e-06 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 4 | Try it 4.3 | = 2.1 × 10⁻⁵ | 2.1e-05 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 4 | Try it 4.3 | About 2.1 × 10⁻⁵ | 2.1e-05 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 4 | Try it 4.3 | up 95 | 95.2382 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 5 | Try it 5.1 | = 3.05 × 10⁻⁴ | 0.000305176 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 5 | Try it 5.1 | = 86.0 | 86.04 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 5 | Try it 5.1 | 0.305 | 0.305176 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 5 | Try it 5.1 | and 86.0 | 86.04 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 5 | Try it 5.2 | = 2000 | 2000 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 5 | Try it 5.2 | = 1024 | 1024 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 5 | Try it 5.2 | = 2048 | 2048 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 5 | Try it 5.2 | = 0.098 | 0.0976562 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 5 | Try it 5.2 | 11 | 11 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 5 | Try it 5.2 | step of 0.098 | 0.0976562 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 5 | Try it 5.3 | = 2778 | 2777.78 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 5 | Try it 5.3 | = 2000 | 2000 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 5 | Try it 5.3 | = 0.72 | 0.72 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 5 | Try it 5.3 | About 2778 | 2777.78 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 5 | Try it 5.3 | is 72 | 72 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 5 | Try it 5.4 | = 181 | 181 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 5 | Try it 5.4 | = 90.5 | 90.5 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 5 | Try it 5.4 | 90.5 | 90.5 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 6 | Try it 6.1 | = 600 | 600 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 6 | Try it 6.1 | = 176.5 | 176.52 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 6 | Try it 6.1 | About 177 | 176.52 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 6 | Try it 6.1 | or 9.807 × 10⁻⁴ | 0.000980665 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 6 | Try it 6.2 | = 1.0 | 1 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 6 | Try it 6.2 | = 3.49 | 3.49048 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 6 | Try it 6.2 | 1.0 | 1 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 6 | Try it 6.2 | about 3.5 | 3.49048 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 6 | Try it 6.3 | = 0.20 | 0.2 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 6 | Try it 6.3 | = 11.3 | 11.3099 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 6 | Try it 6.3 | No. 11.3 | 11.3099 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 6 | Try it 6.4 | = 0.90 | 0.9 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 6 | Try it 6.4 | = 19.7 | 19.7 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 6 | Try it 6.4 | = 3.00 × 10⁻⁶ | 3.00208e-06 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 6 | Try it 6.4 | 19.7 | 19.7 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 6 | Try it 6.4 | error of 3.0 | 3.00208 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 7 | Try it 7.1 | = 36 | 36 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 7 | Try it 7.1 | = 64 | 64 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 7 | Try it 7.1 | = 0.64 | 0.64 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 7 | Try it 7.1 | = 203.6 | 203.6 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 7 | Try it 7.1 | = 4.8 | 4.8 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 7 | Try it 7.1 | 203.6 | 203.6 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 7 | Try it 7.1 | with σ = 4.8 | 4.8 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 7 | Try it 7.2 | = 0.20 | 0.2 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 7 | Try it 7.2 | = 506 | 506 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 7 | Try it 7.2 | = 20 | 20 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 7 | Try it 7.2 | 506 | 506 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 7 | Try it 7.2 | variance 20 | 20 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 7 | Try it 7.3 | = 1.73 | 1.73205 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 7 | Try it 7.3 | = 9 | 9 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 7 | Try it 7.3 | 1.73 | 1.73205 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 7 | Try it 7.4 | = 5 | 5 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 7 | Try it 7.4 | = 5 | 5 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 7 | Try it 7.4 | = 4.4 | 4.4 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 7 | Try it 7.4 | = 15 | 15 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 7 | Try it 7.4 | beyond 15 | 15 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 8 | Try it 8.1 | = 10.95 | 10.9545 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 8 | Try it 8.1 | = 1.414 | 1.41421 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 8 | Try it 8.1 | = 50.9 | 50.9397 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 8 | Try it 8.1 | About 51 | 50.9589 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 8 | Try it 8.2 | = 12.0 | 12.0412 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 8 | Try it 8.2 | = 16 | 16 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 8 | Try it 8.2 | 12 | 12.0412 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 8 | Try it 8.2 | or 16 | 16 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 8 | Try it 8.3 | = 0.3065 | 0.306536 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 8 | Try it 8.3 | = 132.3 | 132.255 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 8 | Try it 8.3 | 0.307 | 0.306536 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 8 | Try it 8.3 | and 132.3 | 132.255 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 8 | Try it 8.4 | = 3000 | 3000 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 8 | Try it 8.4 | = 250 | 250 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 8 | Try it 8.4 | 3 | 3 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 8 | Try it 8.4 | against 250 | 250 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 9 | Try it 9.1 | = 0.65 | 0.65 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 9 | Try it 9.1 | = 0.780 | 0.779763 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 9 | Try it 9.1 | Yes: 0.65 | 0.65 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 9 | Try it 9.1 | About 35 | 35 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 9 | Try it 9.2 | = 0.833 | 0.833333 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 9 | Try it 9.2 | bound of 0.828 | 0.828427 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 9 | Try it 9.2 | = 6 | 6 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 9 | Try it 9.2 | finishes at 6 | 6 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 9 | Try it 9.3 | = 0.757 | 0.756828 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 9 | Try it 9.3 | = 1.19 | 1.1889 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 9 | Try it 9.3 | About 19 | 18.9173 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 10 | Try it 10.1 | = 0.85 | 0.85 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 10 | Try it 10.1 | = 27 | 27 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 10 | Try it 10.1 | = 3 | 3 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 10 | Try it 10.1 | 85 | 85 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 10 | Try it 10.1 | about 3 | 3 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 10 | Try it 10.2 | = 0.94 | 0.94 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 10 | Try it 10.2 | 94 | 94 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 10 | Try it 10.3 | = 21.9 | 21.8543 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 10 | Try it 10.3 | up to 22 | 22 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 10 | Try it 10.3 | 22 | 22 | Pass | None |
| Avionics_Systems_Engineering.html / Midterm | Exam 1.1 | 45 | 45 | Pass | None |
| Avionics_Systems_Engineering.html / Midterm | Exam 1.2 | = 0.905 | 0.904837 | Pass | None |
| Avionics_Systems_Engineering.html / Midterm | Exam 1.2 | 0.991 | 0.990944 | Pass | None |
| Avionics_Systems_Engineering.html / Midterm | Exam 1.3 | 126 | 126 | Pass | None |
| Avionics_Systems_Engineering.html / Midterm | Exam 1.4 | 4.88 | 4.88281 | Pass | None |
| Avionics_Systems_Engineering.html / Midterm | Exam 1.5 | 62.0 | 61.96 | Pass | None |
| Avionics_Systems_Engineering.html / Final | Exam 2.1 | 8.83 | 8.82598 | Pass | None |
| Avionics_Systems_Engineering.html / Final | Exam 2.2 | = 12.5 | 12.5 | Pass | None |
| Avionics_Systems_Engineering.html / Final | Exam 2.2 | 3.54 | 3.53553 | Pass | None |
| Avionics_Systems_Engineering.html / Final | Exam 2.3 | 0.8 | 0.8 | Pass | None |
| Avionics_Systems_Engineering.html / Final | Exam 2.4 | 143.3 | 143.314 | Pass | None |
| Avionics_Systems_Engineering.html / Final | Exam 2.5 | 0.5 | 0.5 | Pass | None |
| Avionics_Systems_Engineering.html / Final | Exam 2.6 | 0.990 | 0.990099 | Pass | None |
| Avionics_Systems_Engineering.html / Lab A | Lab A | = 28 | 28 | Pass | None |
| Avionics_Systems_Engineering.html / Lab A | Lab A | = 66 | 66 | Pass | None |
| Avionics_Systems_Engineering.html / Lab B | Lab B | = 0.607 | 0.606531 | Pass | None |
| Avionics_Systems_Engineering.html / Lab B | Lab B | = 0.657 | 0.657378 | Pass | None |
| Avionics_Systems_Engineering.html / Lab C | Lab C | = 5 | 5 | Pass | None |
| Avionics_Systems_Engineering.html / Lab C | Lab C | = 2.4 | 2.4 | Pass | None |
| Avionics_Systems_Engineering.html / Lab D | Lab D | = 39.06 | 39.0625 | Pass | None |
| Avionics_Systems_Engineering.html / Lab D | Lab D | = 98.1 | 98.08 | Pass | None |
| Avionics_Systems_Engineering.html / Lab E | Lab E | = 0.49 | 0.490333 | Pass | None |
| Avionics_Systems_Engineering.html / Lab E | Lab E | = 2.4 | 2.4 | Pass | None |
| Avionics_Systems_Engineering.html / Lab E | Lab E | b = 9.807 × 10⁻³ | 0.00980665 | Pass | None |
| Avionics_Systems_Engineering.html / Lab F | Lab F | = 0.828 | 0.828427 | Pass | None |
| Avionics_Systems_Engineering.html / Lab F | Lab F | = 0.757 | 0.756828 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 6 | Key concepts | than 84 | 84.4058 | Pass | None |
| Avionics_Systems_Engineering.html / Unit 6 | Key concepts | about 300 | 299.792 | Pass | None |
| Avionics_Systems_Engineering.html / Constants | Constants table | 299,792,458 | 2.99792e+08 | Pass | None |
| Avionics_Systems_Engineering.html / Constants | Constants table | 9.80665 | 9.80665 | Pass | None |
| Avionics_Systems_Engineering.html / Constants | Constants table | 8760 | 8760 | Pass | None |
| assets/courses/avionics/u1.en.json / Unit 1 | Quiz 1.2 | 10 kg | 10 | Pass | None |
| assets/courses/avionics/u1.en.json / Unit 1 | Quiz 1.3 | 30% | 30 | Pass | None |
| assets/courses/avionics/u1.en.json / Unit 1 | Quiz 1.7 | 8.0 | 8 | Pass | None |
| assets/courses/avionics/u1.en.json / Unit 1 | Quiz 1.8 | 0.2 | 0.2 | Pass | None |
| assets/courses/avionics/u1.en.json / Unit 1 | Quiz 1.10 | 7 m | 7 | Pass | None |
| assets/courses/avionics/u1.en.json / Unit 1 | Quiz 1.12 | 50 ms | 50 | Pass | None |
| assets/courses/avionics/u1.en.json / Unit 1 | Quiz 1.14 | 1.85 | 1.85 | Pass | None |
| assets/courses/avionics/u1.en.json / Unit 1 | Quiz 1.15 | 25% | 25 | Pass | None |
| assets/courses/avionics/u1.en.json / Unit 1 | Quiz 1.17 | 0.985 | 0.985 | Pass | None |
| assets/courses/avionics/u2.en.json / Unit 2 | Quiz 2.2 | 10 | 10 | Pass | None |
| assets/courses/avionics/u2.en.json / Unit 2 | Quiz 2.3 | 4.2 | 4.22222 | Pass | None |
| assets/courses/avionics/u2.en.json / Unit 2 | Quiz 2.5 | 30 | 30 | Pass | None |
| assets/courses/avionics/u2.en.json / Unit 2 | Quiz 2.7 | 80% | 80 | Pass | None |
| assets/courses/avionics/u2.en.json / Unit 2 | Quiz 2.10 | 8 | 8 | Pass | None |
| assets/courses/avionics/u2.en.json / Unit 2 | Quiz 2.12 | 6.4 kbit/s | 6.4 | Pass | None |
| assets/courses/avionics/u2.en.json / Unit 2 | Quiz 2.15 | 300 kbit/s | 300 | Pass | None |
| assets/courses/avionics/u2.en.json / Unit 2 | Quiz 2.17 | A connector with 37 pins | 37 | Pass | None |
| assets/courses/avionics/u2.en.json / Unit 2 | Quiz 2.18 | 20% | 20 | Pass | None |
| assets/courses/avionics/u3.en.json / Unit 3 | Quiz 3.1 | 5000 h | 5000 | Pass | None |
| assets/courses/avionics/u3.en.json / Unit 3 | Quiz 3.3 | 0.37 | 0.367879 | Pass | None |
| assets/courses/avionics/u3.en.json / Unit 3 | Quiz 3.4 | 0.72 | 0.72 | Pass | None |
| assets/courses/avionics/u3.en.json / Unit 3 | Quiz 3.5 | 0.96 | 0.96 | Pass | None |
| assets/courses/avionics/u3.en.json / Unit 3 | Quiz 3.7 | 0.972 | 0.972 | Pass | None |
| assets/courses/avionics/u3.en.json / Unit 3 | Quiz 3.8 | 0.5 | 0.5 | Pass | None |
| assets/courses/avionics/u3.en.json / Unit 3 | Quiz 3.9 | 0.95 | 0.95 | Pass | None |
| assets/courses/avionics/u3.en.json / Unit 3 | Quiz 3.12 | 0.90 | 0.904382 | Pass | None |
| assets/courses/avionics/u3.en.json / Unit 3 | Quiz 3.15 | Six | 6 | Pass | None |
| assets/courses/avionics/u3.en.json / Unit 3 | Quiz 3.17 | 0.001 | 0.001 | Pass | None |
| assets/courses/avionics/u3.en.json / Unit 3 | Quiz 3.20 | 1% | 0.995017 | Pass | None |
| assets/courses/avionics/u4.en.json / Unit 4 | Quiz 4.1 | 84 | 84 | Pass | None |
| assets/courses/avionics/u4.en.json / Unit 4 | Quiz 4.3 | 0.02 | 0.02 | Pass | None |
| assets/courses/avionics/u4.en.json / Unit 4 | Quiz 4.4 | 0.28 | 0.28 | Pass | None |
| assets/courses/avionics/u4.en.json / Unit 4 | Quiz 4.8 | one quarter | 0.25 | Pass | None |
| assets/courses/avionics/u4.en.json / Unit 4 | Quiz 4.16 | 10⁻⁶ | 1e-06 | Pass | None |
| assets/courses/avionics/u4.en.json / Unit 4 | Quiz 4.19 | 10% | 10 | Pass | None |
| assets/courses/avionics/u5.en.json / Unit 5 | Quiz 5.1 | 1024 | 1024 | Pass | None |
| assets/courses/avionics/u5.en.json / Unit 5 | Quiz 5.2 | 20 mV | 20 | Pass | None |
| assets/courses/avionics/u5.en.json / Unit 5 | Quiz 5.3 | 6 dB | 6.02 | Pass | None |
| assets/courses/avionics/u5.en.json / Unit 5 | Quiz 5.5 | 0.48 ms | 0.48 | Pass | None |
| assets/courses/avionics/u5.en.json / Unit 5 | Quiz 5.8 | faster than 2 kHz | 2 | Pass | None |
| assets/courses/avionics/u5.en.json / Unit 5 | Quiz 5.9 | 10 Hz | 10 | Pass | None |
| assets/courses/avionics/u5.en.json / Unit 5 | Quiz 5.11 | 13 | 13 | Pass | None |
| assets/courses/avionics/u5.en.json / Unit 5 | Quiz 5.13 | 75% | 75 | Pass | None |
| assets/courses/avionics/u5.en.json / Unit 5 | Quiz 5.14 | 14 bits | 14 | Pass | None |
| assets/courses/avionics/u5.en.json / Unit 5 | Quiz 5.15 | 4 | 4 | Pass | None |
| assets/courses/avionics/u5.en.json / Unit 5 | Quiz 5.17 | 30 MB | 30 | Pass | None |
| assets/courses/avionics/u5.en.json / Unit 5 | Quiz 5.20 | 500 | 500 | Pass | None |
| assets/courses/avionics/u6.en.json / Unit 6 | Quiz 6.2 | 1 g | 1 | Pass | None |
| assets/courses/avionics/u6.en.json / Unit 6 | Quiz 6.3 | 9 times as large | 9 | Pass | None |
| assets/courses/avionics/u6.en.json / Unit 6 | Quiz 6.4 | 100 m | 100 | Pass | None |
| assets/courses/avionics/u6.en.json / Unit 6 | Quiz 6.5 | 1.0° | 1 | Pass | None |
| assets/courses/avionics/u6.en.json / Unit 6 | Quiz 6.6 | 3 m | 2.99792 | Pass | None |
| assets/courses/avionics/u6.en.json / Unit 6 | Quiz 6.7 | 4 | 4 | Pass | None |
| assets/courses/avionics/u6.en.json / Unit 6 | Quiz 6.9 | 150 m | 149.896 | Pass | None |
| assets/courses/avionics/u6.en.json / Unit 6 | Quiz 6.18 | 1.7 km | 1.74524 | Pass | None |
| assets/courses/avionics/u6.en.json / Unit 6 | Quiz 6.19 | 8.5° | 8.53077 | Pass | None |
| assets/courses/avionics/u6.en.json / Unit 6 | Quiz 6.20 | 30 cm | 29.9792 | Pass | None |
| assets/courses/avionics/u7.en.json / Unit 7 | Quiz 7.2 | 0.8 | 0.8 | Pass | None |
| assets/courses/avionics/u7.en.json / Unit 7 | Quiz 7.3 | 7.1 m | 7.07107 | Pass | None |
| assets/courses/avionics/u7.en.json / Unit 7 | Quiz 7.4 | 0.25 | 0.25 | Pass | None |
| assets/courses/avionics/u7.en.json / Unit 7 | Quiz 7.7 | 53 m | 53 | Pass | None |
| assets/courses/avionics/u7.en.json / Unit 7 | Quiz 7.8 | 12 | 12 | Pass | None |
| assets/courses/avionics/u7.en.json / Unit 7 | Quiz 7.17 | 4 m | 4 | Pass | None |
| assets/courses/avionics/u8.en.json / Unit 8 | Quiz 8.2 | 62 km | 61.8 | Pass | None |
| assets/courses/avionics/u8.en.json / Unit 8 | Quiz 8.3 | 6 dB | 6.0206 | Pass | None |
| assets/courses/avionics/u8.en.json / Unit 8 | Quiz 8.4 | 1.0 m | 0.999308 | Pass | None |
| assets/courses/avionics/u8.en.json / Unit 8 | Quiz 8.5 | 30 dBm | 30 | Pass | None |
| assets/courses/avionics/u8.en.json / Unit 8 | Quiz 8.6 | −80 dBm | -80 | Pass | None |
| assets/courses/avionics/u8.en.json / Unit 8 | Quiz 8.7 | 10 dB | 10 | Pass | None |
| assets/courses/avionics/u8.en.json / Unit 8 | Quiz 8.13 | 1800 an hour | 1800 | Pass | None |
| assets/courses/avionics/u8.en.json / Unit 8 | Quiz 8.15 | +6 dB | 6.0206 | Pass | None |
| assets/courses/avionics/u8.en.json / Unit 8 | Quiz 8.17 | 1000 m | 1000 | Pass | None |
| assets/courses/avionics/u8.en.json / Unit 8 | Quiz 8.19 | 120 µs | 120 | Pass | None |
| assets/courses/avionics/u9.en.json / Unit 9 | Quiz 9.2 | 0.25 | 0.25 | Pass | None |
| assets/courses/avionics/u9.en.json / Unit 9 | Quiz 9.3 | 0.4 | 0.4 | Pass | None |
| assets/courses/avionics/u9.en.json / Unit 9 | Quiz 9.5 | 1.0 | 1 | Pass | None |
| assets/courses/avionics/u9.en.json / Unit 9 | Quiz 9.6 | 0.69 | 0.693147 | Pass | None |
| assets/courses/avionics/u9.en.json / Unit 9 | Quiz 9.9 | 20 ms | 20 | Pass | None |
| assets/courses/avionics/u9.en.json / Unit 9 | Quiz 9.10 | 40 Hz | 40 | Pass | None |
| assets/courses/avionics/u9.en.json / Unit 9 | Quiz 9.17 | About 5 | 5 | Pass | None |
| assets/courses/avionics/u9.en.json / Unit 9 | Quiz 9.18 | 4 ms | 4 | Pass | None |
| assets/courses/avionics/u10.en.json / Unit 10 | Quiz 10.6 | 85% | 85 | Pass | None |
| assets/courses/avionics/u10.en.json / Unit 10 | Quiz 10.7 | 72 | 72 | Pass | None |
| assets/courses/avionics/u10.en.json / Unit 10 | Quiz 10.10 | 6 years | 6 | Pass | None |
| assets/courses/avionics/u10.en.json / Unit 10 | Quiz 10.11 | 2.4 | 2.4 | Pass | None |
| assets/courses/avionics/u3.en.json / Unit 3 | Quiz 3.3 | = 0.368 | 0.367879 | Pass | None |
| assets/courses/avionics/u3.en.json / Unit 3 | Quiz 3.12 | = 0.904 | 0.904382 | Pass | None |
| assets/courses/avionics/u3.en.json / Unit 3 | Quiz 3.20 | = 0.00995 | 0.00995017 | Pass | None |
| assets/courses/avionics/u3.en.json / Unit 3 | Quiz 3.7 | = 0.972 | 0.972 | Pass | None |
| assets/courses/avionics/u6.en.json / Unit 6 | Quiz 6.6 | = 3.0 | 2.99792 | Pass | None |
| assets/courses/avionics/u6.en.json / Unit 6 | Quiz 6.18 | = 1.75 | 1.74524 | Pass | None |
| assets/courses/avionics/u7.en.json / Unit 7 | Quiz 7.3 | = 7.07 | 7.07107 | Pass | None |
| assets/courses/avionics/u8.en.json / Unit 8 | Quiz 8.2 | = 61.8 | 61.8 | Pass | None |
| assets/courses/avionics/u8.en.json / Unit 8 | Quiz 8.3 | = 6.02 | 6.0206 | Pass | None |
| assets/courses/avionics/u8.en.json / Unit 8 | Quiz 8.13 | = 1833 | 1833.33 | Pass | None |
| assets/courses/avionics/u9.en.json / Unit 9 | Quiz 9.6 | = 0.693 | 0.693147 | Pass | None |
| assets/courses/avionics/u2.en.json / Unit 2 | Quiz 2.3 | = 4.2 | 4.22222 | Pass | None |
| assets/courses/avionics/u3.en.json / Unit 3 | Quiz 3.10 | only 37 | 36.7879 | Pass | None |
| assets/courses/avionics/u10.en.json / Unit 10 | Quiz 10.13 | about 11 | 10.7374 | Pass | None |
| assets/courses/avionics/u4.en.json / Unit 4 | Quiz 4.11 | both give 50 | 50 | Pass | None |
| assets/courses/avionics/u4.en.json / Unit 4 | Quiz 4.12 | = 0.01 | 0.01 | Pass | None |
| assets/courses/avionics/u5.en.json / Unit 5 | Quiz 5.14 | is 16,384 | 16384 | Pass | None |
| assets/courses/avionics/u1.en.json / Unit 1 | Flashcard 1.17 | about 740 | 740 | Pass | None |
| assets/courses/avionics/u2.en.json / Unit 2 | Flashcard 2.13 | and 66 | 66 | Pass | None |
| assets/courses/avionics/u2.en.json / Unit 2 | Flashcard 2.20 | 45 | 45 | Pass | None |
| assets/courses/avionics/u3.en.json / Unit 3 | Flashcard 3.9 | About 0.37 | 0.367879 | Pass | None |
| assets/courses/avionics/u3.en.json / Unit 3 | Flashcard 3.15 | R = 0.905 | 0.904837 | Pass | None |
| assets/courses/avionics/u3.en.json / Unit 3 | Flashcard 3.16 | R = 0.991 | 0.990944 | Pass | None |
| assets/courses/avionics/u3.en.json / Unit 3 | Flashcard 3.8 | R = 0.5 | 0.5 | Pass | None |
| assets/courses/avionics/u4.en.json / Unit 4 | Flashcard 4.16 | About 3 × 10⁻³ | 0.002998 | Pass | None |
| assets/courses/avionics/u4.en.json / Unit 4 | Flashcard 4.17 | 2 × 10⁻⁶ | 2e-06 | Pass | None |
| assets/courses/avionics/u4.en.json / Unit 4 | Flashcard 4.20 | about 5 × 10⁻⁵ | 5.09e-05 | Pass | None |
| assets/courses/avionics/u5.en.json / Unit 5 | Flashcard 5.15 | of 2.44 | 2.44141 | Pass | None |
| assets/courses/avionics/u5.en.json / Unit 5 | Flashcard 5.16 | 0.32 | 0.32 | Pass | None |
| assets/courses/avionics/u5.en.json / Unit 5 | Flashcard 5.17 | step, 6 | 6.02 | Pass | None |
| assets/courses/avionics/u5.en.json / Unit 5 | Flashcard 5.18 | or 16,384 | 16384 | Pass | None |
| assets/courses/avionics/u5.en.json / Unit 5 | Flashcard 5.20 | About 65 | 64.75 | Pass | None |
| assets/courses/avionics/u6.en.json / Unit 6 | Flashcard 6.6 | About 300 | 299.792 | Pass | None |
| assets/courses/avionics/u6.en.json / Unit 6 | Flashcard 6.15 | 17.7 | 17.652 | Pass | None |
| assets/courses/avionics/u6.en.json / Unit 6 | Flashcard 6.16 | About 1.8 | 1.7652 | Pass | None |
| assets/courses/avionics/u7.en.json / Unit 7 | Flashcard 7.13 | 2.4 | 2.4 | Pass | None |
| assets/courses/avionics/u7.en.json / Unit 7 | Flashcard 7.14 | new P = 5.76 | 5.76 | Pass | None |
| assets/courses/avionics/u8.en.json / Unit 8 | Flashcard 8.3 | 6 | 6.0206 | Pass | None |
| assets/courses/avionics/u8.en.json / Unit 8 | Flashcard 8.11 | 0.275 | 0.275039 | Pass | None |
| assets/courses/avionics/u8.en.json / Unit 8 | Flashcard 8.12 | 139.2 | 139.217 | Pass | None |
| assets/courses/avionics/u8.en.json / Unit 8 | Flashcard 8.13 | 425 | 425.029 | Pass | None |
| assets/courses/avionics/u8.en.json / Unit 8 | Flashcard 8.18 | +3 | 3.0103 | Pass | None |
| assets/courses/avionics/u9.en.json / Unit 9 | Flashcard 9.4 | and 0.757 | 0.756828 | Pass | None |
| assets/courses/avionics/u9.en.json / Unit 9 | Flashcard 9.5 | about 0.69 | 0.693147 | Pass | None |
| assets/courses/avionics/u9.en.json / Unit 9 | Flashcard 9.15 | U = 0.45 | 0.45 | Pass | None |
| assets/courses/avionics/u9.en.json / Unit 9 | Flashcard 9.19 | 14.3 | 14.2857 | Pass | None |
| assets/courses/avionics/u10.en.json / Unit 10 | Flashcard 10.13 | 45 | 45 | Pass | None |
| Avionics_Systems_Engineering.html / Lab A | Data table, 6 cells | 4, 6; 8, 28; 12, 66 | the same, cell by cell | Pass | None |
| Avionics_Systems_Engineering.html / Lab B | Data table, 12 cells | 1000, 0.990, 0.9999, 0.9997; 10,000, 0.905, 0.991, 0.975; 50,000, 0.607, 0.845, 0.657 | the same, cell by cell | Pass | None |
| Avionics_Systems_Engineering.html / Lab C | Data table, 9 cells | Parallel, both good, 5, 2.4; Parallel, one failed, 10, 1.2; Series, both good, 20, 0.6 | the same, cell by cell | Pass | None |
| Avionics_Systems_Engineering.html / Lab D | Data table, 9 cells | 8, 39.06, 49.9; 12, 2.441, 74.0; 16, 0.1526, 98.1 | the same, cell by cell | Pass | None |
| Avionics_Systems_Engineering.html / Lab E | Data table, 6 cells | 10, 0.49; 60, 17.65; 600, 1765 | the same, cell by cell | Pass | None |
| Avionics_Systems_Engineering.html / Lab F | Data table, 8 cells | 1, 1.000; 2, 0.828; 3, 0.780; 4, 0.757 | the same, cell by cell | Pass | None |
| Avionics_Systems_Engineering.html / second method | Example 3.1: a failure rate applied in 100,000 small steps | 0.90484 | 0.904837 | Pass | None |
| Avionics_Systems_Engineering.html / second method | 2-of-3 voting equals one unit at R = 0.5 | 0.5 | 0.5 | Pass | None |
| Avionics_Systems_Engineering.html / second method | Example 3.3: every one of 8 states added, against 3R² − 2R³ | 0.974556 | 0.974556 | Pass | None |
| Avionics_Systems_Engineering.html / second method | signal-to-noise ratio of a sine wave really rounded to 8 bits, dB | 49.92 | 49.784 | Pass | None |
| Avionics_Systems_Engineering.html / second method | signal-to-noise ratio of a sine wave really rounded to 12 bits, dB | 74 | 73.9836 | Pass | None |
| Avionics_Systems_Engineering.html / second method | Example 5.6: 400 Hz sampled at 500 Hz gives the same samples as 100 Hz (largest difference) | 1 | 1 | Pass | None |
| Avionics_Systems_Engineering.html / second method | Example 6.1: bias integrated twice in 0.01 s steps, m | 17.65 | 17.6549 | Pass | None |
| Avionics_Systems_Engineering.html / second method | Example 6.2: 600 s, m | 1765 | 1765.23 | Pass | None |
| Avionics_Systems_Engineering.html / second method | Try it 6.1: with gravity included the 10-minute error is about 5% smaller | 0.955 | 0.954666 | Pass | None |
| Avionics_Systems_Engineering.html / second method | Example 6.4: receiver position found by halving, km | 10 | 10 | Pass | None |
| Avionics_Systems_Engineering.html / second method | Example 7.1: weights searched one by one, variance m² | 5.76 | 5.76 | Pass | None |
| Avionics_Systems_Engineering.html / second method | Try it 7.1: weights searched, σ in m | 4.8 | 4.8 | Pass | None |
| Avionics_Systems_Engineering.html / second method | Example 7.5: steady state from its quadratic, m² | 8.32456 | 8.32456 | Pass | None |
| Avionics_Systems_Engineering.html / second method | Example 8.1: horizon from the geometry of a 4/3 Earth, km | 425 | 425.216 | Pass | None |
| Avionics_Systems_Engineering.html / second method | Example 8.2: power spread over a sphere and caught by an isotropic antenna, dB | 139.2 | 139.217 | Pass | None |
| Avionics_Systems_Engineering.html / second method | Example 9.4: finishing time from the interruption sum, ms (the timeline gives the same) | 14 | 14 | Pass | None |
| Avionics_Systems_Engineering.html / second method | Try it 9.2: finishing time on the timeline, ms | 6 | 6 | Pass | None |
| Avionics_Systems_Engineering.html / second method | Example 10.5: 45 units push the chance below 10%, 44 do not | 1 | 1 | Pass | None |
