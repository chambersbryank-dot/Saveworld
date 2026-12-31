#!/usr/bin/env python3
"""Course share cards (og:image and listing image), one per language. The owner approved this style on Dec 17, 2026
(Calc III 07:39 HST, Calc I and II 07:45, Physics I 08:33) and asked that new courses use it going forward.

Each card is drawn entirely in code (no photo, so no credit): a math visual for the course on the right, on the site's
deep space blue, with a kicker, the course name, code and subtitle, four topic lines, the logo and savingplanets.com.
Arabic and Hebrew are mirrored (text on the right, right to left). To add a course: a visual function + a COURSES entry.
Writes assets/og/share/<key>-<lang>-<date>.jpg (+ .webp). The English card is also the course's listing image on R2
(assets/covers/listings/<key>-og-image-1200x630.jpg, through a job file in .github/r2-jobs/).
Run: python3 scripts/course-og.py [key ...]   (matplotlib, Pillow with raqm; no keys = all courses)
The ten courses added Dec 24 2026 have English and Spanish cards only.
"""
import os
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 630
KICK = {'en': 'FREE SELF-STUDY COURSE', 'fr': 'COURS GRATUIT EN AUTONOMIE', 'es': 'CURSO GRATUITO DE AUTOESTUDIO',
        'it': 'CORSO GRATUITO IN AUTOAPPRENDIMENTO', 'ar': 'مقرر مجاني للتعلم الذاتي', 'he': 'קורס חינמי ללימוד עצמי'}
CALC3 = {
 'en': ('Calculus III', 'MATH 210 · Multivariable calculus',
        ['Vectors and 3D space', 'Partial derivatives and gradients', 'Multiple integrals', 'Green, Stokes and Divergence']),
 'fr': ('Analyse III', 'MATH 210 · Analyse à plusieurs variables',
        ['Vecteurs et espace 3D', 'Dérivées partielles et gradients', 'Intégrales multiples', 'Green, Stokes et flux-divergence']),
 'es': ('Cálculo III', 'MATH 210 · Cálculo multivariable',
        ['Vectores y espacio 3D', 'Derivadas parciales y gradientes', 'Integrales múltiples', 'Green, Stokes y divergencia']),
 'it': ('Analisi III', 'MATH 210 · Analisi in più variabili',
        ['Vettori e spazio 3D', 'Derivate parziali e gradienti', 'Integrali multipli', 'Green, Stokes e divergenza']),
 'ar': ('التفاضل والتكامل 3', 'MATH 210 · التفاضل والتكامل متعدد المتغيرات',
        ['المتجهات والفضاء ثلاثي الأبعاد', 'المشتقات الجزئية والتدرجات', 'التكاملات المتعددة', 'غرين وستوكس والتباعد']),
 'he': ('חשבון אינפיניטסימלי 3', 'MATH 210 · חשבון בכמה משתנים',
        ['וקטורים ומרחב תלת־ממדי', 'נגזרות חלקיות וגרדיאנטים', 'אינטגרלים מרובים', 'גרין, סטוקס ודיברגנץ']),
}
PHYS1 = {
 'en': ('Physics I + Lab', 'PHYS 110/110L · Mechanics',
        ['Vectors and motion', 'Newton’s laws', 'Energy and momentum', 'Rotation, gravity and oscillations']),
 'fr': ('Physique I + TP', 'PHYS 110/110L · Mécanique',
        ['Vecteurs et mouvement', 'Lois de Newton', 'Énergie et quantité de mouvement', 'Rotation, gravitation et oscillations']),
 'es': ('Física I + Laboratorio', 'PHYS 110/110L · Mecánica',
        ['Vectores y movimiento', 'Leyes de Newton', 'Energía y momento lineal', 'Rotación, gravitación y oscilaciones']),
 'it': ('Fisica I + Laboratorio', 'PHYS 110/110L · Meccanica',
        ['Vettori e moto', 'Leggi di Newton', 'Energia e quantità di moto', 'Rotazione, gravitazione e oscillazioni']),
 'ar': ('الفيزياء 1 + المختبر', 'PHYS 110/110L · الميكانيكا',
        ['المتجهات والحركة', 'قوانين نيوتن', 'الطاقة وكمية الحركة', 'الدوران والجاذبية والاهتزازات']),
 'he': ('פיזיקה 1 + מעבדה', 'PHYS 110/110L · מכניקה',
        ['וקטורים ותנועה', 'חוקי ניוטון', 'אנרגיה ותנע', 'סיבוב, כבידה ותנודות']),
}
CALC1 = {
 'en': ('Calculus I', 'MATH 110 · Single-variable calculus',
        ['Limits and continuity', 'Derivatives and their rules', 'Applications of derivatives', 'Integrals and the Fundamental Theorem']),
 'fr': ('Analyse I', 'MATH 110 · Analyse à une variable',
        ['Limites et continuité', 'Dérivées et leurs règles', 'Applications des dérivées', 'Intégrales et théorème fondamental']),
 'es': ('Cálculo I', 'MATH 110 · Cálculo de una variable',
        ['Límites y continuidad', 'Derivadas y sus reglas', 'Aplicaciones de las derivadas', 'Integrales y teorema fundamental']),
 'it': ('Analisi I', 'MATH 110 · Analisi in una variabile',
        ['Limiti e continuità', 'Derivate e loro regole', 'Applicazioni delle derivate', 'Integrali e teorema fondamentale']),
 'ar': ('التفاضل والتكامل 1', 'MATH 110 · التفاضل والتكامل لمتغير واحد',
        ['النهايات والاتصال', 'المشتقات وقواعدها', 'تطبيقات المشتقات', 'التكاملات والمبرهنة الأساسية']),
 'he': ('חשבון אינפיניטסימלי 1', 'MATH 110 · חשבון במשתנה אחד',
        ['גבולות ורציפות', 'נגזרות וכללי הגזירה', 'שימושי הנגזרת', 'אינטגרלים והמשפט היסודי']),
}
CALC2 = {
 'en': ('Calculus II', 'MATH 111 · Integrals and series',
        ['Techniques of integration', 'Differential equations', 'Sequences and power series', 'Parametric and polar curves']),
 'fr': ('Analyse II', 'MATH 111 · Intégrales et séries',
        ['Techniques d’intégration', 'Équations différentielles', 'Suites et séries entières', 'Courbes paramétrées et polaires']),
 'es': ('Cálculo II', 'MATH 111 · Integrales y series',
        ['Técnicas de integración', 'Ecuaciones diferenciales', 'Sucesiones y series de potencias', 'Curvas paramétricas y polares']),
 'it': ('Analisi II', 'MATH 111 · Integrali e serie',
        ['Tecniche di integrazione', 'Equazioni differenziali', 'Successioni e serie di potenze', 'Curve parametriche e polari']),
 'ar': ('التفاضل والتكامل 2', 'MATH 111 · التكاملات والمتسلسلات',
        ['تقنيات التكامل', 'المعادلات التفاضلية', 'المتتاليات ومتسلسلات القوى', 'المنحنيات الوسيطية والقطبية']),
 'he': ('חשבון אינפיניטסימלי 2', 'MATH 111 · אינטגרלים וטורים',
        ['שיטות אינטגרציה', 'משוואות דיפרנציאליות', 'סדרות וטורי חזקות', 'עקומות פרמטריות וקוטביות']),
}
FONT = {'ar': 'NotoSansArabic.ttf', 'he': 'OpenSans.ttf'}
RTL = ('ar', 'he')


def font(lang, size):
    f = ImageFont.truetype('assets/fonts/og/' + FONT.get(lang, 'Montserrat.ttf'), size, layout_engine=ImageFont.Layout.RAQM)
    try:
        f.set_variation_by_name('Bold')
    except Exception:
        pass
    return f


def axes2d():
    fig = plt.figure(figsize=(6.6, 6.3), dpi=100); fig.patch.set_alpha(0)
    ax = fig.add_axes([0.16, 0.14, 0.78, 0.72]); ax.set_facecolor((0, 0, 0, 0))
    for sp in ax.spines.values():
        sp.set_visible(False)
    ax.set_xticks([]); ax.set_yticks([])
    return fig, ax


def phys1_visual(path):
    """Projectile with its velocity: v_x (blue) stays the same, v_y (green) shrinks, flips and grows, v (dashed) along the path. g = 9.8 m/s^2."""
    fig, ax = axes2d(); cm = plt.get_cmap('viridis')
    v0, th, g = 20.0, np.radians(55), 9.8; vx, vy = v0 * np.cos(th), v0 * np.sin(th); T = 2 * vy / g
    t = np.linspace(0, T, 300); x, y = vx * t, vy * t - g * t ** 2 / 2
    ax.plot(x, y, color='#fde047', linewidth=10, alpha=0.15); ax.plot(x, y, color='#fde047', linewidth=4.5)
    k = 0.5
    for ti in np.linspace(0, T, 7):
        xi, yi, vyi = vx * ti, vy * ti - g * ti ** 2 / 2, vy - g * ti
        ax.annotate('', (xi + k * vx, yi), (xi, yi), arrowprops=dict(arrowstyle='-|>', color='#7dd3fc', lw=3))
        ax.annotate('', (xi, yi + k * vyi), (xi, yi), arrowprops=dict(arrowstyle='-|>', color=cm(0.75), lw=3))
        ax.annotate('', (xi + k * vx, yi + k * vyi), (xi, yi), arrowprops=dict(arrowstyle='-|>', color=(1, 1, 1, 0.55), lw=2, linestyle='--'))
        ax.plot([xi], [yi], 'o', color='white', markersize=8, zorder=5)
    ax.axhline(0, color=(1, 1, 1, 0.5), linewidth=1.2)
    ax.set_xlim(-2, vx * T + 8); ax.set_ylim(-10, vy ** 2 / (2 * g) + 10)
    fig.savefig(path, transparent=True); plt.close(fig)


def calc1_visual(path):
    """Riemann rectangles under f(x) = 0.12x^3 - 0.9x^2 + 1.8x + 1.2 on [0.5, 4.5], with the tangent line at x = 1."""
    fig, ax = axes2d(); cm = plt.get_cmap('viridis')
    f = lambda x: 0.12 * x ** 3 - 0.9 * x ** 2 + 1.8 * x + 1.2
    x = np.linspace(0, 5.2, 400); a, b, n = 0.5, 4.5, 8; w = (b - a) / n
    for i in range(n):
        xm = a + (i + 0.5) * w
        ax.bar(xm, f(xm), width=w * 0.96, color=cm(0.2 + 0.6 * i / n), alpha=0.55, edgecolor=(1, 1, 1, 0.35), linewidth=0.8)
    ax.fill_between(x, 0, f(x), where=(x >= a) & (x <= b), color='#34d399', alpha=0.12)
    ax.plot(x, f(x), color='#fde047', linewidth=4)
    x0 = 1.0; m = 0.36 * x0 ** 2 - 1.8 * x0 + 1.8; t = np.linspace(-0.2, 2.6, 50)
    ax.plot(t, f(x0) + m * (t - x0), color='#7dd3fc', linewidth=2.6); ax.plot([x0], [f(x0)], 'o', color='white', markersize=10, zorder=5)
    ax.axhline(0, color=(1, 1, 1, 0.5), linewidth=1.2); ax.set_xlim(-0.1, 5.3); ax.set_ylim(-0.3, 3.6)
    fig.savefig(path, transparent=True); plt.close(fig)


def calc2_visual(path):
    """Taylor polynomials of sin x (degree 1, 3, ..., 11) closing in on sin x."""
    import math
    fig, ax = axes2d(); cm = plt.get_cmap('viridis'); x = np.linspace(-6.3, 6.3, 600); p = np.zeros_like(x)
    for k in range(6):
        p = p + (-1) ** k * x ** (2 * k + 1) / math.factorial(2 * k + 1)
        ax.plot(x, p, color=cm(0.15 + 0.75 * k / 5), linewidth=2.2, alpha=0.9)
    ax.plot(x, np.sin(x), color='#fde047', linewidth=4.2)
    ax.axhline(0, color=(1, 1, 1, 0.5), linewidth=1.2); ax.axvline(0, color=(1, 1, 1, 0.3), linewidth=1)
    ax.set_xlim(-6.4, 6.4); ax.set_ylim(-2.6, 2.6)
    fig.savefig(path, transparent=True); plt.close(fig)


def calc3_visual(path):
    """Saddle z = x^2 - y^2 over its contour lines, with the gradient field (2x, -2y) as arrows under it."""
    fig = plt.figure(figsize=(6.6, 6.3), dpi=100); fig.patch.set_alpha(0)
    ax = fig.add_subplot(projection='3d'); ax.set_facecolor((0, 0, 0, 0))
    x = np.linspace(-1.4, 1.4, 41); X, Y = np.meshgrid(x, x); Z = X ** 2 - Y ** 2
    ax.plot_surface(X, Y, Z, cmap='viridis', rstride=1, cstride=1, linewidth=0.25, edgecolor=(1, 1, 1, 0.25), alpha=0.95)
    g = np.linspace(-1.2, 1.2, 5); GX, GY = np.meshgrid(g, g)
    ax.quiver(GX, GY, np.full_like(GX, -2.4), 2 * GX * 0.25, -2 * GY * 0.25, 0, color='#7dd3fc', linewidth=1.4, arrow_length_ratio=0.3)
    ax.contour(X, Y, Z, levels=9, offset=-2.4, cmap='cool', linewidths=0.8)
    ax.set_zlim(-2.4, 2.0); ax.view_init(elev=24, azim=-58); ax.set_axis_off()
    plt.subplots_adjust(0, 0, 1, 1); fig.savefig(path, transparent=True); plt.close(fig)


def fit(d, text, lang, size, maxw):
    while size > 18:
        f = font(lang, size)
        if d.textlength(text, font=f, **dirn(lang)) <= maxw:
            return f
        size -= 2
    return font(lang, size)


def dirn(lang):
    return {'direction': 'rtl'} if lang in RTL else {}


def card(lang, surf, txt, out):
    title, sub, items = txt[lang]; kick = KICK[lang]; rtl = lang in RTL
    yy, xx = np.mgrid[0:H, 0:W]; t = xx / W * 0.6 + yy / H * 0.4
    if rtl:
        t = (W - 1 - xx) / W * 0.6 + yy / H * 0.4
    bg = Image.fromarray(np.dstack([8 + 14 * t, 20 + 30 * t, 48 + 40 * t]).astype('uint8'), 'RGB')
    s = surf.transpose(Image.FLIP_LEFT_RIGHT) if rtl else surf
    bg.paste(s, (-40 if rtl else W - s.width + 40, (H - s.height) // 2), s)
    d = ImageDraw.Draw(bg); maxw = 600; L, R = 64, W - 64

    def put(y, text, f, fill):
        if rtl:
            d.text((R, y), text, font=f, fill=fill, anchor='ra', direction='rtl')
        else:
            d.text((L, y), text, font=f, fill=fill)
    def bottom(y, text, f):
        return d.textbbox((R if rtl else L, y), text, font=f, anchor='ra' if rtl else 'la', **dirn(lang))[3]
    put(70, kick, fit(d, kick, lang, 24, maxw), '#7dd3fc')
    ft = fit(d, title, lang, 78 if lang not in RTL else 68, maxw); put(112, title, ft, 'white')
    fs = fit(d, sub, lang, 30, maxw); ys = max(206, bottom(112, title, ft) + 16); put(ys, sub, fs, '#cbd5e1')
    fi = min((fit(d, i, lang, 28, maxw - 30) for i in items), key=lambda f: f.size); y = max(290, bottom(ys, sub, fs) + 34)
    for i in items:
        if rtl:
            d.ellipse((R - 14, y + 12, R - 2, y + 24), fill='#34d399'); d.text((R - 30, y), i, font=fi, fill='#e2e8f0', anchor='ra', direction='rtl')
        else:
            d.ellipse((L + 2, y + 12, L + 14, y + 24), fill='#34d399'); d.text((L + 30, y), i, font=fi, fill='#e2e8f0')
        y += 48
    logo = Image.open('assets/SavePlanetLogo.jpg').convert('RGB').resize((56, 56), Image.LANCZOS)
    m = Image.new('L', (56, 56), 0); ImageDraw.Draw(m).ellipse((0, 0, 55, 55), fill=255)
    fu = font('en', 28); site = 'savingplanets.com'
    if rtl:
        bg.paste(logo, (R - 56, H - 96), m); d.text((R - 70, H - 84), site, font=fu, fill='white', anchor='ra')
    else:
        bg.paste(logo, (L, H - 96), m); d.text((L + 70, H - 84), site, font=fu, fill='white')
    bg.save(out + '.jpg', 'JPEG', quality=82, optimize=True, progressive=True)
    bg.save(out + '.webp', 'WEBP', quality=80)
    return out + '.jpg'


# Dec 24 2026: course-specific cards for ten more Year 1-2 courses, English and Spanish (owner approved the review pack
# Dec 24 2026, after switching the English Differential Equations and Mechanics of Materials text to US spelling).
# French, Arabic, Italian and Hebrew cards are not made yet, so those pages keep their current share photo.
from matplotlib.patches import Circle, FancyArrowPatch, Polygon, Rectangle, FancyBboxPatch
CY='#7dd3fc'; GOLD='#fde047'; GR='#34d399'; WHITE='#e2e8f0'; BLUE='#2563eb'; VIOLET='#a78bfa'; RED='#fb7185'
def begin(xlim=(0,10),ylim=(0,10),equal=True):
    fig,ax=axes2d(); ax.set_xlim(*xlim); ax.set_ylim(*ylim)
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


CHEM1 = {
 'en': ('General Chemistry I + Lab', 'CHEM 110/110L · Matter and reactions',
        ['Atoms and molecular structure', 'Chemical reactions and stoichiometry', 'Bonding and molecular geometry', 'Gases, solutions and laboratory work']),
 'es': ('Química General I + Laboratorio', 'CHEM 110/110L · Materia y reacciones',
        ['Átomos y estructura molecular', 'Reacciones y estequiometría', 'Enlaces y geometría molecular', 'Gases, disoluciones y prácticas']),
}
AERO101 = {
 'en': ('Intro to Aerospace Engineering', 'AERO 101 · Flight and space',
        ['Atmosphere and aerodynamics', 'Aircraft and spacecraft', 'Propulsion and performance', 'Spaceflight fundamentals']),
 'es': ('Introducción a la ingeniería aeroespacial', 'AERO 101 · Vuelo y espacio',
        ['Atmósfera y aerodinámica', 'Aeronaves y vehículos espaciales', 'Propulsión y rendimiento', 'Fundamentos del vuelo espacial']),
}
CAD = {
 'en': ('Engineering Graphics & CAD', 'ENGR 120 · Engineering drawings',
        ['Technical sketching and projection', 'Orthographic and isometric views', 'Dimensions and tolerances', 'Computer-aided design']),
 'es': ('Dibujo de ingeniería y CAD', 'ENGR 120 · Representación gráfica',
        ['Croquis y proyección técnica', 'Vistas ortogonales e isométricas', 'Acotación y tolerancias', 'Diseño asistido por ordenador']),
}
PROG = {
 'en': ('Programming for Engineers', 'ENGR 130 · Computational thinking',
        ['Variables and expressions', 'Selection and iteration', 'Functions and data structures', 'Engineering problem solving']),
 'es': ('Programación para ingenieros', 'ENGR 130 · Pensamiento computacional',
        ['Variables y expresiones', 'Condicionales y bucles', 'Funciones y estructuras de datos', 'Resolución de problemas técnicos']),
}
DIFFEQ = {
 'en': ('Differential Equations', 'MATH 220 · Mathematical modeling',
        ['First-order differential equations', 'Linear equations and systems', 'Laplace transforms', 'Numerical methods and modeling']),
 'es': ('Ecuaciones diferenciales', 'MATH 220 · Modelización matemática',
        ['Ecuaciones de primer orden', 'Ecuaciones y sistemas lineales', 'Transformadas de Laplace', 'Métodos numéricos y modelización']),
}
STATICS = {
 'en': ('Statics', 'ENGR 211 · Engineering mechanics',
        ['Forces and free-body diagrams', 'Moments and equilibrium', 'Trusses and structures', 'Centroids and friction']),
 'es': ('Estática', 'ENGR 211 · Mecánica de ingeniería',
        ['Fuerzas y diagramas de cuerpo libre', 'Momentos y equilibrio', 'Armaduras y estructuras', 'Centroides y rozamiento']),
}
DYNAMICS = {
 'en': ('Dynamics', 'ENGR 212 · Engineering mechanics',
        ['Particle and rigid-body kinematics', 'Newton’s laws of motion', 'Work, energy and momentum', 'Mechanical vibrations']),
 'es': ('Dinámica', 'ENGR 212 · Mecánica de ingeniería',
        ['Cinemática de partículas y sólidos', 'Leyes del movimiento de Newton', 'Trabajo, energía y cantidad de movimiento', 'Vibraciones mecánicas']),
}
MOM = {
 'en': ('Mechanics of Materials', 'ENGR 213 · Structural behavior',
        ['Stress and strain', 'Axial loading and torsion', 'Bending and transverse shear', 'Beam deflection and buckling']),
 'es': ('Mecánica de materiales', 'ENGR 213 · Comportamiento estructural',
        ['Tensión y deformación', 'Carga axial y torsión', 'Flexión y esfuerzo cortante', 'Flecha de vigas y pandeo']),
}
LINALG = {
 'en': ('Linear Algebra', 'MATH 230 · Vectors and matrices',
        ['Linear systems and matrices', 'Vector spaces and transformations', 'Orthogonality and least squares', 'Eigenvalues and eigenvectors']),
 'es': ('Álgebra lineal', 'MATH 230 · Vectores y matrices',
        ['Sistemas lineales y matrices', 'Espacios y transformaciones lineales', 'Ortogonalidad y mínimos cuadrados', 'Valores y vectores propios']),
}
CIRCUITS = {
 'en': ('Circuits + Lab', 'ENGR 214/214L · Circuit analysis',
        ['Voltage, current and resistance', 'Kirchhoff’s laws and network analysis', 'Capacitors, inductors and transients', 'AC circuits and laboratory work']),
 'es': ('Circuitos + Laboratorio', 'ENGR 214/214L · Análisis de circuitos',
        ['Tensión, corriente y resistencia', 'Leyes de Kirchhoff y análisis de redes', 'Condensadores, bobinas y transitorios', 'Circuitos de CA y prácticas']),
}



# Dec 29 2026: course-specific cards for the remaining approved courses (Physics II, Year 3 and Year 4), English and
# Spanish, same approved style. Aerodynamics I's card is made now so it is ready later; the course stays on owner hold.
def physics2(p):
    # Electric dipole: field lines from the positive to the negative charge.
    f,a=begin();P=np.array([3.3,5.]);N=np.array([6.7,5.])
    for ang in [0,32,-32,64,-64,100,-100,140,-140,180]:
        th=np.deg2rad(ang);d=np.array([np.cos(th),np.sin(th)])
        if abs(ang)==180:
            line(a,P-np.array([0.75,0]),(0.4,5),CY,2);line(a,N+np.array([0.75,0]),(9.6,5),CY,2);continue
        q=P+0.75*d;pts=[q]
        for _ in range(4000):
            E=(q-P)/np.linalg.norm(q-P)**3-(q-N)/np.linalg.norm(q-N)**3
            E=E/np.linalg.norm(E);q=q+0.03*E;pts.append(q.copy())
            if np.linalg.norm(q-N)<0.75 or not (0<q[0]<10 and 0<q[1]<10):break
        pts=np.array(pts);a.plot(pts[:,0],pts[:,1],color=CY,lw=2,alpha=.85)
        if len(pts)>30:
            k=len(pts)//2;arrow(a,pts[k-4],pts[k+4],CY,1.6)
    dot(a,P,.72,RED);dot(a,N,.72,BLUE)
    a.text(*P,'+',ha='center',va='center',fontsize=30,color='white',weight='bold',zorder=8)
    a.text(*N,'−',ha='center',va='center',fontsize=30,color='white',weight='bold',zorder=8)
    save(f,p)
def thermo(p):
    # Closed thermodynamic cycle on p-v axes, with heat in and work out.
    f,a=begin();arrow(a,(1.3,.9),(1.3,9.4),WHITE,2);arrow(a,(1.3,.9),(9.5,.9),WHITE,2)
    a.text(.75,9.2,'p',color=WHITE,fontsize=24,style='italic');a.text(9.2,.25,'v',color=WHITE,fontsize=24,style='italic')
    t=np.linspace(0,2*np.pi,300);cx,cy,rx,ry=5.3,5.0,2.9,2.5
    x=cx+rx*np.cos(t)+.35*np.sin(t);y=cy+ry*np.sin(t)
    a.fill(x,y,color=BLUE,alpha=.35);a.plot(x,y,color=GOLD,lw=3.5)
    for k in [40,190]:arrow(a,(x[k],y[k]),(x[k+8],y[k+8]),GOLD,3)
    arrow(a,(5.3,9.3),(5.3,7.9),RED,3);a.text(5.6,8.6,'Q',color=RED,fontsize=22,style='italic')
    arrow(a,(8.6,5.0),(9.7,5.0),GR,3);a.text(9.0,5.4,'W',color=GR,fontsize=22,style='italic')
    save(f,p)
def fluid(p):
    # Laminar pipe flow: parabolic velocity profile between pipe walls, with streamlines.
    f,a=begin();line(a,(.6,8.3),(9.4,8.3),WHITE,5);line(a,(.6,1.7),(9.4,1.7),WHITE,5)
    ys=np.linspace(1.9,8.1,9)
    for y in ys:
        u=3.6*(1-((y-5)/3.1)**2)
        arrow(a,(2.2,y),(2.2+u,y),CY,2.2)
    tips=[(2.2+3.6*(1-((y-5)/3.1)**2),y) for y in np.linspace(1.9,8.1,80)]
    tips=np.array(tips);a.plot(tips[:,0],tips[:,1],color=GOLD,lw=3)
    line(a,(2.2,1.9),(2.2,8.1),GR,2,ls='--')
    save(f,p)
def aircraftperf(p):
    # Drag polar C_D = C_D0 + k C_L^2 with the tangent from the origin at maximum lift-to-drag ratio.
    f,a=begin((0,10),(0,10),False);arrow(a,(1.2,.9),(1.2,9.4),WHITE,2);arrow(a,(1.2,.9),(9.5,.9),WHITE,2)
    a.text(.55,9.0,'C_L',color=WHITE,fontsize=20);a.text(9.0,.25,'C_D',color=WHITE,fontsize=20)
    cl=np.linspace(-.3,1.6,200);cd=.02+.05*cl**2
    X=1.2+(cd-.0)/.16*8.0;Y=.9+(cl+.3)/2.0*8.2
    a.plot(X,Y,color=CY,lw=3.5)
    clt=np.sqrt(.02/.05);cdt=.02+.05*clt**2
    s=np.linspace(0,1.45,2);Xt=1.2+(s*cdt/clt)/.16*8.0;Yt=.9+(s+.3)/2.0*8.2
    a.plot(Xt,Yt,color=GOLD,lw=2.5,ls='--')
    dot(a,(1.2+(cdt)/.16*8.0,.9+(clt+.3)/2.0*8.2),.2,GR)
    a.text(1.2+(cdt)/.16*8.0+.35,.9+(clt+.3)/2.0*8.2-0.7,'(L/D)max',color=GR,fontsize=18)
    save(f,p)
def structures(p):
    # Two-cell wing box: front and rear spars, skins and stringers, with shear-flow arrows around the cells.
    f,a=begin()
    top=lambda x:6.9-.9*((x-5)/4.2)**2;bot=lambda x:3.1+.9*((x-5)/4.2)**2
    xs=np.linspace(.8,9.2,120)
    a.fill_between(xs,bot(xs),top(xs),color=BLUE,alpha=.35)
    a.plot(xs,top(xs),color=CY,lw=3.5);a.plot(xs,bot(xs),color=CY,lw=3.5)
    a.plot([.8,.8],[bot(.8),top(.8)],color=CY,lw=3.5);a.plot([9.2,9.2],[bot(9.2),top(9.2)],color=CY,lw=3.5)
    line(a,(5,bot(5)),(5,top(5)),GR,4)
    for x in [2.2,3.6,6.4,7.8]:
        dot(a,(x,top(x)-.28),.13,GOLD);dot(a,(x,bot(x)+.28),.13,GOLD)
    for cx in [2.9,7.1]:
        t=np.linspace(0,2*np.pi,100);a.plot(cx+.95*np.cos(t),5+.75*np.sin(t),color=VIOLET,lw=2)
        arrow(a,(cx+.95,5.05),(cx+.95,4.85),VIOLET,2)
    save(f,p)
def orbital(p):
    # Hohmann transfer: inner and outer circular orbits joined by a transfer half-ellipse (perigee burn, apogee burn).
    f,a=begin();c=np.array([5.,5.]);t=np.linspace(0,2*np.pi,300)
    a.add_patch(Circle(c,1.0,color=BLUE,zorder=5));a.add_patch(Circle(c,1.0,fill=False,edgecolor=CY,lw=2,zorder=6))
    rp,ra=2.2,4.2
    a.plot(c[0]+rp*np.cos(t),c[1]+rp*np.sin(t),color=WHITE,lw=2,alpha=.75)
    a.plot(c[0]+ra*np.cos(t),c[1]+ra*np.sin(t),color=WHITE,lw=2,alpha=.75)
    A=(rp+ra)/2;e=(ra-rp)/(ra+rp)
    th=np.linspace(0,np.pi,200)  # true anomaly 0 at perigee (left) to pi at apogee (right)
    r=A*(1-e*e)/(1+e*np.cos(th))
    a.plot(c[0]+r*np.cos(th+np.pi),c[1]+r*np.sin(th+np.pi),color=GOLD,lw=3.2)
    P=(c[0]-rp,5.);Q=(c[0]+ra,5.)
    dot(a,P,.2,GR);dot(a,Q,.2,RED)
    arrow(a,(P[0],4.9),(P[0],3.5),GR,2.5);arrow(a,(Q[0],5.1),(Q[0],6.5),RED,2.5)
    save(f,p)
def numerical(p):
    # Newton-Raphson root finding: tangent lines stepping from a guess toward the root.
    f,a=begin((0,10),(0,10),False);arrow(a,(.8,4.6),(9.5,4.6),WHITE,2);arrow(a,(1.6,.6),(1.6,9.4),WHITE,2)
    g=lambda x:.09*(x-4.2)**3+.35*(x-4.2)          # root at x = 4.2
    dg=lambda x:.27*(x-4.2)**2+.35
    xs=np.linspace(-.4,7.4,300);X=lambda x:x+1.6;Y=lambda x:4.6+g(x)
    a.plot(X(xs),Y(xs),color=CY,lw=3.5)
    x=7.0
    for i in range(3):
        xn=x-g(x)/dg(x)
        line(a,(X(x),Y(x)),(X(xn),4.6),GOLD,2.2,ls='--')
        line(a,(X(x),4.6),(X(x),Y(x)),WHITE,1.2,alpha=.5,ls=':')
        dot(a,(X(x),4.6),.14,GR);x=xn
    dot(a,(X(4.2),4.6),.17,RED)
    save(f,p)
def probstats(p):
    # Histogram of sampled data with the fitted normal bell curve.
    f,a=begin();rng=np.random.default_rng(350);s=rng.normal(5,1.45,4000)
    h,e=np.histogram(s,bins=16,range=(.6,9.4));h=h/h.max()*6.2
    for i in range(len(h)):
        a.add_patch(Rectangle((e[i]+.03,1.2),e[i+1]-e[i]-.06,h[i],facecolor=BLUE,edgecolor=CY,lw=1.6,alpha=.8))
    x=np.linspace(.6,9.4,300);y=1.2+6.2*np.exp(-.5*((x-5)/1.45)**2)
    a.plot(x,y,color=GOLD,lw=3.5);line(a,(.5,1.2),(9.6,1.2),WHITE,2.5)
    line(a,(5,1.2),(5,7.6),GR,1.8,ls='--')
    save(f,p)
def propulsion(p):
    # Convergent-divergent (de Laval) rocket nozzle with exhaust plume.
    f,a=begin();x=np.linspace(0,1,200)
    top=np.piecewise(x,[x<.35,x>=.35],[lambda u:3.0-1.5*(np.sin(np.pi*u/.7))**1.2,lambda u:1.5+2.3*((u-.35)/.65)**.8])
    X=.6+6.2*x
    a.fill_between(X,5+top,5-top,color=BLUE,alpha=.35)
    a.plot(X,5+top,color=CY,lw=3.5);a.plot(X,5-top,color=CY,lw=3.5)
    line(a,(.6,8),(0.6,2),CY,3.5)
    for y in [3.8,5,6.2]:arrow(a,(1.2,y),(2.6,y),WHITE,2)
    for y,dy in [(5,0),(6.2,1.0),(3.8,-1.0),(6.8,1.8),(3.2,-1.8)]:
        arrow(a,(7.0,y),(9.6,y+dy*.6),GOLD,2.2)
    save(f,p)
def flightdyn(p):
    # Longitudinal stability and control: aircraft side view with pitch axis, tail and elevator deflection.
    f,a=begin()
    body=[(1.0,5.0),(2.0,5.7),(7.4,5.6),(8.8,5.2),(8.8,4.8),(7.4,4.4),(2.0,4.3)]
    poly(a,body,CY,True,2.5,.55)
    poly(a,[(3.6,5.0),(5.4,5.0),(6.4,7.6),(5.4,7.6)],BLUE,True,2.5,.8)
    poly(a,[(7.6,5.5),(8.6,5.5),(9.3,7.3),(8.6,7.3)],BLUE,True,2.5,.8)
    line(a,(8.5,5.0),(9.7,4.2),GOLD,4)
    c=(4.6,5.0);dot(a,c,.18,WHITE)
    t=np.linspace(np.deg2rad(200),np.deg2rad(340),80);a.plot(c[0]+1.5*np.cos(t),c[1]+1.5*np.sin(t),color=GR,lw=2.6)
    arrow(a,(c[0]+1.5*np.cos(t[-1]),c[1]+1.5*np.sin(t[-1])),(c[0]+1.5*np.cos(t[-1])+.35,c[1]+1.5*np.sin(t[-1])-.25),GR,2.4)
    arrow(a,(.2,5.0),(1.0,5.0),WHITE,2)
    for y in [2.2,2.9]:arrow(a,(1.0,y),(3.0,y),CY,1.8)
    save(f,p)
def spacecraft(p):
    # Satellite: central bus, two solar-array wings, dish antenna and Earth below.
    f,a=begin()
    a.add_patch(Rectangle((3.9,4.6),2.2,2.4,facecolor=BLUE,edgecolor=CY,lw=3,alpha=.85))
    for x0 in [.3,6.5]:
        a.add_patch(Rectangle((x0,4.9),3.2,1.8,facecolor='#1e3a8a',edgecolor=CY,lw=2.4))
        for k in range(1,4):line(a,(x0+.8*k,4.9),(x0+.8*k,6.7),CY,1.2)
        line(a,(x0+1.6,4.9),(x0+1.6,6.7),CY,1.2)
    line(a,(3.5,5.8),(3.9,5.8),WHITE,3);line(a,(6.1,5.8),(6.5,5.8),WHITE,3)
    line(a,(5,7.0),(5,7.8),WHITE,2.5)
    t=np.linspace(np.deg2rad(20),np.deg2rad(160),60);a.plot(5+1.1*np.cos(t),7.6+.55*np.sin(t),color=GOLD,lw=3)
    dot(a,(5,8.25),.1,GOLD)
    a.add_patch(Circle((5,-3.2),4.6,color=BLUE,alpha=.6));a.add_patch(Circle((5,-3.2),4.6,fill=False,edgecolor=GR,lw=2.5))
    save(f,p)
def heattransfer(p):
    # Three modes side by side: conduction through a wall (temperature drop), convection currents, radiation from a hot surface.
    f,a=begin()
    # conduction: composite wall, hot on the left
    cols=['#fb7185','#f59e0b','#fde047']
    for i,cx in enumerate(cols):
        a.add_patch(Rectangle((.5+i*.75,2.6),.75,4.6,facecolor=cx,edgecolor=WHITE,lw=1.4,alpha=.8))
    a.plot([.5,1.25,2.0,2.75],[9.2,8.5,8.1,7.8],color=WHITE,lw=2.4,marker='o',ms=5)
    arrow(a,(2.9,4.9),(3.6,4.9),RED,2.6)
    # convection: rising wavy currents over a warm plate
    line(a,(4.1,2.2),(6.5,2.2),RED,5)
    for x0 in [4.6,5.4,6.2]:
        t=np.linspace(0,3*np.pi,120);a.plot(x0+.22*np.sin(t),2.6+5.2*t/(3*np.pi),color=CY,lw=2.2)
        arrow(a,(x0+.0,7.3),(x0+.0,7.9),CY,2)
    # radiation: hot surface emitting wavy rays
    a.add_patch(Rectangle((7.3,2.4),.6,5.0,facecolor='#fb7185',edgecolor=WHITE,lw=1.4,alpha=.85))
    for ang in [-32,-16,0,16,32]:
        th=np.deg2rad(ang);L=1.9
        u=np.linspace(0,L,80);w=.09*np.sin(u*14)
        dx,dy=np.cos(th),np.sin(th);px,py=-dy,dx
        a.plot(8.0+u*dx+w*px,4.9+u*dy+w*py,color=GOLD,lw=2.2)
        arrow(a,(8.0+(L-.15)*dx,4.9+(L-.15)*dy),(8.0+(L+.15)*dx,4.9+(L+.15)*dy),GOLD,2)
    save(f,p)
def avionics(p):
    # Systems block diagram: sensors feed a flight computer that drives actuators, with feedback.
    f,a=begin()
    def box(x,y,w,h,c):a.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=.08,rounding_size=.25',facecolor=BLUE,edgecolor=c,lw=2.8,alpha=.85))
    for y in [7.2,4.6,2.0]:box(.5,y,2.2,1.3,CY)
    box(4.0,4.2,2.4,2.1,GOLD)
    for y in [6.4,2.8]:box(7.5,y,2.1,1.3,GR)
    for y in [7.85,5.25,2.65]:arrow(a,(2.8,y),(3.95,5.25+(y-5.25)*.25),CY,2.2)
    arrow(a,(6.5,5.6),(7.45,7.0),GOLD,2.2);arrow(a,(6.5,4.9),(7.45,3.45),GOLD,2.2)
    line(a,(8.55,2.7),(8.55,1.0),VIOLET,2.2);line(a,(8.55,1.0),(1.6,1.0),VIOLET,2.2);arrow(a,(1.6,1.0),(1.6,1.9),VIOLET,2.2)
    for q,t in [((1.6,7.85),'IMU'),((1.6,5.25),'GNSS'),((1.6,2.65),'ADC'),((5.2,5.25),'FCC')]:
        a.text(*q,t,color=WHITE,weight='bold',size=17,ha='center',va='center')
    save(f,p)
def sustainable(p):
    # Aircraft with a downward pathway of emissions bars toward net zero.
    f,a=begin()
    a.add_patch(FancyBboxPatch((1.2,7.3),6.2,.9,boxstyle='round,pad=.05,rounding_size=.45',facecolor=BLUE,edgecolor=CY,lw=2.6,alpha=.85))
    poly(a,[(7.4,7.3),(7.4,8.2),(8.9,7.75)],CY,True,2,.7)
    poly(a,[(3.6,7.6),(5.0,7.6),(3.2,9.4),(2.4,9.4)],CY,True,2,.8)
    poly(a,[(3.8,7.5),(5.0,7.5),(3.6,6.2),(2.9,6.2)],CY,True,2,.8)
    poly(a,[(1.3,8.1),(2.0,8.1),(1.2,9.2),(0.7,9.2)],CY,True,2,.8)
    hs=[4.6,3.7,2.8,1.9,1.0]
    for i,h in enumerate(hs):
        a.add_patch(Rectangle((1.0+i*1.7,1.0),1.2,h,facecolor=GR if i==4 else BLUE,edgecolor=GR,lw=2,alpha=.85))
    arrow(a,(1.4,6.3),(8.6,2.4),GOLD,2.6)
    line(a,(.6,1.0),(9.6,1.0),WHITE,2.5)
    save(f,p)
def aero1(p):
    # Finite wing: planform with wingtip vortices and the trailing vortex sheet (induced drag).
    f,a=begin()
    poly(a,[(1.2,6.2),(8.8,6.2),(8.0,7.8),(2.0,7.8)],BLUE,True,2.5,.6)
    for q in [[(1.2,6.2),(8.8,6.2),(8.0,7.8),(2.0,7.8),(1.2,6.2)]]:
        for u,v in zip(q,q[1:]):line(a,u,v,CY,2.8)
    for y in [8.6,9.2]:arrow(a,(3.5,y),(6.5,y),WHITE,1.8)
    for x,sgn in [(1.2,-1),(8.8,1)]:
        t=np.linspace(0,3.5*np.pi,160);r=.15+.22*t/(3.5*np.pi)
        a.plot(x+sgn*r*np.cos(t)*1.6,5.6-3.6*t/(3.5*np.pi)+r*np.sin(t),color=GOLD,lw=2.4)
    for x in np.linspace(2.2,7.8,6):
        line(a,(x,6.2),(x+.0,2.2),VIOLET,1.4,alpha=.6,ls='--')
    arrow(a,(5,4.6),(5,3.0),GR,2.6)
    save(f,p)

PHYS2 = {
 'en': ('Physics II + Lab', 'PHYS 210/210L · Electricity and magnetism',
        ['Charge, electric fields and Gauss’s law', 'Potential, capacitance and DC circuits', 'Magnetic fields and induction', 'AC circuits and Maxwell’s equations']),
 'es': ('Física II + Laboratorio', 'PHYS 210/210L · Electricidad y magnetismo',
        ['Carga, campos eléctricos y ley de Gauss', 'Potencial, capacitancia y circuitos de CC', 'Campos magnéticos e inducción', 'Circuitos de CA y ecuaciones de Maxwell']),
}
THERMO = {
 'en': ('Thermodynamics', 'ENGR 320 · Energy, entropy and cycles',
        ['Properties, work and heat', 'First and second laws', 'Entropy and exergy', 'Gas, vapor and refrigeration cycles']),
 'es': ('Termodinámica', 'ENGR 320 · Energía, entropía y ciclos',
        ['Propiedades, trabajo y calor', 'Primera y segunda ley', 'Entropía y exergía', 'Ciclos de gas, vapor y refrigeración']),
}
FLUID = {
 'en': ('Fluid Mechanics', 'ENGR 330 · Fluids at rest and in motion',
        ['Fluid statics and buoyancy', 'Bernoulli and momentum', 'Pipe flow and pumps', 'Drag, lift and open channels']),
 'es': ('Mecánica de fluidos', 'ENGR 330 · Fluidos en reposo y en movimiento',
        ['Estática de fluidos y flotación', 'Bernoulli y cantidad de movimiento', 'Flujo en tuberías y bombas', 'Arrastre, sustentación y canales abiertos']),
}
ACPERF = {
 'en': ('Aircraft Performance', 'AERO 320 · Climb, range and field performance',
        ['Atmosphere, airspeeds and drag polar', 'Climb, glide, range and endurance', 'Takeoff, landing and turning flight', 'Electric, hybrid and sustainable aircraft']),
 'es': ('Actuaciones de aeronaves', 'AERO 320 · Ascenso, alcance y despegue',
        ['Atmósfera, velocidades y polar', 'Ascenso, planeo, alcance y autonomía', 'Despegue, aterrizaje y virajes', 'Aviones eléctricos, híbridos y sostenibles']),
}
STRUCT = {
 'en': ('Aerospace Structures', 'AERO 330 · Wings, shells and composites',
        ['Flight loads and wing bending', 'Shear flow and torsion', 'Buckling and pressurized shells', 'Composites, fatigue and damage tolerance']),
 'es': ('Estructuras aeroespaciales', 'AERO 330 · Alas, cáscaras y compuestos',
        ['Cargas en vuelo y flexión del ala', 'Flujo de cortante y torsión', 'Pandeo y cáscaras presurizadas', 'Compuestos, fatiga y tolerancia al daño']),
}
ORBIT = {
 'en': ('Orbital Mechanics', 'AERO 340 · Orbits and maneuvers',
        ['Two-body problem and orbital elements', 'Hohmann transfers and plane changes', 'Perturbations and ground tracks', 'Interplanetary flight and debris']),
 'es': ('Mecánica orbital', 'AERO 340 · Órbitas y maniobras',
        ['Problema de dos cuerpos y elementos', 'Transferencias de Hohmann y de plano', 'Perturbaciones y trazas terrestres', 'Vuelo interplanetario y basura espacial']),
}
NUM = {
 'en': ('Numerical Methods', 'MATH 340 · Computation and error',
        ['Roots, linear systems and iteration', 'Interpolation and least squares', 'Numerical integration and ODEs', 'Finite differences and optimization']),
 'es': ('Métodos numéricos', 'MATH 340 · Cálculo numérico y error',
        ['Raíces, sistemas lineales e iteración', 'Interpolación y mínimos cuadrados', 'Integración numérica y EDOs', 'Diferencias finitas y optimización']),
}
PROB = {
 'en': ('Probability & Statistics', 'MATH 350 · Data, inference and risk',
        ['Describing data and probability rules', 'Bayes, binomial and normal models', 'Confidence intervals and hypothesis tests', 'Regression, reliability and risk']),
 'es': ('Probabilidad y estadística', 'MATH 350 · Datos, inferencia y riesgo',
        ['Descripción de datos y probabilidad', 'Bayes y modelos binomial y normal', 'Intervalos de confianza y pruebas', 'Regresión, fiabilidad y riesgo']),
}
PROPU = {
 'en': ('Propulsion', 'AERO 410 · Jets, rockets and efficiency',
        ['Thrust, Brayton cycle and nozzles', 'Turbojets, turbofans and turboprops', 'Rockets and specific impulse', 'Sustainable propulsion and hydrogen']),
 'es': ('Propulsión', 'AERO 410 · Reactores, cohetes y eficiencia',
        ['Empuje, ciclo Brayton y toberas', 'Turborreactores y turbofanes', 'Cohetes e impulso específico', 'Propulsión sostenible e hidrógeno']),
}
FDC = {
 'en': ('Flight Dynamics & Controls', 'AERO 420 · Stability and control',
        ['Axes, static stability and trim', 'Equations of motion and modes', 'Feedback, PID and root locus', 'Spacecraft attitude control']),
 'es': ('Dinámica de vuelo y control', 'AERO 420 · Estabilidad y control',
        ['Ejes, estabilidad estática y compensación', 'Ecuaciones del movimiento y modos', 'Realimentación, PID y lugar de raíces', 'Control de actitud de naves espaciales']),
}
SCD = {
 'en': ('Spacecraft Design', 'AERO 430 · Missions and subsystems',
        ['Mission requirements and orbits', 'Power, thermal control and structures', 'Propulsion and attitude control', 'Communications, testing and end of life']),
 'es': ('Diseño de naves espaciales', 'AERO 430 · Misiones y subsistemas',
        ['Requisitos de misión y órbitas', 'Energía, control térmico y estructuras', 'Propulsión y control de actitud', 'Comunicaciones, ensayos y fin de vida']),
}
HT = {
 'en': ('Heat Transfer', 'AERO 440 · Conduction, convection, radiation',
        ['Conduction, resistance and fins', 'Forced and natural convection', 'Heat exchangers', 'Radiation exchange and heat pumps']),
 'es': ('Transferencia de calor', 'AERO 440 · Conducción, convección, radiación',
        ['Conducción, resistencia y aletas', 'Convección forzada y natural', 'Intercambiadores de calor', 'Intercambio radiativo y bombas de calor']),
}
AVS = {
 'en': ('Avionics & Systems Engineering', 'AERO 450 · Avionics and systems',
        ['Life cycle, requirements and architecture', 'Reliability, redundancy and safety', 'Sensors, GNSS and Kalman filtering', 'ADS-B and real-time flight software']),
 'es': ('Aviónica y sistemas', 'AERO 450 · Aviónica y sistemas',
        ['Ciclo de vida, requisitos y arquitectura', 'Fiabilidad, redundancia y seguridad', 'Sensores, GNSS y filtro de Kalman', 'ADS-B y software de vuelo en tiempo real']),
}
SUST = {
 'en': ('Sustainable Aviation', 'AERO 470 · Efficiency, fuels and climate',
        ['Aviation, climate and CO₂', 'Aerodynamic and engine efficiency', 'Sustainable fuels, electric and hydrogen', 'Contrails, operations and net zero']),
 'es': ('Aviación sostenible', 'AERO 470 · Eficiencia, combustibles y clima',
        ['Aviación, clima y CO₂', 'Eficiencia aerodinámica y de motores', 'Combustibles sostenibles, eléctricos e hidrógeno', 'Estelas, operaciones y cero neto']),
}
AERO1 = {
 'en': ('Aerodynamics I', 'AERO 310 · Airfoils, wings and flow',
        ['Bernoulli, potential flow and airfoils', 'Thin airfoil theory', 'Finite wings and induced drag', 'Boundary layers and shock waves']),
 'es': ('Aerodinámica I', 'AERO 310 · Perfiles, alas y flujo',
        ['Bernoulli, flujo potencial y perfiles', 'Teoría de perfiles delgados', 'Alas finitas y resistencia inducida', 'Capas límite y ondas de choque']),
}
def capstone(p):
    # Capstone design cycle: an aircraft and a 3U CubeSat inside an iterative design loop.
    f,a=begin()
    for start,end,c in [(105,255,GR),(285,435,VIOLET)]:
        t=np.linspace(np.deg2rad(start),np.deg2rad(end-12),100)
        a.plot(5+4.65*np.cos(t),5+4.65*np.sin(t),color=c,lw=2.2)
        t1=np.deg2rad(end-12);t2=np.deg2rad(end)
        arrow(a,(5+4.65*np.cos(t1),5+4.65*np.sin(t1)),(5+4.65*np.cos(t2),5+4.65*np.sin(t2)),c,2.2)
    # Aircraft, top view.
    plane=[(5,9.0),(5.3,8.6),(5.4,7.5),(8.0,6.1),(8.0,5.65),(5.4,6.25),(5.3,5.0),
           (6.3,4.45),(6.3,4.1),(5,4.4),(3.7,4.1),(3.7,4.45),(4.7,5.0),
           (4.6,6.25),(2.0,5.65),(2.0,6.1),(4.6,7.5),(4.7,8.6)]
    a.add_patch(Polygon(plane,closed=True,facecolor=BLUE,edgecolor=CY,lw=2.8,joinstyle='round'))
    line(a,(5,8.2),(5,7.6),WHITE,3)
    # CubeSat, isometric three-unit body.
    A=(5,3.95);B=(7.6,3.0);C=(5,2.05);D=(2.4,3.0)
    E=(2.4,1.85);F=(5,.85);G=(7.6,1.85)
    a.add_patch(Polygon([A,B,C,D],closed=True,facecolor='#1e3a8a',edgecolor=GOLD,lw=2.6,joinstyle='round'))
    a.add_patch(Polygon([D,C,F,E],closed=True,facecolor=BLUE,edgecolor=GOLD,lw=2.6,joinstyle='round'))
    a.add_patch(Polygon([C,B,G,F],closed=True,facecolor='#1e3a8a',edgecolor=GOLD,lw=2.6,joinstyle='round'))
    def mix(u,v,k):return (u[0]+(v[0]-u[0])*k,u[1]+(v[1]-u[1])*k)
    for k in [1/3,2/3]:line(a,mix(D,C,k),mix(E,F,k),GOLD,1.8)
    dot(a,(6.2,1.95),.25,CY)
    line(a,(6.5,3.45),(7.5,4.35),WHITE,2)
    dot(a,(7.55,4.4),.12,WHITE)
    save(f,p)

CAPSTONE = {
 'en': ('Capstone Design', 'AERO 490 · Aircraft or CubeSat design',
        ['Mission requirements and concepts', 'Sizing, performance and energy', 'Safety, cost, schedule and risk', 'Testing, design reviews and portfolio']),
 'es': ('Proyecto final', 'AERO 490 · Diseño de avión o CubeSat',
        ['Requisitos de la misión y conceptos', 'Dimensionamiento, rendimiento y energía', 'Seguridad, costo, cronograma y riesgos', 'Pruebas, revisiones de diseño y portafolio']),
}

NEW_COURSES = {
    'physics-ii': (physics2, PHYS2, '20261229'),
    'thermodynamics': (thermo, THERMO, '20261229'),
    'fluid-mechanics': (fluid, FLUID, '20261229'),
    'aircraft-performance': (aircraftperf, ACPERF, '20261229'),
    'aerospace-structures': (structures, STRUCT, '20261229'),
    'orbital-mechanics': (orbital, ORBIT, '20261229'),
    'numerical-methods': (numerical, NUM, '20261229'),
    'probability-statistics': (probstats, PROB, '20261229'),
    'propulsion': (propulsion, PROPU, '20261229'),
    'flight-dynamics-controls': (flightdyn, FDC, '20261229'),
    'spacecraft-design': (spacecraft, SCD, '20261229'),
    'heat-transfer': (heattransfer, HT, '20261229'),
    'avionics-systems-engineering': (avionics, AVS, '20261229'),
    'sustainable-aviation': (sustainable, SUST, '20261229'),
    'aerodynamics-i': (aero1, AERO1, '20261229'),
    'capstone-design': (capstone, CAPSTONE, '20261230'),
}

COURSES = {  # key: (visual, text per language, date in the file name)
    'physics-i': (phys1_visual, PHYS1, '20261217'),
    'calculus-i': (calc1_visual, CALC1, '20261217'),
    'calculus-ii': (calc2_visual, CALC2, '20261217'),
    'calculus-iii': (calc3_visual, CALC3, '20261217'),
    # Dec 24 2026: English and Spanish only (see above)
    'general-chemistry-i': (chemistry, CHEM1, '20261224'),
    'intro-to-aerospace-engineering': (aero, AERO101, '20261224'),
    'engineering-graphics-cad': (cad, CAD, '20261224'),
    'intro-to-programming': (prog, PROG, '20261224'),
    'differential-equations': (diffeq, DIFFEQ, '20261224'),
    'statics': (statics, STATICS, '20261224'),
    'dynamics': (dynamics, DYNAMICS, '20261224'),
    'mechanics-of-materials': (mechanics, MOM, '20261224'),
    'linear-algebra': (linalg, LINALG, '20261224'),
    'circuits': (circuits, CIRCUITS, '20261224'),
    **NEW_COURSES,
}


if __name__ == '__main__':
    import sys
    for key in (sys.argv[1:] or COURSES):
        visual, txt, date = COURSES[key]
        tmp = f'/tmp/{key}-visual.png'; visual(tmp); surf = Image.open(tmp).convert('RGBA')
        for lang in txt:
            p = card(lang, surf, txt, f'assets/og/share/{key}-{lang}-{date}'); print(p, os.path.getsize(p))
