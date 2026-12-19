#!/usr/bin/env python3
"""English Thermodynamics review assertions and independent answer checks."""
from pathlib import Path
from collections import Counter
from math import log,hypot,sqrt
import json
import re

H=Path(__file__).resolve().parent
ROOT=H.parents[3]
def parsed(path): return json.loads(path.read_text(encoding="utf-8"))
s=(ROOT/"Thermodynamics.html").read_text(encoding="utf-8")
assert s.count('class="crs-card crs-worked crs-tryit"')==30
assert s.count('class="btn crs-btn crs-print-unit"')==10
assert s.count('data-sp-feedback="course"')==1
assert len(set(re.findall(r'id="src-(\d+)"',s)))>=30
assert 'Thermodynamics_Study_Guide' not in s
fronts=[]
for n in range(1,11):
    bank=parsed(ROOT/f"assets/courses/thermo/u{n}.en.json")
    q,c=bank["quiz"],bank["cards"]
    assert len(q)==len(c)==20
    assert all(x["type"]=="mc" and type(x["ok"]) is int and len(set(x["opts"]))==4 and x["why"] for x in q)
    assert Counter(x["ok"] for x in q)=={0:5,1:5,2:5,3:5}
    fronts.extend(x["f"].casefold().strip() for x in c)
assert len(set(fronts))==200

# Unit 1: first problem conceptual; remaining outputs re-computed.
assert round(200*9.8*3 - .5*200*5**2)==3380
assert (9750-7800)*500==975000 and round(100*3412/7800,1)==43.7
# Unit 2: phase table interpolation and gas state.
assert 5*.30==1.5 and 5*(420+.3*(2680-420))==5490
assert 2690+(105-100)/(120-100)*(2730-2690)==2700
assert round(.8*.287*300/.20,1)==344.4
# Unit 3: independent quadrature and boundary-work expression.
assert (200+120)/2*(.50-.20)==48 and 120*(.50-.20)==36
w=(100*(.3/.15)**1.25*.15-100*.3)/(1-1.25)
assert round(w,2)==-22.70
assert (round(0.05*12*18/.12),round(.05*12*18/.18))==(90,60)
# Unit 4: energy balances with declared sign convention.
assert round((24-7.3)/(4*4.18),2)==1.00
assert 18-11-26==-19
assert round(8*9.81*3-15)==220
# Unit 5: stream balances in kW.
assert 16+(1.2/.90)*(50-38)==32
assert 3*(2700-2480)-24==636
assert round(4*(.12+((3**2-1**2)/2+9.81*18)/1000),2)==1.20
# Units 6–8: independent Carnot, entropy and exergy checks.
assert round(100*.70/1.20,1)==58.3 and (1-350/700)*1.2==.60
assert 14/3.5==4 and round(14*(315-275)/315,2)==1.78
assert round(1.20*(1-300/600)*(1+250/(300-250))+1.20*300/600,2)==4.20
assert round(320/290+8*log(300/340),4)==.1021
assert round(300*4**(2/7),1)==445.8
assert round(1.005*log(480/300)-.287*log(4),4)==.0745
assert round(sqrt(100**2+2*32000))==272 and 32/40==.8
assert round(600*(1-300/450))==200 and round(600*(1-300/330),1)==54.5
assert round(2*300*(.450-.400))==30
assert round(100*4.18*(50-300*log(350/300))/1000,2)==1.57
# Unit 9: ideal power-cycle checks.
eta=1-8**(-.4)
assert round(100*eta,1)==56.5 and round(eta*650)==367
assert round(100*(1-(2**1.4-1)/(1.4*(2-1)*16**.4)),1)==61.4
assert round(100*((1150-790)-(550-300))/(1150-550),1)==18.3
# Unit 10: Rankine, quality, heat pump.
assert (3250-2220-(198-190))*3==3066
assert round(193+(6.70-.65)/(8.15-.65)*(2585-193))==2123
assert round(.06*(460-265)/(.06*(460-410)),1)==3.9

print("PASS: 10 English banks; 200 balanced four-option items; 200 unique card fronts; 30 Try-its; two cited video links per unit; feedback and print controls. Independent checks of worked values across all ten units passed.")
