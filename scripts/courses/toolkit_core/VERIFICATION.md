# Shared toolkit panels (TOOLKIT-001): verification

Written by `gate.py --table`. Run the gate before review of every course build or translation that has one of the four panels.

| File / Section | Item Checked | Published Value | Recalculated Value | Status (Pass / Fail) | Fix Required |
|---|---|---|---|---|---|
| tk-explog | ln(x²√y) at x = -1, y = 1 | 2 ln\|x\| + ½ ln y | 0.000000 | Pass | None |
| tk-explog | ln(x²√y) at x = -2, y = 4 | 2 ln\|x\| + ½ ln y | 2.079442 | Pass | None |
| tk-explog | ln(x²√y) at x = 2, y = 4 | 2 ln\|x\| + ½ ln y | 2.079442 | Pass | None |
| tk-explog | ln(x²√y) at x = 0.3, y = 7 | 2 ln\|x\| + ½ ln y | -1.434991 | Pass | None |
| tk-explog | x = 0, y = 0 and y < 0 have no value | x ≠ 0, y > 0 | 3 of 3 refused | Pass | None |
| tk-explog | 100e^(0.05t) = 200 | t ≈ 13.86 | 13.86 | Pass | None |
| tk-explog | e^(3x) = 5 | x = (ln 5)/3 ≈ 0.536 | 0.536 | Pass | None |
| tk-prop | wind speed 5 to 10 m/s, same air and area | 8 times as much | 8 | Pass | None |
| tk-prop | gravity one quarter | r = 2R: one Earth radius above the surface | 2 | Pass | None |
| tk-prop | pendulum four times longer | It doubles: √4 = 2. | 2 | Pass | None |
| tk-prop | turbine radius doubled | It becomes 4 times as large. | 4 | Pass | None |
| tk-prop | mass on a spring times four | It doubles: √4 = 2. | 2 | Pass | None |
| tk-prop | the factor 4 needs the same air and wind | stated | 2 in air half as dense | Pass | None |
| tk-prop | the pendulum law fails for wide swings | small swings | 18% longer at 90° | Pass | None |
| tk-antideriv | displacement for v = 4t − t², 0 to 3 s | 9 m | 9.000000 | Pass | None |
| tk-antideriv | the start x₀ is not part of the displacement | Δx | x(3) − x(0) = 9 for any x₀ | Pass | None |
| tk-antideriv | stretching a spring, k = 50 N/m, 0.20 m | ½ × 50 × 0.20² = 1.0 J | 1.0000 J | Pass | None |
| tk-antideriv | work done by the spring itself | −½kx² | -1.0000 J | Pass | None |
| tk-antideriv | power rule, n = 2, 1 to 3 | tⁿ⁺¹/(n + 1) | 8.666667 | Pass | None |
| tk-antideriv | power rule, n = -2, 1 to 3 | tⁿ⁺¹/(n + 1) | 0.666667 | Pass | None |
| tk-antideriv | power rule, n = 0.5, 1 to 3 | tⁿ⁺¹/(n + 1) | 2.797435 | Pass | None |
| tk-antideriv | power rule, n = -0.5, 1 to 3 | tⁿ⁺¹/(n + 1) | 1.464102 | Pass | None |
| tk-antideriv | ∫dt/t from −3 to −1 | ln\|t\| | -1.098612 | Pass | None |
| tk-antideriv | ∫₀² (3t² + 1) dt | (8 + 2) − 0 = 10 | 10 | Pass | None |
| tk-heat | 250.0 g of water, 20.0 to 30.0 °C | q = 1.05 × 10⁴ J (+10.5 kJ) | 10.46 | Pass | None |
| tk-heat | metal in water | c = 0.44 J/(g·°C) | 0.440421 | Pass | None |
| tk-heat | 500 J into 25.0 g of water | 500 ÷ (25.0 × 4.184) = 4.78 °C | 4.78011 | Pass | None |
| tk-heat | 200 J released | q = −200 J | -200 | Pass | None |
| tk-heat | 1500 J into 50.0 g of metal | 1500 ÷ (50.0 × 20.0) = 1.5 J/(g·°C) | 1.5 | Pass | None |
| tk-heat | 4.184 kJ into 100.0 g of water | ΔT = 4184 ÷ (100.0 × 4.184) = 10.0 °C → 30.0 °C | 30 | Pass | None |
| tk-heat | q₁ + q₂ for the metal example | 0 | 0 | Pass | None |
| tk-heat | a cup that takes up heat changes the answer | add a term | 0.48 instead of 0.44 | Pass | None |
| tk-explog | conditions and results in en | 11 lines | all there | Pass | None |
| tk-explog | conditions and results in fr | 11 lines | all there | Pass | None |
| tk-explog | conditions and results in es | 11 lines | all there | Pass | None |
| tk-explog | conditions and results in ar | 11 lines | all there | Pass | None |
| tk-explog | conditions and results in it | 11 lines | all there | Pass | None |
| tk-explog | conditions and results in he | 11 lines | all there | Pass | None |
| tk-prop | conditions and results in en | 11 lines | all there | Pass | None |
| tk-prop | conditions and results in fr | 11 lines | all there | Pass | None |
| tk-prop | conditions and results in es | 11 lines | all there | Pass | None |
| tk-prop | conditions and results in ar | 11 lines | all there | Pass | None |
| tk-prop | conditions and results in it | 11 lines | all there | Pass | None |
| tk-prop | conditions and results in he | 11 lines | all there | Pass | None |
| tk-antideriv | conditions and results in en | 13 lines | all there | Pass | None |
| tk-antideriv | conditions and results in fr | 13 lines | all there | Pass | None |
| tk-antideriv | conditions and results in es | 13 lines | all there | Pass | None |
| tk-antideriv | conditions and results in ar | 13 lines | all there | Pass | None |
| tk-antideriv | conditions and results in it | 13 lines | all there | Pass | None |
| tk-antideriv | conditions and results in he | 13 lines | all there | Pass | None |
| tk-heat | conditions and results in en | 12 lines | all there | Pass | None |
| tk-heat | conditions and results in fr | 12 lines | all there | Pass | None |
| tk-heat | conditions and results in es | 12 lines | all there | Pass | None |
| tk-heat | conditions and results in ar | 12 lines | all there | Pass | None |
| tk-heat | conditions and results in it | 12 lines | all there | Pass | None |
| tk-heat | conditions and results in he | 12 lines | all there | Pass | None |
| Aerospace_Structures tk-explog, course paragraph | t = 8^(1/3) = 2 | 2 | 2 | Pass | None |
| Avionics_Systems_Engineering tk-explog, course paragraph | r = 8^(1/3) = 2 | 2 | 2 | Pass | None |
| Avionics_Systems_Engineering tk-explog, course paragraph | R = 1/2.718 = 0.368 | 0.368 | 0.368 | Pass | None |
| Avionics_Systems_Engineering tk-explog, course paragraph | 10 log₁₀ 100 = 20 | 20 | 20 | Pass | None |
| Avionics_Systems_Engineering tk-prop, course paragraph | 100 | 100 | 100 | Pass | None |
| Heat_Transfer tk-explog, course paragraph | r = 8^(1/3) = 2 | 2 | 2 | Pass | None |
| Heat_Transfer tk-explog, course paragraph | e = 2.718 | 2.718 | 2.718 | Pass | None |
| Heat_Transfer tk-prop, course paragraph | 16 | 16 | 16 | Pass | None |
| Numerical_Methods tk-explog, course paragraph | t = 8^(1/3) = 2 | 2 | 2 | Pass | None |
| Numerical_Methods tk-explog, course paragraph | n = ln 0.001/ln 0.5 = 9.97 | 9.97 | 9.97 | Pass | None |
| Numerical_Methods tk-prop, course paragraph | 1/4 | 4 | 4 | Pass | None |
| Orbital_Mechanics tk-explog, course paragraph | r = 8^(1/3) = 2 | 2 | 2 | Pass | None |
| Probability_Statistics tk-explog, course paragraph | t = 8^(1/3) = 2 | 2 | 2 | Pass | None |
| Probability_Statistics tk-explog, course paragraph | n = ln 0.05/ln 0.98 = 148.3 | 148.3 | 148.3 | Pass | None |
| Propulsion tk-explog, course paragraph | 10^0.2857 = 1.93 | 1.93 | 1.93 | Pass | None |
| Propulsion tk-explog, course paragraph | = 10^0.2857 | 0.2857 | 0.2857 | Pass | None |
| Propulsion tk-explog, course paragraph | 1.8^3.5 = 7.82 | 7.82 | 7.82 | Pass | None |
| Spacecraft_Design tk-explog, course paragraph | r = 8^(1/3) = 2 | 2 | 2 | Pass | None |
| Spacecraft_Design tk-explog, course paragraph | 10 log₁₀ 100 = 20 | 20 | 20 | Pass | None |
| Spacecraft_Design tk-prop, course paragraph | 16 | 16 | 16 | Pass | None |
| Sustainable_Aviation tk-explog, course paragraph | r = 8^(1/3) = 2 | 2 | 2 | Pass | None |
| Sustainable_Aviation tk-explog, course paragraph | n = ln 2/ln 1.03 = 0.69315 | 0.69315 | 0.69315 | Pass | None |
| Sustainable_Aviation tk-explog, course paragraph | 0.69315/0.029559 | 0.029559 | 0.029559 | Pass | None |
| Sustainable_Aviation tk-explog, course paragraph | = 23.4 | 23.4 | 23.4 | Pass | None |
| Sustainable_Aviation tk-explog, course paragraph | 10 log₁₀ 2 = 3.01 | 3.01 | 3.01 | Pass | None |
| Orbital_Mechanics tk-prop, course paragraph | a made four times larger, T eight times longer | 8 | 8 | Pass | None |
| Heat_Transfer tk-prop, course paragraph | twice the insulation, half the heat | 0.5 | 0.5 | Pass | None |
| Probability_Statistics tk-prop, course paragraph | four times the data, half the standard error | 0.5 | 0.5 | Pass | None |
| Spacecraft_Design tk-prop, course paragraph | twice as far, a quarter of the sunlight | 0.25 | 0.25 | Pass | None |
| Sustainable_Aviation tk-prop, course paragraph | twice the aspect ratio, half the induced drag | 0.5 | 0.5 | Pass | None |
| extras.json | numbers of every course paragraph, each translation against the English | the same | the same | Pass | None |
| inventory.json | pages that hold a general panel | 127 pages, 22 courses | 127 pages, 22 courses | Pass | None |
| Aerodynamics_I, en | tk-explog, tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Aerospace_Structures, en | tk-explog, tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Aerospace_Structures, fr | tk-explog, tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Aerospace_Structures, es | tk-explog, tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Aerospace_Structures, ar | tk-explog, tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Aerospace_Structures, it | tk-explog, tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Aerospace_Structures, he | tk-explog, tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Aircraft_Performance, en | tk-explog, tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Aircraft_Performance, fr | tk-explog, tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Aircraft_Performance, es | tk-explog, tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Aircraft_Performance, ar | tk-explog, tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Aircraft_Performance, it | tk-explog, tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Aircraft_Performance, he | tk-explog, tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Avionics_Systems_Engineering, en | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Avionics_Systems_Engineering, fr | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Avionics_Systems_Engineering, es | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Avionics_Systems_Engineering, ar | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Avionics_Systems_Engineering, it | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Avionics_Systems_Engineering, he | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Calculus_II, en | tk-explog | as the source | as the source | Pass | None |
| Calculus_II, fr | tk-explog | as the source | as the source | Pass | None |
| Calculus_II, es | tk-explog | as the source | as the source | Pass | None |
| Calculus_II, ar | tk-explog | as the source | as the source | Pass | None |
| Calculus_II, it | tk-explog | as the source | as the source | Pass | None |
| Calculus_II, he | tk-explog | as the source | as the source | Pass | None |
| Circuits, en | tk-explog | as the source | as the source | Pass | None |
| Circuits, fr | tk-explog | as the source | as the source | Pass | None |
| Circuits, es | tk-explog | as the source | as the source | Pass | None |
| Circuits, ar | tk-explog | as the source | as the source | Pass | None |
| Circuits, it | tk-explog | as the source | as the source | Pass | None |
| Circuits, he | tk-explog | as the source | as the source | Pass | None |
| Dynamics, en | tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Dynamics, fr | tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Dynamics, es | tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Dynamics, ar | tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Dynamics, it | tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Dynamics, he | tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Flight_Dynamics_Controls, en | tk-explog | as the source | as the source | Pass | None |
| Flight_Dynamics_Controls, fr | tk-explog | as the source | as the source | Pass | None |
| Flight_Dynamics_Controls, es | tk-explog | as the source | as the source | Pass | None |
| Flight_Dynamics_Controls, ar | tk-explog | as the source | as the source | Pass | None |
| Flight_Dynamics_Controls, it | tk-explog | as the source | as the source | Pass | None |
| Flight_Dynamics_Controls, he | tk-explog | as the source | as the source | Pass | None |
| Fluid_Mechanics, en | tk-explog, tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Fluid_Mechanics, fr | tk-explog, tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Fluid_Mechanics, es | tk-explog, tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Fluid_Mechanics, ar | tk-explog, tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Fluid_Mechanics, it | tk-explog, tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Fluid_Mechanics, he | tk-explog, tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| General_Chemistry_I, en | tk-heat | as the source | as the source | Pass | None |
| General_Chemistry_I, fr | tk-heat | as the source | as the source | Pass | None |
| General_Chemistry_I, es | tk-heat | as the source | as the source | Pass | None |
| General_Chemistry_I, ar | tk-heat | as the source | as the source | Pass | None |
| General_Chemistry_I, it | tk-heat | as the source | as the source | Pass | None |
| General_Chemistry_I, he | tk-heat | as the source | as the source | Pass | None |
| Heat_Transfer, en | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Heat_Transfer, fr | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Heat_Transfer, es | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Heat_Transfer, ar | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Heat_Transfer, it | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Heat_Transfer, he | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Mechanics_of_Materials, en | tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Mechanics_of_Materials, fr | tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Mechanics_of_Materials, es | tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Mechanics_of_Materials, ar | tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Mechanics_of_Materials, it | tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Mechanics_of_Materials, he | tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Numerical_Methods, en | tk-explog, tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Numerical_Methods, fr | tk-explog, tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Numerical_Methods, es | tk-explog, tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Numerical_Methods, ar | tk-explog, tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Numerical_Methods, it | tk-explog, tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Numerical_Methods, he | tk-explog, tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Orbital_Mechanics, en | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Orbital_Mechanics, fr | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Orbital_Mechanics, es | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Orbital_Mechanics, ar | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Orbital_Mechanics, it | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Orbital_Mechanics, he | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Physics_I, en | tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Physics_I, fr | tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Physics_I, es | tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Physics_I, ar | tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Physics_I, it | tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Physics_I, he | tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Physics_II, en | tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Physics_II, fr | tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Physics_II, es | tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Physics_II, ar | tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Physics_II, it | tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Physics_II, he | tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Probability_Statistics, en | tk-explog, tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Probability_Statistics, fr | tk-explog, tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Probability_Statistics, es | tk-explog, tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Probability_Statistics, ar | tk-explog, tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Probability_Statistics, it | tk-explog, tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Probability_Statistics, he | tk-explog, tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Propulsion, en | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Propulsion, fr | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Propulsion, es | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Propulsion, ar | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Propulsion, it | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Propulsion, he | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Spacecraft_Design, en | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Spacecraft_Design, fr | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Spacecraft_Design, es | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Spacecraft_Design, ar | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Spacecraft_Design, it | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Spacecraft_Design, he | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Statics, en | tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Statics, fr | tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Statics, es | tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Statics, ar | tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Statics, it | tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Statics, he | tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Sustainable_Aviation, en | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Sustainable_Aviation, fr | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Sustainable_Aviation, es | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Sustainable_Aviation, ar | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Sustainable_Aviation, it | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Sustainable_Aviation, he | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Thermodynamics, en | tk-explog, tk-prop, tk-antideriv, tk-heat | as the source | as the source | Pass | None |
| Thermodynamics, fr | tk-explog, tk-prop, tk-antideriv, tk-heat | as the source | as the source | Pass | None |
| Thermodynamics, es | tk-explog, tk-prop, tk-antideriv, tk-heat | as the source | as the source | Pass | None |
| Thermodynamics, ar | tk-explog, tk-prop, tk-antideriv, tk-heat | as the source | as the source | Pass | None |
| Thermodynamics, it | tk-explog, tk-prop, tk-antideriv, tk-heat | as the source | as the source | Pass | None |
| Thermodynamics, he | tk-explog, tk-prop, tk-antideriv, tk-heat | as the source | as the source | Pass | None |
| struct builder | 3 panels after all course changes | as the source | as the source | Pass | None |
| perf builder | 3 panels after all course changes | as the source | as the source | Pass | None |
| fluids builder | 3 panels after all course changes | as the source | as the source | Pass | None |
| aero1 builder | 3 panels after all course changes | as the source | as the source | Pass | None |
| numerics builder | 3 panels after all course changes | as the source | as the source | Pass | None |
| probstat builder | 3 panels after all course changes | as the source | as the source | Pass | None |
| orbit builder | 2 panels after all course changes | as the source | as the source | Pass | None |
| prop builder | 2 panels after all course changes | as the source | as the source | Pass | None |
| heat builder | 2 panels after all course changes | as the source | as the source | Pass | None |
| scdesign builder | 2 panels after all course changes | as the source | as the source | Pass | None |
| avionics builder | 2 panels after all course changes | as the source | as the source | Pass | None |
| sustain builder | 2 panels after all course changes | as the source | as the source | Pass | None |
| thermo builder | 4 panels after all course changes | as the source | as the source | Pass | None |
| fdc builder | 1 panels after all course changes | as the source | as the source | Pass | None |
| circuits builder | 1 panels after all course changes | as the source | as the source | Pass | None |
| statics builder | 2 panels after all course changes | as the source | as the source | Pass | None |
| mom builder | 2 panels after all course changes | as the source | as the source | Pass | None |
| dynamics builder | 2 panels after all course changes | as the source | as the source | Pass | None |
| phys2 builder | 2 panels after all course changes | as the source | as the source | Pass | None |
| phys1 builder | 2 panels after all course changes | as the source | as the source | Pass | None |
| calc2 builder | 1 panels after all course changes | as the source | as the source | Pass | None |
| chem1 builder | 1 panels after all course changes | as the source | as the source | Pass | None |
| builders | every course with a panel has its builder in this gate | none left out | none left out | Pass | None |
238 rows, 273 published panels, 0 problems; 12 of 12 planted errors caught
