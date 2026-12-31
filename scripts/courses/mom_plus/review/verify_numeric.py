import json, math, re
from pathlib import Path
from fractions import Fraction as Q

d=json.loads(Path(__file__).with_name('practice_6_10.json').read_text(encoding='utf-8'))
assert set(d)==set(map(str,range(6,11)))
assert all(len(b['tryits'])==3 and 8<=len(b['glossary'])<=10 for b in d.values())
assert all(len(x)==3 and all(isinstance(v,str) and v for v in x) for b in d.values() for x in b['tryits'])
terms=[term.casefold() for b in d.values() for term,definition in b['glossary']]
assert len(terms)==len(set(terms))==47
assert not re.search(r'\w_\w',json.dumps(d,ensure_ascii=False))

def close(got, expected, tol):
    assert math.isclose(got, expected, rel_tol=0, abs_tol=tol), (got,expected,tol)
def zero(*xs):
    assert not any(xs),xs

# 6.1: closed form of rectangular profile and an independent first-moment integral.
V=18000; b=60; h=120; y=30
peak=Q(3,2)*Q(V,b*h)
assert peak==Q('3.75')
tau=peak*(1-Q(y,h//2)**2)
assert tau==Q('2.8125') and tau/peak==Q(3,4)
assert b*Q((h//2)**2-y**2,2)==81000
# 6.2: inertia by component parallel shifts, stress times area as interface force.
I=3*Q(50*30**3,12)+2*(50*30)*30**2
q=Q(2700*(50*30)*30)/I
zero(I-3037500,q-40,q*25-1000,Q(q,50)-Q('.80'))
# 6.3: both elementary section shape factors applied to the same average.
avg=Q(2400,4800)
zero(avg-Q('.5'),Q(3,2)*avg-Q('.75'),(Q(3,2)/Q(4,3)-1)*100-Q('12.5'))

# 7.1: rotate the 2×2 tensor by direct vector products, then independently verify eigenpair.
def mv(T,v): return [sum(a*b for a,b in zip(row,v)) for row in T]
def dot(a,b): return sum(x*y for x,y in zip(a,b))
S=((60,20),(20,20))
t=math.pi/4; n=(math.cos(t),math.sin(t)); u=(-math.sin(t),math.cos(t))
close(dot(n,mv(S,n)),60,1e-12); close(dot(u,mv(S,n)),-20,1e-12)
t=math.pi/8; n=(math.cos(t),math.sin(t)); u=(-math.sin(t),math.cos(t))
close(dot(n,mv(S,n)),68.28,.005); close(dot(u,mv(S,u)),11.72,.005)
close(dot(u,mv(S,n)),0,1e-12)
# 7.2: evaluate full 3D principal-difference forms and the factor against yield.
p=[90,30,0]; diffs=[90-30,30-0,0-90]
assert max(p)-min(p)==90 and 180/90==2
vm=math.sqrt(sum(x*x for x in diffs)/2)
close(vm,79.37,.005); close(180/vm,2.27,.005)
# 7.3: solve explicit power-law interpolation with the given endpoints.
p=math.log(1e6/1e4)/math.log(50/200)
close(1e4*(100/200)**p,1e5,1e-8)
zero((100+(-100))/2,100-(-100)-200,(100-(-100))/2-100)

# 8.1: use a symbolic radius r and thickness t=1, arbitrary compatible units.
r=25; t=1; p=3-1
F_halfshell=p*math.pi*r*r
close(F_halfshell/(2*math.pi*r*t),25,1e-12)
zero(Q(p*(2*r),2*t)-50)
# 8.2: normalized inequality at limits and trial ratio.
assert 60<=60 and Q(120,2)==60
assert 80>60 and Q(80,2)<60
# 8.3: determinant zero and trace 50 provide the two eigenvalues independent of Mohr radius.
sig_axial=20+5-15; sig_hoop=40; tau=20
zero(sig_axial+sig_hoop-50,sig_axial*sig_hoop-tau**2)
close(math.sqrt(sig_axial**2+sig_hoop**2-sig_axial*sig_hoop+3*tau**2),50,1e-12)

# 9.1: integrate work of unit virtual loads independently for tip, intermediate point and slope.
P=600; L=2; EI=80000; x=1
v=-Q(P,EI)*(Q(L*x*x,2)-Q(x**3,6))
slope=-Q(P,EI)*(L*x-Q(x*x,2))
zero(v+Q('.00625'),slope+Q('.01125'),Q(P*L**3,3*EI)-Q('.020'))
# 9.2: integrate M times virtual M for a unit load at midpoint. On 0<=x<=L/2,
# M = (wL/2-P/2)x - wx²/2 and m=x/2. Double for mirrored half.
w=2000; P=1000; L=4; EI=2_000_000; a=2
v=Q(1,EI)*(Q((w*L-P)*a**3,6)-Q(w*a**4,8))
close(v,.002666667,1e-9); assert v<Q('.003')
# 9.3: integrate clamp moment expression and verify v(L)=v(0)=v'(0)=0 with prop.
w=160; L=3; R=180; EI=90000
v_at_prop=Q(1,EI)*(-Q(w*L**4,8)+Q(R*L**3,3))
zero(v_at_prop,R+300-w*L,180+R*L-Q(w*L**2,2))

# 10.1: P*pi^-2 from section geometry and ratio of two modes.
K=1; L=200; E=3000
coefs=[Q(E*10*4**3,12*(K*L)**2),Q(E*4*10**3,12*(K*L)**2)]
assert coefs==[4,25]
close(coefs[0]*math.pi**2,39.48,.005); close(coefs[1]*math.pi**2,246.74,.005)
# 10.2: compare stresses and evaluate the equality as an inverse check.
sy=200; E=70000; s0=math.pi*math.sqrt(E/sy)
a,b=sorted(math.pi**2*E/s**2 for s in [100,35])
assert a<sy<b
close(a,69.1,.05); close(b,564,.5); close(s0,58.8,.05)
# 10.3: fraction of normalized virtual outcomes below evaluation load.
values=[Q('.72'),Q('.64'),Q('.81')]
zero(min(values)-Q('.64'),1-min(values)-Q('.36'))
assert sum(v<Q('.70') for v in values)==1
print('PASS: 15 worked examples and 47 distinct glossary terms; independent numeric checks.')

# Independently check the 15 worked problems in the first half of the course.
assert 3000/(12*5)==50
assert round(2000/(2*math.pi*10**2/4),1)==12.7
assert 1200/(8*5)==30<45
assert round((100.12-100)/100*1e6)==1200
assert round(-.30*800e-6*25,4)==-.0060
assert (round(60/200000*1e6),round(60/70000*1e6))==(300,857)
assert round(2000*(400/20e6+300/10e6),3)==.100
assert (10/20,12*10/20,8*10/20)==(.5,6,4)
e=12e-6*40;assert (round(e*500,3),round(-e*200000))==(.240,-96)
J1=math.pi*20**4/32;assert round(12000*10/J1,2)==7.64
J2=math.pi*(30**4-20**4)/32;assert round(15e3*250/(26000*J2),5)==.00226
assert round(4*120*2*math.pi/60,1)==50.3
B=2*1/4; assert (2-B,B,(2-B)*1)==(1.5,.50,1.5)
assert -120e3/(25*60**2/6)==-8
assert 60*(2-.5)==90
print("PASS: 15 added worked examples for Units 1–5 independently recomputed.")
