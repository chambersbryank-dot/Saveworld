# Capstone Unit 1 (sample): verification

Run `python3 scripts/courses/capstone_plus/checks_unit1.py --table`. The checker reads the published page, the question bank and both workbooks, and works every number out again from the printed inputs. It does not import the builder or its text.

- Two results are also reached by a second route: the drone's picture width by the view angle, and the satellite's period by its orbital speed.
- D-5 (wind) is tested against D-4 (battery time). At 5 m/s the longest case needs 39.6 min of the 40 min.
- All 24 requirements are tested: one "shall", a number or a named standard, a source that exists, a reason, a way to check, and no word that cannot be checked.
- Workbooks: recalculated by LibreOffice. A changed limit reaches the requirement sentence, the results and the margin, and a poor requirement is flagged. Not opened in Excel or Google Sheets.
- Sources were opened and read on December 29, 2026. Design inputs without a source are labeled as sample values on the page.

| File / Section | Item Checked | Published Value | Recalculated Value | Status (Pass / Fail) | Fix Required |
|---|---|---|---|---|---|
| Example 1.1 | drone: ground covered by one pixel, m | = 0.0244 m | 0.0244 | Pass | None |
| Example 1.1 | drone: the same, cm | 2.4 cm per pixel | 2.4 | Pass | None |
| Example 1.1 | drone: margin on 3.0 cm, % | met with 23% margin | 23 | Pass | None |
| Example 1.1 | drone: picture width, m | a picture 146 m wide | 146 | Pass | None |
| Example 1.2 | drone: exact picture width, m | Pictures are 146.25 m wide | 146.25 | Pass | None |
| Example 1.2 | drone: distance between lines, m | (1 − 0.70) = 43.9 m | 43.9 | Pass | None |
| Example 1.2 | drone: gaps before rounding | 600/43.9 = 13.7 | 13.7 | Pass | None |
| Example 1.2 | drone: survey lines | so 15 lines | 15 | Pass | None |
| Example 1.2 | drone: path, m | 14 × 200 = 25,300 m | 25,300 | Pass | None |
| Example 1.2 | drone: survey time, s | /18 = 1,406 s | 1,406 | Pass | None |
| Example 1.2 | drone: survey time, min | 23.4 minutes on the lines | 23.4 | Pass | None |
| Example 1.3 | drone: flight, min | 23.4 + 6 = 29.4 min | 29.4 | Pass | None |
| Example 1.3 | drone: battery time, min | /0.80 = 36.8 min | 36.8 | Pass | None |
| Example 1.3 | drone: margin on 40 min, % | That is 8.7% more | 8.7 | Pass | None |
| D-5 | drone: battery time in a 5 m/s wind, min | grows to 39.6 min | 39.6 | Pass | None |
| Step 6, drone | drone: farthest corner, m | = 960 m away | 960 | Pass | None |
| D-6 | 400 ft in m | which is 121.9 m | 121.9 | Pass | None |
| D-7 | 55 lb in kg | 55 lb (24.9 kg) | 24.9 | Pass | None |
| Example 1.4 | satellite: ground covered by one pixel, m | = 55.6 m | 55.6 | Pass | None |
| Example 1.4 | satellite: picture width, km | = 35.6 km | 35.6 | Pass | None |
| Example 1.4 | satellite: pixels on 200 ha | 55.56² = 648 | 648 | Pass | None |
| Step 5, satellite | satellite: exact pixels on 200 ha | Pixels on a 200 ha scar ¶ 648 | 648 | Pass | None |
| Example 1.4 | satellite: margin on 60 m, % | met with 8.0% margin | 8.0 | Pass | None |
| Example 1.5 | satellite: period, min | circles Earth in 94.6 minutes | 94.6 | Pass | None |
| Example 1.5 | satellite: orbits a day | 1,440/94.6 = 15.2 | 15.2 | Pass | None |
| Example 1.5 | satellite: distance between day passes, km | 40,075/15.2 = 2,633 km | 2,633 | Pass | None |
| Example 1.5 | satellite: reach, km | tan 25° = 466 km | 466 | Pass | None |
| Example 1.5 | satellite: days to fill the gap | = 5.6. | 5.6 | Pass | None |
| Step 6, satellite | satellite: pixel at 25°, m | stretches to about 68 m | 68 | Pass | None |
| Step 5, satellite | satellite: one picture, Mbit | 12 bits: 9.83 Mbit | 9.83 | Pass | None |
| Step 5, satellite | satellite: data a day, Mbit | 197 Mbit | 197 | Pass | None |
| S-1 | 500 acres in ha | 500 acres (202 ha) | 202 | Pass | None |
| Step 7, drone | drone mass, kg | Total ¶ 4.35 kg | 4.35 | Pass | None |
| Step 7, satellite | satellite mass, kg | Total ¶ 4.30 kg | 4.30 | Pass | None |
| Example 1.6 | drone margin, % | 14.9% for the drone | 14.9 | Pass | None |
| Example 1.6 | satellite margin, % | 16.3% for the satellite | 16.3 | Pass | None |
| Try it 1.1 | height for 2.0 cm, m | At most 82 m | 82 | Pass | None |
| Try it 1.3 | margin before, % | /0.90 = 22.2% | 22.2 | Pass | None |
| Try it 1.3 | margin after, % | /1.02 = 7.8% | 7.8 | Pass | None |
| Practice 2 | practice: ground sample distance, m | /0.100 = 20 m | 20 | Pass | None |
| Practice 3 | practice: battery minutes | (1 − 0.25) = 32 minutes | 32 | Pass | None |
| Practice 4 | practice: margin, % | /2.00 = 20% | 20 | Pass | None |
| u1.en.json | An allocation is 6.0 kg and the estimate is 5.0 kg. The marg | 20% | 20 | Pass | None |
| u1.en.json | A part has a margin of 10% on an estimate of 3.0 kg. Its all | 3.3 kg | 3.3 | Pass | None |
| u1.en.json | A camera 100 m up has 4.0 µm pixels and a 20 mm lens. Its gr | 2.0 cm | 2 | Pass | None |
| u1.en.json | A flight takes 30 minutes and 25% of the battery must be lef | 40 minutes | 40 | Pass | None |
| u1.en.json | A survey site is 400 m wide and the flight lines are 50 m ap | 9 | 9 | Pass | None |
| Capstone_Workbook_Drone.xlsx | results and 12 requirements against the page | same | same | Pass | None |
| Capstone_Workbook_Drone.xlsx | a changed requirement reaches the sentences, results and margins; a poor requirement is flagged | follows | follows | Pass | None |
| Capstone_Workbook_Satellite.xlsx | results and 12 requirements against the page | same | same | Pass | None |
| Capstone_Workbook_Satellite.xlsx | a changed requirement reaches the sentences, results and margins; a poor requirement is flagged | follows | follows | Pass | None |
