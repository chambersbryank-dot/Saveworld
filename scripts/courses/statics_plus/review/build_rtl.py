#!/usr/bin/env python3
"""Bring ar/Statics.html and he/Statics.html (and their banks) up to the English Statics review build (#813).

Dec 19 2026 (Claude). The English review additions come from build.py and its JSON files in this folder; fr, es and it
followed in #821. This script applies the same additions to the two right-to-left pages, from the translations in
i18n/: per unit a "Watch on the publisher's site" lecture list and three more Try-its with a refresher glossary, the
companion-video sources (55-69), the three Unit 9 wording fixes, the shorter sources lead, the visitor feedback form,
and the reworked quiz and flashcard banks (same answer positions as English).

Run from Saveworld: python3 scripts/courses/statics_plus/review/build_rtl.py
It rebuilds from the page's own text each time: existing review blocks are stripped first, so it is safe to rerun.
The banks are rebuilt from git: the ar/he banks and the English banks as they were before #813
(141829a100^), so a rerun gives the same files.
"""
from collections import Counter
from html import escape, unescape
import importlib.util
import json
from pathlib import Path
import re
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
BANK = ROOT / "assets/courses/statics"
EN_PAGE_BEFORE = "141829a100^:Statics.html"          # English page before the review build
BANK_BEFORE = "141829a100^:assets/courses/statics/u{n}.{lang}.json"
HEAD = re.compile(r'<section class="crs-unit" id="u([1-9]|10)"')
BLOCK = re.compile(r'<!-- SP-STATICS-REVIEW:([A-Z]+):START -->.*?<!-- SP-STATICS-REVIEW:\1:END -->\n?', re.S)
SOL = '<ol class="crs-prac">'
LRI, PDI = '\u2066', '\u2069'

def load(name):
    spec = importlib.util.spec_from_file_location(name, HERE / "i18n" / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

def jread(name):
    return json.loads((HERE / name).read_text(encoding="utf-8"))

def git_show(spec):
    return subprocess.run(["git", "show", spec], cwd=ROOT, check=True, capture_output=True, text=True).stdout

def text(s):
    return unescape(re.sub(r"<[^>]+>", "", s))

def mark(label, content):
    return f'<!-- SP-STATICS-REVIEW:{label}:START -->{content}<!-- SP-STATICS-REVIEW:{label}:END -->'

def page_ltr(s):
    """[[...]] -> <bdi dir="ltr">...</bdi>, with the plain text HTML-escaped."""
    parts = re.split(r'\[\[(.*?)\]\]', s)
    out = []
    for k, p in enumerate(parts):
        out.append(f'<bdi dir="ltr">{escape(p, quote=False)}</bdi>' if k % 2 else escape(p, quote=False))
    return ''.join(out)

def bank_ltr(s):
    """[[...]] -> Unicode isolates, as in the existing ar/he banks."""
    assert '[[' not in re.sub(r'\[\[(.*?)\]\]', '', s), s
    return re.sub(r'\[\[(.*?)\]\]', lambda m: LRI + m.group(1) + PDI, s)

UI = {
 'ar': dict(watch='محاضرات مصاحبة بالفيديو',
            watch_p='هذه المحاضرات المجانية موجودة على مواقع ناشريها. اتبع رقم المصدر إلى قائمة المصادر حيث يوجد الرابط. لا يلزم حساب في Saving Planets.',
            video='فيديو', more='مسائل إضافية: جرّب بنفسك', tryit='جرّب بنفسك', hint='اعرض تلميحًا',
            sol='اعرض الحل الكامل', glossary='مسرد مراجعة الوحدة',
            srcnote='مرتبط على موقع الناشر؛ تسري شروط الطرف الثالث.',
            src_aria='المصدر {n}', back_aria='العودة إلى موضع الاستشهاد بالمصدر {n}',
            lead=('تشير الأرقام في النص إلى المصادر أدناه بحسب ترتيب ظهورها الأول.',
                  'تشير الأرقام في النص إلى المصادر المرقّمة أدناه.'),
            u9={7: 'لتحديد أكبر طلب على الانحناء، قارن <bdi dir="ltr">|M|</bdi> عند حدود البحر، وحيث تتغير إشارة القص، وعلى جانبَي أي قفزة في العزم.',
                12: 'ارسم المخططات بالاختصارات: ميل V يساوي <bdi dir="ltr">−w</bdi>، وميل M يساوي V، والحمل المركّز يجعل V يقفز، وتقع قيمة عظمى محلية ملساء لـM حيث يتغير V من موجب إلى سالب.',
                13: 'تحقّق: V وM صفر عند طرف حر غير محمَّل. وعند ركيزة مفصلية أو أسطوانية في طرف بحر بسيط يكون M صفرًا إذا لم تُطبَّق مزدوجة طرفية؛ ولا يلزم أن يكون V صفرًا. وبين المزدوجات المركّزة، تساوي المساحة ذات الإشارة تحت مخطط V التغيّر في M.'}),
 'he': dict(watch='הרצאות וידאו נלוות',
            watch_p='ההרצאות החינמיות האלה נמצאות באתרי המוציאים לאור שלהן. עקבו אחרי מספר המקור אל רשימת המקורות, ושם נמצא הקישור. אין צורך בחשבון Saving Planets.',
            video='סרטון', more='עוד תרגילים: נסו בעצמכם', tryit='נסו בעצמכם', hint='הצג רמז',
            sol='הצג את הפתרון המלא', glossary='מילון מונחים לחזרה על היחידה',
            srcnote='מקושר באתר המוציא לאור; חלים תנאי צד שלישי.',
            src_aria='מקור {n}', back_aria='חזרה למקום שבו מצוטט מקור {n}',
            lead=('המספרים בטקסט מפנים למקורות שלהלן, לפי סדר הופעתם הראשונה.',
                  'המספרים בטקסט מפנים למקורות הממוספרים שלהלן.'),
            u9={7: 'כדי למצוא את דרישת הכפיפה הגדולה ביותר, משווים את <bdi dir="ltr">|M|</bdi> בגבולות המפתח, במקומות שבהם הגזירה מחליפה סימן, ומשני צידי כל קפיצת מומנט.',
                12: 'שרטטו את הדיאגרמות בקיצורי הדרך: השיפוע של V הוא <bdi dir="ltr">−w</bdi>, השיפוע של M הוא V, עומס נקודתי גורם ל-V לקפוץ, ומקסימום מקומי חלק של M מתקבל היכן ש-V משתנה מחיובי לשלילי.',
                13: 'בדקו: V ו-M הם אפס בקצה חופשי לא מועמס. בפין או בגלגלת בקצה של מפתח פשוט, M הוא אפס אם לא מופעל זוג קצה; V אינו חייב להיות אפס. בין זוגות כוחות מרוכזים, השטח המסומן מתחת לדיאגרמת V שווה לשינוי ב-M.'}),
}

def h3_positions(seg):
    return [m.start() for m in re.finditer(r'<h3', seg)]

def unit_slices(s):
    units = list(HEAD.finditer(s))
    assert [m.group(1) for m in units] == [str(n) for n in range(1, 11)]
    out = []
    for i, m in enumerate(units):
        stop = units[i + 1].start() if i + 1 < 10 else s.index('id="sources"')
        close = s.index('</section></details>', m.start(), stop)
        out.append((m.start(), close))
    return out

def english_anchor_ordinals():
    """For each unit, which <h3> (by ordinal) the English build put the lecture and practice blocks before."""
    en = git_show(EN_PAGE_BEFORE)
    res = {}
    for n, (a, b) in enumerate(unit_slices(en), 1):
        left = en[a:b]
        hs = h3_positions(left)
        prac = left.rfind("<h3", 0, left.index(SOL))
        lead = re.search(r'<h3>Problem-solving roadmap</h3>|<h3>How to solve it</h3>|<h3>Roadmap</h3>', left) \
            or re.search(r'<h3>[^<]+</h3><p>[^<]+</p><ol class="crs-how">', left)
        res[n] = (hs.index(lead.start()), hs.index(prac), len(hs), left.count('class="crs-cap-n"'))
    return res

def practice_block(lang, n, data):
    ui = UI[lang]
    tries = []
    for j, (prompt, hint, answer) in enumerate(data['tryits'], 2):
        tries.append(
            f'<div id="u{n}-try{j}" class="crs-card crs-worked crs-tryit">'
            f'<p class="crs-q"><strong>{ui["tryit"]} <bdi dir="ltr">{n}.{j}</bdi>.</strong> {page_ltr(prompt)}</p>'
            f'<details><summary class="btn">{ui["hint"]}</summary><p>{page_ltr(hint)}</p></details>'
            f'<details><summary class="btn">{ui["sol"]}</summary><p class="crs-ans">{page_ltr(answer)}</p></details></div>')
    rows = ''.join(f'<div class="crs-gl-row"><dt>{page_ltr(t)}</dt><dd>{page_ltr(d)}</dd></div>' for t, d in data['glossary'])
    return mark('PRACTICE', f'<h3>{ui["more"]}</h3>' + ''.join(tries)
                + f'<h3 id="u{n}-refresher-glossary">{ui["glossary"]}</h3><dl class="crs-gl">{rows}</dl>')

def build_page(lang, prac, videos, anchors):
    ui = UI[lang]
    path = ROOT / lang / 'Statics.html'
    s = BLOCK.sub('', path.read_text(encoding='utf-8'))
    next_src = 1 + max(map(int, re.findall(r'id="src-(\d+)"', s)))
    assert next_src == 55, next_src
    srcrows, pieces, pos = [], [], 0
    for n, (a, b) in enumerate(unit_slices(s), 1):
        left = s[a:b]
        lead_k, prac_k, n_h3, caps = anchors[n]
        hs = h3_positions(left)
        assert len(hs) == n_h3 and left.count('class="crs-cap-n"') == caps, (lang, n, len(hs), n_h3)
        assert SOL in left[hs[prac_k]:], (lang, n)
        lines = []
        for j, (title, publisher, url) in enumerate(videos[str(n)], caps + 1):
            sid = next_src + len(srcrows)
            t, p, u = map(escape, (title, publisher, url))
            lines.append(f'<li><strong>{ui["video"]} <bdi dir="ltr">{n}.{j}</bdi>.</strong> '
                         f'<bdi lang="en" dir="ltr">{t}</bdi> (<bdi lang="en" dir="ltr">{p}</bdi>)'
                         f'<sup class="crs-cite"><a href="#src-{sid}" id="ref-{sid}" role="doc-noteref" '
                         f'aria-label="{ui["src_aria"].format(n=sid)}">{sid}</a></sup></li>')
            srcrows.append(
                f'<li id="src-{sid}" class="crs-srcitem"><span class="crs-bib"><bdi lang="en" dir="ltr">'
                f'{p}. (n.d.). <i>{t}</i> [Video]. <a href="{u}" rel="noopener">{u}</a></bdi></span> '
                f'<span class="crs-srcnote">{ui["srcnote"]} <span class="crs-backs"><a class="crs-back" href="#ref-{sid}" '
                f'role="doc-backlink" aria-label="{ui["back_aria"].format(n=sid)}"><span aria-hidden="true">↩</span></a></span></span></li>\n')
        lect = mark('LECTURES', f'<h3>{ui["watch"]}</h3><p>{ui["watch_p"]}</p><ul class="crs-how">' + ''.join(lines) + '</ul>')
        if n == 9:  # three wording fixes, located by list-item position (same structure as the English page)
            li = list(re.finditer(r'<li>(.*?)</li>', left, re.S))
            for k in sorted(ui['u9'], reverse=True):
                m = li[k]
                assert '<li>' not in m.group(1) and (m.group(1) == ui['u9'][k] or 'V' in m.group(1)), (lang, k, m.group(1)[:80])
                left = left[:m.start(1)] + ui['u9'][k] + left[m.end(1):]
            hs = h3_positions(left)
        # insert the later anchor first so the earlier offset stays valid
        assert hs[lead_k] < hs[prac_k]
        left = left[:hs[prac_k]] + practice_block(lang, n, prac[str(n)]) + left[hs[prac_k]:]
        left = left[:hs[lead_k]] + lect + left[hs[lead_k]:]
        assert left.count('class="crs-card crs-worked crs-tryit"') == 4, (lang, n)
        pieces.append(s[pos:a] + left)
        pos = b
    out = ''.join(pieces) + s[pos:]
    # companion-video sources after the last existing source
    m = re.search(r'<li id="src-54" class="crs-srcitem">.*?</li>\n?', out, re.S)
    out = out[:m.end()] + mark('SOURCES', '\n' + ''.join(srcrows)) + out[m.end():]
    old, new = ui['lead']
    assert out.count(old) + out.count(new) == 1, lang
    out = out.replace(old, new)
    # visitor feedback form, same assets and versions as en/fr/es/it Statics
    if 'data-sp-feedback="course"' not in out:
        out = out.replace('data-glass-tint="space">', 'data-glass-tint="space" data-sp-feedback="course">', 1)
    if 'assets/sp-feedback.css' not in out:
        out = out.replace('</head>', '<!-- SPFB:START --><link rel="stylesheet" href="../assets/sp-feedback.css?v=20261219b"><!-- SPFB:END --></head>', 1)
    if 'assets/sp-feedback.js' not in out:
        i = out.rindex('</body>')
        out = out[:i] + '<!-- SPFB-JS:START --><script src="../assets/sp-feedback.js?v=20261219b" defer></script><!-- SPFB-JS:END -->' + out[i:]
    assert out.count('data-sp-feedback="course"') == 1
    # chrome as on ar/he Calculus I: site.js version, and the site-wide Arabic footer newsletter label
    out = out.replace('site.js?v=20261215a', 'site.js?v=20261215b')
    if lang == 'ar':
        out = out.replace('للبالغين: احصلوا على النشرة الأسبوعية', 'للبالغين: احصلوا على نشرة Saving Planets')
    assert not re.search(r'\[\[|\]\]', text(out))
    path.write_text(out, encoding='utf-8')
    return len(srcrows)

def build_banks(lang, li, Q, P, C):
    questions, precision, cards = jread('quiz.json'), jread('precision.json'), jread('cards.json')
    fronts = []
    for n in range(1, 11):
        old_en = json.loads(git_show(BANK_BEFORE.format(n=n, lang='en')))
        cur = json.loads(git_show(BANK_BEFORE.format(n=n, lang=lang)))
        new_en = json.loads((BANK / f'u{n}.en.json').read_text(encoding='utf-8'))
        assert len(cur['quiz']) == len(new_en['quiz']) == 20
        for idx, (q, oe, ne) in enumerate(zip(cur['quiz'], old_en['quiz'], new_en['quiz'])):
            fix = questions[str(n)].get(str(idx))
            if fix:
                tr = Q[str(n)][str(idx)]
                assert len(tr) == 6
                en_src = [fix[1], fix[2], fix[3], fix[4]]
                l_src = [bank_ltr(x) for x in tr[1:5]]
                q.update(type='mc', q=bank_ltr(tr[0]), why=bank_ltr(tr[5]))
            else:
                assert oe['type'] == 'mc' and q['type'] == 'mc' and oe['ok'] == q['ok'], (lang, n, idx)
                en_src, l_src = oe['opts'], q['opts']
                for field, (a, h) in P.get(str(n), {}).get(str(idx), {}).items():
                    q[field] = bank_ltr(a if lang == 'ar' else h)
            assert len(en_src) == len(l_src) == 4
            order = [en_src.index(x) for x in ne['opts']]
            assert sorted(order) == [0, 1, 2, 3], (lang, n, idx)
            q['opts'] = [l_src[k] for k in order]
            q['ok'] = ne['ok']
            key_en = fix[1] if fix else oe['opts'][oe['ok']]
            assert ne['opts'][ne['ok']] == key_en and q['opts'][q['ok']] == l_src[en_src.index(key_en)]
            q.pop('type', None); q['type'] = 'mc'
        assert Counter(q['ok'] for q in cur['quiz']) == Counter({i: 5 for i in range(4)})
        for idx, pair in C[str(n)].items():
            f, b = pair[li]
            cur['cards'][int(idx)] = {'f': bank_ltr(f), 'b': bank_ltr(b)}
        for c in cur['cards']:
            fronts.append(re.sub(r'[^\w]+', ' ', text(c['f']).lower()).strip())
        # same key order as the English bank items
        cur['quiz'] = [{k: q[k] for k in ne if k in q} | {k: v for k, v in q.items() if k not in ne}
                       for q, ne in zip(cur['quiz'], new_en['quiz'])]
        (BANK / f'u{n}.{lang}.json').write_text(json.dumps(cur, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    dup = [x for x, c in Counter(fronts).items() if c > 1]
    assert not dup and len(fronts) == 200, (lang, dup)

def main():
    prac = {'ar': {}, 'he': {}}
    for name in ('practice_1_5_rtl', 'practice_6_10_rtl'):
        mod = load(name)
        prac['ar'].update(mod.AR); prac['he'].update(mod.HE)
    eng = jread('practice_1_5.json') | jread('practice_6_10.json')
    for lang in ('ar', 'he'):
        for n, d in eng.items():
            t = prac[lang][n]
            assert len(t['tryits']) == len(d['tryits']) == 3 and len(t['glossary']) == len(d['glossary']), (lang, n)
    videos = jread('lectures.json')
    anchors = english_anchor_ordinals()
    P, C = load('precision_rtl').P, load('cards_rtl').C
    for li, lang in enumerate(('ar', 'he')):
        k = build_page(lang, prac[lang], videos, anchors)
        build_banks(lang, li, load(f'quiz_{lang}').Q, P, C)
        print(f'{lang}: 10 units · 30 new Try-its · {k} companion video links · 200 questions · 200 cards')

if __name__ == '__main__':
    main()
