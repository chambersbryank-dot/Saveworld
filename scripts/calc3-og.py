#!/usr/bin/env python3
"""Dec 17 2026 (owner approved the design Dec 17, 07:39 HST): the Calculus III share card, one per language.

Drawn entirely in code (no photo, so no credit): a saddle z = x^2 - y^2 over its contour lines, with the gradient
field (2x, -2y) drawn as arrows under it, on the site's deep space blue, with the course name, MATH 210, four topic lines,
the logo and savingplanets.com. Arabic and Hebrew are mirrored (text on the right, right to left).
Writes assets/og/share/calculus-iii-<lang>-20261217.jpg (+ .webp). The English card is also the OER listing image
(.github/r2-jobs/2026-12-17-calc3-listing-image.txt copies it to assets/covers/listings/calculus-iii-og-image-1200x630.jpg).
Run: python3 scripts/calc3-og.py   (matplotlib, Pillow with raqm)
"""
import os
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 630
OUT = 'assets/og/share/calculus-iii-{}-20261217'
TXT = {
 'en': ('FREE SELF-STUDY COURSE', 'Calculus III', 'MATH 210 · Multivariable calculus',
        ['Vectors and 3D space', 'Partial derivatives and gradients', 'Multiple integrals', 'Green, Stokes and Divergence']),
 'fr': ('COURS GRATUIT EN AUTONOMIE', 'Analyse III', 'MATH 210 · Analyse à plusieurs variables',
        ['Vecteurs et espace 3D', 'Dérivées partielles et gradients', 'Intégrales multiples', 'Green, Stokes et flux-divergence']),
 'es': ('CURSO GRATUITO DE AUTOESTUDIO', 'Cálculo III', 'MATH 210 · Cálculo multivariable',
        ['Vectores y espacio 3D', 'Derivadas parciales y gradientes', 'Integrales múltiples', 'Green, Stokes y divergencia']),
 'it': ('CORSO GRATUITO IN AUTOAPPRENDIMENTO', 'Analisi III', 'MATH 210 · Analisi in più variabili',
        ['Vettori e spazio 3D', 'Derivate parziali e gradienti', 'Integrali multipli', 'Green, Stokes e divergenza']),
 'ar': ('مقرر مجاني للتعلم الذاتي', 'التفاضل والتكامل 3', 'MATH 210 · التفاضل والتكامل متعدد المتغيرات',
        ['المتجهات والفضاء ثلاثي الأبعاد', 'المشتقات الجزئية والتدرجات', 'التكاملات المتعددة', 'غرين وستوكس والتباعد']),
 'he': ('קורס חינמי ללימוד עצמי', 'חשבון אינפיניטסימלי 3', 'MATH 210 · חשבון בכמה משתנים',
        ['וקטורים ומרחב תלת־ממדי', 'נגזרות חלקיות וגרדיאנטים', 'אינטגרלים מרובים', 'גרין, סטוקס ודיברגנץ']),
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


def surface(path):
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


def card(lang, surf):
    kick, title, sub, items = TXT[lang]; rtl = lang in RTL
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
    out = OUT.format(lang)
    bg.save(out + '.jpg', 'JPEG', quality=82, optimize=True, progressive=True)
    bg.save(out + '.webp', 'WEBP', quality=80)
    return out + '.jpg'


if __name__ == '__main__':
    tmp = '/tmp/calc3-surface.png'; surface(tmp); surf = Image.open(tmp).convert('RGBA')
    for lang in TXT:
        p = card(lang, surf); print(p, os.path.getsize(p))
