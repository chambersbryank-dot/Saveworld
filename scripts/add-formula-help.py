#!/usr/bin/env python3
"""Add a course's Formula Help entries to Formula_Help.html in all six languages.

    python3 scripts/add-formula-help.py calc1

The entries come from scripts/course-shell-data.py (COURSES[cid]['formulas']). Each course page links
its few scattered equations to these entries. Safe to run twice: entries already on the page are skipped.
"""
import importlib.util
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LANGS = ['en', 'fr', 'es', 'ar', 'it', 'he']


def load(name, rel):
    spec = importlib.util.spec_from_file_location(name, ROOT / rel)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


FH = load('build_formula_help', 'scripts/build-formula-help.py')
D = load('course_shell_data', 'scripts/course-shell-data.py')
T = D.T
esc = FH.esc
UI = FH.UI

LEAD = T(
    'Beginner notes for the formulas in our courses. Each section gives the plain meaning, the symbols, one checked example from the course, and the source.',
    'Notes pour débutants sur les formules de nos cours. Chaque section donne le sens, les symboles, un exemple vérifié du cours et la source.',
    'Notas para principiantes sobre las fórmulas de nuestros cursos. Cada sección da el sentido, los símbolos, un ejemplo verificado del curso y la fuente.',
    'ملاحظات للمبتدئين عن الصيغ في مقرراتنا. كل قسم يعطي المعنى والرموز ومثالاً واحداً تم التحقق منه من المقرر والمصدر.',
    'Note per chi inizia sulle formule dei nostri corsi. Ogni sezione dà il senso, i simboli, un esempio verificato del corso e la fonte.',
    'הערות למתחילים על הנוסחאות בקורסים שלנו. כל סעיף נותן את המשמעות, את הסמלים, דוגמה אחת שנבדקה מהקורס, ואת המקור.')
CREDIT = T(
    'Every number below is a checked example from the course named in its section. Saving Planets does not grant credit for this page.',
    'Chaque nombre ci-dessous est un exemple vérifié du cours indiqué dans sa section. Saving Planets ne délivre pas de crédit pour cette page.',
    'Cada número de abajo es un ejemplo verificado del curso que indica su sección. Saving Planets no otorga créditos por esta página.',
    'كل رقم أدناه مثال تم التحقق منه من المقرر المذكور في قسمه. لا تمنح Saving Planets أي رصيد على هذه الصفحة.',
    'Ogni numero qui sotto è un esempio verificato del corso indicato nella sua sezione. Saving Planets non rilascia crediti per questa pagina.',
    'כל מספר להלן הוא דוגמה שנבדקה מהקורס שמצוין בסעיף שלו. Saving Planets אינה מעניקה נקודות זכות עבור עמוד זה.')
DESC = T(
    'Plain-language help for course formulas, with symbols, one checked example, and a named source.',
    'Aide en langage clair pour les formules des cours, avec les symboles, un exemple vérifié et une source nommée.',
    'Ayuda en lenguaje claro para las fórmulas de los cursos, con símbolos, un ejemplo verificado y una fuente nombrada.',
    'مساعدة بلغة واضحة لصيغ المقررات، مع الرموز ومثال تم التحقق منه ومصدر مسمى.',
    'Aiuto in parole chiare per le formule dei corsi, con i simboli, un esempio verificato e una fonte indicata.',
    'עזרה בשפה פשוטה לנוסחאות הקורסים, עם הסמלים, דוגמה שנבדקה ומקור בשמו.')


def section(lang, cfg, f, closer):
    n, steps, ans = f['example']
    lis = ''.join(f'<li>{esc(s)}</li>' for s in steps)
    syms = ''.join(f'<dt dir="ltr">{esc(sym)}</dt><dd>{esc(text[lang])}</dd>' for sym, text in f['symbols'])
    src = '<ul>' + ''.join(f'<li><a href="{esc(u)}" rel="noopener noreferrer">{esc(name)}</a></li>' for u, name in f['sources']) + '</ul>'
    cls = 'fh-sec fh-closer' if closer else 'fh-sec'
    return (f'<section class="{cls}" id="{f["id"]}"><h2>{esc(f["title"][lang])}</h2>'
            f'<p class="fh-eq" dir="ltr">{esc(f["eq"])}</p>'
            f'<h3>{esc(UI["meaning"][lang])}</h3><p>{esc(f["meaning"][lang])}</p>'
            f'<h3>{esc(UI["symbols"][lang])}</h3><dl>{syms}</dl>'
            f'<h3>{esc(UI["example"][lang])}</h3><p>{esc(cfg["from_tpl"][lang].replace("{n}", n))}</p><ol>{lis}</ol>'
            f'<p><strong>{esc(UI["answer"][lang])}</strong> <span dir="ltr">{esc(ans)}</span></p>'
            f'<h3>{esc(UI["source"][lang])}</h3>{src}</section>')


def patch(lang, cid):
    cfg = D.COURSES[cid]
    path = ROOT / ('Formula_Help.html' if lang == 'en' else f'{lang}/Formula_Help.html')
    h = path.read_text(encoding='utf-8')
    # page text that used to name only AERO 101
    h = h.replace(UI['desc'][lang], DESC[lang])
    h = h.replace(esc(UI['desc'][lang]), esc(DESC[lang]))
    old_lead = esc(UI['lead'][lang])
    if old_lead in h:
        h = h.replace(old_lead, esc(LEAD[lang]))
    old_credit = esc(UI['credit'][lang])
    if old_credit in h:
        h = h.replace(old_credit, esc(CREDIT[lang]))
    new = [f for f in cfg['formulas'] if f'id="{f["id"]}"' not in h]
    if not new:
        path.write_text(h, encoding='utf-8')
        return 0
    end = h.rfind('</section></div>', 0, h.find('<script>', h.find('id="fh-back"')))
    if end < 0:
        raise SystemExit(f'{lang}: section end not found')
    end += len('</section>')
    h = h.replace('class="fh-sec fh-closer"', 'class="fh-sec"')
    blocks = ''.join(section(lang, cfg, f, i == len(new) - 1) for i, f in enumerate(new))
    h = h[:end] + blocks + h[end:]
    toc_end = h.find('</ul>', h.find('class="fh-toc"'))
    items = ''.join(f'<li><a href="#{f["id"]}">{esc(f["title"][lang])}</a></li>' for f in new)
    h = h[:toc_end] + items + h[toc_end:]
    path.write_text(h, encoding='utf-8')
    return len(new)


def main():
    cid = sys.argv[1]
    for lang in LANGS:
        print(lang, 'added', patch(lang, cid))


if __name__ == '__main__':
    main()
