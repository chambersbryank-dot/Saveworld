#!/usr/bin/env python3
"""The two Capstone workbooks in fr, es, ar, it, he, from the finished English files. Run after workbooks.py.

Text comes from i18n/workbook.txt and the page tables. Words inside formulas, lists and colour rules are translated together, so the
checks still find them. Numbers and arithmetic are never touched: at the end every number is compared with the English workbook."""
import re
import subprocess
import sys
import tempfile
from math import ceil
from pathlib import Path

from openpyxl import load_workbook
from openpyxl.formatting.formatting import ConditionalFormattingList
from openpyxl.styles import Alignment

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
OUT = ROOT / 'assets/courses/capstone'
sys.argv = ['x', 'sustain', '--missing']
sys.path[:0] = [str(ROOT / 'scripts/courses'), str(ROOT / 'scripts')]
import tplus_i18n as T  # noqa: E402

I18N = HERE / 'i18n'
TAB = {**T.read(I18N / 'bank.txt'), **T.read(I18N / 'fixed.txt'), **T.read(I18N / 'page.txt'), **T.read(I18N / 'workbook.txt')}
LANGS, RTL = T.LANGS, T.RTL
five = lambda s: dict(zip(LANGS, s.split('|')))  # noqa: E731
# sheet names as the course page writes them
SHEETS = {k: five(v) for k, v in {
    'Start here': 'Commencer ici|Empieza aquí|ابدأ هنا|Inizia qui|התחילו כאן', 'Mission': 'Mission|Misión|المهمة|Missione|משימה', 'Requirements': 'Exigences|Requisitos|المتطلبات|Requisiti|דרישות',
    'First numbers': 'Premiers chiffres|Primeros números|الأرقام الأولى|Primi numeri|מספרים ראשונים', 'Mass budget': 'Bilan de masse|Presupuesto de masa|ميزانية الكتلة|Bilancio di massa|תקציב מסה',
    'Concepts': 'Concepts|Conceptos|المفاهيم|Concetti|קונספטים', 'Sizing': 'Dimensionnement|Dimensionamiento|تحديد الأبعاد|Dimensionamento|קביעת ממדים', 'Performance': 'Performances|Prestaciones|الأداء|Prestazioni|ביצועים',
    'Energy and data': 'Énergie et données|Energía y datos|الطاقة والبيانات|Energia e dati|אנרגיה ונתונים', 'Structure and heat': 'Structure et chaleur|Estructura y calor|الهيكل والحرارة|Struttura e calore|מבנה וחום',
    'Margins': 'Marges|Márgenes|الهوامش|Margini|מרווחים', 'Safety': 'Sécurité|Seguridad|السلامة|Sicurezza|בטיחות', 'Plan': 'Plan|Plan|الخطة|Piano|תוכנית', 'Tests': 'Essais|Ensayos|الاختبارات|Prove|ניסויים',
    'Proof': 'Preuves|Pruebas|الإثبات|Dimostrazioni|הוכחות', 'Final': 'Final|Final|النهائي|Finale|סופי', 'Checklist': 'Liste de contrôle|Lista de control|قائمة التحقق|Lista di controllo|רשימת בדיקה',
    'Learning log': 'Journal d’apprentissage|Diario de aprendizaje|سجل التعلم|Diario di apprendimento|יומן למידה'}.items()}
# words that a formula, a list or a colour rule looks for, or shows
WORDS = {k: five(v) for k, v in {
    'yes': 'oui|sí|نعم|sì|כן', 'missing': 'manque|falta|ناقص|manca|חסר', 'look again': 'à revoir|revisar|راجعه|da rivedere|לבדוק שוב', 'none': 'aucun|ninguna|لا شيء|nessuna|אין', 'never': 'jamais|nunca|أبدًا|mai|אף פעם',
    'The weights must add up to 100%': 'La somme des poids doit être 100%|Los pesos deben sumar 100%|يجب أن يكون مجموع الأوزان 100%|I pesi devono sommare a 100%|המשקלים חייבים להסתכם ב־100%',
    'Nearly tied: look for a new fact': 'Presque à égalité : cherchez un fait nouveau|Casi empate: busca un dato nuevo|شبه تعادل: ابحث عن حقيقة جديدة|Quasi pari: cerca un fatto nuovo|כמעט תיקו: חפשו עובדה חדשה',
    ': higher score': ' : meilleure note|: puntuación más alta|: الدرجة الأعلى|: punteggio più alto|: ציון גבוה יותר', 'does not close': 'ne se boucle pas|no cierra|لا يُغلق|non si chiude|לא נסגר',
    'proven': 'prouvé|demostrado|مثبت|dimostrato|הוכח', 'disproven': 'réfuté|refutado|منفي|smentito|הופרך', 'open': 'ouvert|abierto|مفتوح|aperto|פתוח', 'not met': 'non respecté|no se cumple|غير مستوفى|non soddisfatto|לא מתקיים',
    'acceptable': 'acceptable|aceptable|مقبول|accettabile|מספיק', 'excellent': 'excellent|excelente|ممتاز|eccellente|מצוין', 'not yet': 'pas encore|aún no|ليس بعد|non ancora|עדיין לא',
    'Test': 'Essai|Ensayo|اختبار|Prova|ניסוי', 'Analysis': 'Analyse|Análisis|تحليل|Analisi|אנליזה', 'Inspection': 'Inspection|Inspección|فحص|Ispezione|בחינה', 'Demonstration': 'Démonstration|Demostración|عرض عملي|Dimostrazione|הדגמה',
    'Margin': 'Marge|Margen|هامش|Margine|מרווח'}.items()}
SHALL = {'fr': ('doit', 'doivent'), 'es': ('debe',), 'ar': ('يجب',), 'it': ('deve', 'devono'), 'he': ('חייב',)}
VAGUE = {'fr': 'facile|simple|rapide|vite |robuste|suffisant|adéquat|convivial|léger|légère|approprié|flexible|maximiser|minimiser|etc.|et/ou|ne doit pas',
         'es': 'fácil|sencillo|rápido|rápida|robusto|suficiente|adecuado|cómodo|ligero|ligera|apropiado|flexible|maximizar|minimizar|etc.|y/o|no debe',
         'ar': 'سهل|بسهولة|سريع|بأسرع|متين|كافٍ|ملائم|سهل الاستخدام|خفيف|مناسب|مرن|أقصى قدر|أدنى قدر|إلخ|و/أو|يجب ألا',
         'it': 'facile|facilmente|veloce|rapido|robusto|sufficiente|adeguato|intuitivo|leggero|leggera|appropriato|flessibile|massimizzare|minimizzare|ecc.|e/o|non deve',
         'he': 'בקלות|קל לשימוש|מהיר |במהירות האפשרית|חסון|מספק|הולם|ידידותי|קל משקל|מתאים|גמיש|למקסם|למזער|וכו׳|ו/או|אסור'}
VAGUE = {k: v.split('|') for k, v in VAGUE.items()}
REF = re.compile(r"(?:'([^']+)'|\b([A-Z][a-z]+))!(?=\$?[A-Z])")
STR = re.compile(r'"([^"]*)"')
PIECE = re.compile(r'TEXT\(([^,()]+(?:/1000)?),"(0(?:\.0)?)"\)')
LEFT = set()
LRM = '\u200e'
UNIT = re.compile(r'(?<![\w.,"-])(?=\d[\d.,]*[ \u00a0](?:[A-Za-zµ]|°[A-Z]))|(?="&FIXED)|(?=\$k)')


def order(s):
    """in a right-to-left line, an invisible mark keeps 5.0 kg from turning into kg 5.0"""
    return UNIT.sub(LRM, s).replace('(A − E)/E', LRM + '(A − E)/E' + LRM)




def say(s, lang):
    if s in TAB:
        return T.tidy(TAB[s][lang], lang)
    if re.search(r'[A-Za-z]{3}', s) and not re.fullmatch(r'[A-Z]{1,2}-\d+(, [A-Z]-\d+)*', s):
        LEFT.add(s)
    return T.tidy(s, lang)


def word(s, lang):
    if s in WORDS:
        return T.tidy(WORDS[s][lang], lang)
    if re.search('[A-Za-z]{2}', s) and s != '*TBR*':
        LEFT.add('formula: ' + s)
    return s


def refs(f, lang):
    return REF.sub(lambda m: f"'{SHEETS[m[1] or m[2]][lang]}'!", f)


def sentence(f, shown, lang):
    """a requirement whose number comes from another sheet. FIXED follows the decimal sign of the reader's Excel; TEXT with "0.0" does not"""
    text = say(shown, lang)
    lits = [x for x in re.split(r'&?' + PIECE.pattern + r'&?', f[1:])]
    pieces, words = list(PIECE.finditer(f)), [x.strip('"') for x in lits[::3]]
    m = re.fullmatch('(.+?)'.join(map(re.escape, words)), shown)
    assert m, (f, shown)
    for p, value in zip(pieces, m.groups()):
        a = re.compile(r'(?<![\d.])' + re.escape(value) + r'(?![\d.])')
        assert len(a.findall(text)) == 1, (lang, value, text)
        text = a.sub(lambda _: f'"&FIXED({refs(p[1], lang)},{1 if "." in p[2] else 0},TRUE)&"', text)
    return f'="{text}"'.replace('&""', '').replace('""&', '')


def formula(f, shown, lang):
    if f.startswith('="') and 'TEXT(' in f:
        return sentence(f, shown, lang)
    f = refs(f, lang)
    m = re.search(r'ISNUMBER\(SEARCH\("shall",(\w+)\)\)', f)
    if m:
        tests = ','.join(f'ISNUMBER(SEARCH("{w}",{m[1]}))' for w in SHALL[lang])
        a, b = f.split(m[0])
        return a + (f'OR({tests})' if ',' in tests[:-1] and len(SHALL[lang]) > 1 else tests) + STR.sub(lambda x: f'"{word(x[1], lang)}"', b)
    m = re.search(r'\{"easy".*?\}', f)
    if m:
        a, b = f.split(m[0])
        return a + '{' + ';'.join(f'"{w}"' for w in VAGUE[lang]) + '}' + STR.sub(lambda x: f'"{word(x[1], lang)}"', b)
    return STR.sub(lambda x: f'"{word(x[1], lang)}"', f)


def make(p, lang):
    src = OUT / f'Capstone_Workbook_{p}.xlsx'
    wb, seen = load_workbook(src), load_workbook(src, data_only=True)
    for ws in wb:
        name = ws.title
        for r in ws.iter_rows():
            for c in r:
                v = c.value
                if not isinstance(v, str):
                    continue
                shown = seen[name][c.coordinate].value
                if v.startswith('='):
                    c.value = formula(v, shown, lang)
                    text = c.value if 'FIXED(' not in c.value else say(shown, lang)
                else:
                    status = (name in ('Proof', 'Tests') and v in ('open', 'proven', 'disproven')) or (name == 'Checklist' and c.column == 4 and v in WORDS) or (name == 'Requirements' and c.column == 5 and v in WORDS)
                    c.value = text = word(v, lang) if status else SHEETS[v][lang] if v in SHEETS and c.coordinate == 'A1' else say(v, lang)
                if lang in RTL:
                    if re.search('[\u0590-\u06ff]', text) and (not v.startswith('=') or 'FIXED(' in c.value):
                        c.value = order(c.value)
                    a = c.alignment
                    rtl = re.search('[\u0590-\u06ff]', text) or v.startswith('=') and isinstance(shown, str)
                    c.alignment = Alignment(wrap_text=a.wrap_text, vertical=a.vertical, horizontal='right' if rtl or not v.startswith('=') else a.horizontal, readingOrder=2 if rtl else 1)
        for d in ws.data_validations.dataValidation:
            d.formula1 = '"' + ','.join(word(x, lang) for x in d.formula1.strip('"').split(',')) + '"'
            assert len(d.formula1) < 256
        old, ws.conditional_formatting = ws.conditional_formatting, ConditionalFormattingList()
        for rng in old:
            for x in rng.rules:
                fs = []
                for f in x.formula:
                    if 'LEFT(' in f:
                        w = WORDS['Margin'][lang]
                        f = f.replace(',6)="Margin"', f',{len(w)})="{w}"')
                    else:
                        f = STR.sub(lambda m: f'"{word(m[1], lang)}"', f)
                    fs.append(f)
                x.formula = fs
                ws.conditional_formatting.add(str(rng.sqref), x)
        # rows tall enough for the translated text
        width = {k: d.width for k, d in ws.column_dimensions.items()}
        merged = {str(m).split(':')[0]: m for m in ws.merged_cells.ranges}
        for r in ws.iter_rows(min_row=2):
            lines = 1
            for c in r:
                t = c.value
                if isinstance(t, str) and t:
                    if t.startswith('='):
                        t = say(seen[name][c.coordinate].value, lang) if 'FIXED(' in t else ''
                    w = sum(width.get(chr(64 + i), 10) for i in range(merged[c.coordinate].min_col, merged[c.coordinate].max_col + 1)) if c.coordinate in merged else width.get(c.column_letter, 10)
                    lines = max(lines, ceil(len(t) / max(1, w * 0.86)), lines if ' ' in t else ceil(len(t) / max(1, w * 0.95)))
            if lines > 1:
                d = ws.row_dimensions[r[0].row]
                d.height = max(d.height or 0, 15.5 * lines + 4)
        if lang in RTL:
            ws.sheet_view.rightToLeft = True
    for ws in wb:
        ws.title = SHEETS[ws.title][lang]
        assert len(ws.title) <= 31
    wb.properties.title = say(wb.properties.title, lang)
    wb.properties.language = lang
    return wb, seen


def main():
    bad, n = [], 0
    for p in ('Drone', 'Satellite'):
        for lang in LANGS:
            file = f'Capstone_Workbook_{p}_{lang}.xlsx'
            wb, en = make(p, lang)
            if LEFT:
                continue
            with tempfile.TemporaryDirectory() as t:
                wb.save(f'{t}/{file}')
                subprocess.run(['soffice', '--headless', '--calc', '--convert-to', 'xlsx:Calc MS Excel 2007 XML', '--outdir', f'{t}/out', f'{t}/{file}'], check=True, capture_output=True)
                new = load_workbook(f'{t}/out/{file}', data_only=True)
                for a, b in zip(en.worksheets, new.worksheets, strict=True):
                    for r in a.iter_rows():
                        for x in r:
                            y = b[x.coordinate].value
                            y = y.replace(LRM, '') if isinstance(y, str) else y
                            n += 1
                            if isinstance(x.value, (int, float)):
                                ok = isinstance(y, (int, float)) and abs(x.value - y) <= 1e-9 * max(1, abs(x.value))
                            elif isinstance(x.value, str) and x.value.strip():
                                ok = isinstance(y, str) and not y.startswith(('#', 'Err:')) and y.replace('\u00a0', ' ') == (WORDS[x.value][lang] if x.value in WORDS and '=' in str(load[p][a.title][x.coordinate].value)[:1] else y.replace('\u00a0', ' '))
                                num = lambda s: sorted(re.findall(r'\d+(?:\.\d+)?', re.sub(r'(?<=\d)[,\u00a0](?=\d{3}(?!\d))', '', s)))  # noqa: E731
                                ok = ok and num(x.value) == num(y)
                            else:
                                ok = y in (None, '')
                            if not ok:
                                bad.append((file, a.title, x.coordinate, x.value, y))
                (OUT / file).write_bytes(Path(f'{t}/out/{file}').read_bytes())
            print(file, (OUT / file).stat().st_size)
    print('without a translation:', len(LEFT), *sorted(LEFT)[:80], sep='\n  ')
    print('cells compared:', n, 'different:', len(bad), *bad[:40], sep='\n  ')
    return 1 if bad or LEFT else 0


load = {p: load_workbook(OUT / f'Capstone_Workbook_{p}.xlsx') for p in ('Drone', 'Satellite')}
if __name__ == '__main__':
    sys.exit(main())
