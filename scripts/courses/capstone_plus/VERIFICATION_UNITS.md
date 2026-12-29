# Capstone Units 2 to 6: verification

Run `python3 scripts/courses/capstone_plus/checks_units.py`. It reads the published page, the six question banks and both workbooks, and works every number out again from the printed inputs. It does not import the builder, its text or the workbook code.

- The two example designs carry on from Unit 1. A number that appears in several units is the same number.
- The workbooks reach the same results with their own formulas, recalculated by LibreOffice. Not opened in Excel or Google Sheets.
- Design inputs without a source are labeled as sample or textbook values on the page. The vibration level in Unit 6 (0.16 g²/Hz) is a sample value, because the NASA table could not be opened in full.
- The time in orbit is a rough estimate from one exponential air model. The page says so and names NASA's Debris Assessment Software.
- Sources read December 29, 2026: 14 CFR part 107, USGS Landsat 9, NASA-STD-5001B Table 1, NASA Systems Engineering Handbook 4.3 and 6.7. Read only as search excerpts: Handbook 6.8, the Debris Assessment Software page and the Modlin and Zipay slides.
- Films were not watched in full. Titles, years and channels are the ones already checked for the other courses.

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
