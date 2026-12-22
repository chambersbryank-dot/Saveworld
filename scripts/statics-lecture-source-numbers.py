#!/usr/bin/env python3
"""Statics: companion lectures are reached only through superscript source numbers.

Owner decision (Dec 20 2026, confirmed Dec 22 2026): course pages never link off-site in the
text. The "Watch on the publisher's site" lists (from #813) become "Companion video lectures"
and each lecture keeps only its superscript number, which jumps to the Sources list where
the link is. Wording matches Dynamics (#838) and the English #843 fix.

Run from Saveworld: python3 scripts/statics-lecture-source-numbers.py
Safe to rerun. Touches only the SP-STATICS-REVIEW:LECTURES blocks of the six Statics pages.
The English and ar/he generators (scripts/courses/statics_plus/review/build.py, build_rtl.py)
emit the same output, so a rebuild cannot restore the links. fr/es/it Statics (#821) have no
generator in the repo; rerun this script after any re-import of those pages.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

HEAD = {
    'en': ('Companion video lectures',
           'These free lectures are on their publishers’ sites. Follow the source number to the Sources list, where the link is. No Saving Planets login is needed.'),
    'fr': ('Cours vidéo complémentaires',
           'Ces cours vidéo gratuits se trouvent sur le site de leur éditeur. Suivez le numéro de source jusqu’à la liste des sources, où se trouve le lien. Aucun compte Saving Planets n’est nécessaire.'),
    'es': ('Clases complementarias en vídeo',
           'Estas clases gratuitas están en el sitio de su editor. Sigue el número de fuente hasta la lista de fuentes, donde está el enlace. No necesitas una cuenta de Saving Planets.'),
    'ar': ('محاضرات مصاحبة بالفيديو',
           'هذه المحاضرات المجانية موجودة على مواقع ناشريها. اتبع رقم المصدر إلى قائمة المصادر حيث يوجد الرابط. لا يلزم حساب في Saving Planets.'),
    'it': ('Videolezioni integrative',
           'Queste videolezioni gratuite si trovano sul sito del loro editore. Segui il numero della fonte fino all’elenco delle fonti, dove c’è il collegamento. Non occorre un account Saving Planets.'),
    'he': ('הרצאות וידאו נלוות',
           'ההרצאות החינמיות האלה נמצאות באתרי המוציאים לאור שלהן. עקבו אחרי מספר המקור אל רשימת המקורות, ושם נמצא הקישור. אין צורך בחשבון Saving Planets.'),
}

BLOCK = re.compile(r'(<!-- SP-STATICS-REVIEW:LECTURES:START -->)(.*?)(<!-- SP-STATICS-REVIEW:LECTURES:END -->)', re.S)
LEAD = re.compile(r'^<h3>[^<]*</h3><p>[^<]*</p>(?=<ul class="crs-how">)')
# off-site link around a lecture title; ar/he wrap the title in an LTR bdi and mark it English
LINK_RTL = re.compile(r'<a href="https?://[^"]+" rel="noopener" lang="en"><bdi dir="ltr">(.*?)</bdi></a>')
LINK = re.compile(r'<a href="https?://[^"]+" rel="noopener">(.*?)</a>')


def fix(lang, html):
    h3, p = HEAD[lang]
    count = 0

    def one(m):
        nonlocal count
        body = m.group(2)
        body, k = LEAD.subn(f'<h3>{h3}</h3><p>{p}</p>', body)
        assert k == 1, (lang, body[:120])
        body = LINK_RTL.sub(r'<bdi lang="en" dir="ltr">\1</bdi>', body)
        body = LINK.sub(r'\1', body)
        assert 'href="http' not in body, (lang, body[:200])
        count += body.count('<li>')
        return m.group(1) + body + m.group(3)

    out, blocks = BLOCK.subn(one, html)
    assert blocks == 10 and count == 15, (lang, blocks, count)
    return out


def main():
    for lang in HEAD:
        path = ROOT / ('Statics.html' if lang == 'en' else f'{lang}/Statics.html')
        old = path.read_text(encoding='utf-8')
        new = fix(lang, old)
        if new != old:
            path.write_text(new, encoding='utf-8')
        left = sum(len(re.findall(r'href="https?://', b.group(2))) for b in BLOCK.finditer(new))
        print(f'{path.relative_to(ROOT)}: {"updated" if new != old else "unchanged"}; off-site links left in lecture lists: {left}')
        if left:
            sys.exit(1)


if __name__ == '__main__':
    main()
