#!/usr/bin/env python3
"""Course share cards (og:image and listing image), one per language. The owner approved this style on Dec 17, 2026
(Calc III 07:39 HST, Calc I and II 07:45, Physics I 08:33) and asked that new courses use it going forward.

Each card is drawn entirely in code (no photo, so no credit): a math visual for the course on the right, on the site's
deep space blue, with a kicker, the course name, code and subtitle, four topic lines, the logo and savingplanets.com.
Arabic and Hebrew are mirrored (text on the right, right to left). To add a course: a visual function + a COURSES entry.
Writes assets/og/share/<key>-<lang>-<date>.jpg (+ .webp). The English card is also the course's listing image on R2
(assets/covers/listings/<key>-og-image-1200x630.jpg, through a job file in .github/r2-jobs/).
Run: python3 scripts/course-og.py [key ...]   (matplotlib, Pillow with raqm; no keys = all courses)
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


COURSES = {  # key: (visual, text per language, date in the file name)
    'physics-i': (phys1_visual, PHYS1, '20261217'),
    'calculus-i': (calc1_visual, CALC1, '20261217'),
    'calculus-ii': (calc2_visual, CALC2, '20261217'),
    'calculus-iii': (calc3_visual, CALC3, '20261217'),
}


if __name__ == '__main__':
    import sys
    for key in (sys.argv[1:] or COURSES):
        visual, txt, date = COURSES[key]
        tmp = f'/tmp/{key}-visual.png'; visual(tmp); surf = Image.open(tmp).convert('RGBA')
        for lang in txt:
            p = card(lang, surf, txt, f'assets/og/share/{key}-{lang}-{date}'); print(p, os.path.getsize(p))
