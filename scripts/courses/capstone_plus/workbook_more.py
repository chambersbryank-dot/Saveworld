"""The Units 2 to 10 sheets of the two Capstone workbooks. Yellow cells are for the student; every other number is a formula.
Each value has a name. A formula writes {name}, and add() turns it into the cell of that name on whichever sheet it lives, so a change on one sheet reaches all later ones."""
import re

from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.styles import Font

from capstone_plus import unit1 as V

RED = Font(name='Arial', color='C00000', bold=True)
G, RHO, MU, RE = 9.80665, 1.225, 398600.4418, 6378.137

DRONE = [
 ('Sizing', 'Sizing', 'Unit 3. The loop runs for you. Change the flight time or a share, and see whether the design still closes.', [
  '# Guesses',
  ('need_t', 'Flight time on one charge', '={need_time}', 'min', 'From “First numbers” (D-4)', '0'), ('V', 'Flight speed', '={speed}', 'm/s', 'From “First numbers”', '0.0'), ('fa', 'Airframe, share of the mass', 0.40, '', '', '0%'), ('fp', 'Motor, propeller and controller, share of the mass', 0.13, '', '', '0%'),
  ('fixed', 'Camera, autopilot, radio and wiring', 0.80, 'kg', 'Does not grow with the drone', '0.00'), ('ld0', 'First guess of the lift-to-drag ratio', 8, '', 'Unit 4 checks it', '0.0'), ('eta', 'Efficiency from battery to air', 0.5, '', 'Motor, controller and propeller', '0%'),
  ('pa', 'Power of the avionics', 25, 'W', '', '0'), ('enew', 'Energy in a new battery', 150, 'Wh/kg', '', '0'), ('aged', 'Share you can count on', 0.8, '', 'Old and cold', '0%'),
  '# Results',
  ('e', 'Usable energy', '={enew}*{aged}', 'Wh/kg', '', '0'), ('k', 'Battery for each kilogram of drone', '=9.80665*{V}*{need_t}/60/({ld0}*{eta}*{e})', '', 'k = g V t/((L/D) η e)', '0.000'), ('b0', 'Battery for the avionics', '={pa}*{need_t}/60/{e}', 'kg', '', '0.000'),
  ('n1', 'Total after round 1', '={mass}*({fa}+{fp}+{k})+{fixed}+{b0}', 'kg', 'Starts from the mass budget', '0.000'), ('n2', 'Total after round 2', '={n1}*({fa}+{fp}+{k})+{fixed}+{b0}', 'kg', '', '0.000'), ('n3', 'Total after round 3', '={n2}*({fa}+{fp}+{k})+{fixed}+{b0}', 'kg', '', '0.000'),
  ('m', 'Total when the loop has settled', '=IF(1-{fa}-{fp}-{k}<=0,"does not close",({fixed}+{b0})/(1-{fa}-{fp}-{k}))', 'kg', 'Direct formula', '0.000'), ('mm', 'Margin to the mass limit', '=IF(ISNUMBER({m}),({limit}-{m})/{m},"none")', '', 'Limit from the mass budget', '0.0%'),
  ('bneed', 'Battery needed at the mass of the budget', '={k}*{mass}+{b0}', 'kg', '', '0.000'), ('batt', 'Battery chosen', 1.30, 'kg', 'Keep it the same as in the mass budget', '0.00'), ('E', 'Usable energy on board', '={batt}*{e}', 'Wh', '', '0.0')]),
 ('Performance', 'Performance', 'Unit 4. A wing, a speed and a battery time. Then make each input 10% worse.', [
  '# Your choices',
  ('S', 'Wing area', 0.45, 'm²', '', '0.000'), ('AR', 'Aspect ratio', 10, '', 'Span²/area', '0.0'), ('osw', 'Span efficiency e', 0.8, '', '', '0.00'), ('cd0', 'Zero-lift drag coefficient', 0.05, '', '', '0.000'), ('clmax', 'Largest lift coefficient', 1.3, '', '', '0.00'), ('vslim', 'Highest stall speed that you accept', 12, 'm/s', '', '0.0'), ('climb', 'Climb rate', 2.5, 'm/s', '', '0.0'),
  '# Results',
  ('W', 'Weight', '={mass}*9.80665', 'N', '', '0.0'), ('Smin', 'Smallest wing at the mass limit', '={limit}*9.80665/(0.5*1.225*{vslim}^2*{clmax})', 'm²', '', '0.000'), ('Vs', 'Stall speed at the mass limit', '=SQRT(2*{limit}*9.80665/(1.225*{S}*{clmax}))', 'm/s', '', '0.0'), ('span', 'Wingspan', '=SQRT({AR}*{S})', 'm', '', '0.00'),
  ('CL', 'Lift coefficient', '={W}/(0.5*1.225*{V}^2*{S})', '', '', '0.000'), ('CD', 'Drag coefficient', '={cd0}+{CL}^2/(PI()*{AR}*{osw})', '', '', '0.0000'), ('LD', 'Lift-to-drag ratio', '={CL}/{CD}', '', 'Compare with your first guess', '0.00'), ('D', 'Drag', '={W}/{LD}', 'N', '', '0.00'),
  ('P', 'Electric power, level flight', '={D}*{V}/{eta}+{pa}', 'W', '', '0'), ('Pc', 'Electric power, climb', '=({D}*{V}+{W}*{climb})/{eta}+{pa}', 'W', '', '0'), ('t', 'Battery time', '={E}/{P}*60', 'min', '', '0.0'), ('mt', 'Margin on the flight time', '=({t}-{need_t})/{need_t}', '', 'D-4', '0.0%'),
  '# Each input 10% worse, one at a time: battery time',
  ('s1', 'Usable energy', '=0.9*{E}/{P}*60', 'min', '', '0.0'), ('s2', 'Efficiency', '={E}/({D}*{V}/(0.9*{eta})+{pa})*60', 'min', '', '0.0'), ('s3', 'Zero-lift drag', '={E}/((1.1*{cd0}+{CL}^2/(PI()*{AR}*{osw}))/{CL}*{W}*{V}/{eta}+{pa})*60', 'min', '', '0.0'),
  ('s4', 'Mass', '={E}/(({cd0}+(1.1*{CL})^2/(PI()*{AR}*{osw}))/{CL}*{W}*{V}/{eta}+{pa})*60', 'min', '', '0.0'), ('s5', 'Avionics power', '={E}/({D}*{V}/{eta}+1.1*{pa})*60', 'min', '', '0.0')]),
 ('Energy and data', 'Energy and data', 'Unit 5. One flight, on a calm day and on a bad day.', [
  '# Your choices',
  ('wind', 'Wind along the lines', 5, 'm/s', '', '0.0'), ('weak', 'Battery on the bad day', 0.9, '', 'Share of the planned energy', '0%'), ('px2', 'Pixels along a picture', 4000, 'pixels', '', '#,##0'), ('fov', 'Forward overlap', 0.8, '', '', '0%'), ('mb', 'Size of a picture', 12, 'MB', '', '0'), ('dh', 'Height change that must be seen', 20, 'cm', 'D-3', '0'),
  '# Calm day',
  ('tc', 'Climb', '={height}/{climb}/60', 'min', '', '0.00'), ('ts', 'Survey', '={path}*1000/{V}/60', 'min', '', '0.0'), ('Ec', 'Energy, climb', '={Pc}*{tc}/60', 'Wh', '', '0.0'), ('Es', 'Energy, survey', '={P}*{ts}/60', 'Wh', '', '0.0'), ('Er', 'Energy, descent and landing', '={P}*({extra}-{tc})/60', 'Wh', '', '0.0'),
  ('Et', 'Energy, whole flight', '={Ec}+{Es}+{Er}', 'Wh', '', '0.0'), ('left', 'Battery left at landing', '=1-{Et}/{E}', '', '', '0%'),
  '# Bad day',
  ('tw', 'Survey in the wind', '=(ROUNDUP({lines}/2,0)*{length}/({V}-{wind})+ROUNDDOWN({lines}/2,0)*{length}/({V}+{wind})+({lines}-1)*{turn}/SQRT({V}^2-{wind}^2))/60', 'min', 'Lines against, lines with, turns across', '0.0'), ('Ew', 'Energy, whole flight', '={Ec}+{P}*{tw}/60+{Er}', 'Wh', '', '0.0'), ('leftw', 'Battery left, wind only', '=1-{Ew}/{E}', '', '', '0%'),
  ('leftb', 'Battery left, wind and weak battery', '=1-{Ew}/({E}*{weak})', '', '', '0%'), ('go', 'Go only if the battery gives at least', '={Ew}/(1-{reserve})', 'Wh', 'Your go or no-go rule', '0'),
  '# Pictures and accuracy',
  ('gap', 'Distance between pictures', '={gsd}/100*{px2}*(1-{fov})', 'm', '', '0.0'), ('every', 'Time between pictures', '={gap}/{V}', 's', '', '0.00'), ('pics', 'Pictures in one flight', '=(ROUNDUP({length}/{gap},0)+1)*{lines}', '', '', '#,##0'), ('gb', 'Storage', '={pics}*{mb}/1000', 'GB', '', '0.0'), ('sig', 'Largest error of one map', '={dh}/(1.96*SQRT(2))', 'cm', 'New requirement D-13', '0.0')]),
 ('Structure and heat', 'Structure and heat', 'Unit 6. The spar in a pull-up, and the battery on a hot day.', [
  '# Spar',
  ('nz', 'Load factor', 4, '', 'Times the weight', '0.0'), ('od', 'Tube, outside', 16, 'mm', '', '0.0'), ('idd', 'Tube, inside', 14, 'mm', '', '0.0'), ('sall', 'Strength of the material', 500, 'MPa', '', '0'), ('FS', 'Safety factor', 1.5, '', 'Aircraft practice', '0.00'),
  ('M', 'Bending moment in the middle', '={nz}*{limit}*9.80665/2*4/(3*PI())*{span}/2', 'N·m', '', '0.0'), ('I', 'Second moment of area', '=PI()/64*({od}^4-{idd}^4)', 'mm⁴', '', '#,##0'), ('sig1', 'Stress', '={M}*1000*{od}/2/{I}', 'MPa', '', '0'), ('MS', 'Margin of safety', '={sall}/({FS}*{sig1})-1', '', 'Red means that it fails', '0.00'),
  '# Battery',
  ('volt', 'Battery voltage', 22.2, 'V', '', '0.0'), ('ohm', 'Battery resistance', 0.06, 'Ω', '', '0.000'), ('cb', 'Heat to warm 1 kg by 1 °C', 1000, 'J', '', '0'), ('ta', 'Hottest day', 35, '°C', '', '0'), ('tlim', 'Temperature limit', 60, '°C', '', '0'),
  ('amp', 'Current', '={P}/{volt}', 'A', '', '0.0'), ('rise', 'Warming if no heat escapes', '={amp}^2*{ohm}*({ts}+{extra})*60/({batt}*{cb})', '°C', '', '0.0'), ('tb', 'Battery at the end of the flight', '={ta}+{rise}', '°C', '', '0')]),
]
MARG_D = [('Mass (D-7)', '={limit}', '={mass}', 'kg', '=({limit}-{mass})/{mass}', '0.00', '0.0%'), ('Pixel (D-2)', '={need_gsd}', '={gsd}', 'cm', '=({need_gsd}-{gsd})/{gsd}', '0.00', '0.0%'), ('Battery time (D-4)', '={need_t}', '={t}', 'min', '={mt}', '0.0', '0.0%'),
          ('Battery left at landing, calm', '={reserve}', '={left}', '', '={left}-{reserve}', '0%', '0%'), ('Battery left at landing, windy', '={reserve}', '={leftw}', '', '={leftw}-{reserve}', '0%', '0%'), ('Margin of safety, spar', 0, '={MS}', '', '={MS}', '0.00', '0.00'), ('Battery temperature', '={tlim}', '={tb}', '°C', '={tlim}-{tb}', '0', '0')]

SAT = [
 ('Sizing', 'Sizing', 'Unit 3. One height has to serve three requirements.', [
  '# Your choice',
  ('h', 'Height of the orbit, for all later sheets', 520, 'km', 'Unit 1 started with 500 km', '0'), ('area', 'Average area facing the flow', 0.034, 'm²', 'One long side', '0.000'), ('area2', 'Area at the end, panels turned into the flow', 0.060, 'm²', '', '0.000'), ('cdr', 'Drag coefficient', 2.2, '', 'Textbook value', '0.0'),
  ('rho0', 'Air density at 500 km', 6.967e-13, 'kg/m³', 'Textbook value, average Sun', '0.000E+00'), ('H', 'Scale height', 63.822, 'km', 'Textbook value', '0.000'), ('life', 'Mission length', 2, 'years', 'S-12', '0'), ('after', 'Longest time in orbit after the mission', 5, 'years', 'S-10', '0'),
  '# Results',
  ('gsd2', 'Ground covered by one pixel', '={h}*{pixel}/{focal}', 'm', '', '0.0'), ('mg', 'Margin on the pixel size', '=({need_gsd}-{gsd2})/{gsd2}', '', 'S-2', '0.0%'), ('r', 'Distance from the center of Earth', '={earth}+{h}', 'km', '', '#,##0.0'), ('T', 'Time for one orbit', '=2*PI()*SQRT({r}^3/{mu})/60', 'min', '', '0.0'),
  ('visit2', 'Best time between two chances', '={around}/(1440/{T})/(2*{h}*TAN(RADIANS({look})))', 'days', 'At the equator, without clouds', '0.0'), ('rho', 'Air density at your height', '={rho0}*EXP(-({h}-500)/{H})', 'kg/m³', '', '0.000E+00'),
  ('L', 'Time in orbit, average air', '={H}*1000*{mass}/({rho}*{cdr}*{area}*SQRT({mu}*1E9*{r}*1000))/86400/365.25', 'years', 'Rough estimate', '0.0'), ('L2', 'Time in orbit, air twice as dense', '={L}/2', 'years', 'Must be above the mission length', '0.0'), ('Lh', 'Time in orbit, air half as dense', '={L}*2', 'years', '', '0.0'),
  ('m12', 'Margin on the mission length, dense air', '=({L2}-{life})/{life}', '', 'S-12', '0.0%'), ('end', 'Time after the mission, thin air, panels turned', '=({Lh}-{life})*{area}/{area2}', 'years', '', '0.0'), ('m10', 'Margin on leaving the orbit', '=({after}-{end})/{end}', '', 'S-10', '0.0%'),
  '# Space inside',
  ('u1', 'Camera', 1.30, 'U', '', '0.00'), ('u2', 'Battery and power board', 0.45, 'U', '', '0.00'), ('u3', 'Computer', 0.15, 'U', '', '0.00'), ('u4', 'Radio', 0.25, 'U', '', '0.00'), ('u5', 'Pointing system', 0.50, 'U', '', '0.00'), ('ut', 'Total', '={u1}+{u2}+{u3}+{u4}+{u5}', 'U', '', '0.00'), ('mu3', 'Margin on 3U', '=(3-{ut})/{ut}', '', '', '0.0%')]),
 ('Performance', 'Performance', 'Unit 4. Power from the Sun, power for the parts. Then make each input 10% worse.', [
  '# Your choices',
  ('cells', 'Number of solar cells', 21, '', 'Three faces with 7 cells', '0'), ('cellA', 'Area of one cell', 30.15, 'cm²', '', '0.00'), ('ceff', 'Efficiency of the cells', 0.28, '', '', '0%'), ('loss', 'Share left after heat and wiring', 0.85, '', '', '0%'), ('ang', 'Angle between panels and Sun', 30, '°', 'New requirement S-13', '0'), ('eol', 'Share left after the mission', 0.94, '', '', '0%'),
  ('l1', 'Computer', 2.0, 'W', 'Average', '0.0'), ('l2', 'Pointing system', 2.5, 'W', 'Average', '0.0'), ('l3', 'Radio, listening', 0.5, 'W', 'Average', '0.0'), ('l4', 'Radio, sending', 0.2, 'W', '15 W for 12 min a day, rounded up', '0.0'), ('l5', 'Camera and cooler', 1.0, 'W', 'Average', '0.0'), ('l6', 'Battery heater', 0.8, 'W', 'Average', '0.0'), ('board', 'Efficiency of the power board', 0.85, '', '', '0%'),
  '# Results',
  ('f', 'Share of the orbit in shadow', '=ASIN({earth}/{r})/PI()', '', 'Longest case', '0.0%'), ('te', 'Time in shadow', '={f}*{T}', 'min', '', '0.0'), ('Ps', 'Power in full Sun', '=1361*{ceff}*{cells}*{cellA}/10000', 'W', '', '0.0'), ('Pg', 'Average power at the start', '={Ps}*{loss}*COS(RADIANS({ang}))*(1-{f})', 'W', '', '0.0'), ('Pe', 'Average power after the mission', '={Pg}*{eol}', 'W', '', '0.0'),
  ('sum', 'Sum of the loads', '={l1}+{l2}+{l3}+{l4}+{l5}+{l6}', 'W', '', '0.0'), ('Pl', 'Needed from the panels', '={sum}/{board}', 'W', '', '0.00'), ('mp', 'Power margin', '=({Pe}-{Pl})/{Pl}', '', '', '0.0%'),
  '# Each input 10% worse, one at a time: power margin',
  ('s1', 'Efficiency of the cells', '=0.9*{Pe}/{Pl}-1', '', '', '0.0%'), ('s2', 'Loads', '={Pe}/(1.1*{Pl})-1', '', '', '0.0%'), ('s3', 'Share in shadow', '={Pe}*(1-1.1*{f})/(1-{f})/{Pl}-1', '', '', '0.0%'), ('s4', 'Angle', '={Pe}*COS(RADIANS(1.1*{ang}))/COS(RADIANS({ang}))/{Pl}-1', '', '', '0.0%')]),
 ('Energy and data', 'Energy and data', 'Unit 5. The battery in the shadow, the radio link and one day of data.', [
  '# Battery',
  ('bat', 'Battery size', 30, 'Wh', '', '0'), ('dodl', 'Limit for each shadow', 0.25, '', 'Ask the maker', '0%'), ('ptx', 'Power of the radio when sending', 15, 'W', '', '0'), ('tp', 'Length of a pass', 6, 'min', '', '0'),
  ('Ee', 'Energy used in a shadow', '={Pl}*{te}/60', 'Wh', '', '0.00'), ('dod', 'Share of the battery', '={Ee}/{bat}', '', '', '0%'), ('dod2', 'The same, and sending in the shadow', '=({Ee}+{ptx}*{tp}/60/{board})/{bat}', '', '', '0%'), ('cyc', 'Shadows during the mission', '=1440/{T}*365.25*{life}', '', '', '#,##0'), ('safe', 'Time from a full shadow to the 30% alarm', '=(1-{dod}-0.3)*{bat}/{Pl}', 'h', 'If the panels stay dark', '0.0'),
  '# Radio link',
  ('elev', 'Lowest angle above the horizon', 10, '°', '', '0'), ('freq', 'Radio frequency', 2.25, 'GHz', '', '0.00'), ('eirp', 'Radio, cables and antenna', 2, 'dBW', '0 − 1 + 3', '0.0'), ('oth', 'Air, pointing and other losses', 3, 'dB', '', '0.0'), ('gt', 'Ground station', 3, 'dB/K', 'Gain over noise', '0.0'), ('rate', 'Bit rate', 512000, 'bit/s', '', '#,##0'), ('need_eb', 'Needed for a clean signal', 5, 'dB', '', '0.0'),
  ('dist', 'Distance', '=SQRT(({earth}*SIN(RADIANS({elev})))^2+2*{earth}*{h}+{h}^2)-{earth}*SIN(RADIANS({elev}))', 'km', '', '#,##0'), ('fspl', 'Path loss', '=20*LOG10(4*PI()*{dist}*1000*{freq}*1E9/299792458)', 'dB', '', '0.0'), ('cn', 'Signal over noise density', '={eirp}-{fspl}-{oth}+{gt}+228.6', 'dBHz', '', '0.0'), ('lm', 'Link margin', '={cn}-10*LOG10({rate})-{need_eb}', 'dB', 'We want at least 3 dB', '0.0'),
  '# One day of data',
  ('npass', 'Passes each day', 2, '', '', '0'), ('ovh', 'Overhead', 0.3, '', '', '0%'), ('dneed', 'Data to send', '={day}*(1+{ovh})', 'Mbit', '', '0'), ('dhave', 'Data that comes down', '={rate}*{tp}*60*{npass}/1000000', 'Mbit', '', '0'), ('md', 'Margin on data', '=({dhave}-{dneed})/{dneed}', '', '', '0%'), ('dlost', 'Data on a day with one pass lost', '={rate}*{tp}*60*({npass}-1)/1000000', 'Mbit', '', '0'),
  ('clear', 'Share of clear skies', 0.4, '', 'Ask for your region', '0%'), ('wait', 'Average wait for a clear picture', '={visit2}/{clear}', 'days', 'Tell your users', '0.0')]),
 ('Structure and heat', 'Structure and heat', 'Unit 6. The camera bracket during launch, and the temperature in and out of the Sun.', [
  '# Bracket',
  ('mc', 'Mass of the camera', 1.0, 'kg', '', '0.00'), ('fn', 'Natural frequency', 150, 'Hz', '', '0'), ('Q', 'How much it amplifies', 10, '', '', '0'), ('psd', 'Strength of the vibration', 0.16, 'g²/Hz', 'From the launch provider', '0.00'), ('nb', 'Number of brackets', 2, '', '', '0'), ('arm', 'Arm', 20, 'mm', '', '0'), ('bw', 'Width', 60, 'mm', '', '0'), ('bt', 'Thickness', 2, 'mm', '', '0.0'), ('ys', 'Yield strength', 276, 'MPa', 'Textbook value', '0'), ('FS', 'Safety factor on yielding', 1.25, '', 'NASA-STD-5001B', '0.00'),
  ('grms', 'Average vibration of the camera', '=SQRT(PI()/2*{fn}*{Q}*{psd})', 'g', '', '0.0'), ('F', 'Peak force', '=3*{grms}*9.80665*{mc}', 'N', '', '0'), ('sb', 'Stress in a bracket', '=6*{F}/{nb}*{arm}/({bw}*{bt}^2)', 'MPa', '', '0'), ('MS', 'Margin of safety', '={ys}/({FS}*{sb})-1', '', 'Red means that it fails', '0.00'),
  '# Temperature',
  ('alp', 'Share of sunlight taken in', 0.6, '', '', '0.00'), ('eps', 'Emissivity', 0.8, '', '', '0.00'), ('asun', 'Side facing the Sun', 0.034, 'm²', '', '0.000'), ('atot', 'Whole surface', 0.156, 'm²', '', '0.000'), ('heatc', 'Heat stored for each degree', 3870, 'J', '4.30 kg × 900 J', '#,##0'), ('tmin', 'Coldest temperature for charging', 0, '°C', '', '0'),
  ('qh', 'Heat in the Sun', '=1361*{alp}*{asun}*1.3+237*{eps}*{asun}+{Pl}', 'W', 'Sun, light from Earth, warmth of Earth, parts', '0.0'), ('qc', 'Heat in the shadow', '=237*{eps}*{asun}+{Pl}', 'W', '', '0.0'), ('th', 'Temperature in long sunshine', '=({qh}/({eps}*0.00000005670374419*{atot}))^0.25-273.15', '°C', '', '0'),
  ('tq', 'Cooling in one shadow, quick estimate', '=({qh}-{qc})*{te}*60/{heatc}', '°C', 'A little too much', '0'), ('tcold', 'At the end of the shadow', '={th}-{tq}*0.838', '°C', 'The quick estimate times 0.84, from a step-by-step run of the sample design', '0')]),
]
MARG_S = [('Mass (S-6)', '={limit}', '={mass}', 'kg', '=({limit}-{mass})/{mass}', '0.00', '0.0%'), ('Pixel (S-2)', '={need_gsd}', '={gsd2}', 'm', '={mg}', '0.0', '0.0%'), ('Time in orbit, dense air (S-12)', '={life}', '={L2}', 'years', '={m12}', '0.0', '0.0%'), ('Time after the mission, thin air (S-10)', '={after}', '={end}', 'years', '={m10}', '0.0', '0.0%'),
          ('Power after the mission', '={Pl}', '={Pe}', 'W', '={mp}', '0.0', '0.0%'), ('Battery use in a shadow', '={dodl}', '={dod}', '', '={dodl}-{dod}', '0%', '0%'), ('Radio link', 3, '={lm}', 'dB', '={lm}-3', '0.0', '0.0'), ('Data each day (S-5), at least', '={dneed}', '={dhave}', 'Mbit', '={md}', '0', '0.0%'),
          ('Margin of safety, bracket', 0, '={MS}', '', '={MS}', '0.00', '0.00'), ('Coldest battery temperature, before insulation', '={tmin}', '={tcold}', '°C', '={tcold}-{tmin}', '0', '0')]

CONCEPT = {'drone': (('A. Fixed wing', 'C. Hybrid'), [('Flight time to spare', .30, 9, 6, 'The lift motors of C are dead weight in cruise'), ('Works from a beach', .20, 5, 9, 'A needs about 40 m of flat sand'), ('Simple to build and repair', .20, 8, 5, 'C has five motors'), ('Safe near people and birds', .20, 7, 7, 'A is quieter, C lands on a smaller spot'), ('Cost', .10, 8, 5, 'More motors, more parts')]),
           'satellite': (('A. Fixed panels', 'C. Following panels'), [('Power to spare', .25, 6, 9, 'C faces the Sun more of the time'), ('Few moving parts', .30, 8, 4, 'A drive that sticks can end the mission'), ('Mass and space', .20, 7, 5, 'The drive takes room from the battery'), ('Steady pictures', .15, 8, 5, 'A moving panel shakes the camera'), ('Cost', .10, 7, 5, 'More tests')])}
FUN = {'drone': ['Lift the camera and move it along lines', 'Take pictures at the right places', 'Know where it is', 'Store and supply energy', 'Talk to the crew', 'Come home when something breaks', 'Land in one piece on sand'],
       'satellite': ['Take pictures in two color bands', 'Point at a scar and hold still', 'Collect, store and share out energy', 'Send pictures home', 'Keep every part at a safe temperature', 'Survive a fault alone', 'Ride the launch and leave orbit']}


def add(wb, p, at, sheet, put, row, height, grey):
    names = {k: f"'First numbers'!{v}" for k, v in at.items()}
    names |= {'mass': "'Mass budget'!$B$19", 'limit': "'Mass budget'!$B$4"}
    fill = lambda f: re.sub(r'\{(\w+)\}', lambda m: names[m[1]], f)  # noqa: E731

    (a, c), rows = CONCEPT[p['key']]
    ws = sheet(wb, 'Concepts', 'Concepts', 'Unit 2. Functions first, then scores. The last column shows the weight at which the winner changes, if there is one.', (40, 10, 16, 18, 44, 22))
    row(ws, 4, ('Criterion', 'Weight', a, c, 'Reason', 'Winner changes at a weight of'), head=True)
    for r in range(5, 13):
        t = rows[r - 5] if r - 5 < len(rows) else (None,) * 5
        for col, v in zip('ABCDE', t):
            put(ws, f'{col}{r}', v, edit=True, fmt='0%' if col == 'B' else 'General')
        gap = '((SUMPRODUCT($B$5:$B$12,$D$5:$D$12)-B{0}*D{0})-(SUMPRODUCT($B$5:$B$12,$C$5:$C$12)-B{0}*C{0}))/(1-B{0})'.format(r)
        put(ws, f'F{r}', f'=IF(OR(B{r}="",C{r}=D{r}),"",IF(AND({gap}/(C{r}-D{r}+{gap})>0,{gap}/(C{r}-D{r}+{gap})<1),{gap}/(C{r}-D{r}+{gap}),"never"))', fmt='0%')
    put(ws, 'A13', 'Sum of weights and weighted scores', bold=True); put(ws, 'B13', '=SUM(B5:B12)', bold=True, fmt='0%')
    for col in 'CD':
        put(ws, f'{col}13', f'=SUMPRODUCT($B$5:$B$12,{col}5:{col}12)', bold=True, fmt='0.0')
    put(ws, 'E13', '=IF(ABS(B13-1)>0.0001,"The weights must add up to 100%",IF(ABS(C13-D13)<0.2,"Nearly tied: look for a new fact",IF(C13>D13,C4,D4)&": higher score"))', bold=True); put(ws, 'F13', None)
    row(ws, 15, ('Functions (verbs, no parts)', '', '', '', 'Interface: from, to, what crosses', ''), head=True)
    for i in range(10):
        put(ws, f'A{16 + i}', FUN[p['key']][i] if i < 7 else None, edit=True); put(ws, f'E{16 + i}', None, edit=True)

    for name, title, lead, lines in (DRONE if p is V.DRONE else SAT):
        ws = sheet(wb, name, title, lead, (48, 14, 11, 52))
        row(ws, 4, ('Quantity', 'Value', 'Unit', 'Note'), head=True)
        r = 4
        for x in lines:
            r += 1
            if isinstance(x, str):
                for col in 'ABCD':
                    put(ws, f'{col}{r}', x[2:] if col == 'A' else None, bold=True).fill = grey
                continue
            key, label, value, unit, note, fmt = x
            f = isinstance(value, str)
            put(ws, f'A{r}', label); put(ws, f'B{r}', fill(value) if f else value, edit=not f, fmt=fmt); put(ws, f'C{r}', unit); put(ws, f'D{r}', note or (None if f else 'Sample value'))
            height(ws, r, ((note, 52), (label, 48)))
            names[key] = f"'{name}'!$B${r}"
        ws.conditional_formatting.add(f'B5:B{r}', FormulaRule(formula=['AND(LEFT($A5,6)="Margin",ISNUMBER(B5),B5<0)'], font=RED))

    ws = sheet(wb, 'Margins', 'Margins', 'One page for your preliminary design review. Everything comes from the other sheets. Red means that a limit is broken.', (44, 14, 14, 10, 14, 44))
    row(ws, 4, ('What', 'Limit or target', 'We have', 'Unit', 'Margin', 'What we do about it'), head=True)
    M = MARG_D if p is V.DRONE else MARG_S
    for r, (what, need, have, unit, mar, f1, f2) in enumerate(M, 5):
        put(ws, f'A{r}', what); put(ws, f'B{r}', fill(need) if isinstance(need, str) else need, fmt=f1); put(ws, f'C{r}', fill(have), fmt=f1); put(ws, f'D{r}', unit); put(ws, f'E{r}', fill(mar), bold=True, fmt=f2); put(ws, f'F{r}', None, edit=True)
    ws.conditional_formatting.add(f'E5:E{4 + len(M)}', CellIsRule(operator='lessThan', formula=['0'], font=RED))
    return names


# ------------------------------------------------------------------------------------------------ Units 7 to 10
HAZ = {'drone': [('The motor stops over people', 2, 5, 'Closed beach section, no flight over people', 2, 2), ('A propeller cuts a hand at launch', 3, 4, 'Motor starts after the throw, second switch', 1, 4), ('The battery burns', 2, 5, 'Fireproof box, damaged batteries retired', 1, 4), ('Another aircraft comes close', 2, 5, 'Second person watches the sky', 1, 5), ('Birds leave their nests', 4, 3, 'Planning distance, see below', 2, 2)],
       'satellite': [('The battery bursts and leaves debris', 2, 5, 'Protection, emptied at the end', 1, 5), ('A panel opens inside the dispenser', 2, 5, 'Two locks and a 30 min timer', 1, 5), ('The satellite dies early and stays up for years', 3, 4, 'Timer opens the panels without the computer', 2, 3), ('The radio does not stop sending', 2, 4, 'Command and timer stop it', 1, 3), ('A metal part survives the fall to Earth', 1, 5, 'No large steel or titanium parts', 1, 4)]}
SAFE_D = [('stray_t', 'Time without a link before it turns', 5, 's', 'D-9', '0'), ('bank', 'Bank angle in the turn', 30, '°', '', '0'), ('nest', 'Limit around nests', 100, 'm', 'D-10', '0'), ('straight', 'Straight on', '={V}*{stray_t}', 'm', '', '0'), ('turnr', 'Turn radius', '={V}^2/(9.80665*TAN(RADIANS({bank})))', 'm', '', '0'), ('calmstray', 'Farthest from the line, still air', '={straight}+{turnr}', 'm', '', '0'), ('swind', 'Wind from behind', 5, 'm/s', '', '0.0'), ('stray', 'Farthest from the line, with this wind', '={straight}+{turnr}*COS(ASIN({swind}/{V}))+{swind}*({stray_t}+{turnr}*(PI()/2+ASIN({swind}/{V}))/{V})', 'm', '', '0'), ('plan', 'Planning distance from nests, at least', '={nest}+{stray}', 'm', '', '0')]
SAFE_S = [('body', 'Surface of the body', 0.156, 'm²', '', '0.000'), ('panel', 'Area of one panel', 0.034, 'm²', '', '0.000'), ('npan', 'Number of panels that fold out', 2, '', '', '0'), ('aopen', 'Average area, panels open, tumbling', '=({body}+2*{npan}*{panel})/4', 'm²', '', '0.000'), ('aclosed', 'Average area, panels closed, tumbling', '={body}/4', 'm²', '', '0.000'),
          ('dopen', 'Dead after the mission, thin air: years left', '=({Lh}-{life})*{area}/{aopen}', 'years', 'Limit 5 years', '0.0'), ('dclosed', 'Never works, thin air: years', '={Lh}*{area}/{aclosed}', 'years', 'Limit 5 years', '0.0'), ('dclosed2', 'Never works, average air: years', '={L}*{area}/{aclosed}', 'years', 'Limit 5 years', '0.0')]
PLAN = {'drone': ([('Management and reviews', 6), ('Airframe', 9), ('Motor, propeller and batteries', 5), ('Camera and avionics', 8), ('Software for flight and maps', 7), ('Tests', 10)], .20, 26,
                  [('A', 'Finish the details', 4, None, None), ('B', 'Order parts', 6, 'A', None), ('C', 'Write software', 5, 'A', None), ('D', 'Build', 4, 'B', None), ('E', 'Ground tests', 3, 'C', 'D'), ('F', 'Flight tests', 3, 'E', None), ('G', 'Report', 2, 'F', None)], (22, 20, 23)),
        'satellite': ([('Management and reviews', 40), ('Structure and heat', 30), ('Power', 45), ('Camera', 90), ('Pointing system', 60), ('Radio and ground station', 50), ('Tests', 75), ('Licenses, papers and delivery', 30)], .25, 52,
                      [('A', 'Finish the details', 8, None, None), ('B', 'Order parts', 20, 'A', None), ('C', 'Write software', 16, 'A', None), ('D', 'Assemble', 8, 'B', None), ('E', 'Shake and heat tests', 6, 'C', 'D'), ('F', 'Final checks', 4, 'E', None), ('L', 'Licenses', 30, 'A', None), ('G', 'Deliver', 2, 'F', 'L')], (190, 180, 200))}
RISKS = {'drone': [('The battery gives less than planned', 3, 4, 'Below 145 Wh'), ('Motor and propeller are less efficient', 3, 4, 'More than 235 W'), ('The maps are not accurate enough', 3, 4, 'Error above 7.2 cm'), ('Parts come late', 4, 3, 'One week late'), ('The drone cannot be seen at 808 m', 3, 4, 'One failed try'), ('A crash during tests', 2, 5, 'Any crash'), ('Gusts stall the drone', 3, 3, 'Wind above 5 m/s'), ('Permission to fly comes late', 2, 4, 'No answer in week 6'), ('Data are lost', 2, 4, 'One copy only'), ('A key person drops out', 2, 3, 'Two weeks away')],
         'satellite': [('The timer for the panels fails', 3, 5, 'One failure'), ('A license comes late', 3, 4, 'No answer in week 12'), ('Parts come late', 4, 3, 'Two weeks late'), ('The Sun is very active', 3, 4, 'Orbit falls faster than planned'), ('The pixel is larger than planned', 3, 4, 'More than 60 m'), ('The battery gets too cold', 3, 4, 'Below 5 °C'), ('The software is late', 3, 3, 'Two weeks late'), ('The radio link is weaker', 2, 4, 'Less than 3 dB'), ('The launch moves', 4, 2, 'New date'), ('A key person leaves', 2, 4, 'Any notice')]}
TEST = {'drone': ('Energy of the battery at 5 °C, Wh', [149, 152, 147, 151, 146], 145, 'at least', 'Error of the map at check points, cm', [4, -6, 9, -3, 7, -8, 2, 5, -7, -4], 7.2, 'Drone seen at 480 m', 30),
        'satellite': ('Efficiency of the solar cells, %', [27.6, 27.2, 27.5, 27.1, 27.6], 26, 'at least', 'Error of the pointing system, 0.1° (made up)', [2, -3, 1, 4, -2, -1, 3, -4, 0, 2], 5, 'Panels opened', 40)}
PROOF = {'drone': [('D-1', 'Two flights, whole site', 'proven'), ('D-2', '2.5 cm on a printed target', 'proven'), ('D-3', 'From D-13', 'open'), ('D-4', 'Mean of 40.9 to 44.3 min inside assumed bounds', 'proven'), ('D-5', '52% left after each flight at 5 m/s', 'proven'), ('D-6', 'Flight log: at most 104 m', 'proven'), ('D-7', 'Scale: 4.42 kg', 'proven'), ('D-8', '30 of 30 at 480 m', 'proven'), ('D-9', 'Came home 10 of 10', 'proven'), ('D-10', 'Closest line 310 m', 'proven'), ('D-11', 'Rehearsal: 19 hours', 'proven'), ('D-12', 'Deletion list', 'proven'), ('D-13', '6.2 cm with 10 points', 'open')],
         'satellite': [('S-1', '644 pixels on 200 ha', 'proven'), ('S-2', '56 m from 520 km', 'proven'), ('S-3', 'Test with known light', 'proven'), ('S-4', '5.5 days', 'proven'), ('S-5', '24 pictures', 'proven'), ('S-6', 'Scale: 4.41 kg', 'proven'), ('S-7', 'Gauge', 'proven'), ('S-8', '31 min', 'proven'), ('S-9', '46 min', 'proven'), ('S-10', 'Waits for the debris report', 'open'), ('S-11', '12 s', 'proven'), ('S-12', '2.2 years in dense air', 'proven'), ('S-13', '27° on average', 'proven'), ('S-14', '40 of 40', 'proven')]}
FINAL = {'drone': [('Mass, kg', 4.35, '={mass}', 4.42, 5.0, '0.00'), ('Battery time, min', None, '={t}', 42.6, 40, '0.0'), ('One pixel, cm', 2.44, '={gsd}', 2.5, 3.0, '0.00'), ('Error of one map, cm', None, '={sig}', 6.2, 7.2, '0.0'), ('Battery left at landing, windy', None, '={leftw}', 0.52, 0.20, '0%')],
         'satellite': [('Mass, kg', 4.30, '={mass}', 4.41, 5.0, '0.00'), ('One pixel, m', 55.6, '={gsd2}', 56, 60, '0.0'), ('Power margin after the mission', None, '={mp}', 0.239, 0, '0.0%'), ('Data each day, Mbit (target: at least the data to send)', 197, '={dhave}', None, '={dneed}', '0'), ('Wait for a clear picture, days', 10, '={wait}', None, 10, '0.0')]}


def later(wb, p, names, sheet, put, row, height, grey):
    """Safety, Plan, Tests, Proof, Final"""
    from openpyxl.worksheet.datavalidation import DataValidation
    fill = lambda f: re.sub(r'\{(\w+)\}', lambda m: names[m[1]], f) if isinstance(f, str) else f  # noqa: E731
    key = p['key']

    ws = sheet(wb, 'Safety', 'Safety', 'Unit 7. Score each hazard from 1 to 5, before and after your action. From 10 upward, something has to change.', (48, 14, 11, 12, 44, 12, 12, 12))
    row(ws, 4, ('Hazard', 'Likely', 'Bad', 'Score', 'What we do', 'Likely', 'Bad', 'Score'), head=True)
    for r in range(5, 15):
        t = HAZ[key][r - 5] if r - 5 < len(HAZ[key]) else (None,) * 6
        for col, v in zip('ABCEFG', t):
            put(ws, f'{col}{r}', v, edit=True)
        put(ws, f'D{r}', f'=IF(B{r}="","",B{r}*C{r})'); put(ws, f'H{r}', f'=IF(F{r}="","",F{r}*G{r})'); height(ws, r, ((t[0], 48), (t[3], 44)))
    for a in ('D5:D14', 'H5:H14'):
        ws.conditional_formatting.add(a, FormulaRule(formula=[f'AND(ISNUMBER({a[:2]}),{a[:2]}>=10)'], font=RED))
    row(ws, 16, ('How far it can go wrong', 'Value', 'Unit', 'Note'), head=True)
    for r, (k, label, value, unit, note, fmt) in enumerate(SAFE_D if key == 'drone' else SAFE_S, 17):
        put(ws, f'A{r}', label); put(ws, f'B{r}', fill(value), edit=not isinstance(value, str), fmt=fmt); put(ws, f'C{r}', unit); put(ws, f'D{r}', note)
        names[k] = f"'Safety'!$B${r}"; height(ws, r, ((note, 12), (label, 48)))

    costs, share, weeks, tasks, ev = PLAN[key]
    ws = sheet(wb, 'Plan', 'Plan', 'Unit 8. Costs in thousands of made-up dollars. Tasks may only wait for tasks that stand above them.', (12, 40, 12, 12, 12, 12, 12, 14, 12))
    row(ws, 4, ('No.', 'Piece of work', 'Cost, $k'), head=True)
    for r in range(5, 15):
        t = costs[r - 5] if r - 5 < len(costs) else (None, None)
        put(ws, f'A{r}', r - 4); put(ws, f'B{r}', t[0], edit=True); put(ws, f'C{r}', t[1], edit=True, fmt='0.0')
    put(ws, 'B15', 'Sum', bold=True); put(ws, 'C15', '=SUM(C5:C14)', bold=True, fmt='0.0'); put(ws, 'B16', 'Reserve'); put(ws, 'C16', share, edit=True, fmt='0%'); put(ws, 'B17', 'Budget', bold=True); put(ws, 'C17', '=C15*(1+C16)', bold=True, fmt='0.0')
    row(ws, 19, ('Task', 'What', 'Weeks', 'Waits for', 'and for', 'Start', 'End', 'Latest start', 'Float'), head=True)
    a, b = 20, 31
    for r in range(a, b + 1):
        t = tasks[r - a] if r - a < len(tasks) else (None,) * 5
        for col, v in zip('ABCDE', t):
            put(ws, f'{col}{r}', v, edit=True)
        look = lambda c: f'IFERROR(VLOOKUP({c}{r},$A${a}:$G${r - 1},7,FALSE),0)' if r > a else '0'  # noqa: E731, B023
        put(ws, f'F{r}', f'=IF(C{r}="","",MAX({look("D")},{look("E")}))'); put(ws, f'G{r}', f'=IF(C{r}="","",F{r}+C{r})')
        end = f'$C$33'
        nxt = lambda c: f'IF(COUNTIF({c}{r + 1}:{c}${b + 1},A{r})>0,_xlfn.MINIFS(H{r + 1}:H${b + 1},{c}{r + 1}:{c}${b + 1},A{r}),{end})'  # noqa: E731, B023
        put(ws, f'H{r}', f'=IF(C{r}="","",MIN({nxt("D")},{nxt("E")})-C{r})'); put(ws, f'I{r}', f'=IF(C{r}="","",H{r}-F{r})')
    ws.conditional_formatting.add(f'I{a}:I{b}', FormulaRule(formula=[f'AND(ISNUMBER(I{a}),I{a}=0)'], font=RED))
    put(ws, 'B33', 'Length of the project, weeks', bold=True); put(ws, 'C33', f'=MAX(G{a}:G{b})', bold=True); put(ws, 'B34', 'Weeks available'); put(ws, 'C34', weeks, edit=True); put(ws, 'B35', 'Weeks in reserve'); put(ws, 'C35', '=C34-C33')
    row(ws, 37, ('', 'Progress today, $k', 'Value'), head=True)
    for r, (label, v) in enumerate(zip(('Planned value', 'Earned value', 'Actual cost'), ev), 38):
        put(ws, f'B{r}', label); put(ws, f'C{r}', v, edit=True, fmt='0.0')
    for r, (label, fm, fmt) in enumerate((('Cost index', '=C39/C40', '0.000'), ('Schedule index', '=C39/C38', '0.000'), ('Forecast of the final cost', '=C15/C41', '0.0'), ('Left of the budget', '=C17-C43', '0.0')), 41):
        put(ws, f'B{r}', label, bold=True); put(ws, f'C{r}', fm, bold=True, fmt=fmt)
    ws.conditional_formatting.add('C44', CellIsRule(operator='lessThan', formula=['0'], font=RED))
    row(ws, 46, ('Rank', 'Risk', 'Likely', 'Bad', 'Score', 'Trigger'), head=True)
    for r in range(47, 57):
        t = RISKS[key][r - 47]
        put(ws, f'A{r}', f'=IF(E{r}="","",RANK(E{r},$E$47:$E$56))'); put(ws, f'B{r}', t[0], edit=True); put(ws, f'C{r}', t[1], edit=True); put(ws, f'D{r}', t[2], edit=True); put(ws, f'E{r}', f'=IF(C{r}="","",C{r}*D{r})'); put(ws, f'F{r}', t[3], edit=True)
        ws.merge_cells(f'F{r}:I{r}')

    what, five, lim, _, what2, ten, lim2, what3, n = TEST[key]
    ws = sheet(wb, 'Tests', 'Tests', 'Unit 9. The data are made up. Replace them with your own sample data. The sheet works out the range for the true value.', (46, 14, 60))
    row(ws, 4, (what, 'Value', 'Note'), head=True)
    for i in range(10):
        put(ws, f'A{5 + i}', f'Run {i + 1}'); put(ws, f'B{5 + i}', five[i] if i < 5 else None, edit=True); put(ws, f'C{5 + i}', None)
    for r, (label, fm, note) in enumerate((('Mean', '=AVERAGE(B5:B14)', ''), ('Spread (sample standard deviation)', '=STDEV(B5:B14)', ''), ('Half width of the 95% range', '=TINV(0.05,COUNT(B5:B14)-1)*B16/SQRT(COUNT(B5:B14))', 't × s/√n'), ('Lower end', '=B15-B17', ''), ('Upper end', '=B15+B17', '')), 15):
        put(ws, f'A{r}', label, bold=True); put(ws, f'B{r}', fm, bold=True, fmt='0.00'); put(ws, f'C{r}', note)
    put(ws, 'A20', 'Must be at least'); put(ws, 'B20', lim, edit=True); put(ws, 'A21', 'Verdict', bold=True); put(ws, 'B21', '=IF(B18>=B20,"proven",IF(B19<B20,"disproven","open"))', bold=True); put(ws, 'C21', 'Uses the whole range, not only the mean')
    row(ws, 23, (what2, 'Value', 'Note'), head=True)
    for i in range(20):
        put(ws, f'A{24 + i}', f'Point {i + 1}'); put(ws, f'B{24 + i}', ten[i] if i < 10 else None, edit=True); put(ws, f'C{24 + i}', None)
    for r, (label, fm, note) in enumerate((('Spread', '=STDEV(B24:B43)', ''), ('Largest likely spread (95%)', '=B44*SQRT((COUNT(B24:B43)-1)/CHIINV(0.95,COUNT(B24:B43)-1))', 'With few points, the true spread may be much larger')), 44):
        put(ws, f'A{r}', label, bold=True); put(ws, f'B{r}', fm, bold=True, fmt='0.0'); put(ws, f'C{r}', note)
    put(ws, 'A46', 'Must be at most'); put(ws, 'B46', lim2, edit=True); put(ws, 'A47', 'Verdict', bold=True); put(ws, 'B47', '=IF(B45<=B46,"proven",IF(B44>B46,"not met","open"))', bold=True); put(ws, 'C47', None)
    row(ws, 49, ('Trials that all worked', 'Value', 'Note'), head=True)
    put(ws, 'A50', what3); put(ws, 'B50', n, edit=True); put(ws, 'C50', 'Number of trials, all successful'); put(ws, 'A51', 'Works at least in', bold=True); put(ws, 'B51', '=0.05^(1/B50)', bold=True, fmt='0.0%'); put(ws, 'C51', 'With 95% confidence')

    ws = sheet(wb, 'Proof', 'Proof', 'Unit 9. One line for each requirement. “Open” is an honest answer. The sample results are made up.', (12, 60, 20))
    row(ws, 4, ('No.', 'Proof', 'Result'), head=True)
    dv = DataValidation(type='list', formula1='"open,proven,disproven"', allow_blank=True)
    ws.add_data_validation(dv)
    for i in range(20):
        t = PROOF[key][i] if i < len(PROOF[key]) else (None,) * 3
        for col, v in zip('ABC', t):
            put(ws, f'{col}{5 + i}', v, edit=True)
        dv.add(f'C{5 + i}')
    put(ws, 'B26', 'Requirements', bold=True); put(ws, 'C26', '=COUNTA(A5:A24)', bold=True); put(ws, 'B27', 'Proven', bold=True); put(ws, 'C27', '=COUNTIF(C5:C24,"proven")', bold=True); put(ws, 'B28', 'Coverage', bold=True); put(ws, 'C28', '=IF(C26=0,"",C27/C26)', bold=True, fmt='0%')
    ws.conditional_formatting.add('C5:C24', FormulaRule(formula=['OR(C5="open",C5="disproven")'], font=RED))

    ws = sheet(wb, 'Final', 'Final', 'Unit 10. The way from the first guess to the tested value. “Now” comes from the other sheets. If you accept the changes from Unit 8, enter them there first.', (44, 14, 14, 14, 14))
    row(ws, 4, ('What', 'First guess', 'Now', 'Tested', 'Limit or target'), head=True)
    for r, (label, first, now, test, lim, fmt) in enumerate(FINAL[key], 5):
        put(ws, f'A{r}', label); put(ws, f'B{r}', first, edit=True, fmt=fmt); put(ws, f'C{r}', fill(now), fmt=fmt); put(ws, f'D{r}', test, edit=True, fmt=fmt); put(ws, f'E{r}', fill(lim), fmt=fmt)
    r = 6 + len(FINAL[key])
    put(ws, f'A{r}', 'Requirements proven', bold=True); put(ws, f'C{r}', "='Proof'!$C$28", bold=True, fmt='0%'); put(ws, f'A{r + 1}', 'Forecast of the cost, $k', bold=True); put(ws, f'C{r + 1}', "='Plan'!$C$43", bold=True, fmt='0.0'); put(ws, f'E{r + 1}', "='Plan'!$C$17", fmt='0.0')
    if key == 'drone':   # Lab F: the last report, planned 36, earned 35, spent 39
        put(ws, f'A{r + 2}', 'Forecast after the last report (Lab F), $k', bold=True); put(ws, f'C{r + 2}', "='Plan'!$C$15*39/35", bold=True, fmt='0.0'); put(ws, f'E{r + 2}', "='Plan'!$C$17", fmt='0.0')
        put(ws, f'A{r + 3}', 'The first forecast uses the report on the sheet “Plan” (week 11).')
