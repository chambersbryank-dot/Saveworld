#!/usr/bin/env python3
"""Dec 13, 2026: editable Word version of a Tes teacher sheet, from the HTML that
`teacher-sheet-v2-pdf.py --tes` writes next to the PDF in docs/tes/.
Needs pandoc and python-docx. Usage: python3 scripts/teacher-sheet-tes-docx.py docs/tes/<slug>.html
Letter page, Arial 11 pt, full-width tables with a repeating header row, and the student pages,
image cards and Answer Key each starting on a new page (Tes checklist E9a)."""
import os, re, subprocess, sys, tempfile
import docx
from docx.shared import Pt, Inches, RGBColor
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = sys.argv[1]; out = src[:-5] + '.docx'
html = open(src, encoding='utf8').read().replace('file://' + ROOT + '/', ROOT + '/')
title = re.search(r'<h1>(.*?)</h1>', html, re.S).group(1)
html = re.sub(r'<title>.*?</title>', '', html, flags=re.S)
with tempfile.NamedTemporaryFile('w', suffix='.html', delete=False, encoding='utf8') as f: f.write(html); tmp = f.name
raw = tmp[:-5] + '.docx'
subprocess.run(['pandoc', tmp, '-f', 'html', '-t', 'docx', '-o', raw, '--resource-path=' + ROOT], check=True)
D = docx.Document(raw)
for p in [p for p in D.paragraphs if p.style.name in ('Title', 'Author', 'Subtitle', 'Date')]: p._p.getparent().remove(p._p)
for s in D.sections:
    s.page_width, s.page_height = Inches(8.5), Inches(11)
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
for p in D.paragraphs:
    if p.style.name.startswith('Heading') and re.match(r'(Student page [A-Z]|Image cards|Answer Key)', p.text.strip()):
        p.paragraph_format.page_break_before = True
TOTAL, MIN = 10080, 1150
for t in D.tables:
    rows = t.rows; n = len(t.columns)
    lens = [max(8, min(60, max((len(r.cells[i].text) for r in rows if i < len(r.cells)), default=8))) for i in range(n)]
    w = [max(MIN, int(TOTAL * l / sum(lens))) for l in lens]
    extra = sum(w) - TOTAL; big = [i for i, x in enumerate(w) if x > MIN]; bs = sum(w[i] for i in big) or 1
    for i in big: w[i] -= int(extra * w[i] / bs)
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
cp = D.core_properties
cp.title = re.sub('<[^>]+>', '', title) + ': teacher sheet'; cp.author = 'Saving Planets'; cp.language = 'en-US'
cp.comments = 'Saving Planets teacher sheet. CC BY-SA 4.0.'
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
