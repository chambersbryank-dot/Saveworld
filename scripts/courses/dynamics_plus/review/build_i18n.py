#!/usr/bin/env python3
"""Bring fr, es, ar, it and he Dynamics.html (and their banks) up to the English review build of #814.

Dec 22 2026 (Claude). The English additions come from build.py and its JSON files in this folder; the translations are the
tables in i18n/ (tr_quiz, tr_cards, tr_practice, tr_glossary; keyed by the English, the same machinery as tr_u1 ... tr_u10).
Per unit: the companion-lecture list, three more Try-its with a refresher glossary, the lecture sources (69-78), the three
roadmap / misconception wording fixes (Units 6, 8 and 10) and the reworked quiz and flashcard banks, with the same answer
positions as English. Lectures are named in the text and linked only from the Sources list, reached by the superscript number
(owner's rule on off-site links; Dec 20 2026 decision on #814).

Called by scripts/dynamics-language-finish.py right after `tplus.py dynamics`; needs the pages and banks that tplus.py just wrote.
"""
from collections import Counter
from html import escape, unescape
import importlib
import json
from pathlib import Path
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path[:0] = [str(ROOT / 'scripts'), str(ROOT / 'scripts' / 'courses')]
import tplus  # noqa: E402
from dynamics_plus.common import LANGS, num, table, wordless  # noqa: E402

BANK = ROOT / 'assets/courses/dynamics'
BANK_BEFORE = 'a594dea323^:assets/courses/dynamics/u{n}.en.json'   # English banks before the review build
HEAD = re.compile(r'<section class="crs-unit" id="u([1-9]|10)"')
SOL = '<ol class="crs-prac">'
RTL = ('ar', 'he')

UI = {
 'fr': dict(watch='Cours vidéo complémentaires',
            watch_p='Ces cours vidéo gratuits se trouvent sur le site de leur éditeur. Suivez le numéro de source jusqu’à la liste des sources, où se trouve le lien. Aucun compte Saving Planets n’est nécessaire.',
            video='Vidéo', more='D’autres exercices à résoudre', tryit='À vous', glossary='Glossaire de révision de l’unité',
            srcnote='Lien vers le site de l’éditeur ; les conditions du tiers s’appliquent.', src='Source {n}', back='Retour à l’endroit où la source {n} est citée',
            nd='n.d.', vid='[Vidéo]',
            lead=('renvoient aux sources ci-dessous, dans l’ordre de leur première apparition.', 'renvoient aux sources numérotées ci-dessous.')),
 'es': dict(watch='Clases complementarias en vídeo',
            watch_p='Estas clases gratuitas están en el sitio de su editor. Sigue el número de fuente hasta la lista de fuentes, donde está el enlace. No necesitas una cuenta de Saving Planets.',
            video='Vídeo', more='Más ejercicios para resolver', tryit='Tu turno', glossary='Glosario de repaso de la unidad',
            srcnote='Enlace al sitio del editor; se aplican las condiciones de terceros.', src='Fuente {n}', back='Volver a donde se cita la fuente {n}',
            nd='s. f.', vid='[Vídeo]',
            lead=('remiten a las fuentes de abajo, en el orden en que aparecen por primera vez.', 'remiten a las fuentes numeradas de abajo.')),
 'ar': dict(watch='محاضرات مصاحبة بالفيديو',
            watch_p='هذه المحاضرات المجانية موجودة على مواقع ناشريها. اتبع رقم المصدر إلى قائمة المصادر حيث يوجد الرابط. لا يلزم حساب في Saving Planets.',
            video='فيديو', more='مسائل إضافية: جرّب بنفسك', tryit='جرّب بنفسك', glossary='مسرد مراجعة الوحدة',
            srcnote='مرتبط على موقع الناشر؛ تسري شروط الطرف الثالث.', src='المصدر {n}', back='العودة إلى موضع الاستشهاد بالمصدر {n}',
            nd='n.d.', vid='[Video]',
            lead=('تشير الأرقام في النص إلى المصادر أدناه بحسب ترتيب ظهورها الأول.', 'تشير الأرقام في النص إلى المصادر المرقّمة أدناه.')),
 'it': dict(watch='Videolezioni integrative',
            watch_p='Queste videolezioni gratuite si trovano sul sito del loro editore. Segui il numero della fonte fino all’elenco delle fonti, dove c’è il collegamento. Non occorre un account Saving Planets.',
            video='Video', more='Altri esercizi da svolgere', tryit='Prova tu', glossary='Glossario di ripasso dell’unità',
            srcnote='Collegamento al sito dell’editore; si applicano le condizioni del fornitore.', src='Fonte {n}', back='Torna al punto in cui è citata la fonte {n}',
            nd='n.d.', vid='[Video]',
            lead=('rimandano alle fonti qui sotto, nell’ordine della prima comparsa.', 'rimandano alle fonti numerate qui sotto.')),
 'he': dict(watch='הרצאות וידאו נלוות',
            watch_p='ההרצאות החינמיות האלה נמצאות באתרי המוציאים לאור שלהן. עקבו אחרי מספר המקור אל רשימת המקורות, ושם נמצא הקישור. אין צורך בחשבון Saving Planets.',
            video='סרטון', more='עוד תרגילים: נסו בעצמכם', tryit='נסו בעצמכם', glossary='מילון מונחים לחזרה על היחידה',
            srcnote='מקושר באתר המוציא לאור; חלים תנאי צד שלישי.', src='מקור {n}', back='חזרה למקום שבו מצוטט מקור {n}',
            nd='n.d.', vid='[Video]',
            lead=('המספרים בטקסט מפנים למקורות שלהלן, לפי סדר הופעתם הראשונה.', 'המספרים בטקסט מפנים למקורות הממוספרים שלהלן.')),
}
# the three wording fixes of build.py: unit -> start of the list item to replace (from tr_uN / the base page) and its new text
FIX = {
 6: dict(fr=('Vérifiez : le rapport de masse', 'Vérifiez : le rapport de masse m₀/m_f doit être supérieur à 1, et la vitesse du centre de masse d’un ensemble fixe de points matériels est constante si la force extérieure résultante est nulle.'),
         es=('Comprueba: la razón de masas', 'Comprueba: la razón de masas m₀/m_f debe ser mayor que 1, y la velocidad del centro de masa de un conjunto fijo de partículas es constante si la fuerza externa neta es cero.'),
         ar=('تحقّق: يجب أن تكون نسبة الكتلة', 'تحقّق: يجب أن تكون نسبة الكتلة m₀/m_f أكبر من 1، وتكون سرعة مركز كتلة مجموعة ثابتة من الجسيمات ثابتة إذا كانت القوة الخارجية المحصلة صفرًا.'),
         it=('Controlla: il rapporto di massa', 'Controlla: il rapporto di massa m₀/m_f deve essere maggiore di 1, e la velocità del centro di massa di un insieme fisso di punti materiali è costante se la forza esterna risultante è nulla.'),
         he=('בדקו: יחס המסות', 'בדקו: יחס המסות m₀/m_f חייב להיות גדול מ־1, ומהירות מרכז המסה של אוסף קבוע של חלקיקים קבועה אם הכוח החיצוני השקול הוא אפס.')),
 8: dict(fr=('Ajoutez la cinématique', 'Ajoutez la cinématique : a_G = αR pour un roulement sans glissement ; pour un corps articulé en O, la composante tangentielle de l’accélération du centre de masse est αr_G et la composante normale vers O est ω²r_G.'),
         es=('Añade la cinemática', 'Añade la cinemática: a_G = αR para rodadura sin deslizamiento; para un cuerpo articulado en O, la componente tangencial de la aceleración del centro de masa es αr_G y la componente normal hacia O es ω²r_G.'),
         ar=('أضف الحركيات', 'أضف الحركيات: a_G = αR للتدحرج دون انزلاق؛ ولجسم مفصلي عند O تكون المركّبة المماسية لتسارع مركز الكتلة αr_G والمركّبة العمودية نحو O هي ω²r_G.'),
         it=('Aggiungi la cinematica', 'Aggiungi la cinematica: a_G = αR per rotolamento senza strisciamento; per un corpo incernierato in O, la componente tangenziale dell’accelerazione del centro di massa è αr_G e la componente normale verso O è ω²r_G.'),
         he=('הוסיפו את הקינמטיקה', 'הוסיפו את הקינמטיקה: a_G = αR לגלגול בלי החלקה; בגוף שמחובר בפרק ב־O, הרכיב המשיקי של תאוצת מרכז המסה הוא αr_G והרכיב הנורמלי לכיוון O הוא ω²r_G.')),
 10: dict(fr=('À la résonance (r = 1)', 'À r = 1, l’amplification vaut 1/(2ζ). Pour 0 < ζ < 1/√2, le pic de l’amplitude du déplacement se trouve à r = √(1 − 2ζ²), légèrement en dessous de 1 quand l’amortissement est faible.'),
          es=('En resonancia (r = 1)', 'En r = 1 la amplificación es 1/(2ζ). Para 0 < ζ < 1/√2, el pico de la amplitud del desplazamiento está en r = √(1 − 2ζ²), un poco por debajo de 1 cuando el amortiguamiento es débil.'),
          ar=('عند الرنين', 'عند r = 1 يكون التضخيم 1/(2ζ). وعندما 0 < ζ < 1/√2 تقع قمة سعة الإزاحة عند r = √(1 − 2ζ²)، أي أقل قليلًا من 1 عندما يكون التخميد خفيفًا.'),
          it=('In risonanza (r = 1)', 'A r = 1 l’amplificazione è 1/(2ζ). Per 0 < ζ < 1/√2 il picco dell’ampiezza dello spostamento si trova a r = √(1 − 2ζ²), poco sotto 1 quando lo smorzamento è debole.'),
          he=('בתהודה', 'ב־r = 1 ההגברה היא 1/(2ζ). כאשר 0 < ζ < 1/√2, שיא משרעת ההעתק נמצא ב־r = √(1 − 2ζ²), מעט מתחת ל־1 כשהריסון חלש.')),
}


def jread(name):
    return json.loads((HERE / name).read_text(encoding='utf-8'))


def strip(s):
    return unescape(re.sub(r'<[^>]+>', '', s)).replace('\u00a0', ' ')


def load_tables():
    t = dict(table())
    for name in ('tr_quiz', 'tr_cards', 'tr_practice', 'tr_glossary'):
        for en, rest in importlib.import_module(f'dynamics_plus.review.i18n.{name}').TR.items():
            assert len(rest) == 5 and all(rest), en
            t[en] = rest
    return t


TT = load_tables()


def tr(en, lang):
    if en in TT:
        s = TT[en][LANGS.index(lang) - 1]
    else:
        assert wordless(en), f'not translated: {en}'
        s = en
    s = num(s, lang)
    return re.sub(r' (?=[:;?!»])', '\u00a0', s) if lang == 'fr' else s


def bank_text(en, lang):
    return tplus.sub_text(tplus.iso(tr(en, lang).replace('\u00a0:', ' :').replace('\u00a0;', ' ;').replace('\u00a0?', ' ?') if lang == 'fr' else tr(en, lang), lang))


def page_text(s, lang):
    """HTML for one plain string: escaped, subscripts, left-to-right runs isolated on ar and he"""
    h = f'<i>{escape(s, quote=False)}</i>'
    if lang in RTL:
        h = tplus.bidi_html(h)
    return re.sub(r'>([^<]+)<', lambda m: '>' + tplus.sub_text(m.group(1)) + '<', h)[3:-4].replace('\u00a0', '&nbsp;')


def mark(label, content):
    return f'<!-- SP-DYNAMICS-REVIEW:{label}:START -->{content}<!-- SP-DYNAMICS-REVIEW:{label}:END -->'


def practice(lang, n, data):
    ui, L = UI[lang], tplus.LAB
    p = lambda x: page_text(tr(x, lang), lang)  # noqa: E731
    out = []
    for j, (prompt, hint, answer) in enumerate(data['tryits'], 2):
        out.append(f'<div id="u{n}-try{j}" class="crs-card crs-worked crs-tryit">'
                   f'<p class="crs-q"><strong>{ui["tryit"]} <bdi dir="ltr">{n}.{j}</bdi>.</strong> {p(prompt)}</p>'
                   f'<details><summary class="btn">{L["hint"][lang]}</summary><p>{p(hint)}</p></details>'
                   f'<details><summary class="btn">{L["full"][lang]}</summary><p class="crs-ans">{p(answer)}</p></details></div>')
    rows = ''.join(f'<div class="crs-gl-row"><dt>{p(a)}</dt><dd>{p(b)}</dd></div>' for a, b in data['glossary'])
    return mark('PRACTICE', f'<h3>{ui["more"]}</h3>' + ''.join(out)
                + f'<h3 id="u{n}-refresher-glossary">{ui["glossary"]}</h3><dl class="crs-gl">{rows}</dl>')


def build_page(lang, course, videos):
    ui = UI[lang]
    path = ROOT / lang / 'Dynamics.html'
    s = path.read_text(encoding='utf-8')
    assert 'SP-DYNAMICS-REVIEW' not in s, 'run tplus.py dynamics first'
    units = list(HEAD.finditer(s))
    assert [m.group(1) for m in units] == [str(n) for n in range(1, 11)]
    last = max(map(int, re.findall(r'id="src-(\d+)"', s)))
    assert last == 68, last
    srcrows, pieces, pos = [], [], 0
    for i, m in enumerate(units):
        n = i + 1
        stop = units[i + 1].start() if i < 9 else s.index('id="sources"')
        close = s.index('</section></details>', m.start(), stop)
        left = s[m.start():close]
        if n in FIX:
            start, new = FIX[n][lang]
            hits = [x for x in re.finditer(r'<li>(.*?)</li>', left, re.S) if strip(x.group(1)).startswith(start)]
            assert len(hits) == 1, (lang, n, len(hits))
            new = re.sub(r' (?=[:;?!»])', '\u00a0', new) if lang == 'fr' else new
            left = left[:hits[0].start(1)] + page_text(new, lang) + left[hits[0].end(1):]
        lines = []
        for j, (title, publisher, url) in enumerate(videos[str(n)], left.count('class="crs-cap-n"') + 1):
            sid = last + 1 + len(srcrows)
            t, p, u = map(escape, (title, publisher, url))
            lines.append(f'<li><strong>{ui["video"]} <bdi dir="ltr">{n}.{j}</bdi>.</strong> <bdi lang="en" dir="ltr">{t}</bdi> (<bdi lang="en" dir="ltr">{p}</bdi>)'
                         f'<sup class="crs-cite"><a href="#src-{sid}" id="ref-{sid}" role="doc-noteref" aria-label="{ui["src"].format(n=sid)}">{sid}</a></sup></li>')
            srcrows.append(f'<li id="src-{sid}" class="crs-srcitem"><span class="crs-bib"><bdi lang="en" dir="ltr">{p}. ({ui["nd"]}). <i>{t}</i> {ui["vid"]}. '
                           f'<a href="{u}" rel="noopener">{u}</a></bdi></span> <span class="crs-srcnote">{ui["srcnote"].replace(" ;", "&nbsp;;")} '
                           f'<span class="crs-backs"><a class="crs-back" href="#ref-{sid}" role="doc-backlink" aria-label="{ui["back"].format(n=sid)}">'
                           f'<span aria-hidden="true">↩</span></a></span></span></li>\n')
        k = left.rfind('<h3', 0, left.index(SOL))
        left = left[:k] + practice(lang, n, course[str(n)]) + left[k:]
        k = left.rfind('<h3', 0, left.index('<ol class="crs-how">'))
        left = left[:k] + mark('LECTURES', f'<h3>{ui["watch"]}</h3><p>{ui["watch_p"]}</p><ul class="crs-how">' + ''.join(lines) + '</ul>') + left[k:]
        assert left.count('class="crs-card crs-worked crs-tryit"') == 4, (lang, n)
        pieces.append(s[pos:m.start()] + left)
        pos = close
    out = ''.join(pieces) + s[pos:]
    m = re.search(r'<li id="src-68" class="crs-srcitem">.*?</li>\n?', out, re.S)
    out = out[:m.end()] + mark('SOURCES', '\n' + ''.join(srcrows)) + out[m.end():]
    old, new = ui['lead']
    assert out.count(old) == 1, lang
    path.write_text(out.replace(old, new), encoding='utf-8')
    return len(srcrows)


def build_banks(lang):
    questions, precision, cards = jread('quiz.json'), jread('precision.json'), jread('cards.json')
    fronts = []
    for n in range(1, 11):
        old = json.loads(subprocess.run(['git', 'show', BANK_BEFORE.format(n=n)], cwd=ROOT, check=True, capture_output=True, text=True).stdout)
        new = json.loads((BANK / f'u{n}.en.json').read_text(encoding='utf-8'))
        cur = json.loads((BANK / f'u{n}.{lang}.json').read_text(encoding='utf-8'))
        assert len(cur['quiz']) == len(old['quiz']) == len(new['quiz']) == 20
        quiz = []
        for idx, (q, oe, ne) in enumerate(zip(cur['quiz'], old['quiz'], new['quiz'])):
            fix = questions[str(n)].get(str(idx))
            if fix:
                stem, *en_opts, why = fix
                opts = [bank_text(x, lang) for x in en_opts]
                q.update(type='mc', q=bank_text(stem, lang), why=bank_text(why, lang))
            else:
                assert oe['type'] == q['type'] == 'mc' and oe['ok'] == q['ok'], (lang, n, idx)
                en_opts, opts = oe['opts'], q['opts']
                for field, en in precision.get(str(n), {}).get(str(idx), {}).items():
                    q[field] = bank_text(en, lang)
            order = [en_opts.index(x) for x in ne['opts']]
            assert sorted(order) == [0, 1, 2, 3], (lang, n, idx)
            q['opts'], q['ok'] = [opts[k] for k in order], ne['ok']
            assert len({strip(x) for x in q['opts']}) == 4, (lang, n, idx, q['opts'])
            quiz.append({k: q[k] for k in ne if k in q} | {k: v for k, v in q.items() if k not in ne})
        assert Counter(q['ok'] for q in quiz) == Counter({i: 5 for i in range(4)})
        cur['quiz'] = quiz
        for idx, (f, b) in cards[str(n)].items():
            cur['cards'][int(idx)] = {'f': bank_text(f, lang), 'b': bank_text(b, lang)}
        fronts += [(n, re.sub(r'[^\w]+', ' ', strip(c['f']).lower()).strip()) for c in cur['cards']]
        (BANK / f'u{n}.{lang}.json').write_text(json.dumps(cur, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    seen = Counter(f for _, f in fronts)
    dup = [x for x in fronts if seen[x[1]] > 1]
    assert not dup and len(fronts) == 200, (lang, dup)


def main():
    course = jread('practice_1_5.json') | jread('practice_6_10.json')
    videos = jread('lectures.json')
    for lang in LANGS[1:]:
        k = build_page(lang, course, videos)
        build_banks(lang)
        print(f'{lang}: 10 units, 30 new Try-its, {k} companion lectures, 200 questions, 200 cards')


if __name__ == '__main__':
    main()
