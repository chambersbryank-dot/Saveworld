#!/usr/bin/env python3
"""Dec 13, 2026: editable Word version of a Tes teacher sheet, from the HTML that
`teacher-sheet-v2-pdf.py --tes` writes next to the PDF in docs/tes/.
Needs pandoc and python-docx. Usage: python3 scripts/teacher-sheet-tes-docx.py docs/tes/<slug>.html
Letter page, Arial 11 pt, full-width tables with a repeating header row, and the student pages,
image cards and Answer Key each starting on a new page (Tes checklist E9a).
Dec 16, 2026: Arabic editions (docs/tes/ar/<slug>.html, html lang="ar"): right-to-left paragraphs, tables and
section, Arabic runs marked right-to-left in Noto Naskh Arabic (Arial for Latin letters and numbers), and the
left-to-right runs the PDF isolates with <bdi dir="ltr"> kept left-to-right with Unicode LRE/PDF marks."""
import os, re, subprocess, sys, tempfile
import docx
from docx.shared import Pt, Inches, RGBColor
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = sys.argv[1]; out = src[:-5] + '.docx'
html = open(src, encoding='utf8').read()
html = html.replace('file://' + ROOT + '/', ROOT + '/')
title = re.search(r'<h1>(.*?)</h1>', html, re.S).group(1)
AR = bool(re.search(r'<html lang="ar"', html))
IT = bool(re.search(r'<html lang="it"', html))   # Dec 18, 2026: Italian editions, A4 paper
ES = bool(re.search(r'<html lang="es"', html))   # Dec 18, 2026: Spanish editions, A4 paper
FR = bool(re.search(r'<html lang="fr"', html))   # Jan 1, 2027: French editions, A4 paper
HEB = bool(re.search(r'<html lang="he"', html))   # Jan 1, 2027: Hebrew editions, A4 paper, right to left like the Arabic ones
AR = AR or HEB   # from here on AR means "right-to-left edition"; HEB picks the Hebrew font and language
A4 = IT or ES or FR or HEB
if A4: html = re.sub(r'file://[^"\']+/(?=assets/)', ROOT + '/', html)   # the HTML may come from another checkout
m = re.search(r'<meta name="ts-breaks" content="([^"]*)">', html)
BREAKS = [__import__('html').unescape(x) for x in m.group(1).split('|')] if m else []
if AR:
    # A plain number (digits, commas, a decimal point) already reads left to right; marking it can break it across lines.
    # a URL (on its own line in the PDF) becomes one left-to-right run that may break only after "/" or "-" (zero-width space)
    html = re.sub(r'<span class="ts-url" dir="ltr">(.*?)</span>', lambda m: '\u202a' + m.group(1).replace('<wbr>', '\u200b') + '\u202c', html, flags=re.S)
    html = re.sub(r'<bdi[^>]*>(.*?)</bdi>', lambda m: m.group(1) if re.fullmatch(r'[\d.,]+', m.group(1)) else '\u202a' + m.group(1) + '\u202c', html, flags=re.S)
html = re.sub(r'<title>.*?</title>', '', html, flags=re.S)
# Dec 18, 2026 (owner review of the Phytoplankton and Argo Word files): student writing lines and the Name/Date line
# become underlined tabs in Word, so every line prints and stays editable (CSS borders and runs of "_" do not carry over well).
html = re.sub(r'<div class="ts-lines"[^>]*>(.*?)</div>', lambda m: '<p>\u27e6LINE\u27e7</p>' * m.group(1).count('<p>'), html, flags=re.S)
html = re.sub(r'<p class="ts-namedate">\s*(.*?)\s*_+\s*(?:&nbsp;|\s)*(.*?)\s*_+\s*</p>', lambda m: f'<p>\u27e6ND\u27e7{m.group(1)}\u27e6TAB\u27e7{m.group(2)}\u27e6TAB\u27e7</p>', html, flags=re.S)
with tempfile.NamedTemporaryFile('w', suffix='.html', delete=False, encoding='utf8') as f: f.write(html); tmp = f.name
raw = tmp[:-5] + '.docx'
subprocess.run(['pandoc', tmp, '-f', 'html', '-t', 'docx', '-o', raw, '--resource-path=' + ROOT], check=True)
D = docx.Document(raw)
for p in [p for p in D.paragraphs if p.style.name in ('Title', 'Author', 'Subtitle', 'Date')]: p._p.getparent().remove(p._p)
for s in D.sections:
    s.page_width, s.page_height = (Inches(8.27), Inches(11.69)) if A4 else (Inches(8.5), Inches(11))
    s.left_margin = s.right_margin = s.top_margin = s.bottom_margin = Inches(0.75)
def style(name):
    try: return D.styles[name]
    except KeyError: return None
for name in ('Normal', 'Body Text', 'First Paragraph', 'Compact'):
    st = style(name)
    if st is not None: st.font.name = 'Arial'; st.font.size = Pt(11)
for name, size in (('Heading 1', 20), ('Heading 2', 16), ('Heading 3', 14), ('Heading 4', 12)):
    st = style(name)
    if st is not None:
        st.font.name = 'Arial'; st.font.size = Pt(size); st.font.bold = True; st.font.italic = False
        st.font.color.rgb = RGBColor(0x0B, 0x3D, 0x5C); st.paragraph_format.keep_with_next = True
if AR:
    # Dec 16 2026 (review of #772): blank writing lines just before a page break can spill onto a page of their own and leave
    # it blank (Copernicus page 5, Coral page 6). Drop the empty paragraphs right before each new student page, answer key or card page.
    ps = D.paragraphs
    for i, p in enumerate(ps):
        if p.style.name.startswith('Heading') and p.text.strip().strip('\u202a\u202c') in BREAKS:
            k = i - 1
            while k >= 0 and not ps[k].text.replace('\xa0', '').replace('\u27e6LINE\u27e7', '').strip() and not ps[k]._p.xpath('.//w:drawing'):
                ps[k]._p.getparent().remove(ps[k]._p); k -= 1
for p in D.paragraphs:
    if p.style.name.startswith('Heading') and (re.match(r'(Student page [A-Z]|Image cards|Answer Key)', p.text.strip()) or p.text.strip().strip('\u202a\u202c') in BREAKS):
        p.paragraph_format.page_break_before = True
TOTAL, MIN = (9746 if A4 else 10080), 1150
def _word_lens(text):
    return [len(wd) for wd in text.replace('\u00a0', ' ').split()] or [1]
for t in D.tables:
    rows = t.rows; n = len(t.columns)
    lens = [max(8, min(60, max((len(r.cells[i].text) for r in rows if i < len(r.cells)), default=8))) for i in range(n)]
    # Dec 18, 2026: a column is never narrower than its longest word (bold 11 pt Arial is about 130 twips a letter), so "Elaborate" no longer breaks
    words = [max((len(wd) for r in rows if i < len(r.cells) for wd in r.cells[i].text.split()), default=4) for i in range(n)]
    mins = [max(MIN, min(2600, 130 * wl + 260)) for wl in words]
    w = [max(mins[i], int(TOTAL * l / sum(lens))) for i, l in enumerate(lens)]
    extra = sum(w) - TOTAL; big = [i for i, x in enumerate(w) if x > mins[i]]; bs = sum(w[i] - mins[i] for i in big) or 1
    if not A4 or (extra > 0 and big and extra <= bs):
        for i in big: w[i] -= int(extra * (w[i] - mins[i]) / bs)
    # Dec 18, 2026: a row of short number columns (Coral's 13 weeks, Sargassum's 11 pixels) cannot all keep the
    # 1150-twip floor. That floor made the grid wider than the page, Word squeezed every column, and the label
    # broke mid-word ("Semana", "HotSpot", "Reflectancia"). Size each column to its longest word and give the
    # spare width to the label, which is the column with the most text.
    if A4 and (extra > bs or any(x <= 0 for x in w) or sum(w) > TOTAL + n):
        need = []
        for i in range(n):
            hw = max(_word_lens(rows[0].cells[i].text)) if rows and i < len(rows[0].cells) else 1
            bw = max((max(_word_lens(r.cells[i].text)) for r in rows[1:] if i < len(r.cells)), default=1)
            need.append(max(145 * hw, 125 * bw) + 296)   # bold header / regular body, plus cell margins and air
        if sum(need) > TOTAL:
            scale = TOTAL / sum(need)
            need = [max(400, int(x * scale)) for x in need]
        w = need[:]
        left = TOTAL - sum(w)
        if left and sum(lens):
            w[max(range(n), key=lambda i: (lens[i], -i))] += left
        if any(x < 400 for x in w) or sum(w) != TOTAL:
            raise SystemExit(f'table columns do not fit the page: {w}')
        print('table refit', rows[0].cells[0].text[:24], 'widths', w)
    pr = t._tbl.tblPr
    for tag in ('w:tblW', 'w:tblBorders', 'w:tblLayout'):
        for el in pr.findall(qn(tag)): pr.remove(el)
    e = OxmlElement('w:tblW'); e.set(qn('w:w'), str(TOTAL)); e.set(qn('w:type'), 'dxa'); pr.append(e)
    e = OxmlElement('w:tblLayout'); e.set(qn('w:type'), 'fixed'); pr.append(e)
    b = OxmlElement('w:tblBorders')
    for side in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
        x = OxmlElement(f'w:{side}'); x.set(qn('w:val'), 'single'); x.set(qn('w:sz'), '4'); x.set(qn('w:color'), '8A9AA6'); b.append(x)
    pr.append(b)
    for gc, x in zip(t._tbl.tblGrid.findall(qn('w:gridCol')), w): gc.set(qn('w:w'), str(x))
    for ri, r in enumerate(rows):
        for i, c in enumerate(r.cells):
            if i < len(w): c.width = w[i]
        if ri == 0:
            h = OxmlElement('w:tblHeader'); h.set(qn('w:val'), 'true'); r._tr.get_or_add_trPr().append(h)
            for c in r.cells:
                sh = OxmlElement('w:shd'); sh.set(qn('w:val'), 'clear'); sh.set(qn('w:color'), 'auto'); sh.set(qn('w:fill'), 'E8EEF2'); c._tc.get_or_add_tcPr().append(sh)
                for p in c.paragraphs:
                    for run in p.runs: run.bold = True
# Dec 18, 2026 (owner review): a table no longer splits from its header or across pages. Rows cannot break, every row
# but the last keeps with the next, and the paragraph just before the table (its intro line) keeps with the table.
for t in D.tables:
    trs = t._tbl.findall(qn('w:tr'))
    for k, tr in enumerate(trs):
        trpr = tr.get_or_add_trPr()
        if trpr.find(qn('w:cantSplit')) is None: trpr.append(OxmlElement('w:cantSplit'))
        if k < len(trs) - 1:
            for p in tr.iter(qn('w:p')):
                ppr = p.get_or_add_pPr()
                if ppr.find(qn('w:keepNext')) is None: ppr.append(OxmlElement('w:keepNext'))
    prev = t._tbl.getprevious()
    while prev is not None and prev.tag == qn('w:bookmarkEnd'): prev = prev.getprevious()
    if prev is not None and prev.tag == qn('w:p'):
        ppr = prev.get_or_add_pPr()
        if ppr.find(qn('w:keepNext')) is None: ppr.append(OxmlElement('w:keepNext'))
WIDTH = TOTAL   # text width in twips (page width less 0.75 in margins)
def _tab_stop(p, pos):
    ppr = p._p.get_or_add_pPr(); tabs = ppr.find(qn('w:tabs'))
    if tabs is None: tabs = OxmlElement('w:tabs'); ppr.append(tabs)
    t = OxmlElement('w:tab'); t.set(qn('w:val'), 'right' if not AR else 'left'); t.set(qn('w:pos'), str(pos)); tabs.append(t)
def _uline_tab(p):
    r = p.add_run(); r.font.underline = True; r.font.name = 'Arial'; r._r.append(OxmlElement('w:tab')); return r
for p in D.paragraphs:
    txt = p.text
    if txt.strip() == '\u27e6LINE\u27e7':
        for r in list(p.runs): r._r.getparent().remove(r._r)
        p.paragraph_format.space_before = Pt(12); p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.left_indent = p.paragraph_format.right_indent = p.paragraph_format.first_line_indent = Pt(0)
        p.paragraph_format.keep_together = True
        _tab_stop(p, WIDTH - 20); _uline_tab(p)
    elif txt.startswith('\u27e6ND\u27e7'):
        parts = txt[len('\u27e6ND\u27e7'):].split('\u27e6TAB\u27e7')
        for r in list(p.runs): r._r.getparent().remove(r._r)
        _tab_stop(p, 6200); _tab_stop(p, WIDTH)
        p.add_run(parts[0].strip() + ' '); _uline_tab(p); p.add_run('   ' + parts[1].strip() + ' '); _uline_tab(p)
leftover = [p.text for p in D.paragraphs if '\u27e6' in p.text]
if leftover: raise SystemExit(f'writing-line markers left in the Word file: {leftover[:3]}')
ARABIC = re.compile('[\u0590-\u05FF\uFB1D-\uFB4F]' if HEB else '[\u0600-\u06FF\u0750-\u077F\u08A0-\u08FF\uFB50-\uFDFF\uFE70-\uFEFF]')
def _set(parent, tag, **attrs):
    for el in parent.findall(qn(tag)): parent.remove(el)
    e = OxmlElement(tag)
    for k, v in attrs.items(): e.set(qn('w:' + k), v)
    parent.append(e); return e
if AR:
    # Right-to-left: styles get the Arabic font for complex script, every paragraph and table runs right to left.
    for st in D.styles:
        if st.type != 1: continue
        rpr = st.element.get_or_add_rPr()
        rf = rpr.find(qn('w:rFonts'))
        if rf is None: rf = OxmlElement('w:rFonts'); rpr.insert(0, rf)
        rf.set(qn('w:cs'), 'Noto Sans Hebrew' if HEB else 'Noto Naskh Arabic')
        if st.font.size: _set(rpr, 'w:szCs', val=str(int(st.font.size.pt * 2)))
    body = D.element.body
    for ppr_parent in body.iter(qn('w:p')):
        ppr = ppr_parent.find(qn('w:pPr'))
        if ppr is None: ppr = OxmlElement('w:pPr'); ppr_parent.insert(0, ppr)
        if ppr.find(qn('w:bidi')) is None:
            b = OxmlElement('w:bidi'); ppr.insert(1 if ppr.find(qn('w:pStyle')) is not None else 0, b)
    for r in body.iter(qn('w:r')):
        t = ''.join(x.text or '' for x in r.iter(qn('w:t')))
        if not ARABIC.search(t): continue
        rpr = r.find(qn('w:rPr'))
        if rpr is None: rpr = OxmlElement('w:rPr'); r.insert(0, rpr)
        if rpr.find(qn('w:rtl')) is None: rpr.append(OxmlElement('w:rtl'))
        lang = rpr.find(qn('w:lang'))
        if lang is None: lang = OxmlElement('w:lang'); rpr.append(lang)
        lang.set(qn('w:bidi'), 'he-IL' if HEB else 'ar-JO')
    for tbl in body.iter(qn('w:tbl')):
        pr = tbl.find(qn('w:tblPr'))
        if pr.find(qn('w:bidiVisual')) is None: pr.insert(1 if pr.find(qn('w:tblStyle')) is not None else 0, OxmlElement('w:bidiVisual'))
    for sp in body.iter(qn('w:sectPr')):
        if sp.find(qn('w:bidi')) is None: sp.append(OxmlElement('w:bidi'))
    st = D.styles.element
    dflt = st.find(qn('w:docDefaults'))
    if dflt is not None:
        rpr = dflt.find(qn('w:rPrDefault') + '/' + qn('w:rPr'))
        if rpr is not None:
            lang = rpr.find(qn('w:lang'))
            if lang is None: lang = OxmlElement('w:lang'); rpr.append(lang)
            lang.set(qn('w:bidi'), 'he-IL' if HEB else 'ar-JO')
if A4 and not HEB:   # Word spelling and grammar checks in Italian, Spanish or French
    rpr = D.styles.element.find(qn('w:docDefaults') + '/' + qn('w:rPrDefault') + '/' + qn('w:rPr'))
    if rpr is not None:
        lang = rpr.find(qn('w:lang'))
        if lang is None: lang = OxmlElement('w:lang'); rpr.append(lang)
        lang.set(qn('w:val'), 'it-IT' if IT else 'fr-FR' if FR else 'es-ES')
cp = D.core_properties
cp.title = re.sub('<[^>]+>', '', title).strip('\u202a\u202c') + (': דף למורה' if HEB else ': ورقة المعلّم' if AR else ': scheda per l\u2019insegnante' if IT else ': ficha docente' if ES else ': fiche enseignant' if FR else ': teacher sheet'); cp.author = 'Saving Planets'; cp.language = 'he' if HEB else 'ar' if AR else 'it-IT' if IT else 'es-ES' if ES else 'fr-FR' if FR else 'en-US'
cp.comments = 'דף למורה של Saving Planets. CC BY-SA 4.0.' if HEB else 'ورقة المعلّم من Saving Planets. CC BY-SA 4.0.' if AR else 'Fiche enseignant de Saving Planets. CC BY-SA 4.0.' if FR else 'Scheda per l\u2019insegnante di Saving Planets. CC BY-SA 4.0.' if IT else 'Ficha docente de Saving Planets. CC BY-SA 4.0.' if ES else 'Saving Planets teacher sheet. CC BY-SA 4.0.'
D.save(out); os.unlink(tmp); os.unlink(raw)
# Tidy the saved file with the standard library (no zip tool needed): drop directory entries, and replace the
# picture-file path pandoc leaves in each picture's inner description (pic:cNvPr) with the real alt text (wp:docPr).
import zipfile
with zipfile.ZipFile(out) as zin:
    items = [(i, zin.read(i.filename)) for i in zin.infolist() if not i.filename.endswith('/')]
with zipfile.ZipFile(out + '.tmp', 'w', zipfile.ZIP_DEFLATED) as zout:
    for i, data in items:
        if i.filename == 'word/document.xml':
            x = data.decode('utf8')
            x = re.sub(r'(<wp:docPr descr="([^"]*)"[^>]*/>.*?<pic:cNvPr descr=")[^"]*(")', lambda m: m.group(1) + m.group(2) + m.group(3), x, flags=re.S)
            data = x.encode('utf8')
        zout.writestr(i, data)
os.replace(out + '.tmp', out)
print('docx', out)
