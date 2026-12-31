#!/usr/bin/env python3
"""Canvas (IMS Common Cartridge) and Google Classroom exports for every live course.

Nov 2 2026 (Bryan-approved). One .imscc and one Classroom zip per course per language.
Dec 29 2026: Extended to embed auto-graded IMS QTI 1.2 unit quizzes from
assets/courses/<course>/u<N>.<lang>.json (multiple-choice, true/false, numerical),
with RTL support for Arabic and Hebrew, and an LMS import guide on Teachers.html.
Does not rename course codes, touch the Saturn hero, or add analytics.
"""
import argparse, os, sys, re, html, glob, json, zipfile, importlib.util

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
if os.path.join(ROOT, 'scripts') not in sys.path:
    sys.path.insert(0, os.path.join(ROOT, 'scripts'))
if os.path.join(ROOT, 'scripts', 'courses') not in sys.path:
    sys.path.insert(0, os.path.join(ROOT, 'scripts', 'courses'))

LANGS = ['en', 'fr', 'es', 'ar', 'it', 'he']
SITE = 'https://www.savingplanets.com/'
E = lambda s: html.escape(str(s), quote=True)

# Map course module ID -> assets/courses/<dir> when they differ.
QUIZ_DIR = {
    'cad101': 'cad',
    'chem110': 'chem1',
    'phys110': 'phys1',
}

T = {
 'en': {
     'syl': 'Syllabus', 'cal': 'Calendar', 'units': 'Units', 'labs': 'Labs', 'psets': 'Problem Sets', 'exams': 'Exams',
     'quizzes': 'Unit Quizzes', 'unit_quiz': 'Unit {n} Quiz', 'q_label': 'Question',
     'true': 'True', 'false': 'False',
     'intro': 'Free Saving Planets course. No grade and no school credit. Open the live page for the full lesson.',
     'canvas': 'Download for Canvas', 'class': 'Download for Google Classroom',
     'readme': 'Upload the CSV in Google Classroom, or paste each row as a material. The link opens the free lesson on Saving Planets.',
 },
 'fr': {
     'syl': 'Programme', 'cal': 'Calendrier', 'units': 'Unités', 'labs': 'Travaux pratiques', 'psets': 'Exercices', 'exams': 'Examens',
     'quizzes': 'Quiz par unité', 'unit_quiz': 'Quiz — Unité {n}', 'q_label': 'Question',
     'true': 'Vrai', 'false': 'Faux',
     'intro': 'Cours gratuit Saving Planets. Pas de note ni de crédit scolaire. Ouvrez la page pour la leçon complète.',
     'canvas': 'Télécharger pour Canvas', 'class': 'Télécharger pour Google Classroom',
     'readme': 'Importez le CSV dans Google Classroom, ou collez chaque ligne comme un document. Le lien ouvre la leçon gratuite.',
 },
 'es': {
     'syl': 'Programa', 'cal': 'Calendario', 'units': 'Unidades', 'labs': 'Laboratorios', 'psets': 'Problemas', 'exams': 'Exámenes',
     'quizzes': 'Cuestionarios por unidad', 'unit_quiz': 'Cuestionario — Unidad {n}', 'q_label': 'Pregunta',
     'true': 'Verdadero', 'false': 'Falso',
     'intro': 'Curso gratuito de Saving Planets. Sin nota ni crédito escolar. Abre la página para la lección completa.',
     'canvas': 'Descargar para Canvas', 'class': 'Descargar para Google Classroom',
     'readme': 'Sube el CSV a Google Classroom, o pega cada fila como material. El enlace abre la lección gratis.',
 },
 'ar': {
     'syl': 'المنهج', 'cal': 'التقويم', 'units': 'الوحدات', 'labs': 'المختبرات', 'psets': 'مجموعات المسائل', 'exams': 'الامتحانات',
     'quizzes': 'اختبارات الوحدات', 'unit_quiz': 'اختبار الوحدة {n}', 'q_label': 'السؤال',
     'true': 'صحيح', 'false': 'خطأ',
     'intro': 'مقرر مجاني من Saving Planets. بلا درجة وبلا ساعات معتمدة. افتح الصفحة للدرس الكامل.',
     'canvas': 'تنزيل لـ Canvas', 'class': 'تنزيل لـ Google Classroom',
     'readme': 'ارفع ملف CSV إلى Google Classroom، أو الصق كل صف كمادة. الرابط يفتح الدرس المجاني.',
 },
 'it': {
     'syl': 'Programma', 'cal': 'Calendario', 'units': 'Unità', 'labs': 'Laboratori', 'psets': 'Esercizi', 'exams': 'Esami',
     'quizzes': 'Quiz per unità', 'unit_quiz': 'Quiz — Unità {n}', 'q_label': 'Domanda',
     'true': 'Vero', 'false': 'Falso',
     'intro': 'Corso gratuito di Saving Planets. Nessun voto e nessun credito scolastico. Apri la pagina per la lezione intera.',
     'canvas': 'Scarica per Canvas', 'class': 'Scarica per Google Classroom',
     'readme': 'Carica il CSV su Google Classroom, oppure incolla ogni riga come materiale. Il link apre la lezione gratuita.',
 },
 'he': {
     'syl': 'סילבוס', 'cal': 'לוח שנה', 'units': 'יחידות', 'labs': 'מעבדות', 'psets': 'תרגילים', 'exams': 'מבחנים',
     'quizzes': 'בחני יחידה', 'unit_quiz': 'בוחן יחידה {n}', 'q_label': 'שאלה',
     'true': 'נכון', 'false': 'לא נכון',
     'intro': 'קורס חינם של Saving Planets. בלי ציון ובלי נקודות זכות. פתחו את העמוד לשיעור המלא.',
     'canvas': 'הורדה ל-Canvas', 'class': 'הורדה ל-Google Classroom',
     'readme': 'העלו את ה-CSV ל-Google Classroom, או הדביקו כל שורה כחומר. הקישור פותח את השיעור החינמי.',
 },
}

LMS_GUIDE = {
 'en': {
     'h2': 'Import into Canvas, Moodle, Blackboard or D2L',
     'top': 'Back to top',
     'lead': 'Every course page includes an IMS Common Cartridge (.imscc) download with syllabus links and auto-graded QTI 1.2 unit quizzes (shuffled choices and answer explanations).',
     'steps': [
         ('Canvas', 'Settings → Import Course Content → Common Cartridge 1.x Package → upload the .imscc file.'),
         ('Moodle', 'Course administration → Restore → upload the .imscc file (Moodle imports IMS Common Cartridge packages directly).'),
         ('Blackboard', 'Course Menu → Packages and Utilities → Import Package → upload the .imscc file and select all content areas and tests.'),
         ('D2L Brightspace', 'Course Admin → Import/Export/Copy Components → Import Components → upload the .imscc file.'),
     ],
     'lic': 'Course content and cartridges are licensed under CC BY-NC-SA 4.0. Browse all 30 courses:',
     'all': 'Undergraduate Studies',
 },
 'fr': {
     'h2': 'Importer dans Canvas, Moodle, Blackboard ou D2L',
     'top': 'Haut de page',
     'lead': 'Chaque page de cours inclut un paquet IMS Common Cartridge (.imscc) avec les liens du programme et des quiz QTI 1.2 corrigés automatiquement (choix mélangés et explications).',
     'steps': [
         ('Canvas', 'Paramètres → Importer du contenu de cours → Paquet Common Cartridge 1.x → téléversez le fichier .imscc.'),
         ('Moodle', 'Administration du cours → Restaurer → téléversez le fichier .imscc (Moodle importe directement les paquets IMS Common Cartridge).'),
         ('Blackboard', 'Menu du cours → Paquets et utilitaires → Importer un paquet → téléversez le fichier .imscc et sélectionnez les contenus et tests.'),
         ('D2L Brightspace', 'Administration du cours → Importer/Exporter/Copier des composants → Importer des composants → téléversez le fichier .imscc.'),
     ],
     'lic': 'Le contenu des cours et les cartouches sont sous licence CC BY-NC-SA 4.0. Parcourir les 30 cours :',
     'all': 'Études universitaires',
 },
 'es': {
     'h2': 'Importar en Canvas, Moodle, Blackboard o D2L',
     'top': 'Volver arriba',
     'lead': 'Cada página de curso incluye una descarga IMS Common Cartridge (.imscc) con enlaces al programa y cuestionarios QTI 1.2 autocorregibles (opciones mezcladas y explicaciones).',
     'steps': [
         ('Canvas', 'Configuración → Importar contenido del curso → Paquete Common Cartridge 1.x → sube el archivo .imscc.'),
         ('Moodle', 'Administración del curso → Restaurar → sube el archivo .imscc (Moodle importa paquetes IMS Common Cartridge directamente).'),
         ('Blackboard', 'Menú del curso → Paquetes y utilidades → Importar paquete → sube el archivo .imscc y selecciona los contenidos y pruebas.'),
         ('D2L Brightspace', 'Administración del curso → Importar/Exportar/Copiar componentes → Importar componentes → sube el archivo .imscc.'),
     ],
     'lic': 'El contenido de los cursos y los cartuchos tienen licencia CC BY-NC-SA 4.0. Ver los 30 cursos:',
     'all': 'Estudios universitarios',
 },
 'ar': {
     'h2': 'الاستيراد إلى Canvas أو Moodle أو Blackboard أو D2L',
     'top': 'العودة إلى الأعلى',
     'lead': 'تتضمّن كل صفحة مقرر ملف IMS Common Cartridge (.imscc) يحتوي على روابط المنهج واختبارات وحدات QTI 1.2 ذاتية التصحيح (خيارات عشوائية مع شرح الإجابات).',
     'steps': [
         ('Canvas', 'الإعدادات ← استيراد محتوى المقرر ← حزمة Common Cartridge 1.x ← ارفع ملف .imscc.'),
         ('Moodle', 'إدارة المقرر ← استعادة ← ارفع ملف .imscc (يستورد Moodle حزم IMS Common Cartridge مباشرةً).'),
         ('Blackboard', 'قائمة المقرر ← الحزم والأدوات ← استيراد حزمة ← ارفع ملف .imscc وحدد جميع المحتويات والاختبارات.'),
         ('D2L Brightspace', 'إدارة المقرر ← استيراد/تصدير/نسخ المكوّنات ← استيراد المكوّنات ← ارفع ملف .imscc.'),
     ],
     'lic': 'محتوى المقررات والحزم مرخّص بموجب CC BY-NC-SA 4.0. تصفّح المقررات الثلاثين:',
     'all': 'الدراسات الجامعية',
 },
 'it': {
     'h2': 'Importare in Canvas, Moodle, Blackboard o D2L',
     'top': 'Torna su',
     'lead': 'Ogni pagina di corso include un pacchetto IMS Common Cartridge (.imscc) con i collegamenti al programma e quiz QTI 1.2 a correzione automatica (opzioni mescolate e spiegazioni).',
     'steps': [
         ('Canvas', 'Impostazioni → Importa contenuto del corso → Pacchetto Common Cartridge 1.x → carica il file .imscc.'),
         ('Moodle', 'Amministrazione del corso → Ripristina → carica il file .imscc (Moodle importa direttamente i pacchetti IMS Common Cartridge).'),
         ('Blackboard', 'Menu del corso → Pacchetti e utilità → Importa pacchetto → carica il file .imscc e seleziona tutti i contenuti e i test.'),
         ('D2L Brightspace', 'Amministrazione corso → Importa/Esporta/Copia componenti → Importa componenti → carica il file .imscc.'),
     ],
     'lic': 'I contenuti dei corsi e i pacchetti sono rilasciati con licenza CC BY-NC-SA 4.0. Sfoglia tutti i 30 corsi:',
     'all': 'Studi universitari',
 },
 'he': {
     'h2': 'ייבוא ל-Canvas,‏ Moodle,‏ Blackboard או D2L',
     'top': 'חזרה למעלה',
     'lead': 'בכל עמוד קורס יש קובץ IMS Common Cartridge (.imscc) הכולל קישורים לסילבוס ובחני יחידה מסוג QTI 1.2 עם בדיקה אוטומטית (ערבוב תשובות והסברים).',
     'steps': [
         ('Canvas', 'הגדרות ← ייבוא תוכן קורס ← חבילת Common Cartridge 1.x ← העלו את קובץ ה-.imscc.'),
         ('Moodle', 'ניהול הקורס ← שחזור ← העלו את קובץ ה-.imscc (Moodle מייבא חבילות IMS Common Cartridge ישירות).'),
         ('Blackboard', 'תפריט הקורס ← חבילות וכלים ← ייבוא חבילה ← העלו את קובץ ה-.imscc ובחרו את כל התכנים והמבחנים.'),
         ('D2L Brightspace', 'ניהול הקורס ← ייבוא/ייצוא/העתקת רכיבים ← ייבוא רכיבים ← העלו את קובץ ה-.imscc.'),
     ],
     'lic': 'תוכן הקורסים והחבילות מוגנים ברישיון CC BY-NC-SA 4.0. לכל 30 הקורסים:',
     'all': 'לימודי תואר ראשון',
 },
}

_SAFE_TAG_RE = re.compile(r'&lt;(/?su[bp])&gt;', re.I)

def rich_html(text):
    """Escape text for HTML while preserving <sub> and <sup> inline math tags."""
    s = html.escape(str(text), quote=False)
    return _SAFE_TAG_RE.sub(lambda m: f'<{m.group(1).lower()}>', s)

def wrap_html(text, lang, rtl, block=True):
    body = rich_html(text)
    dir_attr = ' dir="rtl"' if rtl else ''
    if block:
        return f'<div{dir_attr} lang="{lang}"><p>{body}</p></div>'
    return f'<span{dir_attr} lang="{lang}">{body}</span>'

def fmt_num(x):
    if isinstance(x, bool):
        return str(x)
    if isinstance(x, int):
        return str(x)
    # Format float cleanly without floating-point noise
    s = f'{x:.10g}'
    return s

def load_unit_quizzes(course_id, lang):
    cdir = QUIZ_DIR.get(course_id, course_id)
    pattern = os.path.join('assets', 'courses', cdir, f'u*.{lang}.json')
    found = []
    for fp in glob.glob(pattern):
        m = re.search(r'u(\d+)\.' + re.escape(lang) + r'.json$', os.path.basename(fp))
        if not m:
            continue
        u_num = int(m.group(1))
        with open(fp, encoding='utf-8') as f:
            data = json.load(f)
        items = data.get('quiz') or []
        if items:
            found.append((u_num, fp, items))
    found.sort(key=lambda x: x[0])
    return found

def qti_assessment_xml(cid, lang, u_num, title, items, rtl):
    t = T[lang]
    assess_id = f'SP_{cid}_{lang}_U{u_num}'
    item_xmls = []
    for idx, it in enumerate(items, 1):
        itype = it.get('type')
        q_ident = f'{assess_id}_Q{idx}'
        q_title = f'{t["q_label"]} {idx}'
        q_html = wrap_html(it['q'], lang, rtl, block=True)
        why_text = it.get('why') or ''
        fb_html = wrap_html(why_text, lang, rtl, block=True) if why_text else ''
        fb_block = (
            f'<itemfeedback ident="general_fb"><flow_mat><material>'
            f'<mattext texttype="text/html">{E(fb_html)}</mattext>'
            f'</material></flow_mat></itemfeedback>'
        ) if fb_html else ''
        disp_fb = '<displayfeedback feedbacktype="Response" linkrefid="general_fb"/>' if fb_html else ''

        if itype == 'mc':
            opts = it['opts']
            ok = int(it['ok'])
            labels = []
            for oi, opt in enumerate(opts):
                opt_html = wrap_html(opt, lang, rtl, block=False)
                labels.append(
                    f'<response_label ident="opt{oi}"><material>'
                    f'<mattext texttype="text/html">{E(opt_html)}</mattext>'
                    f'</material></response_label>'
                )
            cc_prof = 'cc.multiple_choice.v0p1'
            q_type = 'multiple_choice_question'
            resp_xml = (
                f'<response_lid ident="response1" rcardinality="Single">'
                f'<render_choice shuffle="Yes">{"".join(labels)}</render_choice>'
                f'</response_lid>'
            )
            cond_xml = f'<varequal respident="response1">opt{ok}</varequal>'
        elif itype == 'tf':
            ok = bool(it['ok'])
            t_html = wrap_html(t['true'], lang, rtl, block=False)
            f_html = wrap_html(t['false'], lang, rtl, block=False)
            labels = [
                f'<response_label ident="opt_true"><material><mattext texttype="text/html">{E(t_html)}</mattext></material></response_label>',
                f'<response_label ident="opt_false"><material><mattext texttype="text/html">{E(f_html)}</mattext></material></response_label>',
            ]
            cc_prof = 'cc.true_false.v0p1'
            q_type = 'true_false_question'
            resp_xml = (
                f'<response_lid ident="response1" rcardinality="Single">'
                f'<render_choice shuffle="No">{"".join(labels)}</render_choice>'
                f'</response_lid>'
            )
            cond_xml = f'<varequal respident="response1">{"opt_true" if ok else "opt_false"}</varequal>'
        elif itype == 'num':
            ok_val = float(it['ok'])
            tol_val = abs(float(it.get('tol', 0)))
            lo_val = ok_val - tol_val
            hi_val = ok_val + tol_val
            cc_prof = 'cc.fib.v0p1'
            q_type = 'numerical_question'
            resp_xml = (
                '<response_str ident="response1" rcardinality="Single">'
                '<render_fib fibtype="Decimal"><response_label ident="answer1"/></render_fib>'
                '</response_str>'
            )
            cond_xml = (
                f'<and>'
                f'<vargte respident="response1">{E(fmt_num(lo_val))}</vargte>'
                f'<varlte respident="response1">{E(fmt_num(hi_val))}</varlte>'
                f'</and>'
            )
        else:
            raise ValueError(f'Unsupported quiz item type: {itype!r}')

        other_cond = (
            f'<respcondition continue="Yes"><conditionvar><other/></conditionvar>{disp_fb}</respcondition>'
            if disp_fb else ''
        )
        item_xmls.append(
            f'<item ident="{E(q_ident)}" title="{E(q_title)}">'
            f'<itemmetadata><qtimetadata>'
            f'<qtimetadatafield><fieldlabel>cc_profile</fieldlabel><fieldentry>{cc_prof}</fieldentry></qtimetadatafield>'
            f'<qtimetadatafield><fieldlabel>question_type</fieldlabel><fieldentry>{q_type}</fieldentry></qtimetadatafield>'
            f'<qtimetadatafield><fieldlabel>points_possible</fieldlabel><fieldentry>1.0</fieldentry></qtimetadatafield>'
            f'</qtimetadata></itemmetadata>'
            f'<presentation>'
            f'<material><mattext texttype="text/html">{E(q_html)}</mattext></material>'
            f'{resp_xml}'
            f'</presentation>'
            f'<resprocessing>'
            f'<outcomes><decvar maxvalue="100" minvalue="0" varname="SCORE" vartype="Decimal"/></outcomes>'
            f'<respcondition continue="No">'
            f'<conditionvar>{cond_xml}</conditionvar>'
            f'<setvar action="Set" varname="SCORE">100</setvar>'
            f'{disp_fb}'
            f'</respcondition>'
            f'{other_cond}'
            f'</resprocessing>'
            f'{fb_block}'
            f'</item>'
        )

    return (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<questestinterop xmlns="http://www.imsglobal.org/xsd/ims_qtiasiv1p2"'
        ' xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"'
        ' xsi:schemaLocation="http://www.imsglobal.org/xsd/ims_qtiasiv1p2'
        ' http://www.imsglobal.org/profile/cc/ccv1p1/ccv1p1_qtiasiv1p2p1_v1p0.xsd">\n'
        f'<assessment ident="{E(assess_id)}" title="{E(title)}">\n'
        '<qtimetadata>'
        '<qtimetadatafield><fieldlabel>cc_profile</fieldlabel><fieldentry>cc.exam.v0p1</fieldentry></qtimetadatafield>'
        '<qtimetadatafield><fieldlabel>qmd_assessmenttype</fieldlabel><fieldentry>Examination</fieldentry></qtimetadatafield>'
        '<qtimetadatafield><fieldlabel>cc_maxattempts</fieldlabel><fieldentry>unlimited</fieldentry></qtimetadatafield>'
        '</qtimetadata>\n'
        '<section ident="root_section">\n'
        + '\n'.join(item_xmls) + '\n'
        '</section>\n'
        '</assessment>\n'
        '</questestinterop>\n'
    )

def live():
    mods = {}
    for f in sorted(glob.glob('scripts/courses/*.py')):
        name = os.path.basename(f)[:-3]
        if name in ('roadmap', '__init__', 'tplus_i18n'):
            continue
        spec = importlib.util.spec_from_file_location('ex_' + name, f)
        m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
        if getattr(m, 'STATUS', '') == 'live':
            mods[m.PAGE] = m
    return mods

def page_url(lang, page, anchor):
    base = SITE + ('' if lang == 'en' else lang + '/') + page
    return base + anchor

def manifest(cid, lang, title, items, quiz_entries):
    t = T[lang]
    org = []
    res = []
    for i, (ident, label, href) in enumerate(items, 1):
        org.append(f'<item identifier="I{i}" identifierref="R{i}"><title>{E(label)}</title></item>')
        res.append(f'<resource identifier="R{i}" type="webcontent" href="{href}"><file href="{href}"/></resource>')
    if quiz_entries:
        q_org = []
        for u_num, q_title, q_href in quiz_entries:
            q_org.append(f'<item identifier="I_Q_{u_num}" identifierref="R_Q_{u_num}"><title>{E(q_title)}</title></item>')
            res.append(
                f'<resource identifier="R_Q_{u_num}" type="imsqti_xmlv1p2/imscc_xmlv1p1/assessment">'
                f'<file href="{q_href}"/></resource>'
            )
        org.append(f'<item identifier="I_QUIZZES"><title>{E(t["quizzes"])}</title>{"".join(q_org)}</item>')
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<manifest identifier="SP-{cid}-{lang}" xmlns="http://www.imsglobal.org/xsd/imsccv1p1/imscp_v1p1"
 xmlns:lom="http://ltsc.ieee.org/xsd/imsccv1p1/LOM/resource"
 xmlns:lomimscc="http://ltsc.ieee.org/xsd/imsccv1p1/LOM/manifest"
 xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
 xsi:schemaLocation="http://www.imsglobal.org/xsd/imsccv1p1/imscp_v1p1 http://www.imsglobal.org/profile/cc/ccv1p1/ccv1p1_imscp_v1p2_v1p0.xsd http://ltsc.ieee.org/xsd/imsccv1p1/LOM/manifest http://www.imsglobal.org/profile/cc/ccv1p1/LOM/ccv1p1_lommanifest_v1p0.xsd http://ltsc.ieee.org/xsd/imsccv1p1/LOM/resource http://www.imsglobal.org/profile/cc/ccv1p1/LOM/ccv1p1_lomresource_v1p0.xsd">
 <metadata>
  <schema>IMS Common Cartridge</schema>
  <schemaversion>1.1.0</schemaversion>
  <lomimscc:lom><lomimscc:general><lomimscc:title><lomimscc:string language="{lang}">{E(title)}</lomimscc:string></lomimscc:title></lomimscc:general></lomimscc:lom>
 </metadata>
 <organizations><organization identifier="O1" structure="rooted-hierarchy"><item identifier="ROOT">{''.join(org)}</item></organization></organizations>
 <resources>{''.join(res)}</resources>
</manifest>
'''

def doc(lang, title, intro, body, rtl):
    direction = 'rtl' if rtl else 'ltr'
    return (f'<!DOCTYPE html><html lang="{lang}" dir="{direction}"><head><meta charset="utf-8"><title>{E(title)}</title></head>'
            f'<body><h1>{E(title)}</h1><p>{E(intro)}</p>{body}</body></html>')

def build_one(lang, mod, h1):
    t = T[lang]
    rtl = lang in ('ar', 'he')
    units = ''.join(f'<li><a href="{page_url(lang, mod.PAGE, "#" + u["id"])}">{E(u["title"])}</a></li>' for u in getattr(mod, 'EXPORT_UNITS', mod.UNITS))
    labs = ''.join(f'<li><a href="{page_url(lang, mod.PAGE, "#" + L["id"])}">{E(L["title"])}</a></li>' for L in mod.LABS)
    items = [
        ('syllabus', t['syl'], 'syllabus.html'),
        ('calendar', t['cal'], 'calendar.html'),
        ('units', t['units'], 'units.html'),
        ('labs', t['labs'], 'labs.html'),
        ('psets', t['psets'], 'problem-sets.html'),
        ('exams', t['exams'], 'exams.html'),
    ]
    files = {
        'syllabus.html': doc(lang, t['syl'], t['intro'], f'<p>{E(mod.CODE)}</p><p><a href="{page_url(lang, mod.PAGE, "#syllabus")}">{E(h1)}</a></p>', rtl),
        'calendar.html': doc(lang, t['cal'], t['intro'], f'<p><a href="{page_url(lang, mod.PAGE, "#schedule")}">{E(t["cal"])}</a></p>', rtl),
        'units.html': doc(lang, t['units'], t['intro'], f'<ol>{units}</ol>', rtl),
        'labs.html': doc(lang, t['labs'], t['intro'], f'<ol>{labs}</ol>', rtl),
        'problem-sets.html': doc(lang, t['psets'], t['intro'], f'<p><a href="{page_url(lang, mod.PAGE, "#problem-sets")}">{E(t["psets"])}</a></p>', rtl),
        'exams.html': doc(lang, t['exams'], t['intro'], f'<p><a href="{page_url(lang, mod.PAGE, "#exam")}">{E(t["exams"])}</a></p>', rtl),
    }

    quiz_entries = []
    quiz_files = {}
    q_items_total = 0
    for u_num, _fp, q_items in load_unit_quizzes(mod.ID, lang):
        topic = (q_items[0].get('topic') or '').strip()
        base_title = t['unit_quiz'].format(n=u_num)
        q_title = f'{base_title}: {topic}' if topic else base_title
        q_href = f'quizzes/u{u_num}.xml'
        quiz_entries.append((u_num, q_title, q_href))
        quiz_files[q_href] = qti_assessment_xml(mod.ID, lang, u_num, q_title, q_items, rtl)
        q_items_total += len(q_items)

    folder = os.path.join('exports', lang)
    os.makedirs(folder, exist_ok=True)
    stem = mod.PAGE[:-5]
    imscc = os.path.join(folder, stem + '.imscc')
    classroom = os.path.join(folder, stem + '-classroom.zip')
    with zipfile.ZipFile(imscc, 'w', zipfile.ZIP_DEFLATED) as z:
        z.writestr('imsmanifest.xml', manifest(mod.ID, lang, h1, items, quiz_entries))
        for name, data in files.items():
            z.writestr(name, data)
        for name, data in quiz_files.items():
            z.writestr(name, data)
    rows = ['topic,title,description,link']
    for ident, label, href in items:
        url = page_url(lang, mod.PAGE, {'syllabus.html': '#syllabus', 'calendar.html': '#schedule', 'units.html': '#units', 'labs.html': '#lab', 'problem-sets.html': '#problem-sets', 'exams.html': '#exam'}[href])
        rows.append(','.join(csv(x) for x in (label, label, t['intro'], url)))
    with zipfile.ZipFile(classroom, 'w', zipfile.ZIP_DEFLATED) as z:
        z.writestr('materials.csv', '\n'.join(rows) + '\n')
        z.writestr('README.html', doc(lang, t['class'], t['readme'], '', rtl))
    return imscc, classroom, len(quiz_entries), q_items_total

def csv(s):
    s = s.replace('"', '""')
    return f'"{s}"'

def h1_of(lang, page):
    p = page if lang == 'en' else f'{lang}/{page}'
    if not os.path.exists(p): return page
    m = re.search(r'<h1>(.*?)</h1>', open(p, encoding='utf-8').read())
    return html.unescape(re.sub('<[^>]+>', '', m.group(1))) if m else page

def splice(lang, mod, imscc, classroom):
    if mod.PAGE == 'Propulsion.html':
        return  # AERO 410 frozen during OER Commons review
    p = mod.PAGE if lang == 'en' else f'{lang}/{mod.PAGE}'
    if not os.path.exists(p): return
    s = open(p, encoding='utf-8').read()
    s = re.sub(r'<!-- EXPORTS:START -->.*?<!-- EXPORTS:END -->', '', s, flags=re.S)
    pre = '' if lang == 'en' else '../'
    t = T[lang]
    blk = (f'<!-- EXPORTS:START --><p class="crs-tools"><a class="crs-btn" href="{pre}{imscc}">{E(t["canvas"])}</a> '
           f'<a class="crs-btn" href="{pre}{classroom}">{E(t["class"])}</a></p><!-- EXPORTS:END -->')
    if '<!-- INSTRUCT:END -->' in s:
        s = s.replace('<!-- INSTRUCT:END -->', '<!-- INSTRUCT:END -->' + blk, 1)
    else:
        s = s.replace('<section id="start">', blk + '<section id="start">', 1)
    open(p, 'w', encoding='utf-8').write(s)

def update_teachers_pages():
    updated = 0
    for lang in LANGS:
        p = 'Teachers.html' if lang == 'en' else f'{lang}/Teachers.html'
        if not os.path.exists(p):
            continue
        g = LMS_GUIDE[lang]
        li_html = ''.join(f'<li><strong>{E(lms)}:</strong> {E(step)}</li>' for lms, step in g['steps'])
        blk = (
            '<!-- LMS-IMPORT:START -->'
            f'<aside class="sp-hub sp-stick learn-link card-band" id="lms-import" aria-label="{E(g["h2"])}" data-stick="general">'
            f'<h2>{E(g["h2"])}</h2>'
            f'<p class="sol-top"><a class="sol-top-a" href="#top">{E(g["top"])}</a></p>'
            f'<p>{E(g["lead"])}</p>'
            f'<ul>{li_html}</ul>'
            f'<p>{E(g["lic"])} <a href="Undergraduate_Studies.html">{E(g["all"])}</a></p>'
            '</aside>'
            '<!-- LMS-IMPORT:END -->'
        )
        s = open(p, encoding='utf-8').read()
        if '<!-- LMS-IMPORT:START -->' in s:
            s2 = re.sub(r'<!-- LMS-IMPORT:START -->.*?<!-- LMS-IMPORT:END -->', blk, s, flags=re.S)
        elif '<!-- COURSELINK:END -->' in s:
            s2 = s.replace('<!-- COURSELINK:END -->', '<!-- COURSELINK:END -->' + blk, 1)
        else:
            raise RuntimeError(f'Missing COURSELINK:END marker in {p}')
        if s2 != s:
            open(p, 'w', encoding='utf-8').write(s2)
            updated += 1
    print(f'teachers LMS import guide: {updated} pages updated')

def apply(link_pages=True, update_teachers=False):
    n = 0
    by_lang = {l: [0, 0] for l in LANGS}
    for page, mod in live().items():
        for lang in LANGS:
            if not os.path.exists(page if lang == 'en' else f'{lang}/{page}'):
                continue
            imscc, classroom, q_cnt, i_cnt = build_one(lang, mod, h1_of(lang, page))
            if link_pages:
                splice(lang, mod, imscc, classroom)
            by_lang[lang][0] += q_cnt
            by_lang[lang][1] += i_cnt
            n += 1
    print(f'course exports: {n} language copies')
    for l in LANGS:
        print(f'  {l}: {by_lang[l][0]} assessments, {by_lang[l][1]} items')
    if update_teachers:
        update_teachers_pages()

if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--no-link-pages', action='store_true', help='Do not splice export links into course HTML pages')
    ap.add_argument('--teachers', action='store_true', help='Update LMS import guide on Teachers.html in all 6 languages')
    args = ap.parse_args()
    apply(link_pages=not args.no_link_pages, update_teachers=args.teachers)
