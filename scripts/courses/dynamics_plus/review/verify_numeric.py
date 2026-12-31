import json, math, re
from pathlib import Path
from fractions import Fraction as Q

d=json.loads(Path(__file__).with_name('practice_6_10.json').read_text(encoding='utf-8'))
assert set(d)==set(map(str,range(6,11)))
assert all(len(b['tryits'])==3 and 8<=len(b['glossary'])<=10 for b in d.values())
assert all(len(x)==3 and all(isinstance(v,str) and v for v in x) for b in d.values() for x in b['tryits'])
terms=[term.casefold() for b in d.values() for term,definition in b['glossary']]
assert len(terms)==len(set(terms))==48
assert not re.search(r'\w_\w',json.dumps(d,ensure_ascii=False))

def close(got, expected, tol):
    assert math.isclose(got,expected,rel_tol=0,abs_tol=tol),(got,expected,tol)
def zero(*xs):
    assert not any(xs),xs

g=Q('9.81')
# 6.1: weigh the final shore displacements independently.
dx=Q(-4,11); box_dx=Q(40,11)
zero(200*dx+20*box_dx,box_dx-dx-4)
close(abs(dx),.364,.0005); close(box_dx,3.64,.005)
# 6.2: Newton pair and direction from vector components.
zero(2*6-12,2*8-16)
assert math.hypot(12,-16)==20
close(math.degrees(math.atan2(16,12)),53.1,.05)
# 6.3: compare momentum in fixed system, then differentiate mass times held speed.
zero(18*2-12*3,2*3-6)
# 7.1: differentiate x=R cos(theta),y=R sin(theta) at theta=0.
radius=Q(1,4); omega=6; alpha=-2
zero(radius*omega-Q(3,2), -radius*omega**2+9, radius*alpha+Q(1,2))
close(math.hypot(9,.50),9.01,.005)
# 7.2: signed mesh conditions using pitch radius proportional to tooth count.
zero(24*(-300)+36*(200),36*(200)+60*(-120),24*(-300)+60*(120))
# 7.3: independent planar rigid velocity/acceleration calculation at B.
# vB = vA + omega * (-4,-3); aB = aA + alpha*(-4,-3) - omega²*(-3,4).
omega=Q(1,2); alpha=Q(-1,16)
zero(2-4*omega,-3*omega+Q(3,2),-1-4*alpha+3*omega**2,-3*alpha-4*omega**2+Q(13,16))
# 8.1: use component-by-component parallel shifts.
r=Q(3,10); offset=Q(1,5)
I=4*(r*r/2+offset*offset)+(r*r+offset*offset)
zero(I-Q('0.470'),I*2-Q('.94'))
# 8.2: substitute into the two mass equations and pulley torque.
a=Q('2.943'); th=5*(g-a); tl=2*(g+a); R=Q('.20')
zero(5*g-th-5*a,tl-2*g-2*a,(th-tl)*R-Q('.12')*a/R)
close(th,34.3,.05); close(tl,25.5,.05)
# 8.3: compare friction required from translation, torque, and threshold.
a=Q('3.27'); R=Q('.20'); cylinder=3
f=(g/2-a)*cylinder
zero(f*R-Q(1,2)*cylinder*R**2*(a/R))
N=cylinder*float(g)*math.cos(math.pi/6)
close(N,25.49,.005)
assert .15<float(f)/N<.20
# 9.1: use Newton + torque and integrate constant acceleration to verify energy result.
m=4; F=3; x=3; a=Q(2*F,3*m)
assert 1+2*a*x==2**2
zero(Q(1,2)*m*2**2-8,Q(1,4)*m*2**2-4,8+4-3-F*x)
# 9.2: independently integrate omega(t) = -5 + (0.75/0.8)t², then torque times omega.
t=4; I=Q(4,5)
assert -5+Q(3,4)/I*t*t==10
close(math.sqrt(Q(16,3)),2.31,.005)
work=-Q(15,4)*t**2 + Q(45,128)*t**4
zero(work-30)
# 9.3: conserve angular momentum and check final energy with H²/(2I).
H=Q(9,2)
zero(H/Q(9,8)-4,H**2/(2*Q(9,8))-H**2/(2*Q(3,2))-Q(9,4))
# 10.1: solve due force per unit displacement, check combined static extension from individual springs.
ext=g/100+g/300
zero(ext-Q('.1308'))
close(math.sqrt(float(g/ext))/(2*math.pi),1.38,.005)
close(math.sqrt(400)/(2*math.pi),3.18,.005)
# 10.2: independently infer decay rate from amplitude and elapsed time, then compare zeta.
td=.4; sigma=math.log(9/4)/(2*td); w_d=2*math.pi/td
close(sigma/math.hypot(sigma,w_d),.0644,.00005)
close(4*math.exp(-sigma*td),2.67,.005)
# 10.3: derive forced amplitude directly from the dimensional stiffness and damping terms.
def amp(w): return 2/math.hypot(100-w*w,4*w)
close(amp(8),.0415,.00005)
close(amp(10),.050,.00005)
print('PASS: 15 worked examples and 48 distinct glossary terms; independent numeric checks.')

# Independently compute the published answers for units 1–5.
assert 3+(6*3-3**2)+((6*4-4**2)-(6*3-3**2))==11
assert (6*3-3**2)-((6*4-4**2)-(6*3-3**2))==10
assert 2*(25-3*5)/5**2==0.8 and 3+0.8*5==7
assert math.sqrt(1**2+2*2**2)==3
t=math.sqrt(2*1.25/9.81); assert (round(t,3),round(3*t,2))==(0.505,1.51)
assert round(math.hypot(-2,6**2/4),2)==9.22
assert (-.5*2**2,2*.30*2)==(-2,1.2)
assert round((70-.25*12*9.81)/12,2)==3.38
a=9.81*(5-3)/(5+3); assert a==2.4525 and round(3*(9.81+a),2)==36.79
assert 2*5**2/1.25==40
assert round(math.sqrt(1**2+(2/2)*(4*3**2/2)),2)==4.36
assert round(math.sqrt(120*.20**2/1.5),2)==1.79
p=10*9.81*1.5/3; assert round(p,2)==49.05 and round(100*p/75,1)==65.4
j=.5*.5*12; assert j==3 and (4*2+j)/4==2.75
v=(2*5-3)/(2+3); assert v==1.4 and round((2*5**2+3-5*v**2)/2,1)==21.6
v=-.75*8; assert v==-6 and round(.2*(v-8),1)==-2.8
print("PASS: 15 added worked examples for Units 1–5 independently recomputed.")
