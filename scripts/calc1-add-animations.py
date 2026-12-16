#!/usr/bin/env python3
"""Calculus I: two openly licensed step-by-step animations (Dec 8 2026), all six languages.

  Unit 10: Riemann Sum.gif   (Jacopo Bertolotti, Wikimedia Commons, CC0 1.0)
  Unit 7:  NewtonMethod x2-9.gif (Giraffe Gregor, Wikimedia Commons, CC0 1.0)

The GIFs are converted to H.264 MP4 (yuv420p, +faststart, no audio) so they play inline on iPad Safari.
Each figure sits just before the unit's 'Worked examples' heading. Safe to run twice (skips pages that already have it).
"""
import html
import re

ROOT = __file__.rsplit('/scripts/', 1)[0]
LANGS = ['en', 'fr', 'es', 'ar', 'he', 'it']
RTL = {'ar', 'he'}
CC0 = 'https://creativecommons.org/publicdomain/zero/1.0/'

T = {
 'riemann': {
  'unit': 10, 'file': 'riemann', 'w': 1076, 'h': 360,
  'page': 'https://commons.wikimedia.org/wiki/File:Riemann_Sum.gif', 'name': 'Riemann Sum', 'who': 'Jacopo Bertolotti',
  'title': {'en': 'Watch it: rectangles become the area', 'fr': 'À regarder : les rectangles deviennent l’aire', 'es': 'Míralo: los rectángulos se convierten en el área',
            'it': 'Guardalo: i rettangoli diventano l’area', 'ar': 'شاهد: المستطيلات تتحول إلى المساحة', 'he': 'צפו: המלבנים הופכים לשטח'},
  'text': {'en': 'Press play: as the rectangles under the curve get narrower, their total area (graph on the right) levels off at one value. That value is the definite integral.',
           'fr': 'Lancez la lecture : à mesure que les rectangles sous la courbe deviennent plus étroits, leur aire totale (graphique de droite) se stabilise sur une seule valeur. Cette valeur est l’intégrale définie.',
           'es': 'Pulsa reproducir: a medida que los rectángulos bajo la curva se hacen más estrechos, su área total (gráfica de la derecha) se estabiliza en un solo valor. Ese valor es la integral definida.',
           'it': 'Premi play: man mano che i rettangoli sotto la curva si restringono, la loro area totale (grafico a destra) si stabilizza su un solo valore. Quel valore è l’integrale definito.',
           'ar': 'اضغط تشغيل: كلما ضاقت المستطيلات تحت المنحنى استقرت مساحتها الكلية (الرسم البياني على يمين المقطع) عند قيمة واحدة. هذه القيمة هي التكامل المحدد.',
           'he': 'לחצו על הפעלה: ככל שהמלבנים שמתחת לעקומה נעשים צרים יותר, השטח הכולל שלהם (הגרף שמימין) מתייצב על ערך אחד. הערך הזה הוא האינטגרל המסוים.'},
  'alt': {'en': 'Animation of rectangles under a wavy curve getting narrower, next to a graph showing their total area leveling off at one value.',
          'fr': 'Animation de rectangles sous une courbe ondulée qui deviennent plus étroits, à côté d’un graphique montrant leur aire totale qui se stabilise sur une valeur.',
          'es': 'Animación de rectángulos bajo una curva ondulada que se vuelven más estrechos, junto a una gráfica en la que su área total se estabiliza en un valor.',
          'it': 'Animazione di rettangoli sotto una curva ondulata che si restringono, accanto a un grafico in cui la loro area totale si stabilizza su un valore.',
          'ar': 'رسم متحرك لمستطيلات تحت منحنى متموج تضيق تدريجيًا، بجانب رسم بياني تستقر فيه مساحتها الكلية عند قيمة واحدة.',
          'he': 'הנפשה של מלבנים מתחת לעקומה גלית שהולכים ונעשים צרים, לצד גרף שבו השטח הכולל שלהם מתייצב על ערך אחד.'},
 },
 'newton': {
  'unit': 7, 'file': 'newton', 'w': 872, 'h': 654,
  'page': 'https://commons.wikimedia.org/wiki/File:NewtonMethod_x2-9.gif', 'name': 'NewtonMethod x2-9', 'who': 'Giraffe Gregor',
  'title': {'en': 'Watch it: Newton’s method closes in on a zero', 'fr': 'À regarder : la méthode de Newton se rapproche d’un zéro', 'es': 'Míralo: el método de Newton se acerca a un cero',
            'it': 'Guardalo: il metodo di Newton si avvicina a uno zero', 'ar': 'شاهد: طريقة نيوتن تقترب من صفر الدالة', 'he': 'צפו: שיטת ניוטון מתקרבת לשורש'},
  'text': {'en': 'Newton’s method on ⟦f(x) = x² − 9⟧, starting at ⟦x₁ = 8⟧: each tangent line crosses the x-axis closer to the zero at ⟦x = 3⟧. The numbers printed on the graph use a numerical slope (step 0.1), so they differ a little from exact Newton steps: with ⟦f′(x) = 2x⟧, ⟦x₂ = 4.5625⟧, ⟦x₃ ≈ 3.2676⟧, ⟦x₄ ≈ 3.0109⟧.',
           'fr': 'Méthode de Newton pour ⟦f(x) = x² − 9⟧, à partir de ⟦x₁ = 8⟧ : chaque tangente coupe l’axe des x plus près du zéro en ⟦x = 3⟧. Les nombres affichés sur le graphique utilisent une pente numérique (pas 0,1) ; ils diffèrent donc un peu des pas de Newton exacts : avec ⟦f′(x) = 2x⟧, ⟦x₂ = 4,5625⟧, ⟦x₃ ≈ 3,2676⟧, ⟦x₄ ≈ 3,0109⟧.',
           'es': 'Método de Newton para ⟦f(x) = x² − 9⟧, empezando en ⟦x₁ = 8⟧: cada recta tangente corta el eje x más cerca del cero en ⟦x = 3⟧. Los números impresos en la gráfica usan una pendiente numérica (paso 0,1), así que difieren un poco de los pasos exactos de Newton: con ⟦f′(x) = 2x⟧, ⟦x₂ = 4,5625⟧, ⟦x₃ ≈ 3,2676⟧, ⟦x₄ ≈ 3,0109⟧.',
           'it': 'Metodo di Newton per ⟦f(x) = x² − 9⟧, partendo da ⟦x₁ = 8⟧: ogni retta tangente taglia l’asse x più vicino allo zero in ⟦x = 3⟧. I numeri scritti sul grafico usano una pendenza numerica (passo 0,1), quindi differiscono un po’ dai passi esatti di Newton: con ⟦f′(x) = 2x⟧, ⟦x₂ = 4,5625⟧, ⟦x₃ ≈ 3,2676⟧, ⟦x₄ ≈ 3,0109⟧.',
           'ar': 'طريقة نيوتن للدالة ⟦f(x) = x² − 9⟧ بدءًا من ⟦x₁ = 8⟧: كل مماس يقطع محور x أقرب إلى الصفر عند ⟦x = 3⟧. الأعداد المكتوبة على الرسم تستخدم ميلًا عدديًا (خطوة 0.1)، لذلك تختلف قليلًا عن خطوات نيوتن الدقيقة: مع ⟦f′(x) = 2x⟧ نحصل على ⟦x₂ = 4.5625⟧ و⟦x₃ ≈ 3.2676⟧ و⟦x₄ ≈ 3.0109⟧.',
           'he': 'שיטת ניוטון עבור ⟦f(x) = x² − 9⟧, החל מ-⟦x₁ = 8⟧: כל משיק חותך את ציר ה-x קרוב יותר לשורש ב-⟦x = 3⟧. המספרים שמוצגים בגרף משתמשים בשיפוע מספרי (צעד 0.1), ולכן הם שונים מעט מצעדי ניוטון המדויקים: עם ⟦f′(x) = 2x⟧ מקבלים ⟦x₂ = 4.5625⟧, ⟦x₃ ≈ 3.2676⟧, ⟦x₄ ≈ 3.0109⟧.'},
  'alt': {'en': 'Animation on the graph of x squared minus 9: tangent lines drawn at x = 8 and at each new estimate cross the x-axis closer and closer to 3.',
          'fr': 'Animation sur le graphique de x² − 9 : les tangentes tracées en x = 8 puis à chaque nouvelle estimation coupent l’axe des x de plus en plus près de 3.',
          'es': 'Animación sobre la gráfica de x² − 9: las rectas tangentes trazadas en x = 8 y en cada nueva estimación cortan el eje x cada vez más cerca de 3.',
          'it': 'Animazione sul grafico di x² − 9: le rette tangenti tracciate in x = 8 e a ogni nuova stima tagliano l’asse x sempre più vicino a 3.',
          'ar': 'رسم متحرك على منحنى x² − 9: المماسات المرسومة عند x = 8 ثم عند كل تقدير جديد تقطع محور x أقرب فأقرب إلى 3.',
          'he': 'הנפשה על הגרף של x² − 9: משיקים שמסורטטים ב-x = 8 ובכל הערכה חדשה חותכים את ציר ה-x קרוב יותר ויותר ל-3.'},
 },
}
CREDIT = {
 'en': 'Animation: “{name}” by {who}, <a href="{page}" rel="noopener">Wikimedia Commons</a>, <a href="{cc0}" rel="noopener license">CC0 1.0</a> (public domain dedication); converted to MP4.',
 'fr': 'Animation : « {name} » par {who}, <a href="{page}" rel="noopener">Wikimedia Commons</a>, <a href="{cc0}" rel="noopener license">CC0 1.0</a> (dédicace au domaine public) ; convertie en MP4.',
 'es': 'Animación: «{name}» de {who}, <a href="{page}" rel="noopener">Wikimedia Commons</a>, <a href="{cc0}" rel="noopener license">CC0 1.0</a> (dedicación al dominio público); convertida a MP4.',
 'it': 'Animazione: «{name}» di {who}, <a href="{page}" rel="noopener">Wikimedia Commons</a>, <a href="{cc0}" rel="noopener license">CC0 1.0</a> (dedica al pubblico dominio); convertita in MP4.',
 'ar': 'الرسم المتحرك: «<bdi dir="ltr">{name}</bdi>» لـ <bdi dir="ltr">{who}</bdi>، <a href="{page}" rel="noopener">ويكيميديا كومنز</a>، <a href="{cc0}" rel="noopener license"><bdi dir="ltr">CC0 1.0</bdi></a> (تخصيص للملك العام)؛ حُوِّل إلى <bdi dir="ltr">MP4</bdi>.',
 'he': 'הנפשה: «<bdi dir="ltr">{name}</bdi>» מאת <bdi dir="ltr">{who}</bdi>, <a href="{page}" rel="noopener">ויקימדיה קומונס</a>, <a href="{cc0}" rel="noopener license"><bdi dir="ltr">CC0 1.0</bdi></a> (הקדשה לנחלת הכלל); הומרה ל-<bdi dir="ltr">MP4</bdi>.',
}


def wrap(s, lang):
    s = html.escape(s, quote=False)
    if lang in RTL:
        return re.sub(r'⟦(.*?)⟧', r'<bdi dir="ltr">\1</bdi>', s)
    return re.sub(r'⟦(.*?)⟧', r'\1', s)


def figure(k, lang):
    d = T[k]
    cap = (f'<strong>{html.escape(d["title"][lang], quote=False)}</strong> {wrap(d["text"][lang], lang)} '
           f'<span class="crs-src">{CREDIT[lang].format(name=d["name"], who=d["who"], page=d["page"], cc0=CC0)}</span>')
    up = '' if lang == 'en' else '../'
    return (f'<figure class="crs-anim" data-anim="{k}"><video controls muted loop playsinline preload="none" width="{d["w"]}" height="{d["h"]}" '
            f'poster="{up}assets/courses/calc1/anim/{d["file"]}.webp" aria-label="{html.escape(d["alt"][lang], quote=True)}">'
            f'<source src="{up}assets/courses/calc1/anim/{d["file"]}.mp4" type="video/mp4"></video><figcaption>{cap}</figcaption></figure>')


def main():
    for lang in LANGS:
        p = f'{ROOT}/Calculus_I.html' if lang == 'en' else f'{ROOT}/{lang}/Calculus_I.html'
        s = open(p, encoding='utf8').read()
        for k, d in T.items():
            if f'data-anim="{k}"' in s:
                continue
            m = re.search(rf'<section class="crs-unit" id="u{d["unit"]}"', s)
            u0 = m.start()
            u1 = s.index('</section></details>', u0)
            u = s[u0:u1]
            w = u.index('<div class="crs-card crs-worked">')
            h3 = u.rindex('<h3>', 0, w)
            s = s[:u0 + h3] + figure(k, lang) + s[u0 + h3:]
        open(p, 'w', encoding='utf8').write(s)
        print(lang, s.count('data-anim='))


if __name__ == '__main__':
    main()
