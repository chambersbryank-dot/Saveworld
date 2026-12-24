#!/usr/bin/env python3
"""Course-listing extension of Saving Planets' owner-approved course-og.py template.
Run from repository root with scripts/course-og.py and assets installed.
Original vector illustrations are conceptual, not measured data.
"""
from pathlib import Path
import importlib.util
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, Polygon, Rectangle, FancyBboxPatch
from PIL import Image
import sys, tempfile, json, hashlib

root = Path.cwd()
spec = importlib.util.spec_from_file_location("course_og", root/"scripts/course-og.py")
og=importlib.util.module_from_spec(spec); spec.loader.exec_module(og)
CY='#7dd3fc'; GOLD='#fde047'; GR='#34d399'; WHITE='#e2e8f0'; BLUE='#2563eb'; VIOLET='#a78bfa'; RED='#fb7185'
def begin(xlim=(0,10),ylim=(0,10),equal=True):
    fig,ax=og.axes2d(); ax.set_xlim(*xlim); ax.set_ylim(*ylim)
    if equal: ax.set_aspect('equal', adjustable='box')
    return fig,ax
def save(fig,path):
    fig.savefig(path, transparent=True); plt.close(fig)
def line(ax, a,b,c=CY,w=3,**k):
    ax.plot([a[0],b[0]],[a[1],b[1]],color=c,lw=w,solid_capstyle='round',**k)
def arrow(ax,a,b,c=GOLD,w=3):
    ax.add_patch(FancyArrowPatch(a,b,arrowstyle='-|>',mutation_scale=18,linewidth=w,color=c,zorder=7))
def dot(ax,p,r=.12,c=WHITE):
    ax.add_patch(Circle(p,r,color=c,zorder=6))
def poly(ax,p,c=CY,fill=False,lw=2.8,alpha=1):
    ax.add_patch(Polygon(p,closed=True,edgecolor=c,facecolor=c if fill else 'none',lw=lw,alpha=alpha,joinstyle='round'))
def chemistry(p):
    # Two-dimensional schematic of bent H2O: 104.5° H-O-H angle.
    f,a=begin(); o=(5,5.4); ang=np.deg2rad(52.25)
    h1=(o[0]-3*np.sin(ang),o[1]-3*np.cos(ang));h2=(o[0]+3*np.sin(ang),o[1]-3*np.cos(ang))
    for h in [h1,h2]:
        line(a,o,h,WHITE,12);dot(a,h,.68,CY);a.text(*h,'H',ha='center',va='center',fontsize=24,color='#082049',weight='bold',zorder=7)
    dot(a,o,1.1,RED);a.text(*o,'O',ha='center',va='center',fontsize=32,color='white',weight='bold',zorder=7)
    t=np.linspace(-np.pi/2-ang,-np.pi/2+ang,80);a.plot(o[0]+2*np.cos(t),o[1]+2*np.sin(t),color=GOLD,lw=2.8)

    # lone-pair markers at two distinct upper sectors
    for x in [3.9,6.1]:
        dot(a,(x-.12,7.05),.08,GR);dot(a,(x+.12,7.05),.08,GR)
    save(f,p)
def aero(p):
    # Subsonic civil airfoil illustration. Flow direction and qualitative lift/drag.
    f,a=begin();x=np.linspace(0,1,250)
    yt=.6*(.2969*np.sqrt(x)-.126*x-.3516*x*x+.2843*x**3-.1036*x**4)
    xc=1+8*x; yc=4.8+.6*np.sin(np.pi*x)-.17*x
    a.fill_between(xc,yc+8*yt,yc-8*yt,color=BLUE,alpha=.6);a.plot(xc,yc+8*yt,color=CY,lw=3);a.plot(xc,yc-8*yt,color=CY,lw=3)
    for y in [2,3.1,6.9,8]:
        a.plot(xc,y+(.27 if y>5 else -.18)*np.sin(np.pi*x),color=WHITE,alpha=.4,lw=1.5)
        arrow(a,(7.9,y),(9.5,y),CY,1.7)
    arrow(a,(4.5,5),(4.5,8.7),GR);arrow(a,(4.5,5),(7.8,5),GOLD)
    save(f,p)
def cad(p):
    # Isometric sketch of a rectangular block with a step, with construction/dimension guides.
    f,a=begin();proj=lambda x,y,z:(4.6+1.65*(x-y),2.0+.73*(x+y)+1.7*z)
    def face(coords,c,alpha):poly(a,[proj(*q) for q in coords],c,True,2,alpha)
    face([(0,0,0),(3,0,0),(3,0,1),(1,0,1),(1,0,2),(0,0,2)],CY,.45)
    face([(0,0,0),(0,2,0),(0,2,2),(0,0,2)],BLUE,.72)
    face([(0,0,2),(0,2,2),(1,2,2),(1,0,2)],GR,.55)
    face([(1,0,1),(1,0,2),(1,2,2),(1,2,1)],CY,.55)
    face([(1,0,1),(1,2,1),(3,2,1),(3,0,1)],GR,.65)
    face([(3,0,0),(3,2,0),(3,2,1),(3,0,1)],BLUE,.5)
    for q in [[(0,0,0),(3,0,0),(3,0,1),(1,0,1),(1,0,2),(0,0,2),(0,0,0)],[(0,0,2),(0,2,2),(1,2,2),(1,2,1),(3,2,1),(3,2,0)],[(1,0,2),(1,2,2)],[(1,0,1),(1,2,1)],[(3,0,1),(3,2,1)]]:
        for u,v in zip(q,q[1:]):line(a,proj(*u),proj(*v),WHITE,2.4)
    arrow(a,(1,1.3),(6.7,1.3),GOLD,2);arrow(a,(6.7,1.3),(1,1.3),GOLD,2)
    save(f,p)
def prog(p):
    f,a=begin();nodes=[(5,8.4),(5,6.4),(2.6,3.9),(7.4,3.9),(5,1.3)]
    for u,v in [((5,7.8),(5,7.3)),((4.15,6.4),(2.6,4.6)),((5.85,6.4),(7.4,4.6)),((2.6,3.2),(4.45,1.8)),((7.4,3.2),(5.55,1.8))]:arrow(a,u,v,CY,2.5)
    a.add_patch(FancyBboxPatch((3.4,7.9),3.2,1,boxstyle='round,pad=.16,rounding_size=.42',facecolor=BLUE,edgecolor=CY,lw=2.6))
    poly(a,[(5,7.4),(6.25,6.4),(5,5.4),(3.75,6.4)],GOLD,False,3)
    for x in [2.6,7.4]:
        a.add_patch(Rectangle((x-1.1,3.35),2.2,1.1,edgecolor=GR,facecolor=BLUE,alpha=.8,lw=3))
    a.add_patch(FancyBboxPatch((3.4,.8),3.2,1,boxstyle='round,pad=.16,rounding_size=.4',facecolor=BLUE,edgecolor=CY,lw=2.6))
    for q,t in [((5,8.4),'{}'),((5,6.4),'?'),((2.6,3.9),'✓'),((7.4,3.9),'×'),((5,1.3),'↵')]:a.text(*q,t,color=WHITE,weight='bold',size=24,ha='center',va='center')
    save(f,p)
def diffeq(p):
    # Solution family y=C exp(-0.55x); line segments for y'=-0.55y.
    f,a=begin((0,8),(-4,4.1),False);a.set_position([.18,.14,.68,.72])
    for x in np.linspace(.3,7.7,13):
        for y in np.linspace(-3.7,3.7,9):
            m=-.55*y;dx=.23/np.sqrt(1+m*m);line(a,(x-dx,y-m*dx),(x+dx,y+m*dx),CY,1.8,alpha=.58)
    x=np.linspace(0,8,400)
    for c,col in [(3.5,GOLD),(1.8,GR),(-1.8,VIOLET),(-3.5,GOLD)]:
        a.plot(x,c*np.exp(-.55*x),color=col,lw=3.5)
    a.axhline(0,color=WHITE,lw=1,alpha=.6);save(f,p)
def statics(p):
    f,a=begin();P=[(1,3),(3,6.5),(5,3),(7,6.5),(9,3)]
    for u,v in [(0,1),(1,2),(2,3),(3,4),(0,2),(2,4),(1,3)]:line(a,P[u],P[v],CY,5)
    for q in P:dot(a,q,.16,WHITE)
    # Pin and roller supports under end nodes; centered vertical point load.
    poly(a,[(1,2.9),(.45,2.15),(1.55,2.15)],GR,False);poly(a,[(9,2.9),(8.45,2.15),(9.55,2.15)],GR,False)
    dot(a,(8.7,1.95),.11,GR);dot(a,(9.3,1.95),.11,GR)
    line(a,(.25,1.72),(1.75,1.72),WHITE,2);line(a,(8.25,1.72),(9.75,1.72),WHITE,2)
    arrow(a,(3,8.5),(3,6.75),GOLD);arrow(a,(7,8.5),(7,6.75),GOLD)
    arrow(a,(1,1.15),(1,2.95),GR);arrow(a,(9,1.15),(9,2.95),GR)
    save(f,p)
def dynamics(p):
    # Uniform circular motion: velocity tangent, acceleration inward.
    f,a=begin();c=np.array([5.,5.]);r=3.0;t=np.linspace(0,2*np.pi,300);a.plot(c[0]+r*np.cos(t),c[1]+r*np.sin(t),color=WHITE,lw=2,alpha=.7,ls='--')
    for th in np.deg2rad([30,135,245]):
        rr=np.array([np.cos(th),np.sin(th)]);v=np.array([-rr[1],rr[0]]);q=c+r*rr
        line(a,c,q,CY,1.2,alpha=.45);arrow(a,q,q+v*1.65,CY);arrow(a,q,q-rr*1.65,GR);dot(a,q,.18,GOLD)
    dot(a,c,.11,WHITE);save(f,p)
def mechanics(p):
    # Cantilever under end load. Euler-Bernoulli deflection proportional to x²(3L-x).
    f,a=begin();x=np.linspace(0,7,300); X=x+1.4; y=6.9-2.7*(x/7)**2*(3-x/7)/2
    a.fill_between(X,y-.36,y+.36,color=CY,alpha=.35);a.plot(X,y+.36,color=RED,lw=3.7);a.plot(X,y-.36,color=CY,lw=3.7)
    line(a,(1.4,6.9),(8.4,6.9),WHITE,1.4,ls='--',alpha=.6)
    line(a,(1.35,5.2),(1.35,8.3),WHITE,5)
    for y0 in np.linspace(5.25,8.15,10):line(a,(.75,y0+.4),(1.35,y0),GR,1.5)
    arrow(a,(8.4,6.4),(8.4,4.6),GOLD,3.5)
    save(f,p)
def linalg(p):
    # Invertible linear mapping sends a square grid to a parallelogram grid.
    f,a=begin((-4.5,5),(-4,4.5));M=np.array([[1.05,.55],[.25,.9]])
    for k in range(-2,3):
        for u,v in [((k,-2),(k,2)),((-2,k),(2,k))]:
            line(a,u,v,WHITE,1,alpha=.25,ls='--');line(a,M@u,M@v,CY,2,alpha=.8)
    dot(a,(0,0),.12,WHITE)
    arrow(a,(0,0),(2,0),GOLD);arrow(a,(0,0),(0,2),GR)
    arrow(a,(0,0),M@[2,0],GOLD);arrow(a,(0,0),M@[0,2],GR)
    save(f,p)
def circuits(p):
    # Single-loop series RC circuit: battery, resistor, capacitor (unlabelled schematic).
    f,a=begin();line(a,(2,6),(2,8));line(a,(2,8),(3.4,8));line(a,(6.6,8),(8,8));line(a,(8,8),(8,5.45));line(a,(8,4.55),(8,2));line(a,(8,2),(2,2));line(a,(2,2),(2,4.3))
    line(a,(1.25,6),(2.75,6),GOLD,3);line(a,(1.6,4.3),(2.4,4.3),GOLD,3)
    line(a,(1.6,5.55),(2.4,5.55),GOLD,3);line(a,(1.25,5.1),(2.75,5.1),GOLD,3)
    # resistor zigzag
    z=np.array([(3.4,8),(3.8,8.55),(4.3,7.45),(4.8,8.55),(5.3,7.45),(5.8,8.55),(6.2,7.45),(6.6,8)])
    a.plot(z[:,0],z[:,1],lw=3.5,color=GR)
    line(a,(7.1,5.45),(8.9,5.45),WHITE,4);line(a,(7.1,4.55),(8.9,4.55),WHITE,4)
    a.text(5,4.4,'RC',ha='center',color=CY,size=35,weight='bold')
    save(f,p)
COURSES = {
'general-chemistry-i': (chemistry, {
'en': ('General Chemistry I + Lab','CHEM 110/110L · Matter and reactions',['Atoms and molecular structure','Chemical reactions and stoichiometry','Bonding and molecular geometry','Gases, solutions and laboratory work']),
'es': ('Química General I + Laboratorio','CHEM 110/110L · Materia y reacciones',['Átomos y estructura molecular','Reacciones y estequiometría','Enlaces y geometría molecular','Gases, disoluciones y prácticas'])}),
'intro-to-aerospace-engineering': (aero,{
'en': ('Intro to Aerospace Engineering','AERO 101 · Flight and space',['Atmosphere and aerodynamics','Aircraft and spacecraft','Propulsion and performance','Spaceflight fundamentals']),
'es': ('Introducción a la ingeniería aeroespacial','AERO 101 · Vuelo y espacio',['Atmósfera y aerodinámica','Aeronaves y vehículos espaciales','Propulsión y rendimiento','Fundamentos del vuelo espacial'])}),
'engineering-graphics-cad': (cad,{
'en': ('Engineering Graphics & CAD','ENGR 120 · Engineering drawings',['Technical sketching and projection','Orthographic and isometric views','Dimensions and tolerances','Computer-aided design']),
'es': ('Dibujo de ingeniería y CAD','ENGR 120 · Representación gráfica',['Croquis y proyección técnica','Vistas ortogonales e isométricas','Acotación y tolerancias','Diseño asistido por ordenador'])}),
'intro-to-programming':(prog,{
'en': ('Programming for Engineers','ENGR 130 · Computational thinking',['Variables and expressions','Selection and iteration','Functions and data structures','Engineering problem solving']),
'es': ('Programación para ingenieros','ENGR 130 · Pensamiento computacional',['Variables y expresiones','Condicionales y bucles','Funciones y estructuras de datos','Resolución de problemas técnicos'])}),
'differential-equations':(diffeq,{
'en':('Differential Equations','MATH 220 · Mathematical modelling',['First-order differential equations','Linear equations and systems','Laplace transforms','Numerical methods and modelling']),
'es':('Ecuaciones diferenciales','MATH 220 · Modelización matemática',['Ecuaciones de primer orden','Ecuaciones y sistemas lineales','Transformadas de Laplace','Métodos numéricos y modelización'])}),
'statics':(statics,{
'en':('Statics','ENGR 211 · Engineering mechanics',['Forces and free-body diagrams','Moments and equilibrium','Trusses and structures','Centroids and friction']),
'es':('Estática','ENGR 211 · Mecánica de ingeniería',['Fuerzas y diagramas de cuerpo libre','Momentos y equilibrio','Armaduras y estructuras','Centroides y rozamiento'])}),
'dynamics':(dynamics,{
'en':('Dynamics','ENGR 212 · Engineering mechanics',['Particle and rigid-body kinematics','Newton’s laws of motion','Work, energy and momentum','Mechanical vibrations']),
'es':('Dinámica','ENGR 212 · Mecánica de ingeniería',['Cinemática de partículas y sólidos','Leyes del movimiento de Newton','Trabajo, energía y cantidad de movimiento','Vibraciones mecánicas'])}),
'mechanics-of-materials':(mechanics,{
'en':('Mechanics of Materials','ENGR 213 · Structural behaviour',['Stress and strain','Axial loading and torsion','Bending and transverse shear','Beam deflection and buckling']),
'es':('Mecánica de materiales','ENGR 213 · Comportamiento estructural',['Tensión y deformación','Carga axial y torsión','Flexión y esfuerzo cortante','Flecha de vigas y pandeo'])}),
'linear-algebra':(linalg,{
'en':('Linear Algebra','MATH 230 · Vectors and matrices',['Linear systems and matrices','Vector spaces and transformations','Orthogonality and least squares','Eigenvalues and eigenvectors']),
'es':('Álgebra lineal','MATH 230 · Vectores y matrices',['Sistemas lineales y matrices','Espacios y transformaciones lineales','Ortogonalidad y mínimos cuadrados','Valores y vectores propios'])}),
'circuits':(circuits,{
'en':('Circuits + Lab','ENGR 214/214L · Circuit analysis',['Voltage, current and resistance','Kirchhoff’s laws and network analysis','Capacitors, inductors and transients','AC circuits and laboratory work']),
'es':('Circuitos + Laboratorio','ENGR 214/214L · Análisis de circuitos',['Tensión, corriente y resistencia','Leyes de Kirchhoff y análisis de redes','Condensadores, bobinas y transitorios','Circuitos de CA y prácticas'])}),
}
if __name__=='__main__':
    out=Path(sys.argv[1] if len(sys.argv)>1 else 'course-og-listing-output');out.mkdir(parents=True,exist_ok=True)
    keys=sys.argv[2:] or list(COURSES)
    unknown=set(keys)-set(COURSES); assert not unknown,unknown
    old=out/'manifest.json'
    rows=[r for r in json.loads(old.read_text()) if r['course_key'] not in keys] if old.exists() else []
    manifest_notes={'general-chemistry-i':'water molecule geometry, conceptual','intro-to-aerospace-engineering':'civil airfoil, qualitative lift and drag','engineering-graphics-cad':'stepped block isometric geometry','intro-to-programming':'conditional flowchart','differential-equations':'exponential solution family and slope field','statics':'pin and roller truss, symmetric loads and reactions','dynamics':'circular motion with tangent velocity and inward acceleration','mechanics-of-materials':'cantilever end load and qualitative elastic curvature','linear-algebra':'square grid and its linear image','circuits':'series RC circuit schematic'}
    for key in keys:
        visual,labels=COURSES[key]
        with tempfile.TemporaryDirectory() as tmp:
            surface=Path(tmp)/'visual.png';visual(surface)
            img=Image.open(surface).convert('RGBA')
            for lang in labels:
                target=out/f'{key}-{lang}-20261224'
                og.card(lang,img,labels,str(target))
                for f in (target.with_suffix('.jpg'), target.with_suffix('.webp')):
                    assert Image.open(f).size==(1200,630)
                    rows.append({'course_key':key,'language':lang,'file':f.name,'sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'visual':manifest_notes[key],'status':'Listing artwork','source':'original vector illustration; existing approved template','third_party_media':False})
    (out/'manifest.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
