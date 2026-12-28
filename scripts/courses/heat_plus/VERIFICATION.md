# Heat Transfer (AERO 440), English: verification

First-principles check by Claude, Dec 28 2026, under SCIENTIFIC_VERIFICATION_AGREEMENT.md. Made with `python3 scripts/courses/heat_plus/checks.py --table`; the commit reviewed is the head of the pull request.

Result: 506 item-bound values, 239 printed steps, 84 formula slots, 53 lab cells, 2897 texts, 200 keys and 200 cards match the built page and banks; 18 second-route checks agree; 23 of 23 planted errors caught; 176 legacy checks pass

Not checked here: playing the ten films. Their IDs, titles and posters were confirmed by the film-posters workflow, run 52404791020. No lengths were read, so none is shown. Years were worked out from the ages in search results.

## 1. Corrections to inherited content

| Where | Was | Now | Why |
|---|---|---|---|
| Example 2.3 and Lab A | 64.97 W/m² in one, 64.96 W/m² in the other | 65.0 W/m² in both | The same quantity was printed two ways; it is 64.965 |
| Example 5.1, midterm item 5, Lab D | 5 × 0.5/1.5 × 10⁻⁵ | 5 × 0.5/(1.5 × 10⁻⁵) | Read as written, the old line multiplies by 10⁻⁵ |
| Example 8.2 | (240/5.670374419 × 10⁻⁸)^¼ | (240/(5.670374419 × 10⁻⁸))^(1/4) | Missing bracket |
| Unit 9 text | Parker Solar Probe passes about 3.8 million miles from the Sun | About 3.9 million miles (6.2 million km), at its closest | NASA's mission page (updated Mar 19 2026) says 3.9 |
| Unit 6 text | ENERGY STAR credited with explaining coils on both sides | ENERGY STAR credited only with moving heat; the two coils are stated as our own point | The page does not mention coils |
| Unit 8 text | Water vapor "lets most infrared escape between 8 and 14 µm" | "lets part of the infrared through" | NASA says the air is partly transparent there |
| Unit 10 text | Imbalance and CERES in one sentence | The figure is credited to NASA's article; CERES data since 1997 to NASA Langley | Each source says only its own part |
| Unit 10, Example 10.2 | "real units reach about a third of that" | "The COP of 3 in Example 10.1 is about a third of this limit" | The old line was a claim about real units with no source |
| Unit 2 concepts | Linear profile at steady state with no generation | Also needs a constant k | Missing condition |
| Unit 6 concepts | Dittus–Boelter for turbulent flow | Range added: Re above about 10,000 and Pr from 0.6 to 160, long smooth pipes | Missing condition |
| Unit 7 concepts | 0.59 correlation without a lower limit | About 10⁴ to 10⁹ | Missing condition |
| Unit 5 | "Turbulent flat plate"; correlations are "fits to experiments" | "Turbulent from the leading edge"; fits to theory and experiments, with film-temperature properties | The laminar formula comes from theory |
| Unit 8 concepts | α = ε for a gray surface | At each wavelength α = ε, so for a gray surface the totals match too | Kirchhoff's law is a statement about one wavelength |
| Unit 10 concepts | Every system in this course combines all three modes | Most real systems do | Several examples use one mode |
| NASA energy budget link | earthobservatory.nasa.gov/features/EnergyBalance | science.nasa.gov/earth/earth-observatory/climate-and-earths-energy-budget/ | NASA moved the article |

New worked examples (18) cover topics that the unit summaries name but no example worked. Plain-text formula lines are written out by hand (46).

## 2. Every checked value (530 rows)

| File / Section | Item Checked | Published Value | Recalculated Value | Status (Pass / Fail) | Fix Required |
|---|---|---|---|---|---|
| Heat_Transfer.html / Unit 1 | Example 1.1 | 1050 | 1050 | Pass | None |
| Heat_Transfer.html / Unit 1 | Example 1.2 | 893 | 893.084 | Pass | None |
| Heat_Transfer.html / Unit 1 | Example 1.3 | = 98.6 | 98.6 | Pass | None |
| Heat_Transfer.html / Unit 1 | Example 1.3 | 241.4 | 241.4 | Pass | None |
| Heat_Transfer.html / Unit 1 | Example 1.4 | = 300 | 300 | Pass | None |
| Heat_Transfer.html / Unit 1 | Example 1.4 | = 121.8 | 121.753 | Pass | None |
| Heat_Transfer.html / Unit 1 | Example 1.4 | = 421.8 | 421.753 | Pass | None |
| Heat_Transfer.html / Unit 1 | Example 1.4 | About 422 | 421.753 | Pass | None |
| Heat_Transfer.html / Unit 1 | Example 1.5 | = 12,540 | 12540 | Pass | None |
| Heat_Transfer.html / Unit 1 | Example 1.5 | About 12.5 | 12.54 | Pass | None |
| Heat_Transfer.html / Unit 2 | Example 2.1 | = 0.125 | 0.125 | Pass | None |
| Heat_Transfer.html / Unit 2 | Example 2.1 | + 2.5 | 2.5 | Pass | None |
| Heat_Transfer.html / Unit 2 | Example 2.1 | + 0.1429 | 0.142857 | Pass | None |
| Heat_Transfer.html / Unit 2 | Example 2.1 | + 0.04 | 0.04 | Pass | None |
| Heat_Transfer.html / Unit 2 | Example 2.1 | 2.808 | 2.80786 | Pass | None |
| Heat_Transfer.html / Unit 2 | Example 2.2 | = 7.12 | 7.12287 | Pass | None |
| Heat_Transfer.html / Unit 2 | Example 2.2 | 712 | 712.287 | Pass | None |
| Heat_Transfer.html / Unit 2 | Example 2.3 | = 0.3079 | 0.307857 | Pass | None |
| Heat_Transfer.html / Unit 2 | Example 2.3 | = 65.0 | 64.9652 | Pass | None |
| Heat_Transfer.html / Unit 2 | Example 2.3 | About 9.1 | 9.12065 | Pass | None |
| Heat_Transfer.html / Unit 2 | Example 2.3 | by 89.0 | 89.0359 | Pass | None |
| Heat_Transfer.html / Unit 2 | Example 2.4 | = 5.0 × 10⁻⁵ | 5e-05 | Pass | None |
| Heat_Transfer.html / Unit 2 | Example 2.4 | = 1.0 × 10⁵ | 100000 | Pass | None |
| Heat_Transfer.html / Unit 2 | Example 2.4 | = 2.0 × 10⁵ | 200000 | Pass | None |
| Heat_Transfer.html / Unit 2 | Example 2.4 | 100 | 100 | Pass | None |
| Heat_Transfer.html / Unit 2 | Example 2.4 | of 200 | 200 | Pass | None |
| Heat_Transfer.html / Unit 2 | Example 2.5 | = 1.8 | 1.8 | Pass | None |
| Heat_Transfer.html / Unit 2 | Example 2.5 | = 3.4 | 3.4 | Pass | None |
| Heat_Transfer.html / Unit 2 | Example 2.5 | = 5.2 | 5.2 | Pass | None |
| Heat_Transfer.html / Unit 2 | Example 2.5 | = 4.0 | 4 | Pass | None |
| Heat_Transfer.html / Unit 2 | Example 2.5 | 5.2 | 5.2 | Pass | None |
| Heat_Transfer.html / Unit 2 | Example 2.5 | or 30 | 30 | Pass | None |
| Heat_Transfer.html / Unit 3 | Example 3.1 | = 2.758 | 2.75795 | Pass | None |
| Heat_Transfer.html / Unit 3 | Example 3.1 | 36.3 | 36.2589 | Pass | None |
| Heat_Transfer.html / Unit 3 | Example 3.2 | = 14.14 | 14.1421 | Pass | None |
| Heat_Transfer.html / Unit 3 | Example 3.2 | = 0.2828 | 0.282843 | Pass | None |
| Heat_Transfer.html / Unit 3 | Example 3.2 | 0.974 | 0.97416 | Pass | None |
| Heat_Transfer.html / Unit 3 | Example 3.3 | = 3.142 × 10⁻⁴ | 0.000314159 | Pass | None |
| Heat_Transfer.html / Unit 3 | Example 3.3 | 0.765 | 0.765103 | Pass | None |
| Heat_Transfer.html / Unit 3 | Example 3.4 | = 0.663 | 0.663146 | Pass | None |
| Heat_Transfer.html / Unit 3 | Example 3.4 | = 151 | 150.796 | Pass | None |
| Heat_Transfer.html / Unit 3 | Example 3.4 | About 151 | 150.796 | Pass | None |
| Heat_Transfer.html / Unit 3 | Example 3.5 | = 0.020 | 0.02 | Pass | None |
| Heat_Transfer.html / Unit 3 | Example 3.5 | = 7.96 | 7.95775 | Pass | None |
| Heat_Transfer.html / Unit 3 | Example 3.5 | = 2.63 | 2.62811 | Pass | None |
| Heat_Transfer.html / Unit 3 | Example 3.5 | about 3 | 3.02793 | Pass | None |
| Heat_Transfer.html / Unit 3 | Example 3.6 | = 0.0153 | 0.0153021 | Pass | None |
| Heat_Transfer.html / Unit 3 | Example 3.6 | = 0.306 | 0.306041 | Pass | None |
| Heat_Transfer.html / Unit 3 | Example 3.6 | = 32.7 | 32.6753 | Pass | None |
| Heat_Transfer.html / Unit 3 | Example 3.6 | About 33 | 32.6753 | Pass | None |
| Heat_Transfer.html / Unit 4 | Example 4.1 | = 1.667 × 10⁻³ | 0.00166667 | Pass | None |
| Heat_Transfer.html / Unit 4 | Example 4.1 | 3.52 × 10⁻⁴ | 0.000351617 | Pass | None |
| Heat_Transfer.html / Unit 4 | Example 4.2 | 81 | 81 | Pass | None |
| Heat_Transfer.html / Unit 4 | Example 4.3 | = 280 | 280 | Pass | None |
| Heat_Transfer.html / Unit 4 | Example 4.3 | = 30 | 30 | Pass | None |
| Heat_Transfer.html / Unit 4 | Example 4.3 | × 2.234 | 2.23359 | Pass | None |
| Heat_Transfer.html / Unit 4 | Example 4.3 | 181 | 180.921 | Pass | None |
| Heat_Transfer.html / Unit 4 | Example 4.4 | = 1.0 | 1 | Pass | None |
| Heat_Transfer.html / Unit 4 | Example 4.4 | = 0.504 | 0.504 | Pass | None |
| Heat_Transfer.html / Unit 4 | Example 4.4 | = 0.8603 | 0.860334 | Pass | None |
| Heat_Transfer.html / Unit 4 | Example 4.4 | = 1.1191 | 1.11913 | Pass | None |
| Heat_Transfer.html / Unit 4 | Example 4.4 | = 0.771 | 0.770671 | Pass | None |
| Heat_Transfer.html / Unit 4 | Example 4.4 | = 50.8 | 50.8268 | Pass | None |
| Heat_Transfer.html / Unit 4 | Example 4.4 | About 51 | 50.8268 | Pass | None |
| Heat_Transfer.html / Unit 5 | Example 5.1 | 166,667 | 166667 | Pass | None |
| Heat_Transfer.html / Unit 5 | Example 5.2 | × 408.2 | 408.248 | Pass | None |
| Heat_Transfer.html / Unit 5 | Example 5.2 | × 0.892 | 0.892112 | Pass | None |
| Heat_Transfer.html / Unit 5 | Example 5.2 | = 241.8 | 241.831 | Pass | None |
| Heat_Transfer.html / Unit 5 | Example 5.2 | 12.6 | 12.5752 | Pass | None |
| Heat_Transfer.html / Unit 5 | Example 5.3 | = 12.58 | 12.5752 | Pass | None |
| Heat_Transfer.html / Unit 5 | Example 5.3 | 189 | 188.628 | Pass | None |
| Heat_Transfer.html / Unit 5 | Example 5.4 | = 2.0 × 10⁶ | 2e+06 | Pass | None |
| Heat_Transfer.html / Unit 5 | Example 5.4 | = 3626 | 3626.15 | Pass | None |
| Heat_Transfer.html / Unit 5 | Example 5.4 | = 31.4 | 31.4266 | Pass | None |
| Heat_Transfer.html / Unit 5 | Example 5.4 | 31.4 | 31.4266 | Pass | None |
| Heat_Transfer.html / Unit 5 | Example 5.5 | = 3000 | 3000 | Pass | None |
| Heat_Transfer.html / Unit 5 | Example 5.5 | = 25.4 | 25.4202 | Pass | None |
| Heat_Transfer.html / Unit 5 | Example 5.5 | = 33.0 | 33.0462 | Pass | None |
| Heat_Transfer.html / Unit 5 | Example 5.5 | 33 | 33.0462 | Pass | None |
| Heat_Transfer.html / Unit 6 | Example 6.1 | = 138.2 | 138.226 | Pass | None |
| Heat_Transfer.html / Unit 6 | Example 6.1 | About 4150 | 4150 | Pass | None |
| Heat_Transfer.html / Unit 6 | Example 6.2 | = 50 | 50 | Pass | None |
| Heat_Transfer.html / Unit 6 | Example 6.2 | = 30 | 30 | Pass | None |
| Heat_Transfer.html / Unit 6 | Example 6.2 | 39.15 | 39.1523 | Pass | None |
| Heat_Transfer.html / Unit 6 | Example 6.3 | 39.2 | 39.1523 | Pass | None |
| Heat_Transfer.html / Unit 6 | Example 6.4 | = 978.8 | 978.75 | Pass | None |
| Heat_Transfer.html / Unit 6 | Example 6.4 | = 1957.5 | 1957.5 | Pass | None |
| Heat_Transfer.html / Unit 6 | Example 6.4 | = 0.50 | 0.5 | Pass | None |
| Heat_Transfer.html / Unit 6 | Example 6.4 | = 1.022 | 1.02165 | Pass | None |
| Heat_Transfer.html / Unit 6 | Example 6.4 | = 0.571 | 0.571429 | Pass | None |
| Heat_Transfer.html / Unit 6 | Example 6.4 | = 39,123 | 39122.6 | Pass | None |
| Heat_Transfer.html / Unit 6 | Example 6.4 | 39.1 | 39.1226 | Pass | None |
| Heat_Transfer.html / Unit 6 | Example 6.5 | = 782 | 782.257 | Pass | None |
| Heat_Transfer.html / Unit 6 | Example 6.5 | = 1313 | 1312.52 | Pass | None |
| Heat_Transfer.html / Unit 6 | Example 6.5 | = 38.0 | 37.9595 | Pass | None |
| Heat_Transfer.html / Unit 6 | Example 6.5 | 38 | 37.9595 | Pass | None |
| Heat_Transfer.html / Unit 7 | Example 7.1 | 7.52 × 10⁷ | 7.52215e+07 | Pass | None |
| Heat_Transfer.html / Unit 7 | Example 7.2 | = 54.9 | 54.9462 | Pass | None |
| Heat_Transfer.html / Unit 7 | Example 7.2 | 4.76 | 4.762 | Pass | None |
| Heat_Transfer.html / Unit 7 | Example 7.3 | 42.9 | 42.858 | Pass | None |
| Heat_Transfer.html / Unit 7 | Example 7.4 | = 143 | 142.86 | Pass | None |
| Heat_Transfer.html / Unit 7 | Example 7.4 | = 166 | 165.761 | Pass | None |
| Heat_Transfer.html / Unit 7 | Example 7.5 | = 50,000 | 50000 | Pass | None |
| Heat_Transfer.html / Unit 7 | Example 7.5 | = 6.65 × 10⁻⁴ | 0.000664599 | Pass | None |
| Heat_Transfer.html / Unit 7 | Example 7.5 | = 2.39 | 2.39256 | Pass | None |
| Heat_Transfer.html / Unit 7 | Example 7.5 | 50 | 50 | Pass | None |
| Heat_Transfer.html / Unit 7 | Example 7.5 | about 2.4 | 2.39256 | Pass | None |
| Heat_Transfer.html / Unit 7 | Example 7.6 | = 553. | 553.007 | Pass | None |
| Heat_Transfer.html / Unit 7 | Example 7.6 | = 4.85 | 4.84934 | Pass | None |
| Heat_Transfer.html / Unit 7 | Example 7.6 | = 1.11 × 10⁶ | 1.10876e+06 | Pass | None |
| Heat_Transfer.html / Unit 7 | Example 7.6 | About 1.1 | 1.10876 | Pass | None |
| Heat_Transfer.html / Unit 8 | Example 8.1 | 0.500 | 0.499655 | Pass | None |
| Heat_Transfer.html / Unit 8 | Example 8.2 | 255.1 | 255.064 | Pass | None |
| Heat_Transfer.html / Unit 8 | Example 8.2 | about −18 | -18.0856 | Pass | None |
| Heat_Transfer.html / Unit 8 | Example 8.3 | 390 | 390.105 | Pass | None |
| Heat_Transfer.html / Unit 8 | Example 8.4 | = 200 | 200 | Pass | None |
| Heat_Transfer.html / Unit 8 | Example 8.4 | = 720 | 720 | Pass | None |
| Heat_Transfer.html / Unit 8 | Example 8.4 | or 720 | 720 | Pass | None |
| Heat_Transfer.html / Unit 8 | Example 8.5 | = 9.66 | 9.66 | Pass | None |
| Heat_Transfer.html / Unit 8 | Example 8.5 | = 4.965 | 4.9648 | Pass | None |
| Heat_Transfer.html / Unit 8 | Example 8.5 | = 31.3 | 31.2661 | Pass | None |
| Heat_Transfer.html / Unit 8 | Example 8.5 | 31.3 | 31.2661 | Pass | None |
| Heat_Transfer.html / Unit 8 | Example 8.5 | = 459 | 459.3 | Pass | None |
| Heat_Transfer.html / Unit 9 | Example 9.1 | = 1.5 | 1.5 | Pass | None |
| Heat_Transfer.html / Unit 9 | Example 9.1 | 662 | 661.544 | Pass | None |
| Heat_Transfer.html / Unit 9 | Example 9.2 | = 40.5 | 40.5 | Pass | None |
| Heat_Transfer.html / Unit 9 | Example 9.2 | 24.5 | 24.5016 | Pass | None |
| Heat_Transfer.html / Unit 9 | Example 9.2 | m², 27 | 27 | Pass | None |
| Heat_Transfer.html / Unit 9 | Example 9.3 | 0.25 | 0.25 | Pass | None |
| Heat_Transfer.html / Unit 9 | Example 9.4 | = 0.25 | 0.25 | Pass | None |
| Heat_Transfer.html / Unit 9 | Example 9.4 | = 1.0 | 1 | Pass | None |
| Heat_Transfer.html / Unit 9 | Example 9.4 | = 441 | 441.029 | Pass | None |
| Heat_Transfer.html / Unit 9 | Example 9.4 | 441 | 441.029 | Pass | None |
| Heat_Transfer.html / Unit 9 | Example 9.4 | to 794 | 793.852 | Pass | None |
| Heat_Transfer.html / Unit 9 | Example 9.5 | = 39 | 39 | Pass | None |
| Heat_Transfer.html / Unit 9 | Example 9.5 | = 2.31 | 2.31309 | Pass | None |
| Heat_Transfer.html / Unit 9 | Example 9.5 | 2.3 | 2.31309 | Pass | None |
| Heat_Transfer.html / Unit 9 | Example 9.5 | against 992 | 992.316 | Pass | None |
| Heat_Transfer.html / Unit 10 | Example 10.1 | 3 | 3 | Pass | None |
| Heat_Transfer.html / Unit 10 | Example 10.2 | 8.8 | 8.8 | Pass | None |
| Heat_Transfer.html / Unit 10 | Example 10.3 | About 4.1 × 10¹⁴ | 4.08e+14 | Pass | None |
| Heat_Transfer.html / Unit 10 | Example 10.4 | = 153.4 | 153.4 | Pass | None |
| Heat_Transfer.html / Unit 10 | Example 10.4 | = 3068 | 3068 | Pass | None |
| Heat_Transfer.html / Unit 10 | Example 10.4 | = 1023 | 1022.67 | Pass | None |
| Heat_Transfer.html / Unit 10 | Example 10.4 | About 3.1 | 3.068 | Pass | None |
| Heat_Transfer.html / Unit 10 | Example 10.4 | from 1.0 | 1.02267 | Pass | None |
| Heat_Transfer.html / Unit 1 | Practice 1.1 | 30 | 30 | Pass | None |
| Heat_Transfer.html / Unit 1 | Practice 1.2 | 2000 | 2000 | Pass | None |
| Heat_Transfer.html / Unit 1 | Practice 1.4 | = 340 | 340 | Pass | None |
| Heat_Transfer.html / Unit 2 | Practice 2.1 | = 5.308 | 5.30786 | Pass | None |
| Heat_Transfer.html / Unit 2 | Practice 2.1 | = 3.77 | 3.768 | Pass | None |
| Heat_Transfer.html / Unit 2 | Practice 2.2 | insulation, 2.5 | 2.5 | Pass | None |
| Heat_Transfer.html / Unit 2 | Practice 2.2 | of 2.808 | 2.80786 | Pass | None |
| Heat_Transfer.html / Unit 3 | Practice 3.1 | 5 | 5 | Pass | None |
| Heat_Transfer.html / Unit 3 | Practice 3.2 | = 0.566 | 0.565685 | Pass | None |
| Heat_Transfer.html / Unit 3 | Practice 3.2 | = 0.905 | 0.905421 | Pass | None |
| Heat_Transfer.html / Unit 4 | Practice 4.1 | = 0.368 | 0.367879 | Pass | None |
| Heat_Transfer.html / Unit 4 | Practice 4.2 | = 56.1 | 56.1449 | Pass | None |
| Heat_Transfer.html / Unit 4 | Practice 4.4 | to 40.5 | 40.5 | Pass | None |
| Heat_Transfer.html / Unit 5 | Practice 5.1 | = 333,333 | 333333 | Pass | None |
| Heat_Transfer.html / Unit 5 | Practice 5.1 | = 17.8 | 17.784 | Pass | None |
| Heat_Transfer.html / Unit 5 | Practice 5.2 | 33,333 | 33333.3 | Pass | None |
| Heat_Transfer.html / Unit 6 | Practice 6.1 | = 0.865 | 0.864665 | Pass | None |
| Heat_Transfer.html / Unit 6 | Practice 6.2 | 3.66 | 3.66 | Pass | None |
| Heat_Transfer.html / Unit 6 | Practice 6.4 | 55.0 | 55.0289 | Pass | None |
| Heat_Transfer.html / Unit 7 | Practice 7.1 | about 2.64 | 2.64074 | Pass | None |
| Heat_Transfer.html / Unit 7 | Practice 7.4 | = 3.33 × 10⁻³ | 0.00333333 | Pass | None |
| Heat_Transfer.html / Unit 8 | Practice 8.1 | 10.06 | 10.0625 | Pass | None |
| Heat_Transfer.html / Unit 8 | Practice 8.2 | = 16 | 16 | Pass | None |
| Heat_Transfer.html / Unit 8 | Practice 8.3 | 0.966 | 0.966 | Pass | None |
| Heat_Transfer.html / Unit 8 | Practice 8.4 | 0.8 | 0.8 | Pass | None |
| Heat_Transfer.html / Unit 9 | Practice 9.1 | = 4.20 × 10⁵ | 420441 | Pass | None |
| Heat_Transfer.html / Unit 9 | Practice 9.2 | about 39 | 39 | Pass | None |
| Heat_Transfer.html / Unit 9 | Practice 9.3 | 1. | 1 | Pass | None |
| Heat_Transfer.html / Unit 10 | Practice 10.1 | About $950 | 950 | Pass | None |
| Heat_Transfer.html / Unit 10 | Practice 10.2 | 6.84 | 6.84444 | Pass | None |
| Heat_Transfer.html / Unit 1 | Try it 1.1 | = 2 | 2 | Pass | None |
| Heat_Transfer.html / Unit 1 | Try it 1.1 | = 750 | 750 | Pass | None |
| Heat_Transfer.html / Unit 1 | Try it 1.1 | 750 | 750 | Pass | None |
| Heat_Transfer.html / Unit 1 | Try it 1.2 | = 68 | 68 | Pass | None |
| Heat_Transfer.html / Unit 1 | Try it 1.2 | = 97 | 96.9651 | Pass | None |
| Heat_Transfer.html / Unit 1 | Try it 1.2 | 68 | 68 | Pass | None |
| Heat_Transfer.html / Unit 1 | Try it 1.2 | about 97 | 96.9651 | Pass | None |
| Heat_Transfer.html / Unit 1 | Try it 1.3 | = 20 | 20 | Pass | None |
| Heat_Transfer.html / Unit 1 | Try it 1.3 | = 45 | 45 | Pass | None |
| Heat_Transfer.html / Unit 1 | Try it 1.3 | 45 | 45 | Pass | None |
| Heat_Transfer.html / Unit 1 | Try it 1.4 | = 600 | 600 | Pass | None |
| Heat_Transfer.html / Unit 1 | Try it 1.4 | = 0.0012 | 0.0012 | Pass | None |
| Heat_Transfer.html / Unit 1 | Try it 1.4 | = 4.32 | 4.32 | Pass | None |
| Heat_Transfer.html / Unit 1 | Try it 1.4 | About 4.3 | 4.32 | Pass | None |
| Heat_Transfer.html / Unit 2 | Try it 2.1 | = 2.4 | 2.4 | Pass | None |
| Heat_Transfer.html / Unit 2 | Try it 2.1 | = 2.65 | 2.65 | Pass | None |
| Heat_Transfer.html / Unit 2 | Try it 2.1 | = 40 | 40 | Pass | None |
| Heat_Transfer.html / Unit 2 | Try it 2.1 | = 15.1 | 15.0943 | Pass | None |
| Heat_Transfer.html / Unit 2 | Try it 2.1 | 15.1 | 15.0943 | Pass | None |
| Heat_Transfer.html / Unit 2 | Try it 2.2 | = 0.008 | 0.008 | Pass | None |
| Heat_Transfer.html / Unit 2 | Try it 2.2 | = 0.333 | 0.333 | Pass | None |
| Heat_Transfer.html / Unit 2 | Try it 2.2 | = 3.00 | 3.003 | Pass | None |
| Heat_Transfer.html / Unit 2 | Try it 2.2 | About 3.0 | 3.003 | Pass | None |
| Heat_Transfer.html / Unit 2 | Try it 2.3 | = 4.0 | 4 | Pass | None |
| Heat_Transfer.html / Unit 2 | Try it 2.3 | = 3.692 | 3.692 | Pass | None |
| Heat_Transfer.html / Unit 2 | Try it 2.3 | = 0.148 | 0.14768 | Pass | None |
| Heat_Transfer.html / Unit 2 | Try it 2.3 | About 0.15 | 0.14768 | Pass | None |
| Heat_Transfer.html / Unit 2 | Try it 2.3 | or 15 | 15 | Pass | None |
| Heat_Transfer.html / Unit 2 | Try it 2.4 | = 19.1 | 19.1096 | Pass | None |
| Heat_Transfer.html / Unit 2 | Try it 2.4 | = 11.9 | 11.8794 | Pass | None |
| Heat_Transfer.html / Unit 2 | Try it 2.4 | 19.1 | 19.1096 | Pass | None |
| Heat_Transfer.html / Unit 2 | Try it 2.4 | against 11.9 | 11.8794 | Pass | None |
| Heat_Transfer.html / Unit 3 | Try it 3.1 | = 70 | 70 | Pass | None |
| Heat_Transfer.html / Unit 3 | Try it 3.1 | = 3.00 | 2.9967 | Pass | None |
| Heat_Transfer.html / Unit 3 | Try it 3.1 | = 46.7 | 46.6667 | Pass | None |
| Heat_Transfer.html / Unit 3 | Try it 3.1 | About 47 | 46.718 | Pass | None |
| Heat_Transfer.html / Unit 3 | Try it 3.2 | = 0.0125 | 0.0125 | Pass | None |
| Heat_Transfer.html / Unit 3 | Try it 3.2 | or 12.5 | 12.5 | Pass | None |
| Heat_Transfer.html / Unit 3 | Try it 3.2 | is 12.5 | 12.5 | Pass | None |
| Heat_Transfer.html / Unit 3 | Try it 3.3 | = 14.14 | 14.1421 | Pass | None |
| Heat_Transfer.html / Unit 3 | Try it 3.3 | = 0.424 | 0.424264 | Pass | None |
| Heat_Transfer.html / Unit 3 | Try it 3.3 | = 0.944 | 0.944027 | Pass | None |
| Heat_Transfer.html / Unit 3 | Try it 3.3 | About 94 | 94.4027 | Pass | None |
| Heat_Transfer.html / Unit 3 | Try it 3.4 | = 51.6 | 51.6398 | Pass | None |
| Heat_Transfer.html / Unit 3 | Try it 3.4 | = 1.55 | 1.54919 | Pass | None |
| Heat_Transfer.html / Unit 3 | Try it 3.4 | = 0.590 | 0.58976 | Pass | None |
| Heat_Transfer.html / Unit 3 | Try it 3.4 | About 59 | 58.976 | Pass | None |
| Heat_Transfer.html / Unit 4 | Try it 4.1 | = 1.667 × 10⁻⁴ | 0.000166667 | Pass | None |
| Heat_Transfer.html / Unit 4 | Try it 4.1 | = 0.00133 | 0.00133333 | Pass | None |
| Heat_Transfer.html / Unit 4 | Try it 4.1 | = 2.27 | 2.26667 | Pass | None |
| Heat_Transfer.html / Unit 4 | Try it 4.1 | Bi = 0.0013 | 0.00133333 | Pass | None |
| Heat_Transfer.html / Unit 4 | Try it 4.1 | τ = 2.3 | 2.26667 | Pass | None |
| Heat_Transfer.html / Unit 4 | Try it 4.2 | = 4.605 | 4.60517 | Pass | None |
| Heat_Transfer.html / Unit 4 | Try it 4.2 | = 10.5 | 10.4534 | Pass | None |
| Heat_Transfer.html / Unit 4 | Try it 4.2 | About 10.5 | 10.4537 | Pass | None |
| Heat_Transfer.html / Unit 4 | Try it 4.3 | = 0.006667 | 0.00666667 | Pass | None |
| Heat_Transfer.html / Unit 4 | Try it 4.3 | = 0.0089 | 0.00888889 | Pass | None |
| Heat_Transfer.html / Unit 4 | Try it 4.3 | = 407 | 407.333 | Pass | None |
| Heat_Transfer.html / Unit 4 | Try it 4.3 | = 1002 | 1001.55 | Pass | None |
| Heat_Transfer.html / Unit 4 | Try it 4.3 | or 17 | 16.7062 | Pass | None |
| Heat_Transfer.html / Unit 4 | Try it 4.4 | = 0.040 | 0.04 | Pass | None |
| Heat_Transfer.html / Unit 4 | Try it 4.4 | = 1.6 | 1.6 | Pass | None |
| Heat_Transfer.html / Unit 4 | Try it 4.4 | Bi = 1.6 | 1.6 | Pass | None |
| Heat_Transfer.html / Unit 5 | Try it 5.1 | = 80,000 | 80000 | Pass | None |
| Heat_Transfer.html / Unit 5 | Try it 5.1 | = 167.5 | 167.545 | Pass | None |
| Heat_Transfer.html / Unit 5 | Try it 5.1 | = 10.9 | 10.8905 | Pass | None |
| Heat_Transfer.html / Unit 5 | Try it 5.1 | = 109 | 108.905 | Pass | None |
| Heat_Transfer.html / Unit 5 | Try it 5.1 | About 109 | 108.905 | Pass | None |
| Heat_Transfer.html / Unit 5 | Try it 5.2 | = 0.375 | 0.375 | Pass | None |
| Heat_Transfer.html / Unit 5 | Try it 5.2 | About 0.38 | 0.375 | Pass | None |
| Heat_Transfer.html / Unit 5 | Try it 5.3 | = 250,000 | 250000 | Pass | None |
| Heat_Transfer.html / Unit 5 | Try it 5.3 | = 635 | 635.093 | Pass | None |
| Heat_Transfer.html / Unit 5 | Try it 5.3 | = 762 | 762.112 | Pass | None |
| Heat_Transfer.html / Unit 5 | Try it 5.3 | = 60 | 60.4762 | Pass | None |
| Heat_Transfer.html / Unit 5 | Try it 5.3 | About 760 | 760 | Pass | None |
| Heat_Transfer.html / Unit 5 | Try it 5.4 | = 10,667 | 10666.7 | Pass | None |
| Heat_Transfer.html / Unit 5 | Try it 5.4 | = 53.1 | 53.1249 | Pass | None |
| Heat_Transfer.html / Unit 5 | Try it 5.4 | = 17.3 | 17.2656 | Pass | None |
| Heat_Transfer.html / Unit 5 | Try it 5.4 | About 17 | 17.2656 | Pass | None |
| Heat_Transfer.html / Unit 6 | Try it 6.1 | = 51.2 | 51.24 | Pass | None |
| Heat_Transfer.html / Unit 6 | Try it 6.1 | About 51 | 51.24 | Pass | None |
| Heat_Transfer.html / Unit 6 | Try it 6.2 | = 65 | 65 | Pass | None |
| Heat_Transfer.html / Unit 6 | Try it 6.2 | = 40 | 40 | Pass | None |
| Heat_Transfer.html / Unit 6 | Try it 6.2 | = 51.5 | 51.4925 | Pass | None |
| Heat_Transfer.html / Unit 6 | Try it 6.2 | = 3.24 | 3.23672 | Pass | None |
| Heat_Transfer.html / Unit 6 | Try it 6.2 | About 3.2 | 3.23672 | Pass | None |
| Heat_Transfer.html / Unit 6 | Try it 6.3 | = 90 | 90 | Pass | None |
| Heat_Transfer.html / Unit 6 | Try it 6.3 | = 15 | 15 | Pass | None |
| Heat_Transfer.html / Unit 6 | Try it 6.3 | = 41.9 | 41.8583 | Pass | None |
| Heat_Transfer.html / Unit 6 | Try it 6.3 | = 1.23 | 1.23016 | Pass | None |
| Heat_Transfer.html / Unit 6 | Try it 6.3 | to 41.9 | 41.8583 | Pass | None |
| Heat_Transfer.html / Unit 6 | Try it 6.3 | about 23 | 23.0162 | Pass | None |
| Heat_Transfer.html / Unit 6 | Try it 6.4 | = 3344 | 3344 | Pass | None |
| Heat_Transfer.html / Unit 6 | Try it 6.4 | = 1.495 | 1.49522 | Pass | None |
| Heat_Transfer.html / Unit 6 | Try it 6.4 | = 0.776 | 0.7758 | Pass | None |
| Heat_Transfer.html / Unit 6 | Try it 6.4 | = 81.0 | 80.96 | Pass | None |
| Heat_Transfer.html / Unit 6 | Try it 6.4 | = 220,704 | 220704 | Pass | None |
| Heat_Transfer.html / Unit 6 | Try it 6.4 | About 81 | 80.943 | Pass | None |
| Heat_Transfer.html / Unit 6 | Try it 6.4 | and 221 | 220.704 | Pass | None |
| Heat_Transfer.html / Unit 7 | Try it 7.1 | = 5.37 × 10⁸ | 5.36667e+08 | Pass | None |
| Heat_Transfer.html / Unit 7 | Try it 7.1 | = 89.8 | 89.8004 | Pass | None |
| Heat_Transfer.html / Unit 7 | Try it 7.1 | = 4.04 | 4.04102 | Pass | None |
| Heat_Transfer.html / Unit 7 | Try it 7.1 | Ra = 5.4 × 10⁸ | 5.36667e+08 | Pass | None |
| Heat_Transfer.html / Unit 7 | Try it 7.1 | about 4.0 | 4.04102 | Pass | None |
| Heat_Transfer.html / Unit 7 | Try it 7.2 | = 1.2 | 1.2 | Pass | None |
| Heat_Transfer.html / Unit 7 | Try it 7.2 | = 145 | 145.477 | Pass | None |
| Heat_Transfer.html / Unit 7 | Try it 7.2 | About 145 | 145.477 | Pass | None |
| Heat_Transfer.html / Unit 7 | Try it 7.3 | = 2.708 × 10⁶ | 2.7084e+06 | Pass | None |
| Heat_Transfer.html / Unit 7 | Try it 7.3 | = 1354 | 1354 | Pass | None |
| Heat_Transfer.html / Unit 7 | Try it 7.3 | About 1350 | 1350 | Pass | None |
| Heat_Transfer.html / Unit 7 | Try it 7.3 | or 23 | 22.57 | Pass | None |
| Heat_Transfer.html / Unit 7 | Try it 7.4 | = 340 | 340.278 | Pass | None |
| Heat_Transfer.html / Unit 7 | Try it 7.4 | About 340 | 340.278 | Pass | None |
| Heat_Transfer.html / Unit 8 | Try it 8.1 | = 2.90 | 2.898 | Pass | None |
| Heat_Transfer.html / Unit 8 | Try it 8.1 | at 2.90 | 2.898 | Pass | None |
| Heat_Transfer.html / Unit 8 | Try it 8.2 | = 6.147 × 10¹³ | 6.14656e+13 | Pass | None |
| Heat_Transfer.html / Unit 8 | Try it 8.2 | = 4.92 × 10⁻⁵ | 4.91858e-05 | Pass | None |
| Heat_Transfer.html / Unit 8 | Try it 8.2 | About 4.9 × 10⁻⁵ | 4.91858e-05 | Pass | None |
| Heat_Transfer.html / Unit 8 | Try it 8.2 | or 49 | 49.1858 | Pass | None |
| Heat_Transfer.html / Unit 8 | Try it 8.3 | = 109.9 | 109.875 | Pass | None |
| Heat_Transfer.html / Unit 8 | Try it 8.3 | = 210 | 209.808 | Pass | None |
| Heat_Transfer.html / Unit 8 | Try it 8.3 | About 210 | 209.808 | Pass | None |
| Heat_Transfer.html / Unit 8 | Try it 8.3 | or −63 | -63.3421 | Pass | None |
| Heat_Transfer.html / Unit 8 | Try it 8.4 | = 84.1 | 84.1194 | Pass | None |
| Heat_Transfer.html / Unit 8 | Try it 8.4 | About 84 | 84.1194 | Pass | None |
| Heat_Transfer.html / Unit 9 | Try it 9.1 | = 0.50 | 0.5 | Pass | None |
| Heat_Transfer.html / Unit 9 | Try it 9.1 | F₂₂ = 0.50 | 0.5 | Pass | None |
| Heat_Transfer.html / Unit 9 | Try it 9.2 | = 65.7 | 65.6667 | Pass | None |
| Heat_Transfer.html / Unit 9 | Try it 9.2 | = 594 | 593.549 | Pass | None |
| Heat_Transfer.html / Unit 9 | Try it 9.2 | = 9.04 | 9.03881 | Pass | None |
| Heat_Transfer.html / Unit 9 | Try it 9.2 | About 9.0 | 9.03881 | Pass | None |
| Heat_Transfer.html / Unit 9 | Try it 9.2 | m², 66 | 65.6667 | Pass | None |
| Heat_Transfer.html / Unit 9 | Try it 9.2 | the 594 | 593.549 | Pass | None |
| Heat_Transfer.html / Unit 9 | Try it 9.3 | = 1.222 | 1.22222 | Pass | None |
| Heat_Transfer.html / Unit 9 | Try it 9.3 | = 10.11 | 10.1111 | Pass | None |
| Heat_Transfer.html / Unit 9 | Try it 9.3 | = 20.22 | 20.22 | Pass | None |
| Heat_Transfer.html / Unit 9 | Try it 9.3 | = 16.5 | 16.5455 | Pass | None |
| Heat_Transfer.html / Unit 9 | Try it 9.3 | About 16.5 | 16.5455 | Pass | None |
| Heat_Transfer.html / Unit 9 | Try it 9.4 | = 1840 | 1840.03 | Pass | None |
| Heat_Transfer.html / Unit 9 | Try it 9.4 | About 1840 | 1840.03 | Pass | None |
| Heat_Transfer.html / Unit 9 | Try it 9.4 | (1650 | 1650.15 | Pass | None |
| Heat_Transfer.html / Unit 10 | Try it 10.1 | = 25 | 25 | Pass | None |
| Heat_Transfer.html / Unit 10 | Try it 10.1 | = 2250 | 2250 | Pass | None |
| Heat_Transfer.html / Unit 10 | Try it 10.1 | = 804 | 803.571 | Pass | None |
| Heat_Transfer.html / Unit 10 | Try it 10.1 | 2250 | 2250 | Pass | None |
| Heat_Transfer.html / Unit 10 | Try it 10.1 | for 804 | 803.571 | Pass | None |
| Heat_Transfer.html / Unit 10 | Try it 10.2 | = 6.36 | 6.363 | Pass | None |
| Heat_Transfer.html / Unit 10 | Try it 10.2 | = 2.5 | 2.5452 | Pass | None |
| Heat_Transfer.html / Unit 10 | Try it 10.2 | is 6.36 | 6.363 | Pass | None |
| Heat_Transfer.html / Unit 10 | Try it 10.2 | about 2.5 | 2.5452 | Pass | None |
| Heat_Transfer.html / Unit 10 | Try it 10.3 | = 50 | 50 | Pass | None |
| Heat_Transfer.html / Unit 10 | Try it 10.3 | = 0.278 | 0.277778 | Pass | None |
| Heat_Transfer.html / Unit 10 | Try it 10.3 | About 28 | 27.7778 | Pass | None |
| Heat_Transfer.html / Unit 10 | Try it 10.4 | = 4.08 × 10¹⁴ | 4.08e+14 | Pass | None |
| Heat_Transfer.html / Unit 10 | Try it 10.4 | = 1.29 × 10²² | 1.28765e+22 | Pass | None |
| Heat_Transfer.html / Unit 10 | Try it 10.4 | About 1.3 × 10²² | 1.28765e+22 | Pass | None |
| Heat_Transfer.html / Midterm | Exam 1.1 | 900 | 900 | Pass | None |
| Heat_Transfer.html / Midterm | Exam 1.2 | = 4.058 | 4.05786 | Pass | None |
| Heat_Transfer.html / Midterm | Exam 1.2 | 4.93 | 4.92871 | Pass | None |
| Heat_Transfer.html / Midterm | Exam 1.3 | 10 | 10 | Pass | None |
| Heat_Transfer.html / Midterm | Exam 1.4 | 162 | 162 | Pass | None |
| Heat_Transfer.html / Midterm | Exam 1.5 | 66,667 | 66666.7 | Pass | None |
| Heat_Transfer.html / Final | Exam 2.1 | 36.4 | 36.4096 | Pass | None |
| Heat_Transfer.html / Final | Exam 2.2 | 0.632 | 0.632121 | Pass | None |
| Heat_Transfer.html / Final | Exam 2.3 | 6.02 × 10⁸ | 6.01772e+08 | Pass | None |
| Heat_Transfer.html / Final | Exam 2.4 | 2.90 | 2.898 | Pass | None |
| Heat_Transfer.html / Final | Exam 2.5 | 2524 | 2523.83 | Pass | None |
| Heat_Transfer.html / Final | Exam 2.6 | 6.36 | 6.36 | Pass | None |
| Heat_Transfer.html / Unit 1 | How this helps save the planet | about 340 | 340 | Pass | None |
| Heat_Transfer.html / Unit 1 | How this helps save the planet | about 240 | 240 | Pass | None |
| Heat_Transfer.html / Unit 7 | How this helps save the planet | about 85 | 85 | Pass | None |
| Heat_Transfer.html / Unit 7 | How this helps save the planet | and 17 | 17 | Pass | None |
| Heat_Transfer.html / Unit 8 | How this helps save the planet | by 16 | 16 | Pass | None |
| Heat_Transfer.html / Unit 9 | How this helps save the planet | (11.43 | 11.43 | Pass | None |
| Heat_Transfer.html / Unit 10 | Common misconceptions | about 4 × 10¹⁴ | 4.08e+14 | Pass | None |
| Heat_Transfer.html / Lab A | Lab A | = 1.558 | 1.55786 | Pass | None |
| Heat_Transfer.html / Lab A | Lab A | = 12.84 | 12.8381 | Pass | None |
| Heat_Transfer.html / Lab A | Lab A | = 0.3079 | 0.307857 | Pass | None |
| Heat_Transfer.html / Lab B | Lab B | = 14.14 | 14.1421 | Pass | None |
| Heat_Transfer.html / Lab B | Lab B | = 0.905 | 0.905421 | Pass | None |
| Heat_Transfer.html / Lab C | Lab C | = 123.0 | 123.006 | Pass | None |
| Heat_Transfer.html / Lab C | Lab C | = 33.9 | 33.9404 | Pass | None |
| Heat_Transfer.html / Lab D | Lab D | = 33,333 | 33333.3 | Pass | None |
| Heat_Transfer.html / Lab D | Lab D | = 17.78 | 17.784 | Pass | None |
| Heat_Transfer.html / Lab E | Lab E | = 10.06 | 10.0625 | Pass | None |
| Heat_Transfer.html / Lab E | Lab E | = 6.42 × 10⁷ | 6.41688e+07 | Pass | None |
| Heat_Transfer.html / Lab F | Lab F | = 255.4 | 255.436 | Pass | None |
| Heat_Transfer.html / Lab F | Lab F | = −17.7 | -17.7144 | Pass | None |
| Heat_Transfer.html / Constants | Constants table | 5.670374419 × 10⁻⁸ | 5.67037e-08 | Pass | None |
| Heat_Transfer.html / Constants | Constants table | 2898 | 2898 | Pass | None |
| Heat_Transfer.html / Constants | Constants table | 9.80665 | 9.80665 | Pass | None |
| Heat_Transfer.html / Constants | Constants table | 5.1 × 10¹⁴ | 5.10064e+14 | Pass | None |
| assets/courses/heat/u1.en.json / Unit 1 | Quiz 1.2 | 20 W/m² | 20 | Pass | None |
| assets/courses/heat/u1.en.json / Unit 1 | Quiz 1.3 | 400 W/m² | 400 | Pass | None |
| assets/courses/heat/u1.en.json / Unit 1 | Quiz 1.6 | 16 | 16 | Pass | None |
| assets/courses/heat/u1.en.json / Unit 1 | Quiz 1.10 | 500 W/m² | 500 | Pass | None |
| assets/courses/heat/u1.en.json / Unit 1 | Quiz 1.12 | 8.36 kW | 8.36 | Pass | None |
| assets/courses/heat/u1.en.json / Unit 1 | Quiz 1.13 | 340 W/m² | 340 | Pass | None |
| assets/courses/heat/u1.en.json / Unit 1 | Quiz 1.14 | 29% | 29 | Pass | None |
| assets/courses/heat/u1.en.json / Unit 1 | Quiz 1.16 | 700 W | 700 | Pass | None |
| assets/courses/heat/u1.en.json / Unit 1 | Quiz 1.19 | 300 W | 300 | Pass | None |
| assets/courses/heat/u2.en.json / Unit 2 | Quiz 2.1 | 3.0 K/W | 3 | Pass | None |
| assets/courses/heat/u2.en.json / Unit 2 | Quiz 2.2 | 5 W/m² | 5 | Pass | None |
| assets/courses/heat/u2.en.json / Unit 2 | Quiz 2.5 | 2.0 m²·K/W | 2 | Pass | None |
| assets/courses/heat/u2.en.json / Unit 2 | Quiz 2.6 | 0.4 m²·K/W | 0.4 | Pass | None |
| assets/courses/heat/u2.en.json / Unit 2 | Quiz 2.9 | 1 K/W | 1 | Pass | None |
| assets/courses/heat/u2.en.json / Unit 2 | Quiz 2.11 | 0.1 m²·K/W | 0.1 | Pass | None |
| assets/courses/heat/u2.en.json / Unit 2 | Quiz 2.14 | 20 K | 20 | Pass | None |
| assets/courses/heat/u2.en.json / Unit 2 | Quiz 2.15 | 600 W | 600 | Pass | None |
| assets/courses/heat/u2.en.json / Unit 2 | Quiz 2.20 | 20% | 20 | Pass | None |
| assets/courses/heat/u3.en.json / Unit 3 | Quiz 3.3 | 20 mm | 20 | Pass | None |
| assets/courses/heat/u3.en.json / Unit 3 | Quiz 3.8 | 8 W | 8 | Pass | None |
| assets/courses/heat/u3.en.json / Unit 3 | Quiz 3.9 | 4h/(kD) | 4 | Pass | None |
| assets/courses/heat/u3.en.json / Unit 3 | Quiz 3.11 | 15.8 m⁻¹ | 15.8114 | Pass | None |
| assets/courses/heat/u3.en.json / Unit 3 | Quiz 3.12 | 20 W | 20 | Pass | None |
| assets/courses/heat/u3.en.json / Unit 3 | Quiz 3.15 | 15 W | 15 | Pass | None |
| assets/courses/heat/u3.en.json / Unit 3 | Quiz 3.19 | 1.41 | 1.41421 | Pass | None |
| assets/courses/heat/u3.en.json / Unit 3 | Quiz 3.20 | 30 K | 30 | Pass | None |
| assets/courses/heat/u4.en.json / Unit 4 | Quiz 4.2 | 0.004 | 0.004 | Pass | None |
| assets/courses/heat/u4.en.json / Unit 4 | Quiz 4.4 | 37% | 36.7879 | Pass | None |
| assets/courses/heat/u4.en.json / Unit 4 | Quiz 4.5 | 95% | 95.0213 | Pass | None |
| assets/courses/heat/u4.en.json / Unit 4 | Quiz 4.7 | D/6 | 6 | Pass | None |
| assets/courses/heat/u4.en.json / Unit 4 | Quiz 4.9 | 29 K | 29.4304 | Pass | None |
| assets/courses/heat/u4.en.json / Unit 4 | Quiz 4.13 | 0.4 | 0.4 | Pass | None |
| assets/courses/heat/u4.en.json / Unit 4 | Quiz 4.15 | 0.69 | 0.693147 | Pass | None |
| assets/courses/heat/u4.en.json / Unit 4 | Quiz 4.20 | below 0.1 | 0.1 | Pass | None |
| assets/courses/heat/u5.en.json / Unit 5 | Quiz 5.2 | 200,000 | 200000 | Pass | None |
| assets/courses/heat/u5.en.json / Unit 5 | Quiz 5.3 | 13 W/(m²·K) | 13 | Pass | None |
| assets/courses/heat/u5.en.json / Unit 5 | Quiz 5.5 | 1.41 | 1.41421 | Pass | None |
| assets/courses/heat/u5.en.json / Unit 5 | Quiz 5.6 | 0.7 | 0.7 | Pass | None |
| assets/courses/heat/u5.en.json / Unit 5 | Quiz 5.8 | 5 × 10⁵ | 500000 | Pass | None |
| assets/courses/heat/u5.en.json / Unit 5 | Quiz 5.11 | 300 W | 300 | Pass | None |
| assets/courses/heat/u5.en.json / Unit 5 | Quiz 5.15 | 50 °C | 50 | Pass | None |
| assets/courses/heat/u5.en.json / Unit 5 | Quiz 5.17 | 5% | 5 | Pass | None |
| assets/courses/heat/u5.en.json / Unit 5 | Quiz 5.19 | 0.8 | 0.8 | Pass | None |
| assets/courses/heat/u6.en.json / Unit 6 | Quiz 6.1 | 2300 | 2300 | Pass | None |
| assets/courses/heat/u6.en.json / Unit 6 | Quiz 6.2 | 3000 W/(m²·K) | 3000 | Pass | None |
| assets/courses/heat/u6.en.json / Unit 6 | Quiz 6.4 | 21.6 K | 21.6404 | Pass | None |
| assets/courses/heat/u6.en.json / Unit 6 | Quiz 6.5 | 40 kW | 40 | Pass | None |
| assets/courses/heat/u6.en.json / Unit 6 | Quiz 6.7 | 2000 W/K | 2000 | Pass | None |
| assets/courses/heat/u6.en.json / Unit 6 | Quiz 6.8 | 2 | 2 | Pass | None |
| assets/courses/heat/u6.en.json / Unit 6 | Quiz 6.11 | 63% | 63.2121 | Pass | None |
| assets/courses/heat/u6.en.json / Unit 6 | Quiz 6.12 | 8.36 kW | 8.36 | Pass | None |
| assets/courses/heat/u6.en.json / Unit 6 | Quiz 6.13 | 1 | 1 | Pass | None |
| assets/courses/heat/u6.en.json / Unit 6 | Quiz 6.14 | 1.74 | 1.7411 | Pass | None |
| assets/courses/heat/u6.en.json / Unit 6 | Quiz 6.18 | 400 W/(m²·K) | 400 | Pass | None |
| assets/courses/heat/u7.en.json / Unit 7 | Quiz 7.3 | 8 | 8 | Pass | None |
| assets/courses/heat/u7.en.json / Unit 7 | Quiz 7.4 | 0.004 K⁻¹ | 0.004 | Pass | None |
| assets/courses/heat/u7.en.json / Unit 7 | Quiz 7.6 | 3.1 W/(m²·K) | 3.12 | Pass | None |
| assets/courses/heat/u7.en.json / Unit 7 | Quiz 7.11 | 226 kJ | 225.7 | Pass | None |
| assets/courses/heat/u7.en.json / Unit 7 | Quiz 7.13 | 7 × 10⁷ | 7e+07 | Pass | None |
| assets/courses/heat/u7.en.json / Unit 7 | Quiz 7.16 | 25% | 25 | Pass | None |
| assets/courses/heat/u7.en.json / Unit 7 | Quiz 7.17 | 200 W | 200 | Pass | None |
| assets/courses/heat/u7.en.json / Unit 7 | Quiz 7.20 | 2.3 kW | 2.257 | Pass | None |
| assets/courses/heat/u7.en.json / Unit 7 | Quiz 7.14 | 10⁹ | 1e+09 | Pass | None |
| assets/courses/heat/u7.en.json / Unit 7 | Quiz 7.19 | 1/4 | 0.25 | Pass | None |
| assets/courses/heat/u8.en.json / Unit 8 | Quiz 8.1 | 1.45 µm | 1.449 | Pass | None |
| assets/courses/heat/u8.en.json / Unit 8 | Quiz 8.2 | 81 | 81 | Pass | None |
| assets/courses/heat/u8.en.json / Unit 8 | Quiz 8.3 | 726 W/m² | 725.808 | Pass | None |
| assets/courses/heat/u8.en.json / Unit 8 | Quiz 8.6 | 0.30 | 0.3 | Pass | None |
| assets/courses/heat/u8.en.json / Unit 8 | Quiz 8.9 | 5800 K | 5800 | Pass | None |
| assets/courses/heat/u8.en.json / Unit 8 | Quiz 8.12 | 244 K | 243.699 | Pass | None |
| assets/courses/heat/u8.en.json / Unit 8 | Quiz 8.17 | 8 and 14 µm | 14 | Pass | None |
| assets/courses/heat/u8.en.json / Unit 8 | Quiz 8.19 | 10,000 K | 10000 | Pass | None |
| assets/courses/heat/u8.en.json / Unit 8 | Quiz 8.20 | 5.67 × 10⁻⁸ W/(m²·K⁴) | 5.67037e-08 | Pass | None |
| assets/courses/heat/u8.en.json / Unit 8 | Quiz 8.16 | 1/16 | 0.0625 | Pass | None |
| assets/courses/heat/u9.en.json / Unit 9 | Quiz 9.2 | 0.30 | 0.3 | Pass | None |
| assets/courses/heat/u9.en.json / Unit 9 | Quiz 9.3 | 1 | 1 | Pass | None |
| assets/courses/heat/u9.en.json / Unit 9 | Quiz 9.4 | 0 | 0 | Pass | None |
| assets/courses/heat/u9.en.json / Unit 9 | Quiz 9.5 | 1 | 1 | Pass | None |
| assets/courses/heat/u9.en.json / Unit 9 | Quiz 9.10 | 2 m⁻² | 2 | Pass | None |
| assets/courses/heat/u9.en.json / Unit 9 | Quiz 9.11 | 0 | 0 | Pass | None |
| assets/courses/heat/u9.en.json / Unit 9 | Quiz 9.12 | 2 | 2 | Pass | None |
| assets/courses/heat/u9.en.json / Unit 9 | Quiz 9.13 | 4.5 inches (11.43 cm) | 4.5 | Pass | None |
| assets/courses/heat/u9.en.json / Unit 9 | Quiz 9.18 | 0.20 | 0.2 | Pass | None |
| assets/courses/heat/u9.en.json / Unit 9 | Quiz 9.6 | one third | 0.333333 | Pass | None |
| assets/courses/heat/u10.en.json / Unit 10 | Quiz 10.1 | 3 | 3 | Pass | None |
| assets/courses/heat/u10.en.json / Unit 10 | Quiz 10.4 | 6 kW | 6 | Pass | None |
| assets/courses/heat/u10.en.json / Unit 10 | Quiz 10.5 | 3 kW | 3 | Pass | None |
| assets/courses/heat/u10.en.json / Unit 10 | Quiz 10.6 | 10 | 10 | Pass | None |
| assets/courses/heat/u10.en.json / Unit 10 | Quiz 10.8 | 3 | 3 | Pass | None |
| assets/courses/heat/u10.en.json / Unit 10 | Quiz 10.14 | 12 W/K | 12 | Pass | None |
| assets/courses/heat/u10.en.json / Unit 10 | Quiz 10.17 | 4 MWh | 4 | Pass | None |
| assets/courses/heat/u10.en.json / Unit 10 | Quiz 10.19 | 4 × 10¹⁴ W | 4e+14 | Pass | None |
| assets/courses/heat/u3.en.json / Unit 3 | Quiz 3.11 | = √250 | 250 | Pass | None |
| assets/courses/heat/u4.en.json / Unit 4 | Quiz 4.4 | = 0.368 | 0.367879 | Pass | None |
| assets/courses/heat/u4.en.json / Unit 4 | Quiz 4.5 | = 0.950 | 0.950213 | Pass | None |
| assets/courses/heat/u4.en.json / Unit 4 | Quiz 4.9 | = 29.4 | 29.44 | Pass | None |
| assets/courses/heat/u4.en.json / Unit 4 | Quiz 4.15 | = 0.693 | 0.693147 | Pass | None |
| assets/courses/heat/u6.en.json / Unit 6 | Quiz 6.11 | = 0.632 | 0.632121 | Pass | None |
| assets/courses/heat/u7.en.json / Unit 7 | Quiz 7.6 | = 3.12 | 3.12 | Pass | None |
| assets/courses/heat/u7.en.json / Unit 7 | Quiz 7.11 | = 2.257 × 10⁵ | 225700 | Pass | None |
| assets/courses/heat/u8.en.json / Unit 8 | Quiz 8.12 | = 243.7 | 243.699 | Pass | None |
| assets/courses/heat/u8.en.json / Unit 8 | Quiz 8.19 | = 9993 | 9993.1 | Pass | None |
| assets/courses/heat/u9.en.json / Unit 9 | Quiz 9.19 | from 19 | 19 | Pass | None |
| assets/courses/heat/u8.en.json / Unit 8 | Quiz 8.10 | near 10 | 10 | Pass | None |
| assets/courses/heat/u1.en.json / Unit 1 | Flashcard 1.20 | 1050 | 1050 | Pass | None |
| assets/courses/heat/u1.en.json / Unit 1 | Flashcard 1.17 | About 340 | 340 | Pass | None |
| assets/courses/heat/u1.en.json / Unit 1 | Flashcard 1.18 | About 240 | 240 | Pass | None |
| assets/courses/heat/u2.en.json / Unit 2 | Flashcard 2.15 | = 0.125 | 0.125 | Pass | None |
| assets/courses/heat/u2.en.json / Unit 2 | Flashcard 2.16 | = 2.5 | 2.5 | Pass | None |
| assets/courses/heat/u2.en.json / Unit 2 | Flashcard 2.17 | K/W; 7.12 | 7.12287 | Pass | None |
| assets/courses/heat/u2.en.json / Unit 2 | Flashcard 2.18 | K/W; 65.0 | 64.9652 | Pass | None |
| assets/courses/heat/u3.en.json / Unit 3 | Flashcard 3.15 | 2.758 | 2.75795 | Pass | None |
| assets/courses/heat/u3.en.json / Unit 3 | Flashcard 3.16 | = 0.974 | 0.97416 | Pass | None |
| assets/courses/heat/u3.en.json / Unit 3 | Flashcard 3.17 | Carries 0.765 | 0.765103 | Pass | None |
| assets/courses/heat/u3.en.json / Unit 3 | Flashcard 3.18 | 5 | 5 | Pass | None |
| assets/courses/heat/u4.en.json / Unit 4 | Flashcard 4.9 | and 5 | 4.97871 | Pass | None |
| assets/courses/heat/u4.en.json / Unit 4 | Flashcard 4.10 | 0.693 | 0.693147 | Pass | None |
| assets/courses/heat/u4.en.json / Unit 4 | Flashcard 4.16 | τ = 81 | 81 | Pass | None |
| assets/courses/heat/u4.en.json / Unit 4 | Flashcard 4.17 | 181 | 180.921 | Pass | None |
| assets/courses/heat/u5.en.json / Unit 5 | Flashcard 5.15 | h = 12.6 | 12.5752 | Pass | None |
| assets/courses/heat/u5.en.json / Unit 5 | Flashcard 5.16 | h = 17.8 | 17.784 | Pass | None |
| assets/courses/heat/u6.en.json / Unit 6 | Flashcard 6.15 | = 39.15 | 39.1523 | Pass | None |
| assets/courses/heat/u6.en.json / Unit 6 | Flashcard 6.16 | about 4150 | 4150 | Pass | None |
| assets/courses/heat/u6.en.json / Unit 6 | Flashcard 6.18 | 0.865 | 0.864665 | Pass | None |
| assets/courses/heat/u7.en.json / Unit 7 | Flashcard 7.14 | About 1.1 | 1.1087 | Pass | None |
| assets/courses/heat/u7.en.json / Unit 7 | Flashcard 7.17 | h = 4.76 | 4.762 | Pass | None |
| assets/courses/heat/u8.en.json / Unit 8 | Flashcard 8.9 | About 0.50 | 0.499655 | Pass | None |
| assets/courses/heat/u8.en.json / Unit 8 | Flashcard 8.10 | About 10 | 10 | Pass | None |
| assets/courses/heat/u8.en.json / Unit 8 | Flashcard 8.11 | About 255 | 255.064 | Pass | None |
| assets/courses/heat/u8.en.json / Unit 8 | Flashcard 8.12 | 390 | 390.105 | Pass | None |
| assets/courses/heat/u8.en.json / Unit 8 | Flashcard 8.13 | grows 16 | 16 | Pass | None |
| assets/courses/heat/u8.en.json / Unit 8 | Flashcard 8.19 | = 459 | 459.3 | Pass | None |
| assets/courses/heat/u8.en.json / Unit 8 | Flashcard 8.3 | 5.67 × 10⁻⁸ | 5.67037e-08 | Pass | None |
| assets/courses/heat/u9.en.json / Unit 9 | Flashcard 9.10 | 662 | 661.544 | Pass | None |
| assets/courses/heat/u9.en.json / Unit 9 | Flashcard 9.11 | 24.5 | 24.5016 | Pass | None |
| assets/courses/heat/u10.en.json / Unit 10 | Flashcard 10.10 | of 8.8 | 8.8 | Pass | None |
| assets/courses/heat/u10.en.json / Unit 10 | Flashcard 10.17 | About 4.1 × 10¹⁴ | 4.08e+14 | Pass | None |
| assets/courses/heat/u10.en.json / Unit 10 | Flashcard 10.18 | 5.1 × 10¹⁴ | 5.10064e+14 | Pass | None |
| Heat_Transfer.html / Lab A | Data table, 12 cells | 0, 0.3079, 65.0; 0.05, 1.558, 12.84; 0.1, 2.808, 7.12; 0.2, 5.308, 3.77 | the same, cell by cell | Pass | None |
| Heat_Transfer.html / Lab B | Data table, 9 cells | 10, 0.1414, 0.993; 20, 0.2828, 0.974; 40, 0.5657, 0.905 | the same, cell by cell | Pass | None |
| Heat_Transfer.html / Lab C | Data table, 8 cells | 0, 300; 81, 123.0; 162, 57.9; 243, 33.9 | the same, cell by cell | Pass | None |
| Heat_Transfer.html / Lab D | Data table, 9 cells | 1, 33,333, 5.62; 5, 166,667, 12.58; 10, 333,333, 17.78 | the same, cell by cell | Pass | None |
| Heat_Transfer.html / Lab E | Data table, 9 cells | 288, 10.06, 390; 3000, 0.966, 4.59 × 10⁶; 5800, 0.500, 6.42 × 10⁷ | the same, cell by cell | Pass | None |
| Heat_Transfer.html / Lab F | Data table, 6 cells | 0.25, 259.0; 0.29, 255.4; 0.35, 249.9 | the same, cell by cell | Pass | None |
| Heat_Transfer.html / second method | Example 3.1: insulated pipe cut into 20,000 thin rings, K/W | 2.75795 | 2.75795 | Pass | None |
| Heat_Transfer.html / second method | Example 3.4: spherical insulation cut into thin shells, K/W | 0.6631 | 0.663146 | Pass | None |
| Heat_Transfer.html / second method | Example 3.3: pin fin worked slice by slice, W | 0.765103 | 0.765103 | Pass | None |
| Heat_Transfer.html / second method | Example 4.3: cooling followed step by step, s | 181 | 180.92 | Pass | None |
| Heat_Transfer.html / second method | Try it 4.3: steel ball, s | 1002 | 1002.35 | Pass | None |
| Heat_Transfer.html / second method | Example 4.4: concrete slab solved on a grid, share left at the centre | 0.771 | 0.770231 | Pass | None |
| Heat_Transfer.html / second method | laminar plate in air: Nu/√Re from the boundary-layer equations | 0.592362 | 0.58833 | Pass | None |
| Heat_Transfer.html / second method | Example 6.3: hot outlet of the exchanger walked in 100,000 steps, °C | 50 | 49.9999 | Pass | None |
| Heat_Transfer.html / second method | Example 6.3: cold inlet, °C | 20 | 20 | Pass | None |
| Heat_Transfer.html / second method | Example 6.5: water followed along the tube, °C | 37.96 | 37.9595 | Pass | None |
| Heat_Transfer.html / second method | all wavelengths of Planck’s law at 300 K, W/m² | 459.3 | 459.298 | Pass | None |
| Heat_Transfer.html / second method | peak of Planck’s law at 300 K, µm | 9.66 | 9.65956 | Pass | None |
| Heat_Transfer.html / second method | all wavelengths of Planck’s law at 5800 K, W/m² | 6.41688e+07 | 6.41685e+07 | Pass | None |
| Heat_Transfer.html / second method | peak of Planck’s law at 5800 K, µm | 0.499655 | 0.499632 | Pass | None |
| Heat_Transfer.html / second method | Example 9.1: absorbed less returned, bounce by bounce, W/m² | 661.5 | 661.544 | Pass | None |
| Heat_Transfer.html / second method | Example 9.5: ten shield temperatures settled one by one, W/m² | 2.313 | 2.31309 | Pass | None |
| Heat_Transfer.html / second method | Earth warmed step by step until it emits 240 W/m², K | 255.064 | 255.064 | Pass | None |
| Heat_Transfer.html / second method | Example 1.4: plate with a 421.8 W/m² heater settles at, K | 320 | 320 | Pass | None |
