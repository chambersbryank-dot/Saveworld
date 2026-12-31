# Sustainable Aviation (AERO 470), English: verification

First-principles check by Claude, Dec 28 2026, under SCIENTIFIC_VERIFICATION_AGREEMENT.md. Made with `python3 scripts/courses/sustain_plus/checks.py --table`; the commit reviewed is the head of the pull request.

Result: 454 item-bound values, 212 printed steps, 82 formula slots, 42 lab cells, 2862 texts, 200 keys and 200 cards match the built page and banks; 15 second-route checks agree; 26 of 26 planted errors caught; 172 legacy checks pass

Not checked here: playing the ten films. Their IDs, titles and posters were confirmed by the film-posters workflow, run 52427877976. No lengths were read, so none is shown.

## 1. Corrections to inherited content

| Where | Was | Now | Why |
|---|---|---|---|
| Unit 3, X-66 | First flight "no earlier than late 2026" | NASA and Boeing were weighing a pause in April 2025; wind-tunnel tests went on (April 2026) | NASA's newer pages; the old date has passed |
| Units 3 and Lab B | An X-plane demonstrator "tests" the design | Truss-braced wings are tested in wind tunnels | It has not flown |
| Unit 10, CORSIA | Caps net CO₂ at 2020 levels through 2035 | Offsets above a baseline: 85% of 2019 emissions for 2024 to 2035 | EASA's page; the older wording is out of date |
| Unit 10 concepts | 3% a year doubles traffic in about 24 years | About 23 years | ln 2/ln 1.03 = 23.4 |
| Unit 5 planet text | All three U.S. plants use the HEFA pathway | U.S. SAF use in 2021, 2022 and 2023 (EPA figures shown by DOE) | The plant count changes |
| Unit 5, Grand Challenge | "Aims for", as if new each year | Announced in 2021, set goals for 2030 and 2050 | Dated |
| Unit 7 planet text | General sentence on electrified aircraft | The hybrid-electric flights NASA reported in July 2026 | Newer result |
| Unit 7 concepts | Range formula with no condition | In still air, with no reserve | Missing condition |
| Unit 8 concepts and misconception | Hydrogen makes only water | Burning it in air also makes some NOx | Missing effect |
| Unit 8 misconception | Most hydrogen comes from fossil gas | From fossil fuels | Coal is used too |
| Unit 9 concepts | Equal sources add 3 dB; 6 dB per doubling of distance | Independent sources; a small source in open air | Missing conditions |
| Example 1.3 | 5000 × 3.785 for 18,927 L | 5000 × 3.7854 | With 3.785 the line gives 18,925 |
| Practice 2.1, 3.1, 3.2, 4.1, 4.2, 7.1, 9.3, 10.2; midterm 3; final 2 | Borrowed values from another item | Each states its own values | Clearer on their own; answers unchanged |
| Prerequisites | "Capstone Design or Avionics" | Avionics & Systems Engineering | Capstone comes after this course |
| Formula sheet | Ten lines, several formulas to a line | One formula to a line, each with a plain-text line written by hand | Easier to read on a phone |

New worked examples (27) cover topics that the unit summaries name but no example worked.

## 2. Every checked value (475 rows)

| File / Section | Item Checked | Published Value | Recalculated Value | Status (Pass / Fail) | Fix Required |
|---|---|---|---|---|---|
| Sustainable_Aviation.html / Unit 1 | Example 1.1 | 48,750 | 48750 | Pass | None |
| Sustainable_Aviation.html / Unit 1 | Example 1.1 | (48.75 | 48.75 | Pass | None |
| Sustainable_Aviation.html / Unit 1 | Example 1.2 | 9.75 | 9.75224 | Pass | None |
| Sustainable_Aviation.html / Unit 1 | Example 1.3 | = 18,927 | 18927.1 | Pass | None |
| Sustainable_Aviation.html / Unit 1 | Example 1.3 | 18,927 | 18927.1 | Pass | None |
| Sustainable_Aviation.html / Unit 1 | Example 1.4 | = 3.043 | 3.04347 | Pass | None |
| Sustainable_Aviation.html / Unit 1 | Example 1.4 | = 3.20 | 3.20358 | Pass | None |
| Sustainable_Aviation.html / Unit 1 | Example 1.4 | 3.20 | 3.20358 | Pass | None |
| Sustainable_Aviation.html / Unit 1 | Example 1.4 | of 3.16 | 3.16067 | Pass | None |
| Sustainable_Aviation.html / Unit 1 | Example 1.5 | = 14.6 | 14.6 | Pass | None |
| Sustainable_Aviation.html / Unit 1 | Example 1.5 | = 17.8 | 17.8 | Pass | None |
| Sustainable_Aviation.html / Unit 1 | Example 1.5 | 14.6 | 14.6 | Pass | None |
| Sustainable_Aviation.html / Unit 1 | Example 1.5 | and 17.8 | 17.8 | Pass | None |
| Sustainable_Aviation.html / Unit 2 | Example 2.1 | 0.0526 | 0.0525752 | Pass | None |
| Sustainable_Aviation.html / Unit 2 | Example 2.2 | 0.135 | 0.135417 | Pass | None |
| Sustainable_Aviation.html / Unit 2 | Example 2.2 | (135 | 135.417 | Pass | None |
| Sustainable_Aviation.html / Unit 2 | Example 2.3 | 36,563 | 36562.5 | Pass | None |
| Sustainable_Aviation.html / Unit 2 | Example 2.4 | = 0.135 | 0.135417 | Pass | None |
| Sustainable_Aviation.html / Unit 2 | Example 2.4 | = 0.1625 | 0.1625 | Pass | None |
| Sustainable_Aviation.html / Unit 2 | Example 2.4 | = 1.20 | 1.2 | Pass | None |
| Sustainable_Aviation.html / Unit 2 | Example 2.4 | 135 | 135.417 | Pass | None |
| Sustainable_Aviation.html / Unit 2 | Example 2.4 | 162.5 | 162.5 | Pass | None |
| Sustainable_Aviation.html / Unit 2 | Example 2.4 | 162.5 g: 20 | 20 | Pass | None |
| Sustainable_Aviation.html / Unit 2 | Example 2.5 | = 1.81 | 1.80858 | Pass | None |
| Sustainable_Aviation.html / Unit 2 | Example 2.5 | 1.81 | 1.80858 | Pass | None |
| Sustainable_Aviation.html / Unit 2 | Example 2.6 | = 1.05 | 1.05 | Pass | None |
| Sustainable_Aviation.html / Unit 2 | Example 2.6 | by 5 | 5 | Pass | None |
| Sustainable_Aviation.html / Unit 3 | Example 3.1 | = 0.1279 | 0.127877 | Pass | None |
| Sustainable_Aviation.html / Unit 3 | Example 3.1 | 0.120 | 0.120039 | Pass | None |
| Sustainable_Aviation.html / Unit 3 | Example 3.2 | 0.103 | 0.102997 | Pass | None |
| Sustainable_Aviation.html / Unit 3 | Example 3.2 | 0.103: 14.2 | 14.1971 | Pass | None |
| Sustainable_Aviation.html / Unit 3 | Example 3.3 | 0.0104 | 0.0104023 | Pass | None |
| Sustainable_Aviation.html / Unit 3 | Example 3.4 | = 0.0284 | 0.0284023 | Pass | None |
| Sustainable_Aviation.html / Unit 3 | Example 3.4 | = 0.0258 | 0.0258017 | Pass | None |
| Sustainable_Aviation.html / Unit 3 | Example 3.4 | = 17.6 | 17.6042 | Pass | None |
| Sustainable_Aviation.html / Unit 3 | Example 3.4 | = 19.4 | 19.3786 | Pass | None |
| Sustainable_Aviation.html / Unit 3 | Example 3.4 | 17.6 | 17.6042 | Pass | None |
| Sustainable_Aviation.html / Unit 3 | Example 3.4 | and 19.4 | 19.3786 | Pass | None |
| Sustainable_Aviation.html / Unit 3 | Example 3.4 | about 10 | 10.0791 | Pass | None |
| Sustainable_Aviation.html / Unit 3 | Example 3.5 | fuel: 0.1200 | 0.120039 | Pass | None |
| Sustainable_Aviation.html / Unit 3 | Example 3.5 | fuel: 0.1030 | 0.102997 | Pass | None |
| Sustainable_Aviation.html / Unit 3 | Example 3.5 | = 0.1071 | 0.107116 | Pass | None |
| Sustainable_Aviation.html / Unit 3 | Example 3.5 | = 0.108 | 0.10765 | Pass | None |
| Sustainable_Aviation.html / Unit 3 | Example 3.5 | 10.8 | 10.765 | Pass | None |
| Sustainable_Aviation.html / Unit 3 | Example 3.5 | of 14.2 | 14.1971 | Pass | None |
| Sustainable_Aviation.html / Unit 4 | Example 4.1 | 0.730 | 0.730159 | Pass | None |
| Sustainable_Aviation.html / Unit 4 | Example 4.2 | 0.868 | 0.867925 | Pass | None |
| Sustainable_Aviation.html / Unit 4 | Example 4.3 | 0.434 | 0.433962 | Pass | None |
| Sustainable_Aviation.html / Unit 4 | Example 4.4 | = 9.2 | 9.2 | Pass | None |
| Sustainable_Aviation.html / Unit 4 | Example 4.4 | = 21.2 | 21.1982 | Pass | None |
| Sustainable_Aviation.html / Unit 4 | Example 4.4 | = 0.493 | 0.49298 | Pass | None |
| Sustainable_Aviation.html / Unit 4 | Example 4.4 | 0.493 | 0.49298 | Pass | None |
| Sustainable_Aviation.html / Unit 4 | Example 4.4 | about 1.8 | 1.77473 | Pass | None |
| Sustainable_Aviation.html / Unit 4 | Example 4.5 | = 235 | 235.294 | Pass | None |
| Sustainable_Aviation.html / Unit 4 | Example 4.5 | = 571 | 571.429 | Pass | None |
| Sustainable_Aviation.html / Unit 4 | Example 4.5 | 235 | 235.294 | Pass | None |
| Sustainable_Aviation.html / Unit 4 | Example 4.5 | and 571 | 571.429 | Pass | None |
| Sustainable_Aviation.html / Unit 4 | Example 4.5 | moves 2.4 | 2.42857 | Pass | None |
| Sustainable_Aviation.html / Unit 5 | Example 5.1 | 25 | 25 | Pass | None |
| Sustainable_Aviation.html / Unit 5 | Example 5.2 | About 14.6 | 14.625 | Pass | None |
| Sustainable_Aviation.html / Unit 5 | Example 5.3 | About 171 | 170.625 | Pass | None |
| Sustainable_Aviation.html / Unit 5 | Example 5.4 | = 122 | 122.449 | Pass | None |
| Sustainable_Aviation.html / Unit 5 | Example 5.4 | = 1.99 | 1.98737 | Pass | None |
| Sustainable_Aviation.html / Unit 5 | Example 5.4 | About 99 | 98.7373 | Pass | None |
| Sustainable_Aviation.html / Unit 5 | Example 5.5 | = 0.286 | 0.285714 | Pass | None |
| Sustainable_Aviation.html / Unit 5 | Example 5.5 | 28.6 | 28.5714 | Pass | None |
| Sustainable_Aviation.html / Unit 5 | Example 5.6 | = 6.825 | 6.825 | Pass | None |
| Sustainable_Aviation.html / Unit 5 | Example 5.6 | = 440 | 440 | Pass | None |
| Sustainable_Aviation.html / Unit 5 | Example 5.6 | About 440 | 440 | Pass | None |
| Sustainable_Aviation.html / Unit 6 | Example 6.1 | 5 × 10¹⁴ | 5e+14 | Pass | None |
| Sustainable_Aviation.html / Unit 6 | Example 6.2 | 3 × 10¹⁴ | 3e+14 | Pass | None |
| Sustainable_Aviation.html / Unit 6 | Example 6.3 | 4.5 × 10¹⁸ | 4.5e+18 | Pass | None |
| Sustainable_Aviation.html / Unit 6 | Example 6.4 | makes 8.94 | 8.93601 | Pass | None |
| Sustainable_Aviation.html / Unit 6 | Example 6.4 | = 1.23 | 1.23317 | Pass | None |
| Sustainable_Aviation.html / Unit 6 | Example 6.4 | 1.23 | 1.23317 | Pass | None |
| Sustainable_Aviation.html / Unit 6 | Example 6.5 | = 3.333 | 3.33333 | Pass | None |
| Sustainable_Aviation.html / Unit 6 | Example 6.5 | = 1.494 | 1.4938 | Pass | None |
| Sustainable_Aviation.html / Unit 6 | Example 6.5 | = 2.23 | 2.23144 | Pass | None |
| Sustainable_Aviation.html / Unit 6 | Example 6.5 | About 1.5 | 1.4938 | Pass | None |
| Sustainable_Aviation.html / Unit 6 | Example 6.5 | and 2.2 | 2.23144 | Pass | None |
| Sustainable_Aviation.html / Unit 6 | Example 6.6 | = 150 | 150 | Pass | None |
| Sustainable_Aviation.html / Unit 6 | Example 6.6 | = 474 | 474 | Pass | None |
| Sustainable_Aviation.html / Unit 6 | Example 6.6 | 474 | 474 | Pass | None |
| Sustainable_Aviation.html / Unit 7 | Example 7.1 | = 11,944 | 11944.4 | Pass | None |
| Sustainable_Aviation.html / Unit 7 | Example 7.1 | 47.8 | 47.7778 | Pass | None |
| Sustainable_Aviation.html / Unit 7 | Example 7.2 | About 18.6 | 18.5802 | Pass | None |
| Sustainable_Aviation.html / Unit 7 | Example 7.3 | About 330 | 330.388 | Pass | None |
| Sustainable_Aviation.html / Unit 7 | Example 7.4 | = 1.02 | 1.01972 | Pass | None |
| Sustainable_Aviation.html / Unit 7 | Example 7.4 | About 330 | 330.388 | Pass | None |
| Sustainable_Aviation.html / Unit 7 | Example 7.5 | = 0.52 | 0.519716 | Pass | None |
| Sustainable_Aviation.html / Unit 7 | Example 7.5 | About 168 | 168.388 | Pass | None |
| Sustainable_Aviation.html / Unit 7 | Example 7.6 | = 400 | 400 | Pass | None |
| Sustainable_Aviation.html / Unit 7 | Example 7.6 | 400 | 400 | Pass | None |
| Sustainable_Aviation.html / Unit 8 | Example 8.1 | 2.79 | 2.7907 | Pass | None |
| Sustainable_Aviation.html / Unit 8 | Example 8.2 | 8.50 | 8.496 | Pass | None |
| Sustainable_Aviation.html / Unit 8 | Example 8.3 | About 4.05 | 4.04896 | Pass | None |
| Sustainable_Aviation.html / Unit 8 | Example 8.4 | = 1792 | 1791.67 | Pass | None |
| Sustainable_Aviation.html / Unit 8 | Example 8.4 | = 25.3 | 25.306 | Pass | None |
| Sustainable_Aviation.html / Unit 8 | Example 8.4 | 1792 | 1791.67 | Pass | None |
| Sustainable_Aviation.html / Unit 8 | Example 8.4 | in 25.3 | 25.306 | Pass | None |
| Sustainable_Aviation.html / Unit 8 | Example 8.4 | weighs 2.8 | 2.7907 | Pass | None |
| Sustainable_Aviation.html / Unit 8 | Example 8.4 | in 6.25 | 6.25 | Pass | None |
| Sustainable_Aviation.html / Unit 8 | Example 8.5 | = 43.2 | 43.2 | Pass | None |
| Sustainable_Aviation.html / Unit 8 | Example 8.5 | = 96.9 | 96.861 | Pass | None |
| Sustainable_Aviation.html / Unit 8 | Example 8.5 | About 97 | 96.861 | Pass | None |
| Sustainable_Aviation.html / Unit 8 | Example 8.5 | 97 kg, 5.4 | 5.40619 | Pass | None |
| Sustainable_Aviation.html / Unit 8 | Example 8.6 | = 98,560 | 98560 | Pass | None |
| Sustainable_Aviation.html / Unit 8 | Example 8.6 | About 98.6 | 98.56 | Pass | None |
| Sustainable_Aviation.html / Unit 9 | Example 9.1 | 83.0 | 83.0103 | Pass | None |
| Sustainable_Aviation.html / Unit 9 | Example 9.2 | 6.02 | 6.0206 | Pass | None |
| Sustainable_Aviation.html / Unit 9 | Example 9.3 | = 60 | 60 | Pass | None |
| Sustainable_Aviation.html / Unit 9 | Example 9.3 | 60 | 60 | Pass | None |
| Sustainable_Aviation.html / Unit 9 | Example 9.3 | about 190 | 190 | Pass | None |
| Sustainable_Aviation.html / Unit 9 | Example 9.4 | = 4.16 × 10⁸ | 4.16228e+08 | Pass | None |
| Sustainable_Aviation.html / Unit 9 | Example 9.4 | = 86.2 | 86.1933 | Pass | None |
| Sustainable_Aviation.html / Unit 9 | Example 9.4 | 86.2 | 86.1933 | Pass | None |
| Sustainable_Aviation.html / Unit 9 | Example 9.5 | = 18.1 | 18.0618 | Pass | None |
| Sustainable_Aviation.html / Unit 9 | Example 9.5 | = 81.9 | 81.9382 | Pass | None |
| Sustainable_Aviation.html / Unit 9 | Example 9.5 | 81.9 | 81.9382 | Pass | None |
| Sustainable_Aviation.html / Unit 9 | Example 9.6 | = 8,760,000 | 8.76e+06 | Pass | None |
| Sustainable_Aviation.html / Unit 9 | Example 9.6 | About 27,700 | 27700 | Pass | None |
| Sustainable_Aviation.html / Unit 10 | Example 10.1 | 2.03 | 2.03279 | Pass | None |
| Sustainable_Aviation.html / Unit 10 | Example 10.2 | 1.52 | 1.5246 | Pass | None |
| Sustainable_Aviation.html / Unit 10 | Example 10.3 | 0.762 | 0.762298 | Pass | None |
| Sustainable_Aviation.html / Unit 10 | Example 10.3 | still 76 | 76.2298 | Pass | None |
| Sustainable_Aviation.html / Unit 10 | Example 10.4 | = 2.667 | 2.66667 | Pass | None |
| Sustainable_Aviation.html / Unit 10 | Example 10.4 | = 1.0417 | 1.04171 | Pass | None |
| Sustainable_Aviation.html / Unit 10 | Example 10.4 | About 4.2 | 4.17145 | Pass | None |
| Sustainable_Aviation.html / Unit 10 | Example 10.5 | = 24,000 | 24000 | Pass | None |
| Sustainable_Aviation.html / Unit 10 | Example 10.5 | = 12,000 | 12000 | Pass | None |
| Sustainable_Aviation.html / Unit 10 | Example 10.5 | 24,000 | 24000 | Pass | None |
| Sustainable_Aviation.html / Unit 10 | Example 10.5 | against 12,000 | 12000 | Pass | None |
| Sustainable_Aviation.html / Unit 10 | Example 10.6 | = 510 | 510 | Pass | None |
| Sustainable_Aviation.html / Unit 10 | Example 10.6 | = 110 | 110 | Pass | None |
| Sustainable_Aviation.html / Unit 10 | Example 10.6 | = 0.177 | 0.177419 | Pass | None |
| Sustainable_Aviation.html / Unit 10 | Example 10.6 | 110 | 110 | Pass | None |
| Sustainable_Aviation.html / Unit 10 | Example 10.6 | or 17.7 | 17.7419 | Pass | None |
| Sustainable_Aviation.html / Unit 1 | Practice 1.1 | 9750 | 9750 | Pass | None |
| Sustainable_Aviation.html / Unit 1 | Practice 1.2 | = 3.67 | 3.66667 | Pass | None |
| Sustainable_Aviation.html / Unit 2 | Practice 2.1 | 162.5 | 162.5 | Pass | None |
| Sustainable_Aviation.html / Unit 2 | Practice 2.2 | 0.9 | 0.9 | Pass | None |
| Sustainable_Aviation.html / Unit 2 | Practice 2.3 | 34,125 | 34125 | Pass | None |
| Sustainable_Aviation.html / Unit 3 | Practice 3.1 | 0.0078 | 0.00780171 | Pass | None |
| Sustainable_Aviation.html / Unit 3 | Practice 3.2 | 0.0049 | 0.0049274 | Pass | None |
| Sustainable_Aviation.html / Unit 3 | Practice 3.3 | 10.8 | 10.8 | Pass | None |
| Sustainable_Aviation.html / Unit 4 | Practice 4.1 | 0.793 | 0.793103 | Pass | None |
| Sustainable_Aviation.html / Unit 4 | Practice 4.2 | 0.365 | 0.365079 | Pass | None |
| Sustainable_Aviation.html / Unit 4 | Practice 4.3 | 15.9 | 15.8986 | Pass | None |
| Sustainable_Aviation.html / Unit 5 | Practice 5.1 | 8 | 8 | Pass | None |
| Sustainable_Aviation.html / Unit 6 | Practice 6.3 | 40 | 40 | Pass | None |
| Sustainable_Aviation.html / Unit 7 | Practice 7.1 | About 661 | 660.776 | Pass | None |
| Sustainable_Aviation.html / Unit 7 | Practice 7.2 | 9 × 10⁵ | 900000 | Pass | None |
| Sustainable_Aviation.html / Unit 8 | Practice 8.1 | About 894 | 893.601 | Pass | None |
| Sustainable_Aviation.html / Unit 8 | Practice 8.2 | = 34.4 | 34.4 | Pass | None |
| Sustainable_Aviation.html / Unit 9 | Practice 9.1 | 80 | 80 | Pass | None |
| Sustainable_Aviation.html / Unit 9 | Practice 9.2 | 12.0 | 12.0412 | Pass | None |
| Sustainable_Aviation.html / Unit 9 | Practice 9.3 | 120 | 120 | Pass | None |
| Sustainable_Aviation.html / Unit 10 | Practice 10.1 | 23.4 | 23.4498 | Pass | None |
| Sustainable_Aviation.html / Unit 10 | Practice 10.3 | 24 | 24 | Pass | None |
| Sustainable_Aviation.html / Unit 1 | Try it 1.1 | = 19,500,000 | 1.95e+07 | Pass | None |
| Sustainable_Aviation.html / Unit 1 | Try it 1.1 | 19,500 | 19500 | Pass | None |
| Sustainable_Aviation.html / Unit 1 | Try it 1.2 | = 7926 | 7926.02 | Pass | None |
| Sustainable_Aviation.html / Unit 1 | Try it 1.2 | = 77,300 | 77300 | Pass | None |
| Sustainable_Aviation.html / Unit 1 | Try it 1.2 | About 77.3 | 77.2787 | Pass | None |
| Sustainable_Aviation.html / Unit 1 | Try it 1.3 | = 3.15 | 3.15333 | Pass | None |
| Sustainable_Aviation.html / Unit 1 | Try it 1.3 | About 3.15 | 3.15333 | Pass | None |
| Sustainable_Aviation.html / Unit 1 | Try it 1.4 | = 0.167 | 0.166667 | Pass | None |
| Sustainable_Aviation.html / Unit 1 | Try it 1.4 | About 17 | 16.6667 | Pass | None |
| Sustainable_Aviation.html / Unit 2 | Try it 2.1 | = 48,000 | 48000 | Pass | None |
| Sustainable_Aviation.html / Unit 2 | Try it 2.1 | = 0.0313 | 0.03125 | Pass | None |
| Sustainable_Aviation.html / Unit 2 | Try it 2.1 | 0.0313 | 0.03125 | Pass | None |
| Sustainable_Aviation.html / Unit 2 | Try it 2.1 | or 3.13 | 3.125 | Pass | None |
| Sustainable_Aviation.html / Unit 2 | Try it 2.2 | = 100 | 100 | Pass | None |
| Sustainable_Aviation.html / Unit 2 | Try it 2.2 | = 133 | 133.333 | Pass | None |
| Sustainable_Aviation.html / Unit 2 | Try it 2.2 | with 100 | 100 | Pass | None |
| Sustainable_Aviation.html / Unit 2 | Try it 2.2 | against 133 | 133.333 | Pass | None |
| Sustainable_Aviation.html / Unit 2 | Try it 2.3 | = 1.04 | 1.04 | Pass | None |
| Sustainable_Aviation.html / Unit 2 | Try it 2.3 | by 4 | 4 | Pass | None |
| Sustainable_Aviation.html / Unit 2 | Try it 2.4 | = 0.882 | 0.882353 | Pass | None |
| Sustainable_Aviation.html / Unit 2 | Try it 2.4 | = 0.118 | 0.117647 | Pass | None |
| Sustainable_Aviation.html / Unit 2 | Try it 2.4 | about 12 | 11.7647 | Pass | None |
| Sustainable_Aviation.html / Unit 3 | Try it 3.1 | = 10.0 | 10 | Pass | None |
| Sustainable_Aviation.html / Unit 3 | Try it 3.1 | = 14.4 | 14.4 | Pass | None |
| Sustainable_Aviation.html / Unit 3 | Try it 3.1 | = 0.306 | 0.305556 | Pass | None |
| Sustainable_Aviation.html / Unit 3 | Try it 3.1 | about 31 | 30.5556 | Pass | None |
| Sustainable_Aviation.html / Unit 3 | Try it 3.2 | = 1.528 × 10⁻⁴ | 0.000152778 | Pass | None |
| Sustainable_Aviation.html / Unit 3 | Try it 3.2 | = 0.177 | 0.176826 | Pass | None |
| Sustainable_Aviation.html / Unit 3 | Try it 3.2 | = 0.162 | 0.162075 | Pass | None |
| Sustainable_Aviation.html / Unit 3 | Try it 3.2 | 0.162 | 0.162075 | Pass | None |
| Sustainable_Aviation.html / Unit 3 | Try it 3.2 | so 16.2 | 16.2075 | Pass | None |
| Sustainable_Aviation.html / Unit 3 | Try it 3.3 | = 0.0113 | 0.0113281 | Pass | None |
| Sustainable_Aviation.html / Unit 3 | Try it 3.3 | = 0.0313 | 0.0313281 | Pass | None |
| Sustainable_Aviation.html / Unit 3 | Try it 3.3 | = 17.6 | 17.5561 | Pass | None |
| Sustainable_Aviation.html / Unit 3 | Try it 3.3 | About 17.6 | 17.5561 | Pass | None |
| Sustainable_Aviation.html / Unit 3 | Try it 3.4 | = 0.1131 | 0.11308 | Pass | None |
| Sustainable_Aviation.html / Unit 3 | Try it 3.4 | = 0.1080 | 0.107997 | Pass | None |
| Sustainable_Aviation.html / Unit 3 | Try it 3.4 | = 0.1091 | 0.109077 | Pass | None |
| Sustainable_Aviation.html / Unit 3 | Try it 3.4 | = 0.035 | 0.0353968 | Pass | None |
| Sustainable_Aviation.html / Unit 3 | Try it 3.4 | About 3.5 | 3.53968 | Pass | None |
| Sustainable_Aviation.html / Unit 4 | Try it 4.1 | = 6.0 | 6 | Pass | None |
| Sustainable_Aviation.html / Unit 4 | Try it 4.1 | = 15.05 | 15.05 | Pass | None |
| Sustainable_Aviation.html / Unit 4 | Try it 4.1 | = 0.399 | 0.398671 | Pass | None |
| Sustainable_Aviation.html / Unit 4 | Try it 4.1 | 0.399 | 0.398671 | Pass | None |
| Sustainable_Aviation.html / Unit 4 | Try it 4.1 | About 40 | 39.8671 | Pass | None |
| Sustainable_Aviation.html / Unit 4 | Try it 4.2 | = 0.416 | 0.416 | Pass | None |
| Sustainable_Aviation.html / Unit 4 | Try it 4.2 | = 0.447 | 0.4472 | Pass | None |
| Sustainable_Aviation.html / Unit 4 | Try it 4.2 | About 7 | 6.97674 | Pass | None |
| Sustainable_Aviation.html / Unit 4 | Try it 4.3 | = 1.222 | 1.22222 | Pass | None |
| Sustainable_Aviation.html / Unit 4 | Try it 4.3 | = 281 | 281.111 | Pass | None |
| Sustainable_Aviation.html / Unit 4 | Try it 4.3 | 281 | 281.111 | Pass | None |
| Sustainable_Aviation.html / Unit 4 | Try it 4.3 | only 51 | 51.1111 | Pass | None |
| Sustainable_Aviation.html / Unit 4 | Try it 4.4 | = 495 | 495 | Pass | None |
| Sustainable_Aviation.html / Unit 4 | Try it 4.4 | = 540 | 540 | Pass | None |
| Sustainable_Aviation.html / Unit 4 | Try it 4.4 | 495 | 495 | Pass | None |
| Sustainable_Aviation.html / Unit 4 | Try it 4.4 | and 540 | 540 | Pass | None |
| Sustainable_Aviation.html / Unit 5 | Try it 5.1 | = 2,000,000 | 2e+06 | Pass | None |
| Sustainable_Aviation.html / Unit 5 | Try it 5.1 | = 12,675,000 | 1.2675e+07 | Pass | None |
| Sustainable_Aviation.html / Unit 5 | Try it 5.1 | About 12,700 | 12700 | Pass | None |
| Sustainable_Aviation.html / Unit 5 | Try it 5.2 | = 0.08 | 0.08 | Pass | None |
| Sustainable_Aviation.html / Unit 5 | Try it 5.2 | = 0.40 | 0.4 | Pass | None |
| Sustainable_Aviation.html / Unit 5 | Try it 5.2 | 8 | 8 | Pass | None |
| Sustainable_Aviation.html / Unit 5 | Try it 5.2 | against 40 | 40 | Pass | None |
| Sustainable_Aviation.html / Unit 5 | Try it 5.3 | = 4.9 | 4.9 | Pass | None |
| Sustainable_Aviation.html / Unit 5 | Try it 5.3 | = 2.21 | 2.21359 | Pass | None |
| Sustainable_Aviation.html / Unit 5 | Try it 5.3 | 4.9 | 4.9 | Pass | None |
| Sustainable_Aviation.html / Unit 5 | Try it 5.3 | about 2.2 | 2.21359 | Pass | None |
| Sustainable_Aviation.html / Unit 5 | Try it 5.4 | = 8333 | 8333.33 | Pass | None |
| Sustainable_Aviation.html / Unit 5 | Try it 5.4 | About 8300 | 8300 | Pass | None |
| Sustainable_Aviation.html / Unit 6 | Try it 6.1 | = 8.0 × 10¹⁴ | 8e+14 | Pass | None |
| Sustainable_Aviation.html / Unit 6 | Try it 6.1 | = 6.4 × 10¹⁸ | 6.4e+18 | Pass | None |
| Sustainable_Aviation.html / Unit 6 | Try it 6.1 | 8.0 × 10¹⁴ | 8e+14 | Pass | None |
| Sustainable_Aviation.html / Unit 6 | Try it 6.1 | and 6.4 × 10¹⁸ | 6.4e+18 | Pass | None |
| Sustainable_Aviation.html / Unit 6 | Try it 6.2 | = 1.26 | 1.25992 | Pass | None |
| Sustainable_Aviation.html / Unit 6 | Try it 6.2 | About 26 | 25.9921 | Pass | None |
| Sustainable_Aviation.html / Unit 6 | Try it 6.3 | = 0.096 | 0.096 | Pass | None |
| Sustainable_Aviation.html / Unit 6 | Try it 6.3 | = 0.00144 | 0.00144 | Pass | None |
| Sustainable_Aviation.html / Unit 6 | Try it 6.3 | 9.6 | 9.6 | Pass | None |
| Sustainable_Aviation.html / Unit 6 | Try it 6.3 | only 0.14 | 0.144 | Pass | None |
| Sustainable_Aviation.html / Unit 6 | Try it 6.4 | = 632 | 632 | Pass | None |
| Sustainable_Aviation.html / Unit 6 | Try it 6.4 | 632 | 632 | Pass | None |
| Sustainable_Aviation.html / Unit 7 | Try it 7.1 | = 720,000 | 720000 | Pass | None |
| Sustainable_Aviation.html / Unit 7 | Try it 7.1 | = 0.2167 | 0.216667 | Pass | None |
| Sustainable_Aviation.html / Unit 7 | Try it 7.1 | About 178 | 178.165 | Pass | None |
| Sustainable_Aviation.html / Unit 7 | Try it 7.2 | = 420 | 420.285 | Pass | None |
| Sustainable_Aviation.html / Unit 7 | Try it 7.2 | = 21,000 | 21000 | Pass | None |
| Sustainable_Aviation.html / Unit 7 | Try it 7.2 | About 21 | 21.0143 | Pass | None |
| Sustainable_Aviation.html / Unit 7 | Try it 7.3 | = 2.0 | 2 | Pass | None |
| Sustainable_Aviation.html / Unit 7 | Try it 7.3 | = 666,667 | 666667 | Pass | None |
| Sustainable_Aviation.html / Unit 7 | Try it 7.3 | = 2667 | 2666.67 | Pass | None |
| Sustainable_Aviation.html / Unit 7 | Try it 7.3 | About 2700 | 2700 | Pass | None |
| Sustainable_Aviation.html / Unit 7 | Try it 7.4 | = 326 | 326.087 | Pass | None |
| Sustainable_Aviation.html / Unit 7 | Try it 7.4 | = 114 | 114.13 | Pass | None |
| Sustainable_Aviation.html / Unit 7 | Try it 7.4 | = 316 | 316 | Pass | None |
| Sustainable_Aviation.html / Unit 7 | Try it 7.4 | About 114 | 114.13 | Pass | None |
| Sustainable_Aviation.html / Unit 7 | Try it 7.4 | against 316 | 316 | Pass | None |
| Sustainable_Aviation.html / Unit 8 | Try it 8.1 | = 51,600 | 51600 | Pass | None |
| Sustainable_Aviation.html / Unit 8 | Try it 8.1 | = 430 | 430 | Pass | None |
| Sustainable_Aviation.html / Unit 8 | Try it 8.1 | = 6.07 | 6.07345 | Pass | None |
| Sustainable_Aviation.html / Unit 8 | Try it 8.1 | 430 | 430 | Pass | None |
| Sustainable_Aviation.html / Unit 8 | Try it 8.1 | in 6.07 | 6.07345 | Pass | None |
| Sustainable_Aviation.html / Unit 8 | Try it 8.1 | only 1.5 | 1.5 | Pass | None |
| Sustainable_Aviation.html / Unit 8 | Try it 8.2 | = 0.40 | 0.4 | Pass | None |
| Sustainable_Aviation.html / Unit 8 | Try it 8.2 | 0.40 | 0.4 | Pass | None |
| Sustainable_Aviation.html / Unit 8 | Try it 8.3 | = 1.552 | 1.55176 | Pass | None |
| Sustainable_Aviation.html / Unit 8 | Try it 8.3 | = 1.1577 | 1.15773 | Pass | None |
| Sustainable_Aviation.html / Unit 8 | Try it 8.3 | = 16.8 | 16.8433 | Pass | None |
| Sustainable_Aviation.html / Unit 8 | Try it 8.3 | Radius 1.16 | 1.15773 | Pass | None |
| Sustainable_Aviation.html / Unit 8 | Try it 8.3 | and 16.8 | 16.8433 | Pass | None |
| Sustainable_Aviation.html / Unit 8 | Try it 8.4 | = 4300 | 4300 | Pass | None |
| Sustainable_Aviation.html / Unit 8 | Try it 8.4 | = 3792 | 3792 | Pass | None |
| Sustainable_Aviation.html / Unit 8 | Try it 8.4 | 4300 | 4300 | Pass | None |
| Sustainable_Aviation.html / Unit 8 | Try it 8.4 | against 3792 | 3792 | Pass | None |
| Sustainable_Aviation.html / Unit 9 | Try it 9.1 | = 60 | 60 | Pass | None |
| Sustainable_Aviation.html / Unit 9 | Try it 9.1 | = 7500 | 7500 | Pass | None |
| Sustainable_Aviation.html / Unit 9 | Try it 9.1 | 7500 | 7500 | Pass | None |
| Sustainable_Aviation.html / Unit 9 | Try it 9.1 | about 23.7 | 23.7 | Pass | None |
| Sustainable_Aviation.html / Unit 9 | Try it 9.2 | = 14.0 | 13.9794 | Pass | None |
| Sustainable_Aviation.html / Unit 9 | Try it 9.2 | = 78.0 | 78.0206 | Pass | None |
| Sustainable_Aviation.html / Unit 9 | Try it 9.2 | 78.0 | 78.0206 | Pass | None |
| Sustainable_Aviation.html / Unit 9 | Try it 9.3 | = 6.02 | 6.0206 | Pass | None |
| Sustainable_Aviation.html / Unit 9 | Try it 9.3 | = 85.0 | 84.9794 | Pass | None |
| Sustainable_Aviation.html / Unit 9 | Try it 9.3 | 85.0 | 84.9794 | Pass | None |
| Sustainable_Aviation.html / Unit 9 | Try it 9.4 | = 120 | 120 | Pass | None |
| Sustainable_Aviation.html / Unit 9 | Try it 9.4 | = 8,760,000 | 8.76e+06 | Pass | None |
| Sustainable_Aviation.html / Unit 9 | Try it 9.4 | About 27,700 | 27700 | Pass | None |
| Sustainable_Aviation.html / Unit 10 | Try it 10.1 | = 1.0096 | 1.00962 | Pass | None |
| Sustainable_Aviation.html / Unit 10 | Try it 10.1 | = 1.258 | 1.25847 | Pass | None |
| Sustainable_Aviation.html / Unit 10 | Try it 10.1 | about 26 | 25.8468 | Pass | None |
| Sustainable_Aviation.html / Unit 10 | Try it 10.2 | = 0.354 | 0.3542 | Pass | None |
| Sustainable_Aviation.html / Unit 10 | Try it 10.2 | 35.4 | 35.42 | Pass | None |
| Sustainable_Aviation.html / Unit 10 | Try it 10.2 | cuts 64.6 | 64.58 | Pass | None |
| Sustainable_Aviation.html / Unit 10 | Try it 10.2 | give 83 | 83 | Pass | None |
| Sustainable_Aviation.html / Unit 10 | Try it 10.3 | = 1,200,000,000 | 1.2e+09 | Pass | None |
| Sustainable_Aviation.html / Unit 10 | Try it 10.3 | = 0.012 | 0.012 | Pass | None |
| Sustainable_Aviation.html / Unit 10 | Try it 10.3 | 1.2 | 1.2 | Pass | None |
| Sustainable_Aviation.html / Unit 10 | Try it 10.3 | or 1.2 | 1.2 | Pass | None |
| Sustainable_Aviation.html / Unit 10 | Try it 10.4 | = 12,000 | 12000 | Pass | None |
| Sustainable_Aviation.html / Unit 10 | Try it 10.4 | = 18,000 | 18000 | Pass | None |
| Sustainable_Aviation.html / Unit 10 | Try it 10.4 | 12,000 | 12000 | Pass | None |
| Sustainable_Aviation.html / Unit 10 | Try it 10.4 | against 18,000 | 18000 | Pass | None |
| Sustainable_Aviation.html / Midterm | Exam 1.1 | 19,500 | 19500 | Pass | None |
| Sustainable_Aviation.html / Midterm | Exam 1.2 | 130 | 130 | Pass | None |
| Sustainable_Aviation.html / Midterm | Exam 1.3 | 0.135 | 0.134915 | Pass | None |
| Sustainable_Aviation.html / Midterm | Exam 1.4 | 0.833 | 0.833333 | Pass | None |
| Sustainable_Aviation.html / Midterm | Exam 1.5 | 28 | 28 | Pass | None |
| Sustainable_Aviation.html / Final | Exam 2.1 | 4 × 10¹⁴ | 4e+14 | Pass | None |
| Sustainable_Aviation.html / Final | Exam 2.2 | About 396 | 396.466 | Pass | None |
| Sustainable_Aviation.html / Final | Exam 2.3 | 118 | 117.702 | Pass | None |
| Sustainable_Aviation.html / Final | Exam 2.4 | 79.8 | 79.7712 | Pass | None |
| Sustainable_Aviation.html / Final | Exam 2.5 | 1.61 | 1.60844 | Pass | None |
| Sustainable_Aviation.html / Final | Exam 2.6 | 0.603 | 0.603164 | Pass | None |
| Sustainable_Aviation.html / Lab A | Lab A | = 48,750 | 48750 | Pass | None |
| Sustainable_Aviation.html / Lab A | Lab A | = 195,000 | 195000 | Pass | None |
| Sustainable_Aviation.html / Lab B | Lab B | = 0.135 | 0.134915 | Pass | None |
| Sustainable_Aviation.html / Lab B | Lab B | = 0.103 | 0.102997 | Pass | None |
| Sustainable_Aviation.html / Lab C | Lab C | = 0.793 | 0.793103 | Pass | None |
| Sustainable_Aviation.html / Lab C | Lab C | = 0.397 | 0.396552 | Pass | None |
| Sustainable_Aviation.html / Lab D | Lab D | = 15 | 15 | Pass | None |
| Sustainable_Aviation.html / Lab D | Lab D | = 2437.5 | 2437.5 | Pass | None |
| Sustainable_Aviation.html / Lab E | Lab E | = 529 | 528.621 | Pass | None |
| Sustainable_Aviation.html / Lab F | Lab F | = 2.033 | 2.03279 | Pass | None |
| Sustainable_Aviation.html / Lab F | Lab F | = 0.762 | 0.762298 | Pass | None |
| Sustainable_Aviation.html / Unit 7 | Key concepts | (11,944 | 11944.4 | Pass | None |
| Sustainable_Aviation.html / Unit 8 | Key concepts | MJ/kg, 2.8 | 2.7907 | Pass | None |
| Sustainable_Aviation.html / Unit 8 | Key concepts | about 8.5 | 8.496 | Pass | None |
| Sustainable_Aviation.html / Unit 8 | Key concepts | about 34.4 | 34.4 | Pass | None |
| Sustainable_Aviation.html / Unit 8 | Key concepts | about 8.9 | 8.93601 | Pass | None |
| Sustainable_Aviation.html / Unit 9 | Key concepts | are 3 | 3.0103 | Pass | None |
| Sustainable_Aviation.html / Unit 9 | Key concepts | about 6 | 6.0206 | Pass | None |
| Sustainable_Aviation.html / Unit 10 | Key concepts | about 23 | 23.4498 | Pass | None |
| Sustainable_Aviation.html / Constants | Constants table | g = 9.80665 | 9.80665 | Pass | None |
| Sustainable_Aviation.html / Constants | Constants table | 9.75 | 9.75224 | Pass | None |
| Sustainable_Aviation.html / Constants | Constants table | 43 | 43 | Pass | None |
| Sustainable_Aviation.html / Constants | Constants table | 120 | 120 | Pass | None |
| Sustainable_Aviation.html / Constants | Constants table | 70.8 | 70.8 | Pass | None |
| Sustainable_Aviation.html / Constants | Constants table | 3.785411784 | 3.78541 | Pass | None |
| assets/courses/sustain/u1.en.json / Unit 1 | Quiz 1.2 | 7800 kg | 7800 | Pass | None |
| assets/courses/sustain/u1.en.json / Unit 1 | Quiz 1.4 | 4000 gal | 4000 | Pass | None |
| assets/courses/sustain/u1.en.json / Unit 1 | Quiz 1.6 | 44/12 | 3.66667 | Pass | None |
| assets/courses/sustain/u1.en.json / Unit 1 | Quiz 1.8 | 3.785 L | 3.78541 | Pass | None |
| assets/courses/sustain/u1.en.json / Unit 1 | Quiz 1.9 | 9.75 kg | 9.7524 | Pass | None |
| assets/courses/sustain/u1.en.json / Unit 1 | Quiz 1.12 | 37,900 kg | 37900 | Pass | None |
| assets/courses/sustain/u1.en.json / Unit 1 | Quiz 1.13 | 89 g/MJ | 89 | Pass | None |
| assets/courses/sustain/u1.en.json / Unit 1 | Quiz 1.15 | 4875 t a day | 4875 | Pass | None |
| assets/courses/sustain/u1.en.json / Unit 1 | Quiz 1.16 | 1000 kg of CO₂ | 1000 | Pass | None |
| assets/courses/sustain/u1.en.json / Unit 1 | Quiz 1.17 | about 17% more | 17.3285 | Pass | None |
| assets/courses/sustain/u2.en.json / Unit 2 | Quiz 2.1 | 100,000 | 100000 | Pass | None |
| assets/courses/sustain/u2.en.json / Unit 2 | Quiz 2.3 | 0.85 | 0.85 | Pass | None |
| assets/courses/sustain/u2.en.json / Unit 2 | Quiz 2.4 | 150 g | 150 | Pass | None |
| assets/courses/sustain/u2.en.json / Unit 2 | Quiz 2.6 | 28,000 kg | 28000 | Pass | None |
| assets/courses/sustain/u2.en.json / Unit 2 | Quiz 2.9 | 1.5 times as large | 1.5 | Pass | None |
| assets/courses/sustain/u2.en.json / Unit 2 | Quiz 2.12 | 77 g | 77.2787 | Pass | None |
| assets/courses/sustain/u2.en.json / Unit 2 | Quiz 2.15 | 20% less | 20 | Pass | None |
| assets/courses/sustain/u2.en.json / Unit 2 | Quiz 2.17 | 0.040 L | 0.04 | Pass | None |
| assets/courses/sustain/u2.en.json / Unit 2 | Quiz 2.20 | 180 kg | 180 | Pass | None |
| assets/courses/sustain/u3.en.json / Unit 3 | Quiz 3.3 | 9.0 | 9 | Pass | None |
| assets/courses/sustain/u3.en.json / Unit 3 | Quiz 3.5 | 40 kN | 40 | Pass | None |
| assets/courses/sustain/u3.en.json / Unit 3 | Quiz 3.6 | 0.095 | 0.0951626 | Pass | None |
| assets/courses/sustain/u3.en.json / Unit 3 | Quiz 3.10 | 15% | 15 | Pass | None |
| assets/courses/sustain/u3.en.json / Unit 3 | Quiz 3.11 | 20 | 20 | Pass | None |
| assets/courses/sustain/u3.en.json / Unit 3 | Quiz 3.12 | about 10% | 9.95506 | Pass | None |
| assets/courses/sustain/u3.en.json / Unit 3 | Quiz 3.13 | 11% | 10.56 | Pass | None |
| assets/courses/sustain/u3.en.json / Unit 3 | Quiz 3.17 | 0.0052 | 0.0052 | Pass | None |
| assets/courses/sustain/u3.en.json / Unit 3 | Quiz 3.2 | halves it | 0.5 | Pass | None |
| assets/courses/sustain/u4.en.json / Unit 4 | Quiz 4.2 | 0.40 | 0.4 | Pass | None |
| assets/courses/sustain/u4.en.json / Unit 4 | Quiz 4.3 | 0.80 | 0.8 | Pass | None |
| assets/courses/sustain/u4.en.json / Unit 4 | Quiz 4.5 | 10 kg goes around the core | 10 | Pass | None |
| assets/courses/sustain/u4.en.json / Unit 4 | Quiz 4.7 | 12.5% | 12.5 | Pass | None |
| assets/courses/sustain/u4.en.json / Unit 4 | Quiz 4.10 | 6.0 MW | 6 | Pass | None |
| assets/courses/sustain/u4.en.json / Unit 4 | Quiz 4.11 | 21.5 MW | 21.5 | Pass | None |
| assets/courses/sustain/u4.en.json / Unit 4 | Quiz 4.18 | 500 kg/s | 500 | Pass | None |
| assets/courses/sustain/u4.en.json / Unit 4 | Quiz 4.20 | 1 | 1 | Pass | None |
| assets/courses/sustain/u5.en.json / Unit 5 | Quiz 5.3 | 18% | 18 | Pass | None |
| assets/courses/sustain/u5.en.json / Unit 5 | Quiz 5.10 | 5850 kg | 5850 | Pass | None |
| assets/courses/sustain/u5.en.json / Unit 5 | Quiz 5.13 | 20% | 20 | Pass | None |
| assets/courses/sustain/u5.en.json / Unit 5 | Quiz 5.14 | 120 times | 120 | Pass | None |
| assets/courses/sustain/u5.en.json / Unit 5 | Quiz 5.17 | 60% | 60 | Pass | None |
| assets/courses/sustain/u5.en.json / Unit 5 | Quiz 5.19 | 500 dollars | 500 | Pass | None |
| assets/courses/sustain/u6.en.json / Unit 6 | Quiz 6.6 | 4 × 10¹⁴ per kg | 4e+14 | Pass | None |
| assets/courses/sustain/u6.en.json / Unit 6 | Quiz 6.11 | 474 kg | 474 | Pass | None |
| assets/courses/sustain/u6.en.json / Unit 6 | Quiz 6.14 | 1.5 | 1.4938 | Pass | None |
| assets/courses/sustain/u6.en.json / Unit 6 | Quiz 6.20 | 1.23 kg of water | 1.23317 | Pass | None |
| assets/courses/sustain/u7.en.json / Unit 7 | Quiz 7.1 | 11,900 | 11900 | Pass | None |
| assets/courses/sustain/u7.en.json / Unit 7 | Quiz 7.2 | 900,000 | 900000 | Pass | None |
| assets/courses/sustain/u7.en.json / Unit 7 | Quiz 7.5 | 19 to 1 | 18.6667 | Pass | None |
| assets/courses/sustain/u7.en.json / Unit 7 | Quiz 7.9 | 2 hours | 2 | Pass | None |
| assets/courses/sustain/u7.en.json / Unit 7 | Quiz 7.10 | 20 kg | 20 | Pass | None |
| assets/courses/sustain/u7.en.json / Unit 7 | Quiz 7.12 | 0.30 | 0.3 | Pass | None |
| assets/courses/sustain/u7.en.json / Unit 7 | Quiz 7.13 | +20% | 20 | Pass | None |
| assets/courses/sustain/u7.en.json / Unit 7 | Quiz 7.16 | 400 A | 400 | Pass | None |
| assets/courses/sustain/u7.en.json / Unit 7 | Quiz 7.20 | 800 kW | 800 | Pass | None |
| assets/courses/sustain/u8.en.json / Unit 8 | Quiz 8.1 | About 2.8 times as much | 2.7907 | Pass | None |
| assets/courses/sustain/u8.en.json / Unit 8 | Quiz 8.3 | −253 °C | -253.15 | Pass | None |
| assets/courses/sustain/u8.en.json / Unit 8 | Quiz 8.5 | 8.9 kg | 8.93601 | Pass | None |
| assets/courses/sustain/u8.en.json / Unit 8 | Quiz 8.7 | 200 kg | 200 | Pass | None |
| assets/courses/sustain/u8.en.json / Unit 8 | Quiz 8.8 | 2.8 m³ | 2.82486 | Pass | None |
| assets/courses/sustain/u8.en.json / Unit 8 | Quiz 8.13 | 0.30 | 0.3 | Pass | None |
| assets/courses/sustain/u8.en.json / Unit 8 | Quiz 8.15 | 11,000 kWh | 11000 | Pass | None |
| assets/courses/sustain/u9.en.json / Unit 9 | Quiz 9.1 | 73 dB | 73.0103 | Pass | None |
| assets/courses/sustain/u9.en.json / Unit 9 | Quiz 9.2 | 70 dB | 70 | Pass | None |
| assets/courses/sustain/u9.en.json / Unit 9 | Quiz 9.3 | 6 dB | 6.0206 | Pass | None |
| assets/courses/sustain/u9.en.json / Unit 9 | Quiz 9.10 | 144 kg | 144 | Pass | None |
| assets/courses/sustain/u9.en.json / Unit 9 | Quiz 9.17 | 80 dB | 80.0432 | Pass | None |
| assets/courses/sustain/u9.en.json / Unit 9 | Quiz 9.18 | 316 kg | 316 | Pass | None |
| assets/courses/sustain/u10.en.json / Unit 10 | Quiz 10.2 | 1.48 times as large | 1.48024 | Pass | None |
| assets/courses/sustain/u10.en.json / Unit 10 | Quiz 10.3 | 60% | 60 | Pass | None |
| assets/courses/sustain/u10.en.json / Unit 10 | Quiz 10.9 | 23 years | 23.4498 | Pass | None |
| assets/courses/sustain/u10.en.json / Unit 10 | Quiz 10.16 | 0.84 | 0.84 | Pass | None |
| assets/courses/sustain/u10.en.json / Unit 10 | Quiz 10.18 | 110 Mt | 110 | Pass | None |
| assets/courses/sustain/u1.en.json / Unit 1 | Quiz 1.12 | = 37,920 | 37920 | Pass | None |
| assets/courses/sustain/u1.en.json / Unit 1 | Quiz 1.17 | = 1.17 | 1.17329 | Pass | None |
| assets/courses/sustain/u1.en.json / Unit 1 | Quiz 1.9 | = 9.75 | 9.7524 | Pass | None |
| assets/courses/sustain/u3.en.json / Unit 3 | Quiz 3.6 | 1 − 0.9048 | 0.904837 | Pass | None |
| assets/courses/sustain/u3.en.json / Unit 3 | Quiz 3.13 | = 0.106 | 0.1056 | Pass | None |
| assets/courses/sustain/u5.en.json / Unit 5 | Quiz 5.14 | = 122 | 122.449 | Pass | None |
| assets/courses/sustain/u6.en.json / Unit 6 | Quiz 6.14 | = 1.49 | 1.4938 | Pass | None |
| assets/courses/sustain/u7.en.json / Unit 7 | Quiz 7.1 | = 11,944 | 11944.4 | Pass | None |
| assets/courses/sustain/u7.en.json / Unit 7 | Quiz 7.5 | = 18.7 | 18.6667 | Pass | None |
| assets/courses/sustain/u8.en.json / Unit 8 | Quiz 8.2 | 8.5 | 8.496 | Pass | None |
| assets/courses/sustain/u8.en.json / Unit 8 | Quiz 8.5 | = 8.94 | 8.93601 | Pass | None |
| assets/courses/sustain/u8.en.json / Unit 8 | Quiz 8.8 | = 2.82 | 2.82486 | Pass | None |
| assets/courses/sustain/u9.en.json / Unit 9 | Quiz 9.1 | adds 3 | 3.0103 | Pass | None |
| assets/courses/sustain/u9.en.json / Unit 9 | Quiz 9.3 | = 6.02 | 6.0206 | Pass | None |
| assets/courses/sustain/u9.en.json / Unit 9 | Quiz 9.9 | factor of 10 | 10 | Pass | None |
| assets/courses/sustain/u9.en.json / Unit 9 | Quiz 9.17 | only 1 | 1 | Pass | None |
| assets/courses/sustain/u10.en.json / Unit 10 | Quiz 10.9 | = 23.4 | 23.4498 | Pass | None |
| assets/courses/sustain/u10.en.json / Unit 10 | Quiz 10.13 | = 1 | 1 | Pass | None |
| assets/courses/sustain/u1.en.json / Unit 1 | Flashcard 1.2 | (21.50 | 21.5 | Pass | None |
| assets/courses/sustain/u1.en.json / Unit 1 | Flashcard 1.4 | = 3.67 | 3.66667 | Pass | None |
| assets/courses/sustain/u1.en.json / Unit 1 | Flashcard 1.9 | 3.785 | 3.78541 | Pass | None |
| assets/courses/sustain/u1.en.json / Unit 1 | Flashcard 1.11 | 48,750 | 48750 | Pass | None |
| assets/courses/sustain/u1.en.json / Unit 1 | Flashcard 1.14 | 0.4536 | 0.453592 | Pass | None |
| assets/courses/sustain/u2.en.json / Unit 2 | Flashcard 2.13 | 270 | 270 | Pass | None |
| assets/courses/sustain/u2.en.json / Unit 2 | Flashcard 2.15 | = 1.05 | 1.05 | Pass | None |
| assets/courses/sustain/u3.en.json / Unit 3 | Flashcard 3.13 | About 14 | 14.1971 | Pass | None |
| assets/courses/sustain/u4.en.json / Unit 4 | Flashcard 4.16 | 0.868 | 0.867925 | Pass | None |
| assets/courses/sustain/u4.en.json / Unit 4 | Flashcard 4.17 | 0.730 | 0.730159 | Pass | None |
| assets/courses/sustain/u5.en.json / Unit 5 | Flashcard 5.15 | 25 | 25 | Pass | None |
| assets/courses/sustain/u6.en.json / Unit 6 | Flashcard 6.12 | About 1.23 | 1.23317 | Pass | None |
| assets/courses/sustain/u7.en.json / Unit 7 | Flashcard 7.2 | 3600 | 3600 | Pass | None |
| assets/courses/sustain/u7.en.json / Unit 7 | Flashcard 7.3 | or 11,944 | 11944.4 | Pass | None |
| assets/courses/sustain/u7.en.json / Unit 7 | Flashcard 7.4 | 0.9 | 0.9 | Pass | None |
| assets/courses/sustain/u8.en.json / Unit 8 | Flashcard 8.1 | MJ, 2.8 | 2.7907 | Pass | None |
| assets/courses/sustain/u8.en.json / Unit 8 | Flashcard 8.2 | About 8.5 | 8.496 | Pass | None |
| assets/courses/sustain/u8.en.json / Unit 8 | Flashcard 8.4 | About −253 | -253.15 | Pass | None |
| assets/courses/sustain/u8.en.json / Unit 8 | Flashcard 8.6 | 8.94 | 8.93601 | Pass | None |
| assets/courses/sustain/u8.en.json / Unit 8 | Flashcard 8.19 | in 25.3 | 25.306 | Pass | None |
| assets/courses/sustain/u9.en.json / Unit 9 | Flashcard 9.2 | +3 | 3.0103 | Pass | None |
| assets/courses/sustain/u9.en.json / Unit 9 | Flashcard 9.3 | +10 | 10 | Pass | None |
| assets/courses/sustain/u9.en.json / Unit 9 | Flashcard 9.4 | −6 | -6.0206 | Pass | None |
| assets/courses/sustain/u9.en.json / Unit 9 | Flashcard 9.13 | 83 | 83.0103 | Pass | None |
| assets/courses/sustain/u9.en.json / Unit 9 | Flashcard 9.14 | 86.2 | 86.1933 | Pass | None |
| assets/courses/sustain/u10.en.json / Unit 10 | Flashcard 10.15 | 2.03 | 2.03279 | Pass | None |
| assets/courses/sustain/u10.en.json / Unit 10 | Flashcard 10.16 | About 4.2 | 4.17145 | Pass | None |
| Sustainable_Aviation.html / Lab A | Data table, 6 cells | 1000, 9750; 5000, 48,750; 20,000, 195,000 | the same, cell by cell | Pass | None |
| Sustainable_Aviation.html / Lab B | Data table, 6 cells | 15, 0.135; 17, 0.120; 20, 0.103 | the same, cell by cell | Pass | None |
| Sustainable_Aviation.html / Lab C | Data table, 9 cells | 400, 0.730, 0.365; 350, 0.793, 0.397; 300, 0.868, 0.434 | the same, cell by cell | Pass | None |
| Sustainable_Aviation.html / Lab D | Data table, 9 cells | 10%, 5%, 487.5; 30%, 15%, 1462.5; 50%, 25%, 2437.5 | the same, cell by cell | Pass | None |
| Sustainable_Aviation.html / Lab E | Data table, 6 cells | 250, 330; 400, 529; 500, 661 | the same, cell by cell | Pass | None |
| Sustainable_Aviation.html / Lab F | Data table, 6 cells | Growth only, 2.03; + efficiency, 1.52; + SAF, 0.762 | the same, cell by cell | Pass | None |
| Sustainable_Aviation.html / second method | Example 3.1: the cruise flown in 10 m steps, share of weight burned | 0.120039 | 0.120039 | Pass | None |
| Sustainable_Aviation.html / second method | Example 4.1: useful power over the kinetic energy given to the air | 0.730159 | 0.730159 | Pass | None |
| Sustainable_Aviation.html / second method | Example 7.3: the battery emptied one second at a time, km | 330.388 | 330.39 | Pass | None |
| Sustainable_Aviation.html / second method | Example 7.4: hours in the air | 1.02 | 1.01972 | Pass | None |
| Sustainable_Aviation.html / second method | Example 1.4: CO₂ per gallon from 86% carbon and 0.804 kg/L, against EIA’s factor, kg | 9.75 | 9.59025 | Pass | None |
| Sustainable_Aviation.html / second method | Practice 1.2: CO₂ over carbon from the atomic masses | 3.66667 | 3.66406 | Pass | None |
| Sustainable_Aviation.html / second method | Example 9.1: two unrelated notes added point by point, dB above one | 3.0103 | 3.0103 | Pass | None |
| Sustainable_Aviation.html / second method | Example 9.5: the same sound power through spheres of 100 m and 800 m, dB | 18.0618 | 18.0618 | Pass | None |
| Sustainable_Aviation.html / second method | Practice 10.1: doubling time found by halving, years | 23.4498 | 23.4498 | Pass | None |
| Sustainable_Aviation.html / second method | Example 10.4: the growth rate that keeps emissions level, year by year, % | 4.17 | 4.17145 | Pass | None |
| Sustainable_Aviation.html / second method | Example 5.4: yearly growth from 24.5 million to 3 billion gallons in 7 steps, % | 98.7 | 98.7373 | Pass | None |
| Sustainable_Aviation.html / second method | Example 10.5 and Try it 10.4: area under the straight line, Mt | 12000 | 12000 | Pass | None |
| Sustainable_Aviation.html / second method | Try it 10.4: area under the late cut, Mt | 18000 | 18000 | Pass | None |
| Sustainable_Aviation.html / second method | Try it 8.3: the sphere sliced into 20,000 disks, m³ | 6.5 | 6.50451 | Pass | None |
| Sustainable_Aviation.html / second method | Example 5.1: fuel mixed gallon by gallon, share of CO₂ left | 0.75 | 0.75 | Pass | None |
