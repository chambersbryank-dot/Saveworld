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
| extras.json | numbers of every course paragraph, each translation against the English | the same | the same | Pass | None |
| Heat_Transfer tk-prop | slab: quantities that must be named as fixed when L changes | k, A, dT | each one is in the law and changes the answer | Pass | None |
| Heat_Transfer tk-prop | left out by the wording: a second layer with the same resistance stays | not 0.5 | 0.6667 | Pass | None |
| Heat_Transfer tk-prop | emitted: quantities that must be named as fixed when T changes | eps, A | each one is in the law and changes the answer | Pass | None |
| Heat_Transfer tk-prop | left out by the wording: net exchange with surroundings at 280 K | not 16 | 63.2 | Pass | None |
| Heat_Transfer tk-prop | left out by the wording: degrees Celsius doubled, 27 to 54 °C | not 16 | 1.411 | Pass | None |
| Spacecraft_Design tk-prop | flux: quantities that must be named as fixed when r changes | P | each one is in the law and changes the answer | Pass | None |
| Spacecraft_Design tk-prop | left out by the wording: power on a panel turned from 0° to 60° as well | not 0.25 | 0.125 | Pass | None |
| Spacecraft_Design tk-prop | emitted: quantities that must be named as fixed when T changes | eps, A | each one is in the law and changes the answer | Pass | None |
| Spacecraft_Design tk-prop | left out by the wording: net exchange with surroundings at 280 K | not 16 | 63.2 | Pass | None |
| Spacecraft_Design tk-prop | left out by the wording: degrees Celsius doubled, 27 to 54 °C | not 16 | 1.411 | Pass | None |
| Probability_Statistics tk-prop | sem: quantities that must be named as fixed when n changes | sigma | each one is in the law and changes the answer | Pass | None |
| Probability_Statistics tk-prop | left out by the wording: variances 1, then 1, 9, 9, 9 | not 0.5 | 1.323 | Pass | None |
| Probability_Statistics tk-prop | left out by the wording: observations with correlation 0.5, 1 then 4 | not 0.5 | 0.7906 | Pass | None |
| Propulsion tk-prop | thrust: quantities that must be named as fixed when mdot changes | Ve, V0, dp, Ae | each one is in the law and changes the answer | Pass | None |
| Propulsion tk-prop | left out by the wording: a pressure term of 20 kN that stays, flow doubled | not 2 | 1.556 | Pass | None |
| Propulsion tk-prop | exhaust: quantities that must be named as fixed when T0 changes | gam, pr | each one is in the law and changes the answer | Pass | None |
| Propulsion tk-prop | jetnoise: quantities that must be named as fixed when V changes | A, rho, air | each one is in the law and changes the answer | Pass | None |
| Sustainable_Aviation tk-prop | co2: quantities that must be named as fixed when m changes | ef | each one is in the law and changes the answer | Pass | None |
| Sustainable_Aviation tk-prop | cdi: quantities that must be named as fixed when AR changes | CL, e | each one is in the law and changes the answer | Pass | None |
| Sustainable_Aviation tk-prop | induced: quantities that must be named as fixed when AR changes | rho, V, S, CL, e | each one is in the law and changes the answer | Pass | None |
| Sustainable_Aviation tk-prop | left out by the wording: airspeed doubled as well | not 0.5 | 2 | Pass | None |
| Avionics_Systems_Engineering tk-prop | drift: quantities that must be named as fixed when t changes | b | each one is in the law and changes the answer | Pass | None |
| Avionics_Systems_Engineering tk-prop | left out by the wording: a starting speed error of 0.05 m/s | not 100 | 55 | Pass | None |
| Avionics_Systems_Engineering tk-prop | pairs: quantities that must be named as fixed when n changes | none | each one is in the law and changes the answer | Pass | None |
| Avionics_Systems_Engineering tk-prop | left out by the wording: 2 parts, then 4 | not 4 | 6 | Pass | None |
| Numerical_Methods tk-prop | second: quantities that must be named as fixed when h changes | c | each one is in the law and changes the answer | Pass | None |
| Numerical_Methods tk-prop | left out by the wording: rounding error 1e-6/h | not 0.25 | 0.8333 | Pass | None |
| Orbital_Mechanics tk-prop | period: quantities that must be named as fixed when a changes | GM | each one is in the law and changes the answer | Pass | None |
| Aerospace_Structures tk-prop | euler: quantities that must be named as fixed when L changes | E, I, K | each one is in the law and changes the answer | Pass | None |
| Aircraft_Performance tk-prop | drag: quantities that must be named as fixed when V changes | CD, rho, S | each one is in the law and changes the answer | Pass | None |
| Aircraft_Performance tk-prop | left out by the wording: speed doubled while CD rises by two thirds | not 4 | 6.667 | Pass | None |
| tk-prop | wind: quantities that must be named as fixed | rho, A, cp | each one is in the law and changes the answer | Pass | None |
| tk-prop | gravity: quantities that must be named as fixed | GM | each one is in the law and changes the answer | Pass | None |
| tk-prop | pendulum: quantities that must be named as fixed | g | each one is in the law and changes the answer | Pass | None |
| tk-prop | turbine: quantities that must be named as fixed | rho, v, cp | each one is in the law and changes the answer | Pass | None |
| tk-prop | spring: quantities that must be named as fixed | k | each one is in the law and changes the answer | Pass | None |
| tk-prop | gravity: quantities that must be named as fixed | GM | each one is in the law and changes the answer | Pass | None |
| reviewed.json | exact text, markup, title and labels of every panel and course paragraph since the last scientific reading | 217 texts | 217 texts, unchanged | Pass | None |
| inventory.json | pages that hold a general panel | 127 pages, 22 courses | 127 pages, 22 courses | Pass | None |
| Aerodynamics_I, en | tk-explog, tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Aerodynamics_I, en | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Aerospace_Structures, en | tk-explog, tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Aerospace_Structures, en | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Aerospace_Structures, fr | tk-explog, tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Aerospace_Structures, fr | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Aerospace_Structures, es | tk-explog, tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Aerospace_Structures, es | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Aerospace_Structures, ar | tk-explog, tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Aerospace_Structures, ar | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Aerospace_Structures, it | tk-explog, tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Aerospace_Structures, it | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Aerospace_Structures, he | tk-explog, tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Aerospace_Structures, he | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Aircraft_Performance, en | tk-explog, tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Aircraft_Performance, en | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Aircraft_Performance, fr | tk-explog, tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Aircraft_Performance, fr | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Aircraft_Performance, es | tk-explog, tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Aircraft_Performance, es | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Aircraft_Performance, ar | tk-explog, tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Aircraft_Performance, ar | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Aircraft_Performance, it | tk-explog, tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Aircraft_Performance, it | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Aircraft_Performance, he | tk-explog, tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Aircraft_Performance, he | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Avionics_Systems_Engineering, en | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Avionics_Systems_Engineering, en | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Avionics_Systems_Engineering, fr | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Avionics_Systems_Engineering, fr | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Avionics_Systems_Engineering, es | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Avionics_Systems_Engineering, es | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Avionics_Systems_Engineering, ar | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Avionics_Systems_Engineering, ar | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Avionics_Systems_Engineering, it | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Avionics_Systems_Engineering, it | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Avionics_Systems_Engineering, he | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Avionics_Systems_Engineering, he | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Calculus_II, en | tk-explog | as the source | as the source | Pass | None |
| Calculus_II, en | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Calculus_II, fr | tk-explog | as the source | as the source | Pass | None |
| Calculus_II, fr | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Calculus_II, es | tk-explog | as the source | as the source | Pass | None |
| Calculus_II, es | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Calculus_II, ar | tk-explog | as the source | as the source | Pass | None |
| Calculus_II, ar | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Calculus_II, it | tk-explog | as the source | as the source | Pass | None |
| Calculus_II, it | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Calculus_II, he | tk-explog | as the source | as the source | Pass | None |
| Calculus_II, he | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Circuits, en | tk-explog | as the source | as the source | Pass | None |
| Circuits, en | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Circuits, fr | tk-explog | as the source | as the source | Pass | None |
| Circuits, fr | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Circuits, es | tk-explog | as the source | as the source | Pass | None |
| Circuits, es | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Circuits, ar | tk-explog | as the source | as the source | Pass | None |
| Circuits, ar | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Circuits, it | tk-explog | as the source | as the source | Pass | None |
| Circuits, it | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Circuits, he | tk-explog | as the source | as the source | Pass | None |
| Circuits, he | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Dynamics, en | tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Dynamics, en | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Dynamics, fr | tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Dynamics, fr | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Dynamics, es | tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Dynamics, es | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Dynamics, ar | tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Dynamics, ar | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Dynamics, it | tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Dynamics, it | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Dynamics, he | tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Dynamics, he | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Flight_Dynamics_Controls, en | tk-explog | as the source | as the source | Pass | None |
| Flight_Dynamics_Controls, en | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Flight_Dynamics_Controls, fr | tk-explog | as the source | as the source | Pass | None |
| Flight_Dynamics_Controls, fr | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Flight_Dynamics_Controls, es | tk-explog | as the source | as the source | Pass | None |
| Flight_Dynamics_Controls, es | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Flight_Dynamics_Controls, ar | tk-explog | as the source | as the source | Pass | None |
| Flight_Dynamics_Controls, ar | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Flight_Dynamics_Controls, it | tk-explog | as the source | as the source | Pass | None |
| Flight_Dynamics_Controls, it | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Flight_Dynamics_Controls, he | tk-explog | as the source | as the source | Pass | None |
| Flight_Dynamics_Controls, he | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Fluid_Mechanics, en | tk-explog, tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Fluid_Mechanics, en | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Fluid_Mechanics, fr | tk-explog, tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Fluid_Mechanics, fr | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Fluid_Mechanics, es | tk-explog, tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Fluid_Mechanics, es | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Fluid_Mechanics, ar | tk-explog, tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Fluid_Mechanics, ar | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Fluid_Mechanics, it | tk-explog, tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Fluid_Mechanics, it | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Fluid_Mechanics, he | tk-explog, tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Fluid_Mechanics, he | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| General_Chemistry_I, en | tk-heat | as the source | as the source | Pass | None |
| General_Chemistry_I, en | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| General_Chemistry_I, fr | tk-heat | as the source | as the source | Pass | None |
| General_Chemistry_I, fr | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| General_Chemistry_I, es | tk-heat | as the source | as the source | Pass | None |
| General_Chemistry_I, es | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| General_Chemistry_I, ar | tk-heat | as the source | as the source | Pass | None |
| General_Chemistry_I, ar | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| General_Chemistry_I, it | tk-heat | as the source | as the source | Pass | None |
| General_Chemistry_I, it | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| General_Chemistry_I, he | tk-heat | as the source | as the source | Pass | None |
| General_Chemistry_I, he | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Heat_Transfer, en | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Heat_Transfer, en | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Heat_Transfer, fr | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Heat_Transfer, fr | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Heat_Transfer, es | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Heat_Transfer, es | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Heat_Transfer, ar | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Heat_Transfer, ar | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Heat_Transfer, it | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Heat_Transfer, it | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Heat_Transfer, he | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Heat_Transfer, he | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Mechanics_of_Materials, en | tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Mechanics_of_Materials, en | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Mechanics_of_Materials, fr | tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Mechanics_of_Materials, fr | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Mechanics_of_Materials, es | tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Mechanics_of_Materials, es | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Mechanics_of_Materials, ar | tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Mechanics_of_Materials, ar | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Mechanics_of_Materials, it | tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Mechanics_of_Materials, it | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Mechanics_of_Materials, he | tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Mechanics_of_Materials, he | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Numerical_Methods, en | tk-explog, tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Numerical_Methods, en | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Numerical_Methods, fr | tk-explog, tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Numerical_Methods, fr | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Numerical_Methods, es | tk-explog, tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Numerical_Methods, es | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Numerical_Methods, ar | tk-explog, tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Numerical_Methods, ar | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Numerical_Methods, it | tk-explog, tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Numerical_Methods, it | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Numerical_Methods, he | tk-explog, tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Numerical_Methods, he | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Orbital_Mechanics, en | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Orbital_Mechanics, en | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Orbital_Mechanics, fr | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Orbital_Mechanics, fr | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Orbital_Mechanics, es | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Orbital_Mechanics, es | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Orbital_Mechanics, ar | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Orbital_Mechanics, ar | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Orbital_Mechanics, it | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Orbital_Mechanics, it | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Orbital_Mechanics, he | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Orbital_Mechanics, he | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Physics_I, en | tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Physics_I, en | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Physics_I, fr | tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Physics_I, fr | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Physics_I, es | tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Physics_I, es | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Physics_I, ar | tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Physics_I, ar | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Physics_I, it | tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Physics_I, it | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Physics_I, he | tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Physics_I, he | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Physics_II, en | tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Physics_II, en | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Physics_II, fr | tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Physics_II, fr | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Physics_II, es | tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Physics_II, es | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Physics_II, ar | tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Physics_II, ar | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Physics_II, it | tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Physics_II, it | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Physics_II, he | tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Physics_II, he | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Probability_Statistics, en | tk-explog, tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Probability_Statistics, en | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Probability_Statistics, fr | tk-explog, tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Probability_Statistics, fr | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Probability_Statistics, es | tk-explog, tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Probability_Statistics, es | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Probability_Statistics, ar | tk-explog, tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Probability_Statistics, ar | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Probability_Statistics, it | tk-explog, tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Probability_Statistics, it | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Probability_Statistics, he | tk-explog, tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Probability_Statistics, he | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Propulsion, en | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Propulsion, en | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Propulsion, fr | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Propulsion, fr | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Propulsion, es | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Propulsion, es | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Propulsion, ar | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Propulsion, ar | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Propulsion, it | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Propulsion, it | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Propulsion, he | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Propulsion, he | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Spacecraft_Design, en | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Spacecraft_Design, en | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Spacecraft_Design, fr | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Spacecraft_Design, fr | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Spacecraft_Design, es | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Spacecraft_Design, es | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Spacecraft_Design, ar | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Spacecraft_Design, ar | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Spacecraft_Design, it | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Spacecraft_Design, it | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Spacecraft_Design, he | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Spacecraft_Design, he | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Statics, en | tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Statics, en | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Statics, fr | tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Statics, fr | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Statics, es | tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Statics, es | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Statics, ar | tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Statics, ar | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Statics, it | tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Statics, it | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Statics, he | tk-prop, tk-antideriv | as the source | as the source | Pass | None |
| Statics, he | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Sustainable_Aviation, en | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Sustainable_Aviation, en | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Sustainable_Aviation, fr | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Sustainable_Aviation, fr | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Sustainable_Aviation, es | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Sustainable_Aviation, es | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Sustainable_Aviation, ar | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Sustainable_Aviation, ar | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Sustainable_Aviation, it | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Sustainable_Aviation, it | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Sustainable_Aviation, he | tk-explog, tk-prop | as the source | as the source | Pass | None |
| Sustainable_Aviation, he | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Thermodynamics, en | tk-explog, tk-prop, tk-antideriv, tk-heat | as the source | as the source | Pass | None |
| Thermodynamics, en | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Thermodynamics, fr | tk-explog, tk-prop, tk-antideriv, tk-heat | as the source | as the source | Pass | None |
| Thermodynamics, fr | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Thermodynamics, es | tk-explog, tk-prop, tk-antideriv, tk-heat | as the source | as the source | Pass | None |
| Thermodynamics, es | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Thermodynamics, ar | tk-explog, tk-prop, tk-antideriv, tk-heat | as the source | as the source | Pass | None |
| Thermodynamics, ar | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Thermodynamics, it | tk-explog, tk-prop, tk-antideriv, tk-heat | as the source | as the source | Pass | None |
| Thermodynamics, it | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
| Thermodynamics, he | tk-explog, tk-prop, tk-antideriv, tk-heat | as the source | as the source | Pass | None |
| Thermodynamics, he | what the published words claim, put into the law | factors, powers and conditions | agree with the law | Pass | None |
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
| all published panels | each visible character changed in turn: does the comparison see it? | 341151 changes | all seen | Pass | None |
| builders | every course with a panel has its builder in this gate | none left out | none left out | Pass | None |
399 rows, 273 published panels, 0 problems; 53 of 53 planted errors caught
