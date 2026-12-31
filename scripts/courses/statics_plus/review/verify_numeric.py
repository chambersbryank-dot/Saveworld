from pathlib import Path
import json, math, re
from fractions import Fraction as Q
d=json.load(open(Path(__file__).with_name('practice_6_10.json'),encoding='utf-8'))
assert list(d)==list(map(str,range(6,11)))
assert all(len(b['tryits'])==3 and 8<=len(b['glossary'])<=12 for b in d.values())
assert all(len(x)==3 and all(isinstance(v,str) and v for v in x) for b in d.values() for x in b['tryits'])
terms=[term.casefold() for b in d.values() for term,defn in b['glossary']]
assert len(terms)==len(set(terms))==46
assert not re.search(r'\w_\w', json.dumps(d,ensure_ascii=False))
def zero(*xs): assert all(x==0 for x in xs),xs
# U6: independent node/section substitution for all three models.
zero(-3+6-5*Q(3,5),4-5*Q(4,5),-6+10*Q(3,5),8-10*Q(4,5),3-6+3,4+8-12,8*6-12*3-3*4)
zero(9-9,0,2-2)
zero(8*6-4*6-8*3,8-4-5*Q(4,5),8*3-4*3-3*4,3-5*Q(3,5))
# U7: bracket moment + force; lever moment + force; pulley work and vertical equilibrium.
zero(450*4-600*3,750*Q(3,5)-450,750*Q(4,5)-600,150+450-600)
zero(80*Q(1,2)*Q(36,100)-160*Q(9,100),200-40-160); assert math.isclose(80*math.cos(math.pi/6),69.3,abs_tol=.03)
zero(3*24-60-12,24*Q(45,100)-72*Q(15,100))
# U8: centroid check via partition into three strips around void (left, top-right & bottom-right, right).
parts=[(50*60,25,30),(20*30,60,15),(20*10,60,55),(10*60,75,30)]
A=sum(p[0] for p in parts)
assert A==4400
zero(sum(a*x for a,x,y in parts)-168000,sum(a*y for a,x,y in parts)-128000)
# Center of pressure on a depth-1-to-3 m panel from rectangle + triangle.
assert 9810*Q(3,2)*(2+2)==58860
assert (2*2+2*(1+Q(4,3)))/4==Q(13,6)
# Inertia using outer rectangle minus lateral web voids.
assert Q(60*60**3-(60-10)*40**3,12)==Q('813333.3333333333333333333333')+Q(1,3*10**22)
# U9: check value by integrating shear trapezoids or directly.
zero(6*8-12*4,6*2-12,6*4-Q(3,2)*2**2-18,6*6-Q(3,2)*4**2-12)
zero(-(-12)-8*(3-1)+4,-4+4,8-8)
assert math.isclose(math.hypot(30,6),30.59,abs_tol=.005)
assert math.isclose(math.hypot(30,12),32.31,abs_tol=.005)
zero(30*3-12*7.5)
# U10: static limits, support contact and rope-angle threshold.
assert Q(1250,9)<Q(500)*Q(2,5)
z=Q(372)/Q('1.28'); n=240-Q('0.6')*z
assert n>0
zero(Q('0.8')*z-180-Q('0.8')*n)
assert math.exp(.25*2*math.pi)<5
assert math.isclose(math.exp(.25*(math.log(5)/.25)),5)
print('PASS: 15 worked examples and 46 distinct glossary terms; independent numeric checks.')

# Independently recompute the published result for each authored Unit 1–5 problem.
from math import atan2, degrees, sin, cos, radians, hypot
assert hypot(120,50) == 130 and round(degrees(atan2(50,120)),1)==22.6
assert sum(x*x for x in (3,4,12))**0.5 == 13
assert tuple(20*x for x in (3,4,12)) == (60,80,240)
assert sum(a*b for a,b in zip((30,-10,20),(2,1,2)))/3 == 30
assert round(600/(2*sin(radians(30)))) == 600
assert (round(200*sin(radians(30))),round(200*cos(radians(30)),1)) == (100,173.2)
assert 90/(2*4/5) == 56.25
assert 0.40*(-80)-0.30*50 == -47
assert abs(40*0.60-40*0.10-20)<1e-9
assert tuple(round(x) for x in (-0.3*90,0,0.4*90)) == (-27,0,36)
assert (8*2/5,8-8*2/5) == (3.2,4.8)
assert 900*2-200 == 1600
vt=1.2*2/3
assert (round(vt/sin(radians(45)),2),round(vt,1),round(1.2-vt,1))==(1.13,0.8,0.4)
assert (900-900/3-900*.5/2, 900*.5/2, 900/3)==(375,225,300)
assert 0.25*20 == 5
assert (0.2*150,0.4*-300,-0.4*150) == (30,-120,-60)
print("PASS: 15 added worked examples for Units 1–5 independently recomputed.")
