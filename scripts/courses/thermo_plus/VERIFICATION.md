# Thermodynamics (ENGR 320): verification table

Made by `python3 scripts/courses/thermo_plus/checks.py --table` from the six built pages and sixty banks in the same commit. Part 1: the 24 Fail rows of the Dec 26, 2026 audit (issue #871). Part 2: every value, recomputed in checks.py; each was found in its own item on all six pages.

## 1. Ledger rows

| Ledger ID | File / Section | Item Checked | Published Value | Recalculated Value | Status (Pass / Fail) | Fix Required |
|---|---|---|---|---|---|---|
| THERMO-001a | Unit 1, key concepts | Boundary energy | Energy crosses a boundary only as heat or work | Closed system: only heat Q or work W; control volume: flowing mass also carries energy | Pass | None |
| THERMO-001b | Unit 3, key concepts, captions, Examples 3.1 and 3.2 | Boundary work | W=∫p dV with no scope | System pressure for quasi-equilibrium; external resisting pressure otherwise; n ≠ 1 formula and n = 1 logarithm; total work only with no other work; Example 3.1 59.7 kJ and 3.2 −15.4 kJ found again by integration | Pass | None |
| THERMO-001c | Unit 6, key concepts; glossary Heat engine, Heat pump | Kelvin–Planck, Clausius, COP | No cycle converts all heat; refrigerator needs work | Sole-net-effect wording; heat-driven (absorption) units named; COP relations limited to one work-driven cycle with only Q_L and Q_H | Pass | None |
| THERMO-001d | Glossary, source and pages | Entropy, Isentropic | Entropy measures irreversibility; isentropic = reversible and adiabatic | dS = δQ_rev/T; entropy generation measures irreversibility; isentropic = constant entropy, reversible adiabatic is the usual case | Pass | None |
| THERMO-002a | Unit 1, Example 1.3 | Braking model | All 450 kJ to the brakes, unstated | Idealized model stated: nothing to tires, air or drivetrain; 450 kJ = 0.125 kWh | Pass | None |
| THERMO-002b | Unit 2, key concepts and caption | Mixture rule | Any specific property | Only v, u, h, s; not c_p, viscosity or conductivity | Pass | None |
| THERMO-002c | Unit 3, Practice 2 and 3 | Unit conversion shown | 2π×50×50 = 15.7 kW; 1500×600 = 900 kJ | 15,707.96 W → 15,708 W = 15.7 kW; 900,000 J = 900 kJ | Pass | None |
| THERMO-002d | Unit 3, key concepts and caption | Conduction, convection, radiation | General expressions | Steady 1-D conduction with constant k; empirical h; gray diffuse surface, large isothermal surroundings, T in kelvin, view factors otherwise | Pass | None |
| THERMO-002e | Unit 4, key concepts, captions, Examples 4.1 and 4.3; formula sheet constants | Heat at constant pressure, rigid tank, latent heat | W = 0 (rigid); Q = ΔH | Rigid removes boundary work only; Q = ΔH with boundary work only and no bulk KE/PE; constant c stated; latent heats at 1 atm; 143.6, 334.4 and 225.7 kJ unchanged | Pass | None |
| THERMO-002f | Unit 5, key concepts, captions, Examples 5.1–5.3, Practice 2; exam 5; formula sheet; glossary Throttling | Steady-flow shortcuts | Shortcuts without conditions; ΔV²/2 | Conditions stated per device; Δ(V²) = V₂² − V₁² in both formulas; V²/2 and gz divided by 1000 with h in kJ/kg; V₁ ≈ 0 stated; 317.0 m/s unchanged | Pass | None |
| THERMO-002g | Unit 7, key concepts, captions, Practice 4 | Entropy balance, T ds, efficiencies | S₂ − S₁ ≥ ∫δQ/T for any process | Closed system with boundary temperature and S_gen; Σṁs for control volumes; constant c, c_p, k; same inlet state and outlet pressure | Pass | None |
| THERMO-002h | Unit 8, key concepts, captions; glossary Dead state, Exergy | Exergy reference | Dead state T₀, p₀ | Composition, rest and reference height included; useful work excludes atmosphere; physical exergy; sign below T₀; 2000 K flame to 60 °C keeps about 12% of its exergy (T₀ = 300 K), called an illustration | Pass | None |
| THERMO-002i | Unit 9, objective, key concepts, captions, Practice 2 and 4, misconception, planet text | Cycle improvement | Intercooling and reheat move cycle toward Carnot; back work 40–80% | Net work peaks at an intermediate pressure ratio (13.0 for 300 K and 1300 K); intercooling alone raises net work and lowers efficiency (computed); Otto better at equal r; back work replaced by Example 9.3, 41.8% | Pass | None |
| THERMO-002j | Unit 10, film note, key concepts, caption, Practice 4, misconception | Rankine trade-offs, pump work | Always better; tiny because incompressible | Exhaust wetness, reheat condition and plant losses stated; pump work small because of small specific volume: 3.03 kJ/kg, 0.425% | Pass | None |
| THERMO-003a | Unit 1, planet text | Fuel and CO₂ | 28.6% less fuel and CO₂ (source) | 28.57% less fuel energy; mass and direct CO₂ only for the same fuel, heating value and emission factor | Pass | None |
| THERMO-003b | Lab A | Extrapolation to 0 K | Line passes p = 0 at 0 K | Called a mathematical extrapolation of the ideal-gas line | Pass | None |
| THERMO-003c | Lab B | Kettle energy | Rating × time, 100 °C | Meter preferred, rating × time an estimate; local boiling point; switch-off lag; no opening of the kettle; 89.2% unchanged | Pass | None |
| THERMO-003d | Lab C | Error direction | A little higher | Either way; warm water loses heat to cup and room; ice at 0 °C and dry; 22.9 °C unchanged | Pass | None |
| THERMO-003e | Lab D | Cooling constants | Compare heat-loss rates from k | Matched mugs, equal water, covered; k is not thermal conductivity; 0.0203 and 0.00912 unchanged | Pass | None |
| THERMO-003f | Lab E | Rated COP | Carnot against any rating | Rated heating COP at a stated outdoor temperature; seasonal ratings excluded; ideal reservoir model named | Pass | None |
| THERMO-003g | Lab F | State selection | h₄ supplied | Four states defined; x₄ = 0.88614, h₄ = 2403.0 kJ/kg, η = 26.024% → 26.0% (NISTIR 5078 Tables 2 and 3) | Pass | None |
| THERMO-003h | Toolkit | Log, integral, heat, scaling scope | No domains or limits | Not changed: shared text held for TOOLKIT-001 (Bryan’s decision, Dec 27, 2026) | Fail (open, held) | Fix under TOOLKIT-001 once approved |
| THERMO-003i | Unit 3, planet text; Source #28 | Dish/engine size and source | 5 to 25 kilowatts each; source address returns 404 | Range removed; the sentence says only what DOE's current page says (three system types; dish/engine smaller, suited to modular use); Source #28 links to that page, read Dec 27, 2026 | Pass | None |
| THERMO-004a | scripts/courses/thermo_plus/checks.py | Checks read the rendered pages | 174 literal pairs, 0.6% | 337 values in 228 items on six pages and 60 banks, to the printed digit; planted errors all caught | Pass | None |

## 2. Values

| File / Section | Item Checked | Published Value | Recalculated Value | Status (Pass / Fail) | Fix Required |
|---|---|---|---|---|---|
| Thermodynamics.html / Unit 1 | Example 1.1 | 32.5% | 32.4952 | Pass | None |
| Thermodynamics.html / Unit 1 | Example 1.1 | 45.5% | 45.4933 | Pass | None |
| Thermodynamics.html / Unit 1 | Example 1.2 | 0.25 m³/kg | 0.25 | Pass | None |
| Thermodynamics.html / Unit 1 | Example 1.2 | 4 kg/m³ | 4 | Pass | None |
| Thermodynamics.html / Unit 1 | Example 1.3 | 450 kJ | 450 | Pass | None |
| Thermodynamics.html / Unit 1 | Example 1.3 | 0.125 kWh | 0.125 | Pass | None |
| Thermodynamics.html / Unit 2 | Example 2.1 | 1772.0 kJ/kg | 1772.01 | Pass | None |
| Thermodynamics.html / Unit 2 | Example 2.1 | 1.0169 m³/kg | 1.01688 | Pass | None |
| Thermodynamics.html / Unit 2 | Example 2.2 | 0.581 kg | 0.58072 | Pass | None |
| Thermodynamics.html / Unit 2 | Example 2.3 | 459.2 kPa | 459.2 | Pass | None |
| Thermodynamics.html / Unit 3 | Example 3.1 | 59.7 kJ | 59.68 | Pass | None |
| Thermodynamics.html / Unit 3 | Example 3.2 | 246.2 kPa | 246.229 | Pass | None |
| Thermodynamics.html / Unit 3 | Example 3.2 | −15.4 kJ | -15.4096 | Pass | None |
| Thermodynamics.html / Unit 3 | Example 3.3 | 80 W | 80 | Pass | None |
| Thermodynamics.html / Unit 4 | Example 4.1 | 143.6 kJ | 143.6 | Pass | None |
| Thermodynamics.html / Unit 4 | Example 4.2 | 201.0 kJ | 201 | Pass | None |
| Thermodynamics.html / Unit 4 | Example 4.2 | 57.4 kJ | 57.4 | Pass | None |
| Thermodynamics.html / Unit 4 | Example 4.2 | 143.6 kJ | 143.6 | Pass | None |
| Thermodynamics.html / Unit 4 | Example 4.3 | 334.4 kJ | 334.4 | Pass | None |
| Thermodynamics.html / Unit 4 | Example 4.3 | 225.7 kJ | 225.7 | Pass | None |
| Thermodynamics.html / Unit 5 | Example 5.1 | 317.0 m/s | 317.017 | Pass | None |
| Thermodynamics.html / Unit 5 | Example 5.2 | 3565.5 kW | 3565.5 | Pass | None |
| Thermodynamics.html / Unit 5 | Example 5.2 | 3.57 MW | 3.5655 | Pass | None |
| Thermodynamics.html / Unit 5 | Example 5.3 | 180.9 kW | 180.9 | Pass | None |
| Thermodynamics.html / Unit 6 | Example 6.1 | 35% | 35 | Pass | None |
| Thermodynamics.html / Unit 6 | Example 6.1 | 650 kJ | 650 | Pass | None |
| Thermodynamics.html / Unit 6 | Example 6.2 | 62.5% | 62.5 | Pass | None |
| Thermodynamics.html / Unit 6 | Example 6.2 | 72.7% | 72.6934 | Pass | None |
| Thermodynamics.html / Unit 6 | Example 6.3 | 14.0 | 14 | Pass | None |
| Thermodynamics.html / Unit 6 | Example 6.3 | 9 kWh | 9 | Pass | None |
| Thermodynamics.html / Unit 7 | Example 7.1 | 1.557 kJ/K | 1.55743 | Pass | None |
| Thermodynamics.html / Unit 7 | Example 7.2 | 0.1155 kJ/(kg·K) | 0.115513 | Pass | None |
| Thermodynamics.html / Unit 7 | Example 7.3 | 543.4 K | 543.434 | Pass | None |
| Thermodynamics.html / Unit 7 | Example 7.3 | 586.4 K | 586.393 | Pass | None |
| Thermodynamics.html / Unit 8 | Example 8.1 | 50 kJ | 50 | Pass | None |
| Thermodynamics.html / Unit 8 | Example 8.2 | 2.083 kJ/K | 2.08333 | Pass | None |
| Thermodynamics.html / Unit 8 | Example 8.2 | 625 kJ | 625 | Pass | None |
| Thermodynamics.html / Unit 8 | Example 8.3 | 56% | 56 | Pass | None |
| Thermodynamics.html / Unit 9 | Example 9.1 | 56.5% | 56.4725 | Pass | None |
| Thermodynamics.html / Unit 9 | Example 9.1 | 60.2% | 60.1893 | Pass | None |
| Thermodynamics.html / Unit 9 | Example 9.2 | 0.3147 | 0.314696 | Pass | None |
| Thermodynamics.html / Unit 9 | Example 9.2 | 1.1707 | 1.17073 | Pass | None |
| Thermodynamics.html / Unit 9 | Example 9.2 | 63.2% | 63.1578 | Pass | None |
| Thermodynamics.html / Unit 9 | Example 9.3 | 543.4 K | 543.434 | Pass | None |
| Thermodynamics.html / Unit 9 | Example 9.3 | 717.7 K | 717.658 | Pass | None |
| Thermodynamics.html / Unit 9 | Example 9.3 | 244.7 kJ/kg | 244.651 | Pass | None |
| Thermodynamics.html / Unit 9 | Example 9.3 | 585.3 kJ/kg | 585.254 | Pass | None |
| Thermodynamics.html / Unit 9 | Example 9.3 | 0.418 | 0.418026 | Pass | None |
| Thermodynamics.html / Unit 9 | Example 9.3 | 340.6 kJ/kg | 340.602 | Pass | None |
| Thermodynamics.html / Unit 9 | Example 9.3 | 44.8% | 44.7955 | Pass | None |
| Thermodynamics.html / Unit 10 | Example 10.1 | 3.03 kJ/kg | 3.0339 | Pass | None |
| Thermodynamics.html / Unit 10 | Example 10.1 | 387.47 | 387.474 | Pass | None |
| Thermodynamics.html / Unit 10 | Example 10.1 | 2728.6 kJ/kg | 2728.63 | Pass | None |
| Thermodynamics.html / Unit 10 | Example 10.1 | 710.1 kJ/kg | 710.098 | Pass | None |
| Thermodynamics.html / Unit 10 | Example 10.1 | 26.0% | 26.024 | Pass | None |
| Thermodynamics.html / Unit 10 | Example 10.2 | 149.0 kJ/kg | 149 | Pass | None |
| Thermodynamics.html / Unit 10 | Example 10.2 | 30.9 kJ/kg | 30.9 | Pass | None |
| Thermodynamics.html / Unit 10 | Example 10.2 | 4.82 | 4.82201 | Pass | None |
| Thermodynamics.html / Unit 10 | Example 10.3 | 179.9 kJ/kg | 179.9 | Pass | None |
| Thermodynamics.html / Unit 10 | Example 10.3 | 5.82 | 5.82201 | Pass | None |
| Thermodynamics.html / Unit 1 | Practice 1.1 | 298.15 K | 298.15 | Pass | None |
| Thermodynamics.html / Unit 1 | Practice 1.3 | 37.9% | 37.9111 | Pass | None |
| Thermodynamics.html / Unit 1 | Practice 1.4 | 3.6 GJ | 3.6 | Pass | None |
| Thermodynamics.html / Unit 1 | Practice 1.4 | 3600 MJ | 3600 | Pass | None |
| Thermodynamics.html / Unit 2 | Practice 2.1 | 99.61 °C | 99.61 | Pass | None |
| Thermodynamics.html / Unit 2 | Practice 2.3 | 104.8 kJ/kg | 104.8 | Pass | None |
| Thermodynamics.html / Unit 2 | Practice 2.4 | 2.077 kJ/(kg·K) | 2.07694 | Pass | None |
| Thermodynamics.html / Unit 3 | Practice 3.1 | 60 kJ | 60 | Pass | None |
| Thermodynamics.html / Unit 3 | Practice 3.2 | 15,708 W | 15708 | Pass | None |
| Thermodynamics.html / Unit 3 | Practice 3.2 | 15.7 kW | 15.708 | Pass | None |
| Thermodynamics.html / Unit 3 | Practice 3.3 | 900,000 J | 900000 | Pass | None |
| Thermodynamics.html / Unit 3 | Practice 3.3 | 900 kJ | 900 | Pass | None |
| Thermodynamics.html / Unit 3 | Practice 3.4 | 600 W | 600 | Pass | None |
| Thermodynamics.html / Unit 4 | Practice 4.1 | 66.8 kJ | 66.8 | Pass | None |
| Thermodynamics.html / Unit 4 | Practice 4.2 | 0.287 kJ/(kg·K) | 0.287 | Pass | None |
| Thermodynamics.html / Unit 4 | Practice 4.3 | 200 kJ | 200 | Pass | None |
| Thermodynamics.html / Unit 4 | Practice 4.4 | 1.40 | 1.39972 | Pass | None |
| Thermodynamics.html / Unit 5 | Practice 5.1 | 62.7 kW | 62.7 | Pass | None |
| Thermodynamics.html / Unit 5 | Practice 5.2 | 2800 kJ/kg | 2800 | Pass | None |
| Thermodynamics.html / Unit 5 | Practice 5.3 | 5000 J/kg | 5000 | Pass | None |
| Thermodynamics.html / Unit 5 | Practice 5.3 | 5 kJ/kg | 5 | Pass | None |
| Thermodynamics.html / Unit 5 | Practice 5.4 | 2 kg/s | 2 | Pass | None |
| Thermodynamics.html / Unit 6 | Practice 6.1 | 200 kJ | 200 | Pass | None |
| Thermodynamics.html / Unit 6 | Practice 6.2 | 3.5 | 3.5 | Pass | None |
| Thermodynamics.html / Unit 6 | Practice 6.3 | 11.96 | 11.9565 | Pass | None |
| Thermodynamics.html / Unit 6 | Practice 6.4 | 50% | 50 | Pass | None |
| Thermodynamics.html / Unit 7 | Practice 7.1 | 2.083 kJ/K | 2.08333 | Pass | None |
| Thermodynamics.html / Unit 7 | Practice 7.2 | 579.2 K | 579.209 | Pass | None |
| Thermodynamics.html / Unit 8 | Practice 8.1 | 9.09 kJ | 9.09091 | Pass | None |
| Thermodynamics.html / Unit 8 | Practice 8.2 | 21.4% | 21.4286 | Pass | None |
| Thermodynamics.html / Unit 9 | Practice 9.1 | 50.8% | 50.8343 | Pass | None |
| Thermodynamics.html / Unit 9 | Practice 9.3 | 3.7 | 3.71681 | Pass | None |
| Thermodynamics.html / Unit 10 | Practice 10.1 | 2018.6 kJ/kg | 2018.56 | Pass | None |
| Thermodynamics.html / Unit 10 | Practice 10.2 | 0.425% | 0.425433 | Pass | None |
| Thermodynamics.html / Unit 10 | Practice 10.3 | 140.8 kg/s | 140.826 | Pass | None |
| Thermodynamics.html / Exams | Exam problem 1 | 40.0% | 40 | Pass | None |
| Thermodynamics.html / Exams | Exam problem 2 | 3.98 kg | 3.98208 | Pass | None |
| Thermodynamics.html / Exams | Exam problem 3 | 2449.3 kJ/kg | 2449.26 | Pass | None |
| Thermodynamics.html / Exams | Exam problem 4 | 627 kJ | 627 | Pass | None |
| Thermodynamics.html / Exams | Exam problem 5 | 8000 kW | 8000 | Pass | None |
| Thermodynamics.html / Exams | Exam problem 6 | 66.7% | 66.6667 | Pass | None |
| Thermodynamics.html / Exams | Exam problem 7 | 3 kW | 3 | Pass | None |
| Thermodynamics.html / Exams | Exam problem 7 | 9 kW | 9 | Pass | None |
| Thermodynamics.html / Exams | Exam problem 8 | 0.697 kJ/(kg·K) | 0.696613 | Pass | None |
| Thermodynamics.html / Exams | Exam problem 9 | 350 kJ | 350 | Pass | None |
| Thermodynamics.html / Exams | Exam problem 10 | 58.5% | 58.4756 | Pass | None |
| Thermodynamics.html / Exams | Exam problem 11 | 4.0 | 4 | Pass | None |
| Thermodynamics.html / Exams | Exam problem 11 | 5.0 | 5 | Pass | None |
| Thermodynamics.html / Unit 9 | Misconception, Unit 9 | 41.8% | 41.8026 | Pass | None |
| Thermodynamics.html / Unit 10 | Misconception, Unit 10 | 0.425% | 0.425433 | Pass | None |
| Thermodynamics.html / Unit 1 | Try it 1.2 | −2500 J | -2500 | Pass | None |
| Thermodynamics.html / Unit 1 | Try it 1.2 | +5880 J | 5880 | Pass | None |
| Thermodynamics.html / Unit 1 | Try it 1.2 | +3380 J | 3380 | Pass | None |
| Thermodynamics.html / Unit 1 | Try it 1.3 | 4,875,000 Btu | 4.875e+06 | Pass | None |
| Thermodynamics.html / Unit 1 | Try it 1.3 | 3,900,000 Btu | 3.9e+06 | Pass | None |
| Thermodynamics.html / Unit 1 | Try it 1.3 | 975,000 Btu | 975000 | Pass | None |
| Thermodynamics.html / Unit 1 | Try it 1.3 | 20% | 20 | Pass | None |
| Thermodynamics.html / Unit 1 | Try it 1.3 | 43.7% | 43.7436 | Pass | None |
| Thermodynamics.html / Unit 2 | Try it 2.1 | 1.5 kg | 1.5 | Pass | None |
| Thermodynamics.html / Unit 2 | Try it 2.1 | 1098 kJ/kg | 1098 | Pass | None |
| Thermodynamics.html / Unit 2 | Try it 2.1 | 5490 kJ | 5490 | Pass | None |
| Thermodynamics.html / Unit 2 | Try it 2.2 | 2700 kJ/kg | 2700 | Pass | None |
| Thermodynamics.html / Unit 2 | Try it 2.3 | 344.4 kPa | 344.4 | Pass | None |
| Thermodynamics.html / Unit 2 | Try it 2.3 | 1.002 | 1.00174 | Pass | None |
| Thermodynamics.html / Unit 3 | Try it 3.1 | +48 kJ | 48 | Pass | None |
| Thermodynamics.html / Unit 3 | Try it 3.1 | +36 kJ | 36 | Pass | None |
| Thermodynamics.html / Unit 3 | Try it 3.1 | 12 kJ | 12 | Pass | None |
| Thermodynamics.html / Unit 3 | Try it 3.2 | 237.84 kPa | 237.841 | Pass | None |
| Thermodynamics.html / Unit 3 | Try it 3.2 | −22.70 kJ | -22.7049 | Pass | None |
| Thermodynamics.html / Unit 3 | Try it 3.3 | 90 W | 90 | Pass | None |
| Thermodynamics.html / Unit 3 | Try it 3.3 | 0.180 kWh | 0.18 | Pass | None |
| Thermodynamics.html / Unit 3 | Try it 3.3 | 60 W | 60 | Pass | None |
| Thermodynamics.html / Unit 3 | Try it 3.3 | 0.120 kWh | 0.12 | Pass | None |
| Thermodynamics.html / Unit 3 | Try it 3.3 | 0.060 kWh | 0.06 | Pass | None |
| Thermodynamics.html / Unit 4 | Try it 4.1 | 16.7 kJ | 16.7 | Pass | None |
| Thermodynamics.html / Unit 4 | Try it 4.1 | 1.00 K | 0.998804 | Pass | None |
| Thermodynamics.html / Unit 4 | Try it 4.1 | 19.0 °C | 18.9988 | Pass | None |
| Thermodynamics.html / Unit 4 | Try it 4.2 | 7 kJ | 7 | Pass | None |
| Thermodynamics.html / Unit 4 | Try it 4.2 | −19 kJ | -19 | Pass | None |
| Thermodynamics.html / Unit 4 | Try it 4.3 | −235.44 J | -235.44 | Pass | None |
| Thermodynamics.html / Unit 4 | Try it 4.3 | +220 J | 220.44 | Pass | None |
| Thermodynamics.html / Unit 5 | Try it 5.1 | 32 °C | 32 | Pass | None |
| Thermodynamics.html / Unit 5 | Try it 5.2 | 660 kW | 660 | Pass | None |
| Thermodynamics.html / Unit 5 | Try it 5.2 | 636 kW | 636 | Pass | None |
| Thermodynamics.html / Unit 5 | Try it 5.3 | 4 J/kg | 4 | Pass | None |
| Thermodynamics.html / Unit 5 | Try it 5.3 | 176.58 J/kg | 176.58 | Pass | None |
| Thermodynamics.html / Unit 5 | Try it 5.3 | 1.20 kW | 1.20232 | Pass | None |
| Thermodynamics.html / Unit 6 | Try it 6.1 | 58.3% | 58.3333 | Pass | None |
| Thermodynamics.html / Unit 6 | Try it 6.1 | 50.0% | 50 | Pass | None |
| Thermodynamics.html / Unit 6 | Try it 6.1 | 0.60 kJ | 0.6 | Pass | None |
| Thermodynamics.html / Unit 6 | Try it 6.2 | 4.00 kWh | 4 | Pass | None |
| Thermodynamics.html / Unit 6 | Try it 6.2 | 10.0 kWh | 10 | Pass | None |
| Thermodynamics.html / Unit 6 | Try it 6.2 | 7.875 | 7.875 | Pass | None |
| Thermodynamics.html / Unit 6 | Try it 6.2 | 1.78 kWh | 1.77778 | Pass | None |
| Thermodynamics.html / Unit 6 | Try it 6.2 | 2.22 kWh | 2.22222 | Pass | None |
| Thermodynamics.html / Unit 6 | Try it 6.3 | 0.60 MJ | 0.6 | Pass | None |
| Thermodynamics.html / Unit 6 | Try it 6.3 | 3.00 MJ | 3 | Pass | None |
| Thermodynamics.html / Unit 6 | Try it 6.3 | 3.60 MJ | 3.6 | Pass | None |
| Thermodynamics.html / Unit 6 | Try it 6.3 | 4.20 MJ | 4.2 | Pass | None |
| Thermodynamics.html / Unit 7 | Try it 7.1 | 320 kJ | 320 | Pass | None |
| Thermodynamics.html / Unit 7 | Try it 7.1 | −1.0013 kJ/K | -1.00131 | Pass | None |
| Thermodynamics.html / Unit 7 | Try it 7.1 | 1.1034 kJ/K | 1.10345 | Pass | None |
| Thermodynamics.html / Unit 7 | Try it 7.1 | 0.1021 kJ/K | 0.102143 | Pass | None |
| Thermodynamics.html / Unit 7 | Try it 7.2 | 445.8 K | 445.798 | Pass | None |
| Thermodynamics.html / Unit 7 | Try it 7.2 | 81.0% | 80.999 | Pass | None |
| Thermodynamics.html / Unit 7 | Try it 7.2 | 0.0745 kJ/(kg·K) | 0.0744872 | Pass | None |
| Thermodynamics.html / Unit 7 | Try it 7.3 | 300 m/s | 300 | Pass | None |
| Thermodynamics.html / Unit 7 | Try it 7.3 | 272 m/s | 272.029 | Pass | None |
| Thermodynamics.html / Unit 7 | Try it 7.3 | 80.0% | 80 | Pass | None |
| Thermodynamics.html / Unit 8 | Try it 8.1 | 200 kJ | 200 | Pass | None |
| Thermodynamics.html / Unit 8 | Try it 8.1 | 54.5 kJ | 54.5455 | Pass | None |
| Thermodynamics.html / Unit 8 | Try it 8.1 | 3.67 | 3.66667 | Pass | None |
| Thermodynamics.html / Unit 8 | Try it 8.2 | 100 kW | 100 | Pass | None |
| Thermodynamics.html / Unit 8 | Try it 8.2 | 120 kJ/kg | 120 | Pass | None |
| Thermodynamics.html / Unit 8 | Try it 8.2 | 55 kJ/kg | 55 | Pass | None |
| Thermodynamics.html / Unit 8 | Try it 8.2 | 130 kW | 130 | Pass | None |
| Thermodynamics.html / Unit 8 | Try it 8.2 | 30 kW | 30 | Pass | None |
| Thermodynamics.html / Unit 8 | Try it 8.3 | 20,900 kJ | 20900 | Pass | None |
| Thermodynamics.html / Unit 8 | Try it 8.3 | 1,570 kJ | 1569.5 | Pass | None |
| Thermodynamics.html / Unit 8 | Try it 8.3 | 1.57 MJ | 1.5695 | Pass | None |
| Thermodynamics.html / Unit 8 | Try it 8.3 | 2.99 MJ | 2.98571 | Pass | None |
| Thermodynamics.html / Unit 9 | Try it 9.1 | 56.5% | 56.4725 | Pass | None |
| Thermodynamics.html / Unit 9 | Try it 9.1 | 367 kJ/kg | 367.071 | Pass | None |
| Thermodynamics.html / Unit 9 | Try it 9.1 | 283 kJ/kg | 282.929 | Pass | None |
| Thermodynamics.html / Unit 9 | Try it 9.2 | 16 | 16 | Pass | None |
| Thermodynamics.html / Unit 9 | Try it 9.2 | 61.4% | 61.3805 | Pass | None |
| Thermodynamics.html / Unit 9 | Try it 9.3 | 250 kJ/kg | 250 | Pass | None |
| Thermodynamics.html / Unit 9 | Try it 9.3 | 360 kJ/kg | 360 | Pass | None |
| Thermodynamics.html / Unit 9 | Try it 9.3 | 110 kJ/kg | 110 | Pass | None |
| Thermodynamics.html / Unit 9 | Try it 9.3 | 0.694 | 0.694444 | Pass | None |
| Thermodynamics.html / Unit 9 | Try it 9.3 | 600 kJ/kg | 600 | Pass | None |
| Thermodynamics.html / Unit 9 | Try it 9.3 | 18.3% | 18.3333 | Pass | None |
| Thermodynamics.html / Unit 10 | Try it 10.1 | 3,052 kJ/kg | 3052 | Pass | None |
| Thermodynamics.html / Unit 10 | Try it 10.1 | 9,156 kW | 9156 | Pass | None |
| Thermodynamics.html / Unit 10 | Try it 10.1 | 1,030 kJ/kg | 1030 | Pass | None |
| Thermodynamics.html / Unit 10 | Try it 10.1 | 1,022 kJ/kg | 1022 | Pass | None |
| Thermodynamics.html / Unit 10 | Try it 10.1 | 3,066 kW | 3066 | Pass | None |
| Thermodynamics.html / Unit 10 | Try it 10.1 | 33.5% | 33.4862 | Pass | None |
| Thermodynamics.html / Unit 10 | Try it 10.2 | 0.807 | 0.806667 | Pass | None |
| Thermodynamics.html / Unit 10 | Try it 10.2 | 2,123 kJ/kg | 2122.55 | Pass | None |
| Thermodynamics.html / Unit 10 | Try it 10.2 | 19.3% | 19.3333 | Pass | None |
| Thermodynamics.html / Unit 10 | Try it 10.3 | 3.0 kW | 3 | Pass | None |
| Thermodynamics.html / Unit 10 | Try it 10.3 | 11.7 kW | 11.7 | Pass | None |
| Thermodynamics.html / Unit 10 | Try it 10.3 | 8.7 kW | 8.7 | Pass | None |
| Thermodynamics.html / Unit 10 | Try it 10.3 | 3.9 | 3.9 | Pass | None |
| Thermodynamics.html / Lab A | Sample calculation | 133.3 kPa | 133.333 | Pass | None |
| Thermodynamics.html / Lab B | Sample calculation | 334.4 kJ | 334.4 | Pass | None |
| Thermodynamics.html / Lab B | Sample calculation | 89.2% | 89.1733 | Pass | None |
| Thermodynamics.html / Lab C | Sample calculation | 22.9 °C | 22.8708 | Pass | None |
| Thermodynamics.html / Lab D | Sample calculation | 0.0203 | 0.0202733 | Pass | None |
| Thermodynamics.html / Lab D | Sample calculation | 0.00912 | 0.00911608 | Pass | None |
| Thermodynamics.html / Lab E | Sample calculation | 9.48 | 9.48387 | Pass | None |
| Thermodynamics.html / Lab F | Sample calculation | 0.88614 | 0.886135 | Pass | None |
| Thermodynamics.html / Lab F | Sample calculation | 2403.0 kJ/kg | 2402.97 | Pass | None |
| Thermodynamics.html / Lab F | Sample calculation | 26.0% | 26.024 | Pass | None |
| Thermodynamics.html / Lab F | Sample calculation | 140.8 kg/s | 140.826 | Pass | None |
| Thermodynamics.html / Lab A | Table row 2, column 2 | 133.3 | 133.333 | Pass | None |
| Thermodynamics.html / Lab A | Table row 3, column 2 | 200 | 200 | Pass | None |
| Thermodynamics.html / Lab B | Table row 1, column 2 | 334.4 | 334.4 | Pass | None |
| Thermodynamics.html / Lab B | Table row 2, column 2 | 375.0 | 375 | Pass | None |
| Thermodynamics.html / Lab B | Table row 3, column 2 | 89.2% | 89.1733 | Pass | None |
| Thermodynamics.html / Lab C | Table row 3, column 2 | 22.9 °C | 22.8708 | Pass | None |
| Thermodynamics.html / Lab D | Table row 1, column 3 | 0.0203 | 0.0202733 | Pass | None |
| Thermodynamics.html / Lab D | Table row 2, column 3 | 0.00912 | 0.00911608 | Pass | None |
| Thermodynamics.html / Lab E | Table row 1, column 2 | 9.48 | 9.48387 | Pass | None |
| Thermodynamics.html / Lab E | Table row 2, column 2 | 14.0 | 14 | Pass | None |
| Thermodynamics.html / Lab E | Table row 3, column 2 | 26.7 | 26.7273 | Pass | None |
| Thermodynamics.html / Lab F | Table row 1, column 2 | 3.03 | 3.0339 | Pass | None |
| Thermodynamics.html / Lab F | Table row 2, column 2 | 2728.6 | 2728.63 | Pass | None |
| Thermodynamics.html / Lab F | Table row 3, column 2 | 710.1 | 710.098 | Pass | None |
| Thermodynamics.html / Lab F | Table row 4, column 2 | 26.0% | 26.024 | Pass | None |
| Thermodynamics.html / Unit 1 | Quiz question 1.5 | 0.001 m³/kg | 0.001 | Pass | None |
| Thermodynamics.html / Unit 1 | Quiz question 1.8 | 260.00 K | 260 | Pass | None |
| Thermodynamics.html / Unit 1 | Quiz question 1.9 | 13 K | 13 | Pass | None |
| Thermodynamics.html / Unit 1 | Quiz question 1.10 | 400.15 | 400.15 | Pass | None |
| Thermodynamics.html / Unit 1 | Quiz question 1.10 | 300.15 | 300.15 | Pass | None |
| Thermodynamics.html / Unit 1 | Quiz question 1.11 | 308 kPa | 308 | Pass | None |
| Thermodynamics.html / Unit 1 | Quiz question 1.12 | 30 kPa | 30 | Pass | None |
| Thermodynamics.html / Unit 1 | Quiz question 1.15 | 360 J | 360 | Pass | None |
| Thermodynamics.html / Unit 1 | Quiz question 1.16 | 1.96 kJ | 1.96 | Pass | None |
| Thermodynamics.html / Unit 1 | Quiz question 1.17 | 2700 kJ | 2700 | Pass | None |
| Thermodynamics.html / Unit 1 | Quiz question 1.18 | 40% | 40 | Pass | None |
| Thermodynamics.html / Unit 1 | Quiz question 1.19 | 40% | 40 | Pass | None |
| Thermodynamics.html / Unit 1 | Quiz question 1.20 | 20% | 20 | Pass | None |
| Thermodynamics.html / Unit 2 | Quiz question 2.6 | 0.25 | 0.25 | Pass | None |
| Thermodynamics.html / Unit 2 | Quiz question 2.7 | 7.0 kg | 7 | Pass | None |
| Thermodynamics.html / Unit 2 | Quiz question 2.8 | 700 kJ/kg | 700 | Pass | None |
| Thermodynamics.html / Unit 2 | Quiz question 2.9 | 0.20 | 0.2 | Pass | None |
| Thermodynamics.html / Unit 2 | Quiz question 2.10 | 1 | 1 | Pass | None |
| Thermodynamics.html / Unit 2 | Quiz question 2.14 | 340 | 340 | Pass | None |
| Thermodynamics.html / Unit 2 | Quiz question 2.16 | 0.50 kg | 0.5 | Pass | None |
| Thermodynamics.html / Unit 2 | Quiz question 2.17 | 0.297 kJ/(kg·K) | 0.296929 | Pass | None |
| Thermodynamics.html / Unit 2 | Quiz question 2.18 | 20% | 20 | Pass | None |
| Thermodynamics.html / Unit 2 | Quiz question 2.19 | 0.90 | 0.9 | Pass | None |
| Thermodynamics.html / Unit 3 | Quiz question 3.2 | +24 kJ | 24 | Pass | None |
| Thermodynamics.html / Unit 3 | Quiz question 3.3 | −36 kJ | -36 | Pass | None |
| Thermodynamics.html / Unit 3 | Quiz question 3.7 | 36 kJ | 36 | Pass | None |
| Thermodynamics.html / Unit 3 | Quiz question 3.8 | +99 kJ | 98.8751 | Pass | None |
| Thermodynamics.html / Unit 3 | Quiz question 3.10 | 50 kPa | 50 | Pass | None |
| Thermodynamics.html / Unit 3 | Quiz question 3.12 | 754 W | 753.982 | Pass | None |
| Thermodynamics.html / Unit 3 | Quiz question 3.13 | 14.4 kJ | 14.4 | Pass | None |
| Thermodynamics.html / Unit 3 | Quiz question 3.15 | 30 W | 30 | Pass | None |
| Thermodynamics.html / Unit 3 | Quiz question 3.17 | 120 W | 120 | Pass | None |
| Thermodynamics.html / Unit 4 | Quiz question 4.1 | 105 kJ | 105 | Pass | None |
| Thermodynamics.html / Unit 4 | Quiz question 4.2 | 65 kJ | 65 | Pass | None |
| Thermodynamics.html / Unit 4 | Quiz question 4.3 | 40 kJ | 40 | Pass | None |
| Thermodynamics.html / Unit 4 | Quiz question 4.6 | 90 kJ | 90 | Pass | None |
| Thermodynamics.html / Unit 4 | Quiz question 4.8 | 72 kJ | 72 | Pass | None |
| Thermodynamics.html / Unit 4 | Quiz question 4.11 | 10 kJ | 10 | Pass | None |
| Thermodynamics.html / Unit 4 | Quiz question 4.13 | −32 kJ | -32 | Pass | None |
| Thermodynamics.html / Unit 4 | Quiz question 4.14 | 125.4 kJ | 125.4 | Pass | None |
| Thermodynamics.html / Unit 4 | Quiz question 4.15 | 167 kJ | 167 | Pass | None |
| Thermodynamics.html / Unit 4 | Quiz question 4.16 | 160 J | 160 | Pass | None |
| Thermodynamics.html / Unit 4 | Quiz question 4.17 | 1.962 kJ | 1.962 | Pass | None |
| Thermodynamics.html / Unit 4 | Quiz question 4.18 | 4 kJ | 4 | Pass | None |
| Thermodynamics.html / Unit 4 | Quiz question 4.19 | 50 kJ | 50 | Pass | None |
| Thermodynamics.html / Unit 5 | Quiz question 5.1 | 1.00 kg/s | 1 | Pass | None |
| Thermodynamics.html / Unit 5 | Quiz question 5.2 | 20 kg/s | 20 | Pass | None |
| Thermodynamics.html / Unit 5 | Quiz question 5.8 | 100 m/s | 100 | Pass | None |
| Thermodynamics.html / Unit 5 | Quiz question 5.10 | 270 kW | 270 | Pass | None |
| Thermodynamics.html / Unit 5 | Quiz question 5.11 | 44 kW | 44 | Pass | None |
| Thermodynamics.html / Unit 5 | Quiz question 5.12 | 16 kW | 16 | Pass | None |
| Thermodynamics.html / Unit 5 | Quiz question 5.16 | 30 kJ/kg | 30 | Pass | None |
| Thermodynamics.html / Unit 5 | Quiz question 5.17 | 35 °C | 35 | Pass | None |
| Thermodynamics.html / Unit 5 | Quiz question 5.19 | 0.245 kJ/kg | 0.24525 | Pass | None |
| Thermodynamics.html / Unit 6 | Quiz question 6.1 | 280 J | 280 | Pass | None |
| Thermodynamics.html / Unit 6 | Quiz question 6.2 | 300 J | 300 | Pass | None |
| Thermodynamics.html / Unit 6 | Quiz question 6.3 | 40% | 40 | Pass | None |
| Thermodynamics.html / Unit 6 | Quiz question 6.4 | 44.4% | 44.4444 | Pass | None |
| Thermodynamics.html / Unit 6 | Quiz question 6.5 | 14.4% | 14.3616 | Pass | None |
| Thermodynamics.html / Unit 6 | Quiz question 6.9 | 3.60 kW | 3.6 | Pass | None |
| Thermodynamics.html / Unit 6 | Quiz question 6.10 | 3.0 | 3 | Pass | None |
| Thermodynamics.html / Unit 6 | Quiz question 6.11 | 3.3 | 3.3 | Pass | None |
| Thermodynamics.html / Unit 6 | Quiz question 6.12 | 0.667 kW | 0.666667 | Pass | None |
| Thermodynamics.html / Unit 6 | Quiz question 6.13 | 9.0 | 9 | Pass | None |
| Thermodynamics.html / Unit 6 | Quiz question 6.18 | 40% | 40 | Pass | None |
| Thermodynamics.html / Unit 6 | Quiz question 6.18 | 50% | 50 | Pass | None |
| Thermodynamics.html / Unit 6 | Quiz question 6.20 | 800 J | 800 | Pass | None |
| Thermodynamics.html / Unit 7 | Quiz question 7.2 | 0.050 kJ/K | 0.05 | Pass | None |
| Thermodynamics.html / Unit 7 | Quiz question 7.4 | 0.167 kJ/K | 0.166667 | Pass | None |
| Thermodynamics.html / Unit 7 | Quiz question 7.6 | 0.438 kJ/K | 0.437572 | Pass | None |
| Thermodynamics.html / Unit 7 | Quiz question 7.7 | −0.199 kJ/(kg·K) | -0.198933 | Pass | None |
| Thermodynamics.html / Unit 7 | Quiz question 7.8 | 0.405 kJ/(kg·K) | 0.405465 | Pass | None |
| Thermodynamics.html / Unit 7 | Quiz question 7.10 | 600 K | 600 | Pass | None |
| Thermodynamics.html / Unit 7 | Quiz question 7.12 | 60.0 kJ/kg | 60 | Pass | None |
| Thermodynamics.html / Unit 7 | Quiz question 7.13 | 80.0% | 80 | Pass | None |
| Thermodynamics.html / Unit 7 | Quiz question 7.14 | 76.9% | 76.9231 | Pass | None |
| Thermodynamics.html / Unit 7 | Quiz question 7.15 | 81% | 81 | Pass | None |
| Thermodynamics.html / Unit 7 | Quiz question 7.19 | 0.060 kW/K | 0.06 | Pass | None |
| Thermodynamics.html / Unit 8 | Quiz question 8.2 | 100 kJ | 100 | Pass | None |
| Thermodynamics.html / Unit 8 | Quiz question 8.3 | 2.0 | 2 | Pass | None |
| Thermodynamics.html / Unit 8 | Quiz question 8.4 | 0 kJ | 0 | Pass | None |
| Thermodynamics.html / Unit 8 | Quiz question 8.5 | 12 kJ | 12 | Pass | None |
| Thermodynamics.html / Unit 8 | Quiz question 8.6 | 24.8 kJ | 24.8 | Pass | None |
| Thermodynamics.html / Unit 8 | Quiz question 8.7 | 11.8 kW | 11.8 | Pass | None |
| Thermodynamics.html / Unit 8 | Quiz question 8.9 | 35 kJ/kg | 35 | Pass | None |
| Thermodynamics.html / Unit 8 | Quiz question 8.10 | 0.80 kJ/kg | 0.8 | Pass | None |
| Thermodynamics.html / Unit 8 | Quiz question 8.11 | 0.196 kJ/kg | 0.1962 | Pass | None |
| Thermodynamics.html / Unit 8 | Quiz question 8.12 | 40 kW | 40 | Pass | None |
| Thermodynamics.html / Unit 8 | Quiz question 8.13 | 11 kW | 11 | Pass | None |
| Thermodynamics.html / Unit 8 | Quiz question 8.15 | 55% | 55 | Pass | None |
| Thermodynamics.html / Unit 8 | Quiz question 8.16 | 40% | 40 | Pass | None |
| Thermodynamics.html / Unit 8 | Quiz question 8.19 | −20 kJ | -20 | Pass | None |
| Thermodynamics.html / Unit 9 | Quiz question 9.5 | 300 kPa | 300 | Pass | None |
| Thermodynamics.html / Unit 9 | Quiz question 9.6 | 9 | 9 | Pass | None |
| Thermodynamics.html / Unit 9 | Quiz question 9.7 | 60% | 60.1893 | Pass | None |
| Thermodynamics.html / Unit 9 | Quiz question 9.9 | 2.30 | 2.3 | Pass | None |
| Thermodynamics.html / Unit 9 | Quiz question 9.11 | 0.60 | 0.6 | Pass | None |
| Thermodynamics.html / Unit 9 | Quiz question 9.12 | 8 | 8 | Pass | None |
| Thermodynamics.html / Unit 9 | Quiz question 9.20 | 195 kJ/kg | 195 | Pass | None |
| Thermodynamics.html / Unit 10 | Quiz question 10.3 | 4.0 kJ/kg | 4 | Pass | None |
| Thermodynamics.html / Unit 10 | Quiz question 10.4 | 900 kJ/kg | 900 | Pass | None |
| Thermodynamics.html / Unit 10 | Quiz question 10.5 | 35.2% | 35.2258 | Pass | None |
| Thermodynamics.html / Unit 10 | Quiz question 10.10 | 0.857 | 0.857143 | Pass | None |
| Thermodynamics.html / Unit 10 | Quiz question 10.14 | 3.0 | 3 | Pass | None |
| Thermodynamics.html / Unit 10 | Quiz question 10.15 | 3.6 kW | 3.6 | Pass | None |
| Thermodynamics.html / Unit 10 | Quiz question 10.16 | 3.8 | 3.8 | Pass | None |

## 3. Second routes and planted errors

| File / Section | Item Checked | Published Value | Recalculated Value | Status (Pass / Fail) | Fix Required |
|---|---|---|---|---|---|
| checks.py / second route | Rankine efficiency from heat rejected, 1 − (h4 − h1)/q_in | agrees | agrees | Pass | None |
| checks.py / second route | Rankine efficiency against the audit value 26.0240% | agrees | agrees | Pass | None |
| checks.py / second route | Brayton efficiency from the states against 1 − r^((1−k)/k) | agrees | agrees | Pass | None |
| checks.py / second route | Otto efficiency state by state against 1 − r^(1−k) | agrees | agrees | Pass | None |
| checks.py / second route | Diesel efficiency state by state against the closed form | agrees | agrees | Pass | None |
| checks.py / second route | polytropic work by integration against (p2V2 − p1V1)/(1 − n) | agrees | agrees | Pass | None |
| checks.py / second route | n = 1 limit of the polytropic work is p1V1 ln(V2/V1) | agrees | agrees | Pass | None |
| checks.py / second route | exergy destroyed in Example 8.2 = exergy of the heat at 800 K less that at 300 K | agrees | agrees | Pass | None |
| checks.py / second route | net Brayton work peaks inside the range of pressure ratios, at (T3/T1)^(k/2(k−1)) | agrees | agrees | Pass | None |
| checks.py / second route | intercooling alone: more net work, lower efficiency | agrees | agrees | Pass | None |
| checks.py / second route | a 2000 K flame warming water to 60 °C loses most of its exergy | agrees | agrees | Pass | None |
| checks.py / planted error | old isentropic definition back (en) | must be caught | caught | Pass | None |
| checks.py / planted error | old isentropic definition back (he) | must be caught | caught | Pass | None |
| checks.py / planted error | closed-system limit removed from the Unit 1 energy statement (ar) | must be caught | caught | Pass | None |
| checks.py / planted error | unit conversion dropped: 2π × 50 × 50 = 15.7 kW | must be caught | caught | Pass | None |
| checks.py / planted error | wrong unit: 15,708 kW | must be caught | caught | Pass | None |
| checks.py / planted error | wrong exponent: 8^(−0.4) becomes 8^(−0.3) | must be caught | caught | Pass | None |
| checks.py / planted error | one digit changed in the state 4 calculation (fr) | must be caught | caught | Pass | None |
| checks.py / planted error | Rankine efficiency 26.0% to 28.0% in the lab table (it) | must be caught | caught | Pass | None |
| checks.py / planted error | lab cells swapped, first half | must be caught | caught | Pass | None |
| checks.py / planted error | lab cells swapped, second half | must be caught | caught | Pass | None |
| checks.py / planted error | Try it answer changed | must be caught | caught | Pass | None |
| checks.py / planted error | exam answer changed (es) | must be caught | caught | Pass | None |
| checks.py / planted error | Sources moved out of the course container | must be caught | caught | Pass | None |
| checks.py / planted error | old kinetic term in the text line | must be caught | caught | Pass | None |
| checks.py / planted error | dotted Q outside its equation (ar) | must be caught | caught | Pass | None |
| checks.py / planted error | dead DOE address back in Source #28 (en) | must be caught | caught | Pass | None |
| checks.py / planted error | dead DOE address back in Source #28 (ar) | must be caught | caught | Pass | None |
| checks.py / planted error | changed right answer, Q7.10 | must be caught | caught | Pass | None |
| checks.py / planted error | one digit changed in an Arabic right answer, Q3.12 | must be caught | caught | Pass | None |
