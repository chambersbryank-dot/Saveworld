# Capstone Units 2 to 10: verification

Run `python3 scripts/courses/capstone_plus/checks_units.py`. It reads the published page, the ten question banks and both workbooks, and works every number out again from the printed inputs. It does not import the builder, its text or the workbook code.

- The two example designs carry on from Unit 1. A number that appears in several units is the same number.
- The workbooks reach the same results with their own formulas, recalculated by LibreOffice. Not opened in Excel or Google Sheets.
- Design inputs without a source are labeled as sample or textbook values on the page. The vibration level in Unit 6 (0.16 g²/Hz) is a sample value, because the NASA table could not be opened in full.
- The time in orbit is a rough estimate from one exponential air model. The page says so and names NASA's Debris Assessment Software.
- Sources read December 29, 2026: 14 CFR part 107, USGS Landsat 9, NASA-STD-5001B Table 1, NASA Systems Engineering Handbook 4.3 and 6.7. Read only as search excerpts: Handbook 6.8, the Debris Assessment Software page and the Modlin and Zipay slides.
- Films were not watched in full. Titles, years and channels are the ones already checked for the other courses.
- Units 7 to 10 (read December 29, 2026): FAA Remote ID, 14 CFR 107.51, FCC space stations page, 15 CFR part 960, NTIA best practices, AIAA Code of Ethics, Handbook 5.3, 6.4 and 6.5. The NOAA licensing page was read only as a search excerpt.
- All test results in Unit 9 are made up, and the page says so. The answers of officers and managers in Unit 7 are made up, too.
- The planning distance from nests (300 m) includes a wind of 5 m/s from behind, because the drone may fly in that wind.

| File / Section | Item Checked | Published Value | Recalculated Value | Status (Pass / Fail) | Fix Required |
|---|---|---|---|---|---|
| Unit 2 | hovering takes 527 W | 527 | 527 | Pass | None |
| Unit 2 | then lasts 17 minutes | 17 | 17 | Pass | None |
| Unit 2 | sends 23 Mbit a day | 23 | 23 | Pass | None |
| Unit 2 | Twenty pictures are 197 Mbit | 197 | 197 | Pass | None |
| Unit 2 | counts for more than 36% | 36 | 36 | Pass | None |
| Unit 2 | √(750² + 300²) = 808 m | 808 | 808 | Pass | None |
| Unit 2 | √(375² + 300²) = 480 m | 480 | 480 | Pass | None |
| Unit 2 | A wins, 7.5 to | 7.5 | 7.5 | Pass | None |
| Unit 2 | A wins, 7.5 to 6.5 | 6.5 | 6.5 | Pass | None |
| Unit 2 | Weighted score    1.00    7.2 | 7.2 | 7.2 | Pass | None |
| Unit 2 | 7.2    5.7 | 5.7 | 5.7 | Pass | None |
| Unit 2 | 1.225 × 0.456) | 0.456 | 0.456 | Pass | None |
| Unit 2 | About 208,000 bit/s | 208 | 208 | Pass | None |
| Unit 2 | Pictures: 23.04/9.83 = 2.3 | 2.3 | 2.3 | Pass | None |
| Unit 2 | the strip is only 36 km wide | 36 | 36 | Pass | None |
| Unit 2 | 1 − w).   w = 2.25/6.25 | 6.25 | 6.25 | Pass | None |
| Unit 2 | 2^1.5 = 2.83 | 2.83 | 2.83 | Pass | None |
| Unit 3 | needs 0.245 kg of battery | 0.245 | 0.245 | Pass | None |
| Unit 3 | avionics need 0.139 kg more | 0.139 | 0.139 | Pass | None |
| Unit 3 | 1   4.350   1.205 | 1.205 | 1.205 | Pass | None |
| Unit 3 | 1.205   4.311 | 4.311 | 4.311 | Pass | None |
| Unit 3 | 1.196   4.281 | 1.196 | 1.196 | Pass | None |
| Unit 3 | 1.196   4.281 | 4.281 | 4.281 | Pass | None |
| Unit 3 | 1.188   4.257 | 4.257 | 4.257 | Pass | None |
| Unit 3 | loop settles at 4.18 kg | 4.18 | 4.18 | Pass | None |
| Unit 3 | Settled   4.176   1.163 | 1.163 | 1.163 | Pass | None |
| Unit 3 | That is a margin of 19.7% | 19.7 | 19.7 | Pass | None |
| Unit 3 | The extra 0.09 kg | 0.09 | 0.09 | Pass | None |
| Unit 3 | budget covers it with 7.9% to spare | 7.9 | 7.9 | Pass | None |
| Unit 3 | 500 km   55.6 m | 55.6 | 55.6 | Pass | None |
| Unit 3 | 55.6 m   3.2 years | 3.2 | 3.2 | Pass | None |
| Unit 3 | 3.2 years   1.6 years | 1.6 | 1.6 | Pass | None |
| Unit 3 | 1.6 years   6.4 years | 6.4 | 6.4 | Pass | None |
| Unit 3 | 520 km   57.8 m | 57.8 | 57.8 | Pass | None |
| Unit 3 | 57.8 m   4.4 years | 4.4 | 4.4 | Pass | None |
| Unit 3 | 4.4 years   2.2 years | 2.2 | 2.2 | Pass | None |
| Unit 3 | 2.2 years   8.7 years | 8.7 | 8.7 | Pass | None |
| Unit 3 | 550 km   61.1 m | 61.1 | 61.1 | Pass | None |
| Unit 3 | 61.1 m   7.0 years | 7.0 | 7.0 | Pass | None |
| Unit 3 | 7.0 years   3.5 years | 3.5 | 3.5 | Pass | None |
| Unit 3 | 3.5 years   13.9 years | 13.9 | 13.9 | Pass | None |
| Unit 3 | 6.7 years become 3.8 years | 3.8 | 3.8 | Pass | None |
| Unit 3 | Margin    13.2% | 13.2 | 13.2 | Pass | None |
| Unit 3 | 57.8 m, margin 3.8% | 3.8 | 3.8 | Pass | None |
| Unit 3 | 648   599 | 599 | 599 | Pass | None |
| Unit 3 | 94.6 min   95.0 min | 95.0 | 95.0 | Pass | None |
| Unit 3 | 5.6 days   5.5 days | 5.5 | 5.5 | Pass | None |
| Unit 3 | /398,600) = 5,702 s | 5,702 | 5,702 | Pass | None |
| Unit 3 | About 9.9 kg | 9.9 | 9.9 | Pass | None |
| Unit 3 | At about 77 minutes | 77 | 77 | Pass | None |
| Unit 3 | About 6.1 years | 6.1 | 6.1 | Pass | None |
| Unit 3 | S-2 fails at once, with 66.7 m | 66.7 | 66.7 | Pass | None |
| Unit 3 | air density of 5.093 × 10 | 5.093 | 5.093 | Pass | None |
| Unit 3 | √(3.986 × 10¹⁴ × 6.898 × 10⁶) = 5.244 × 10 | 5.244 | 5.244 | Pass | None |
| Unit 3 | ) = 1.374 × 10⁸ s | 1.374 | 1.374 | Pass | None |
| Unit 4 | takes at least 0.428 m² | 0.428 | 0.428 | Pass | None |
| Unit 4 | with a span of 2.12 m | 2.12 | 2.12 | Pass | None |
| Unit 4 | Stall speed: 10.9 m/s | 10.9 | 10.9 | Pass | None |
| Unit 4 | 4.35 kg and 11.7 m/s | 11.7 | 11.7 | Pass | None |
| Unit 4 | 21 cells with 0.0633 m² | 0.0633 | 0.0633 | Pass | None |
| Unit 4 | 28% efficiency give 24.1 W | 24.1 | 24.1 | Pass | None |
| Unit 4 | W = m g   42.7 N | 42.7 | 42.7 | Pass | None |
| Unit 4 | ½ρV²S)   0.478 | 0.478 | 0.478 | Pass | None |
| Unit 4 | (π AR e)   0.0591 | 0.0591 | 0.0591 | Pass | None |
| Unit 4 | CL/CD   8.09 | 8.09 | 8.09 | Pass | None |
| Unit 4 | D = W/(L/D)   5.28 N | 5.28 | 5.28 | Pass | None |
| Unit 4 | + 25 W   215 W | 215 | 215 | Pass | None |
| Unit 4 | E = 156 Wh   43.5 min | 43.5 | 43.5 | Pass | None |
| Unit 4 | 37.6%, or | 37.6 | 37.6 | Pass | None |
| Unit 4 | 37.6%, or 35.7 min | 35.7 | 35.7 | Pass | None |
| Unit 4 | × 0.85   20.5 W | 20.5 | 20.5 | Pass | None |
| Unit 4 | × cos 30°   17.8 W | 17.8 | 17.8 | Pass | None |
| Unit 4 | × (1 − f)   11.1 W | 11.1 | 11.1 | Pass | None |
| Unit 4 | × 0.94   10.4 W | 10.4 | 10.4 | Pass | None |
| Unit 4 | The margin is 8.9% | 8.9 | 8.9 | Pass | None |
| Unit 4 | upward, it takes 428 W | 428 | 428 | Pass | None |
| Unit 4 | power board   8.24 W | 8.24 | 8.24 | Pass | None |
| Unit 4 | The margin is 26.6% | 26.6 | 26.6 | Pass | None |
| Unit 4 | 15 m/s   153 W | 153 | 153 | Pass | None |
| Unit 4 | 153 W   61.2 min | 61.2 | 61.2 | Pass | None |
| Unit 4 | 61.2 min   42.6 min | 42.6 | 42.6 | Pass | None |
| Unit 4 | 43.5 min   36.8 min | 36.8 | 36.8 | Pass | None |
| Unit 4 | 21 m/s   305 W | 305 | 305 | Pass | None |
| Unit 4 | 305 W   30.7 min | 30.7 | 30.7 | Pass | None |
| Unit 4 | 30.7 min   32.6 min | 32.6 | 32.6 | Pass | None |
| Unit 4 | at 5.0 kg, which is 17.5 m/s | 17.5 | 17.5 | Pass | None |
| Unit 4 | 0°   12.0 W | 12.0 | 12.0 | Pass | None |
| Unit 4 | 12.0 W   46% | 46 | 46 | Pass | None |
| Unit 4 | 45°   8.5 W | 8.5 | 8.5 | Pass | None |
| Unit 4 | 8.5 W   3% | 3 | 3 | Pass | None |
| Unit 4 | 60°   6.0 W | 6.0 | 6.0 | Pass | None |
| Unit 4 | 6.0 W   −27% | −27 | -27 | Pass | None |
| Unit 4 | Usable energy of the battery   39.2 min | 39.2 | 39.2 | Pass | None |
| Unit 4 | 39.2 min   −2.0% | −2.0 | -2.0 | Pass | None |
| Unit 4 | motor and propeller   39.7 min | 39.7 | 39.7 | Pass | None |
| Unit 4 | 39.7 min   −0.9% | −0.9 | -0.9 | Pass | None |
| Unit 4 | Drag coefficient CD0   40.5 min | 40.5 | 40.5 | Pass | None |
| Unit 4 | 40.5 min   1.3% | 1.3 | 1.3 | Pass | None |
| Unit 4 | Mass   42.3 min | 42.3 | 42.3 | Pass | None |
| Unit 4 | 42.3 min   5.9% | 5.9 | 5.9 | Pass | None |
| Unit 4 | Avionics power   43.0 min | 43.0 | 43.0 | Pass | None |
| Unit 4 | 43.0 min   7.6% | 7.6 | 7.6 | Pass | None |
| Unit 4 | Efficiency of the cells   13.9% | 13.9 | 13.9 | Pass | None |
| Unit 4 | used by all parts   15.1% | 15.1 | 15.1 | Pass | None |
| Unit 4 | orbit in shadow   19.0% | 19.0 | 19.0 | Pass | None |
| Unit 4 | instead of 30°)   22.6% | 22.6 | 22.6 | Pass | None |
| Unit 4 | model then gives 47.1 minutes | 47.1 | 47.1 | Pass | None |
| Unit 4 | a margin of 17.7% | 17.7 | 17.7 | Pass | None |
| Unit 4 | from 26.6% to 32.3% | 32.3 | 32.3 | Pass | None |
| Unit 4 | 12.4 m/s. That is above | 12.4 | 12.4 | Pass | None |
| Unit 4 | 140.4/236 = 35.7 min | 35.7 | 35.7 | Pass | None |
| Unit 4 | 10.3/0.405 = 25.4 | 25.4 | 25.4 | Pass | None |
| Unit 5 | 428 W   4.8 Wh | 4.8 | 4.8 | Pass | None |
| Unit 5 | 215 W   83.9 Wh | 83.9 | 83.9 | Pass | None |
| Unit 5 | 215 W   19.1 Wh | 19.1 | 19.1 | Pass | None |
| Unit 5 | 29.4 min      107.8 Wh | 107.8 | 107.8 | Pass | None |
| Unit 5 | so 31% is left | 31 | 31 | Pass | None |
| Unit 5 | lines   115.9 Wh | 115.9 | 115.9 | Pass | None |
| Unit 5 | 156 Wh   26% | 26 | 26 | Pass | None |
| Unit 5 | 140.4 Wh   17% | 17 | 17 | Pass | None |
| Unit 5 | gave at least 145 Wh | 145 | 145 | Pass | None |
| Unit 5 | across it at 17.3 m/s | 17.3 | 17.3 | Pass | None |
| Unit 5 | That takes 25.7 minutes | 25.7 | 25.7 | Pass | None |
| Unit 5 | has to last 39.6 minutes | 39.6 | 39.6 | Pass | None |
| Unit 5 | or 4.90 Wh | 4.90 | 4.90 | Pass | None |
| Unit 5 | uses 16% of it | 16 | 16 | Pass | None |
| Unit 5 | about 11,000 shadows | 11 | 11 | Pass | None |
| Unit 5 | as well   6.66 Wh | 6.66 | 6.66 | Pass | None |
| Unit 5 | 6.66 Wh   22% | 22 | 22 | Pass | None |
| Unit 5 | in 2.0 hours, or about | 2.0 | 2.0 | Pass | None |
| Unit 5 | covers 97.5 m | 97.5 | 97.5 | Pass | None |
| Unit 5 | every 19.5 m | 19.5 | 19.5 | Pass | None |
| Unit 5 | every 1.08 seconds | 1.08 | 1.08 | Pass | None |
| Unit 5 | and 1,170 in all | 1,170 | 1,170 | Pass | None |
| Unit 5 | they fill 14 GB | 14 | 14 | Pass | None |
| Unit 5 | Twenty pictures are 196.6 Mbit | 196.6 | 196.6 | Pass | None |
| Unit 5 | repeats: 256 Mbit | 256 | 256 | Pass | None |
| Unit 5 | bring down 369 Mbit | 369 | 369 | Pass | None |
| Unit 5 | a margin of 44% | 44 | 44 | Pass | None |
| Unit 5 | lost, 184 Mbit | 184 | 184 | Pass | None |
| Unit 5 | arrive and 71 Mbit wait | 71 | 71 | Pass | None |
| Unit 5 | next day has 113 Mbit | 113 | 113 | Pass | None |
| Unit 5 | √2) = 7.2 cm | 7.2 | 7.2 | Pass | None |
| Unit 5 | horizon, 1,744 km | 1,744 | 1,744 | Pass | None |
| Unit 5 | at 2.25 GHz   −164.3 dB | −164.3 | -164.3 | Pass | None |
| Unit 5 | density     66.3 dBHz | 66.3 | 66.3 | Pass | None |
| Unit 5 | 512,000 bit/s   −57.1 dB | −57.1 | -57.1 | Pass | None |
| Unit 5 | Link margin    4.2 dB | 4.2 | 4.2 | Pass | None |
| Unit 5 | only 1.3 dB would | 1.3 | 1.3 | Pass | None |
| Unit 5 | 5.5/0.4 = 13.6 days | 13.6 | 13.6 | Pass | None |
| Unit 5 | Over 30 days, 94% of | 94 | 94 | Pass | None |
| Unit 5 | would be only 153.8 dB | 153.8 | 153.8 | Pass | None |
| Unit 5 | = 24.9 cm | 24.9 | 24.9 | Pass | None |
| Unit 5 | 10^(6/10) = 3.98 | 3.98 | 3.98 | Pass | None |
| Unit 5 | Left: 1 − 115.2/156 = 26% | 26 | 26 | Pass | None |
| Unit 6 | The lift is then 196 N | 196 | 196 | Pass | None |
| Unit 6 | or 98 N for each | 98 | 98 | Pass | None |
| Unit 6 | bending moment is 44.1 N·m | 44.1 | 44.1 | Pass | None |
| Unit 6 | the stress is 265 MPa | 265 | 265 | Pass | None |
| Unit 6 | push of 19.4 times | 19.4 | 19.4 | Pass | None |
| Unit 6 | that, 58.2 times | 58.2 | 58.2 | Pass | None |
| Unit 6 | or 571 N | 571 | 571 | Pass | None |
| Unit 6 | The stress is 143 MPa | 143 | 143 | Pass | None |
| Unit 6 | 265.3) − 1 = 0.26 | 0.26 | 0.26 | Pass | None |
| Unit 6 | Margins: 0.55 against | 0.55 | 0.55 | Pass | None |
| Unit 6 | yielding and 0.55 against | 0.55 | 0.55 | Pass | None |
| Unit 6 | 5 times the weight   332 MPa | 332 | 332 | Pass | None |
| Unit 6 | 332 MPa   0.01 | 0.01 | 0.01 | Pass | None |
| Unit 6 | 356 MPa | 356 | 356 | Pass | None |
| Unit 6 | 356 MPa   −0.06 | −0.06 | -0.06 | Pass | None |
| Unit 6 | save only about 21 grams | 21 | 21 | Pass | None |
| Unit 6 | wing tip is 11 cm | 11 | 11 | Pass | None |
| Unit 6 | 3.0 mm   63 MPa | 63 | 63 | Pass | None |
| Unit 6 | 63 MPa   2.48 | 2.48 | 2.48 | Pass | None |
| Unit 6 | 1.5 mm   254 MPa | 254 | 254 | Pass | None |
| Unit 6 | 254 MPa   −0.13 | −0.13 | -0.13 | Pass | None |
| Unit 6 | battery gives 9.7 A | 9.7 | 9.7 | Pass | None |
| Unit 6 | That makes 5.6 W | 5.6 | 5.6 | Pass | None |
| Unit 6 | warm by 7.6 °C | 7.6 | 7.6 | Pass | None |
| Unit 6 | it reaches 43 °C | 43 | 43 | Pass | None |
| Unit 6 | 0.034 m²   27.8 W | 27.8 | 27.8 | Pass | None |
| Unit 6 | (30% of that)   8.3 W | 8.3 | 8.3 | Pass | None |
| Unit 6 | 0.8 × 0.034 m²   6.4 W | 6.4 | 6.4 | Pass | None |
| Unit 6 | 50.8 W | 50.8 | 50.8 | Pass | None |
| Unit 6 | settles at 291 K | 291 | 291 | Pass | None |
| Unit 6 | 291 K, or 18 °C | 18 | 18 | Pass | None |
| Unit 6 | cools by about 17 °C | 17 | 17 | Pass | None |
| Unit 6 | 17 °C, to 1 °C | 1 | 1 | Pass | None |
| Unit 6 | 77,300/3,870 = 20 °C | 20 | 20 | Pass | None |
| Unit 6 | I = π(18⁴ − 16⁴)/64 = 1,936 mm | 1,936 | 1,936 | Pass | None |
| Unit 6 | 0.62, for only | 0.62 | 0.62 | Pass | None |
| Unit 6 | gives up to 61 minutes | 61 | 61 | Pass | None |
| Unit 6 | 2^(1/4) = 1.19 | 1.19 | 1.19 | Pass | None |
| lab | 4.30   16.3% | 16.3 | 16.3 | Pass | None |
| lab | 4.35   14.9% | 14.9 | 14.9 | Pass | None |
| lab | 4.60   8.7% | 8.7 | 8.7 | Pass | None |
| lab | 4.80   4.2% | 4.2 | 4.2 | Pass | None |
| lab | 50%   6.6 | 6.6 | 6.6 | Pass | None |
| lab | 6.6   7.4 | 7.4 | 7.4 | Pass | None |
| lab | 36%   7.0 | 7.0 | 7.0 | Pass | None |
| lab | 30 min   3.16 kg | 3.16 | 3.16 | Pass | None |
| lab | 50 min   5.95 kg | 5.95 | 5.95 | Pass | None |
| lab | 3   553 Mbit | 553 | 553 | Pass | None |
| exam | (5.0 − 4.5)/4.5.    Answer: 11.1% | 11.1 | 11.1 | Pass | None |
| exam | 1.2/0.24.    Answer: 5.0 kg | 5.0 | 5.0 | Pass | None |
| exam | At least 0.44 m² | 0.44 | 0.44 | Pass | None |
| exam | Answer: 96.7 minutes | 96.7 | 96.7 | Pass | None |
| exam | (360 − 300)/300.    Answer: 20% | 20 | 20 | Pass | None |
| exam | 100/0.80.    Answer: 125 Wh | 125 | 125 | Pass | None |
| Unit 7 | has a radius of 57 m | 57 | 57 | Pass | None |
| Unit 7 | Together that is 147 m | 147 | 147 | Pass | None |
| Unit 7 | can glide about 810 m | 810 | 810 | Pass | None |
| Unit 7 | = 57.2 m | 57.2 | 57.2 | Pass | None |
| Unit 7 | about 6 s of turning | 6 | 6 | Pass | None |
| Unit 7 | 0.156 + 4 × 0.034 = 0.292 m² | 0.292 | 0.292 | Pass | None |
| Unit 7 | 0.292/4 = 0.073 m² | 0.073 | 0.073 | Pass | None |
| Unit 7 | About 3.1 years | 3.1 | 3.1 | Pass | None |
| Unit 7 | it had 6.7 years left | 6.7 | 6.7 | Pass | None |
| Unit 7 | thin air the time in orbit was 8.7 years | 8.7 | 8.7 | Pass | None |
| Unit 7 | Answer: 7.6 years | 7.6 | 7.6 | Pass | None |
| Unit 7 | it would be 3.8 years | 3.8 | 3.8 | Pass | None |
| Unit 7 | Answer: 705 J | 705 | 705 | Pass | None |
| Unit 7 | falls from about 14 m | 14 | 14 | Pass | None |
| Unit 7 | 0.5774) = 39.7 m | 39.7 | 39.7 | Pass | None |
| Unit 7 | Answer: 115 m | 115 | 115 | Pass | None |
| Unit 7 | At about 7.6 km/s | 7.6 | 7.6 | Pass | None |
| Unit 8 | A, B, D, E, F, G: 22 weeks | 22 | 22 | Pass | None |
| Unit 8 | A, B, D, E, F, G: 48 weeks | 48 | 48 | Pass | None |
| Unit 8 | have only 8 weeks of float | 8 | 8 | Pass | None |
| Unit 8 | 20/23 = 0.87: | 0.87 | 0.87 | Pass | None |
| Unit 8 | 20/22 = 0.91 | 0.91 | 0.91 | Pass | None |
| Unit 8 | 45/0.87 = $51.8k | 51.8 | 51.8 | Pass | None |
| Unit 8 | cost index is 0.90 | 0.90 | 0.90 | Pass | None |
| Unit 8 | schedule index is 0.95 | 0.95 | 0.95 | Pass | None |
| Unit 8 | 420/0.90 = $467k | 467 | 467 | Pass | None |
| Unit 8 | 4.35 kg, margin 14.9% | 14.9 | 14.9 | Pass | None |
| Unit 8 | 4.40 kg, margin 13.6% | 13.6 | 13.6 | Pass | None |
| Unit 8 | 57.8 m, margin 3.8% | 3.8 | 3.8 | Pass | None |
| Unit 8 | 55.7 m, margin | 55.7 | 55.7 | Pass | None |
| Unit 8 | 55.7 m, margin 7.7% | 7.7 | 7.7 | Pass | None |
| Unit 8 | 4.30 kg, margin 16.3% | 16.3 | 16.3 | Pass | None |
| Unit 8 | 4.38 kg, margin 14.2% | 14.2 | 14.2 | Pass | None |
| Unit 8 | 2.65U, margin 13.2% | 13.2 | 13.2 | Pass | None |
| Unit 8 | 2.70U, margin 11.1% | 11.1 | 11.1 | Pass | None |
| Unit 8 | CPI = 20/23 = 0.870 | 0.870 | 0.870 | Pass | None |
| Unit 8 | SPI = 20/22 = 0.909 | 0.909 | 0.909 | Pass | None |
| Unit 8 | which is $6.8k more | 6.8 | 6.8 | Pass | None |
| Unit 8 | Answer: 5 weeks | 5 | 5 | Pass | None |
| Unit 8 | Answer: 7 weeks | 7 | 7 | Pass | None |
| Unit 8 | Float of C: 17 − 9 = 8 weeks | 8 | 8 | Pass | None |
| Unit 8 | 4.63 kg, margin 8.0% | 8.0 | 8.0 | Pass | None |
| Unit 8 | 2.80U, margin 7.1% | 7.1 | 7.1 | Pass | None |
| Unit 8 | need 8.82 W | 8.82 | 8.82 | Pass | None |
| Unit 8 | falls from 26.6% | 26.6 | 26.6 | Pass | None |
| Unit 8 | 26.6% to 18.1% | 18.1 | 18.1 | Pass | None |
| Unit 8 | Answer: $2.2k | 2.2 | 2.2 | Pass | None |
| Unit 9 | Mean 149 Wh | 149 | 149 | Pass | None |
| Unit 9 | spread 2.55 Wh | 2.55 | 2.55 | Pass | None |
| Unit 9 | s = √(26/4) = 2.55 Wh | 2.55 | 2.55 | Pass | None |
| Unit 9 | true mean energy is 145.8 to | 145.8 | 145.8 | Pass | None |
| Unit 9 | 145.8 to 152.2 Wh (Example 9.1) | 152.2 | 152.2 | Pass | None |
| Unit 9 | The model had said 200 W | 200 | 200 | Pass | None |
| Unit 9 | 149/210 h = 42.6 minutes | 42.6 | 42.6 | Pass | None |
| Unit 9 | a mean battery time of 40.9 to 44.3 | 40.9 | 40.9 | Pass | None |
| Unit 9 | 40.9 to 44.3 minutes | 44.3 | 44.3 | Pass | None |
| Unit 9 | 145.8/214 = 0.681 h | 0.681 | 0.681 | Pass | None |
| Unit 9 | 152.2/206 = 0.739 h | 0.739 | 0.739 | Pass | None |
| Unit 9 | mean of 40.9 to 44.3 min | 44.3 | 44.3 | Pass | None |
| Unit 9 | Here it is −0.1 cm | −0.1 | -0.1 | Pass | None |
| Unit 9 | The margin is 6.4% | 6.4 | 6.4 | Pass | None |
| Unit 9 | instead of 17.3% | 17.3 | 17.3 | Pass | None |
| Unit 9 | Mean 27.4% | 27.4 | 27.4 | Pass | None |
| Unit 9 | spread 0.23, | 0.23 | 0.23 | Pass | None |
| Unit 9 | true mean is 27.1% to | 27.1 | 27.1 | Pass | None |
| Unit 9 | 27.1% to 27.7% | 27.7 | 27.7 | Pass | None |
| Unit 9 | falls from 26.6% to 23.9% | 23.9 | 23.9 | Pass | None |
| Unit 9 | and to 22.6% at the lower | 22.6 | 22.6 | Pass | None |
| Unit 9 | open in at least 92.8% | 92.8 | 92.8 | Pass | None |
| Unit 9 | The spread is 6.2 cm | 6.2 | 6.2 | Pass | None |
| Unit 9 | could be as large as 10.2 cm | 10.2 | 10.2 | Pass | None |
| Unit 9 | changes of about 17 cm | 17 | 17 | Pass | None |
| Unit 9 | changes below about 28.4 cm | 28.4 | 28.4 | Pass | None |
| Unit 9 | it takes 7.8 years | 7.8 | 7.8 | Pass | None |
| Unit 9 | The farthest point is then 480 m | 480 | 480 | Pass | None |
| Unit 9 | One flight now takes 19.0 minutes | 19.0 | 19.0 | Pass | None |
| Unit 9 | a battery time of 23.8 minutes | 23.8 | 23.8 | Pass | None |
| Unit 9 | 14 × 200 = 14,050 m | 14,050 | 14,050 | Pass | None |
| Unit 9 | 14,050/18 = 781 s | 781 | 781 | Pass | None |
| Unit 9 | 781 s = 13.0 min | 13.0 | 13.0 | Pass | None |
| Unit 9 | test at 5 m/s: 52% left | 52 | 52 | Pass | None |
| Unit 9 | from 571 to 556 N | 556 | 556 | Pass | None |
| Unit 9 | or 85% | 85 | 85 | Pass | None |
| Unit 9 | or 93% | 93 | 93 | Pass | None |
| Unit 9 | 0.05^(1/10) = 0.74 | 0.74 | 0.74 | Pass | None |
| Unit 9 | about 300 trials | 300 | 300 | Pass | None |
| Unit 9 | 0.05^(1/30) = 90.5% | 90.5 | 90.5 | Pass | None |
| Unit 9 | about 59 times | 59 | 59 | Pass | None |
| Unit 9 | Distance to the limit: 0.59 kg | 0.59 | 0.59 | Pass | None |
| Unit 10 | Growth: 0.11/4.30 = 2.6% | 2.6 | 2.6 | Pass | None |
| Unit 10 | and 13.4% margin is left | 13.4 | 13.4 | Pass | None |
| Unit 10 | Answer: 33 minutes | 33 | 33 | Pass | None |
| Unit 10 | Answer: 85% | 85 | 85 | Pass | None |
| Unit 10 | every 5.5 days | 5.5 | 5.5 | Pass | None |
| Unit 10 | to about 14 days | 14 | 14 | Pass | None |
| Unit 10 | (One pixel covers 2.4 cm.) | 2.4 | 2.4 | Pass | None |
| Unit 10 | +0.2% | 0.2 | 0.2 | Pass | None |
| labF | 10, 10, 11   0.909 | 0.909 | 0.909 | Pass | None |
| labF | 0.909   1.00   $49.5k | 49.5 | 49.5 | Pass | None |
| labF | 22, 20, 23   0.870 | 0.870 | 0.870 | Pass | None |
| labF | 0.870   0.909 | 0.909 | 0.909 | Pass | None |
| labF | 36, 35, 39   0.897 | 0.897 | 0.897 | Pass | None |
| labF | 0.897   0.972 | 0.972 | 0.972 | Pass | None |
| labF | 0.972   $50.1k | 50.1 | 50.1 | Pass | None |
| final | 4.0 × 10⁻⁶/0.020 = 0.018 m | 0.018 | 0.018 | Pass | None |
| final | Answer: 6.0 kg | 6.0 | 6.0 | Pass | None |
| final | Answer: 220 W | 220 | 220 | Pass | None |
| final | 3.6/18.    Answer: 20% | 20 | 20 | Pass | None |
| final | Answer: 0.47. | 0.47 | 0.47 | Pass | None |
| final | tan 30°) = 39.7 m | 39.7 | 39.7 | Pass | None |
| final | About 100 m | 100 | 100 | Pass | None |
| final | Answer: $250k | 250 | 250 | Pass | None |
| final | Answer: 88.7% | 88.7 | 88.7 | Pass | None |
| final | 27/30.  Name the three that are open and how they will be settled.    Answer: 90% | 90 | 90 | Pass | None |
| Drone workbook | Sizing: Total when the loop has settled | 4.176 | 4.176 | Pass | None |
| Drone workbook | Sizing: Battery needed at the mass of the budget | 1.205 | 1.205 | Pass | None |
| Drone workbook | Performance: Battery time | 43.55 | 43.55 | Pass | None |
| Drone workbook | Performance: Electric power, climb | 428.2 | 428.2 | Pass | None |
| Drone workbook | Performance: Mass | 42.34 | 42.34 | Pass | None |
| Drone workbook | Energy and data: Battery left at landing | 0.3091 | 0.3091 | Pass | None |
| Drone workbook | Energy and data: Battery left, wind and weak battery | 0.1745 | 0.1745 | Pass | None |
| Drone workbook | Energy and data: Go only if the battery gives at least | 144.9 | 144.9 | Pass | None |
| Drone workbook | Energy and data: Pictures in one flight | 1170 | 1170 | Pass | None |
| Drone workbook | Structure and heat: Margin of safety | 0.2565 | 0.2565 | Pass | None |
| Drone workbook | Structure and heat: Warming if no heat escapes | 7.638 | 7.638 | Pass | None |
| Drone workbook | Safety: Farthest from the line, still air | 147.2 | 147.2 | Pass | None |
| Drone workbook | Safety: Farthest from the line, with this wind | 199.4 | 199.4 | Pass | None |
| Drone workbook | Plan: Length of the project, weeks | 22 | 22 | Pass | None |
| Drone workbook | Plan: Cost index | 0.8696 | 0.8696 | Pass | None |
| Drone workbook | Plan: Forecast of the final cost | 51.75 | 51.75 | Pass | None |
| Drone workbook | Tests: Lower end | 145.8 | 145.8 | Pass | None |
| Drone workbook | Tests: Largest likely spread (95%) | 10.24 | 10.24 | Pass | None |
| Drone workbook | Tests: Works at least in | 0.905 | 0.905 | Pass | None |
| Drone workbook | Proof: Coverage | 0.8462 | 0.8462 | Pass | None |
| Drone workbook | Final: Forecast after the last report (Lab F), $k | 50.14 | 50.14 | Pass | None |
| Satellite workbook | Sizing: Time in orbit, average air | 4.354 | 4.354 | Pass | None |
| Satellite workbook | Sizing: Time after the mission, thin air, panels turned | 3.801 | 3.801 | Pass | None |
| Satellite workbook | Performance: Power margin | 0.2658 | 0.2658 | Pass | None |
| Satellite workbook | Performance: Angle | 0.2258 | 0.2258 | Pass | None |
| Satellite workbook | Energy and data: Link margin | 4.186 | 4.186 | Pass | None |
| Satellite workbook | Energy and data: Margin on data | 0.4423 | 0.4423 | Pass | None |
| Satellite workbook | Energy and data: Average wait for a clear picture | 13.63 | 13.63 | Pass | None |
| Satellite workbook | Structure and heat: Margin of safety | 0.5461 | 0.5461 | Pass | None |
| Satellite workbook | Structure and heat: Temperature in long sunshine | 17.89 | 17.89 | Pass | None |
| Satellite workbook | Structure and heat: At the end of the shadow | 1.154 | 1.148 | Pass | None |
| Satellite workbook | Safety: Dead after the mission, thin air: years left | 3.124 | 3.124 | Pass | None |
| Satellite workbook | Safety: Never works, thin air: years | 7.591 | 7.591 | Pass | None |
| Satellite workbook | Plan: Length of the project, weeks | 48 | 48 | Pass | None |
| Satellite workbook | Plan: Forecast of the final cost | 466.7 | 466.7 | Pass | None |
| Satellite workbook | Tests: Lower end | 27.11 | 27.11 | Pass | None |
| Satellite workbook | Tests: Works at least in | 0.9278 | 0.9278 | Pass | None |
| Satellite workbook | Proof: Coverage | 0.9286 | 0.9286 | Pass | None |
