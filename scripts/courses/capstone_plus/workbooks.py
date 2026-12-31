#!/usr/bin/env python3
"""The two Capstone workbooks (drone, small satellite), Unit 1 part. Yellow cells are for the student; every other number is a formula.
Run by build_unit1.py in its own process. Values come from unit1.py. LibreOffice works the formulas out once, so that previews show numbers."""
import subprocess
import sys
import tempfile
from pathlib import Path

from openpyxl import Workbook, load_workbook
from openpyxl.formatting.rule import CellIsRule, FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.worksheet.datavalidation import DataValidation

sys.path.append(str(Path(__file__).resolve().parents[1]))   # last: a course file there is called struct.py
from capstone_plus import unit1 as V, unit1_text as X, workbook_more as MORE  # noqa: E402

ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / 'assets/courses/capstone'
YELLOW, GREY, HEAD = (PatternFill('solid', start_color=x) for x in ('FFF9C4', 'F2F2F2', '1F3A5F'))
LINE = Border(*[Side(style='thin', color='BFBFBF')] * 4)
F = lambda **k: Font(name='Arial', size=k.pop('size', 11), **k)  # noqa: E731
WORDS = ['easy', 'easily', 'fast', 'quickly', 'robust', 'sufficient', 'adequate', 'user-friendly', 'lightweight', 'appropriate', 'flexible', 'maximize', 'minimize', 'etc.', 'and/or', 'shall not']


def sheet(wb, name, title, lead, widths):
    ws = wb.create_sheet(name)
    ws.sheet_view.showGridLines = False
    ws['A1'], ws['A2'] = title, lead
    ws['A1'].font, ws['A2'].font = F(size=16, bold=True), F()
    ws['A2'].alignment = Alignment(wrap_text=True, vertical='top')
    last = chr(64 + len(widths))
    ws.merge_cells(f'A2:{last}2')
    ws.row_dimensions[2].height = 48
    for i, w in enumerate(widths):
        ws.column_dimensions[chr(65 + i)].width = w
    ws.page_setup.orientation, ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = 'landscape', 1, 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    return ws


def put(ws, ref, value, edit=False, bold=False, fmt=None, head=False):
    x = ws[ref]
    x.value, x.border = value, LINE
    x.font = F(bold=bold or head, color='FFFFFF' if head else '0000FF' if edit and isinstance(value, (int, float)) else '000000')
    x.alignment = Alignment(wrap_text=True, vertical='top')
    if edit or head:
        x.fill = HEAD if head else YELLOW
    if fmt:
        x.number_format = fmt
    return x


def row(ws, r, values, **k):
    for i, v in enumerate(values):
        put(ws, f'{chr(65 + i)}{r}', v, **k)


def height(ws, r, pairs):
    """a row tall enough for its longest cell: (text, column width)"""
    ws.row_dimensions[r].height = 15.5 * max(-(-len(str(t)) // max(1, int(w * 0.95))) for t, w in pairs) + 4


def numbers(ws, p):
    """the inputs and first numbers; returns name -> cell"""
    D, S, at, r = V.D, V.S, {}, 4
    row(ws, r, ('Quantity', 'Value', 'Unit', 'Note'), head=True)

    def line(key, label, value, unit, note='', fmt='General'):
        nonlocal r
        r += 1
        edit = not str(value).startswith('=')
        put(ws, f'A{r}', label); put(ws, f'B{r}', value, edit=edit, fmt=fmt); put(ws, f'C{r}', unit); put(ws, f'D{r}', note)
        height(ws, r, ((note, 52), (label, 44)))
        at[key] = f'$B${r}'

    def part(title):
        nonlocal r
        r += 1
        for col in 'ABCD':
            put(ws, f'{col}{r}', title if col == 'A' else None, bold=True).fill = GREY
    if p is V.DRONE:
        part('What the mission asks for')
        line('need_gsd', 'Ground covered by one pixel, at most', D['need_gsd'], 'cm', 'Requirement D-2', '0.0')
        line('need_time', 'Flight time on one charge, at least', D['need_time'], 'min', 'Requirement D-4', '0')
        line('length', 'Length of the site', D['length'], 'm', 'Requirement D-1', '#,##0')
        line('width', 'Width of the site', D['width'], 'm', 'Requirement D-1', '#,##0')
        part('Your first choices (sample values)')
        line('height', 'Height above the ground', D['height'], 'm', 'Must stay at or below 120 m (D-6)', '0')
        line('pixel', 'Pixel size', D['pixel'] * 1e6, 'µm', 'From the data sheet of a camera', '0.0')
        line('focal', 'Focal length of the lens', D['focal'] * 1000, 'mm', 'From the data sheet of a camera', '0')
        line('px', 'Pixels across a picture', D['px'], 'pixels', 'From the data sheet of a camera', '#,##0')
        line('overlap', 'Sideways overlap of pictures', D['overlap'], '', 'Mapping software needs a large overlap', '0%')
        line('speed', 'Flight speed', D['speed'], 'm/s', '', '0.0')
        line('turn', 'Extra path for each turn', D['turn'], 'm', '', '0')
        line('extra', 'Climb and landing', D['extra'], 'min', '', '0.0')
        line('reserve', 'Battery left at landing', D['reserve'], '', '', '0%')
        part('Results')
        line('gsd', 'Ground covered by one pixel', f'={at["height"]}*{at["pixel"]}/{at["focal"]}/10', 'cm', 'GSD = H p/f', '0.00')
        line('swath', 'Width of a picture', f'={at["gsd"]}/100*{at["px"]}', 'm', '', '0.0')
        line('spacing', 'Distance between lines', f'={at["swath"]}*(1-{at["overlap"]})', 'm', '', '0.0')
        line('lines', 'Survey lines', f'=ROUNDUP({at["width"]}/{at["spacing"]},0)+1', '', 'One line on each edge', '0')
        line('path', 'Path with turns', f'=({at["lines"]}*{at["length"]}+({at["lines"]}-1)*{at["turn"]})/1000', 'km', '', '0.0')
        line('flight', 'Flight time', f'={at["path"]}*1000/{at["speed"]}/60+{at["extra"]}', 'min', '', '0.0')
        line('time', 'Battery time with reserve', f'={at["flight"]}/(1-{at["reserve"]})', 'min', 'Compare with D-4', '0.0')
        part('Margins')
        line('m1', 'Margin on the pixel size', f'=({at["need_gsd"]}-{at["gsd"]})/{at["gsd"]}', '', 'Red means the requirement is not met', '0.0%')
        line('m2', 'Margin on the flight time', f'=({at["need_time"]}-{at["time"]})/{at["time"]}', '', 'Red means the requirement is not met', '0.0%')
    else:
        part('What the mission asks for')
        line('need_gsd', 'Ground covered by one pixel, at most', S['need_gsd'], 'm', 'Requirement S-2', '0')
        line('need_visit', 'Longest wait between two chances', S['need_visit'], 'days', 'Requirement S-4', '0')
        line('scar', 'Smallest scar on the map', S['scar'], 'ha', 'Requirement S-1', '0')
        line('scenes', 'Pictures sent home each day', S['scenes'], '', 'Requirement S-5', '0')
        part('Your first choices (sample values)')
        line('height', 'Height of the orbit', S['height'], 'km', 'Unit 3 decides this for good', '0')
        line('pixel', 'Pixel size', S['pixel'] * 1e6, 'µm', 'From the data sheet of a detector', '0.0')
        line('focal', 'Focal length of the lens', S['focal'] * 1000, 'mm', 'It has to fit inside a 3U CubeSat', '0')
        line('px', 'Pixels across a picture', S['px'], 'pixels', 'A square picture', '0')
        line('look', 'Largest angle to the side', S['look'], '°', '', '0')
        line('bands', 'Color bands', S['bands'], '', 'Near infrared and shortwave infrared', '0')
        line('bits', 'Bits for each pixel and band', S['bits'], '', '', '0')
        part('Constants')
        line('earth', 'Earth’s equatorial radius', S['earth'], 'km', '', '#,##0.000')
        line('mu', 'Earth’s gravitational parameter μ', S['mu'], 'km³/s²', '', '#,##0.0000')
        line('around', 'Length of the equator', S['around'], 'km', '', '#,##0')
        part('Results')
        line('gsd', 'Ground covered by one pixel', f'={at["height"]}*{at["pixel"]}/{at["focal"]}', 'm', 'GSD = H p/f, straight down', '0.0')
        line('swath', 'Width of a picture', f'={at["gsd"]}*{at["px"]}/1000', 'km', '', '0.0')
        line('pixels', 'Pixels on the smallest scar', f'={at["scar"]}*10000/{at["gsd"]}^2', '', '', '0')
        line('period', 'Time for one orbit', f'=2*PI()*SQRT(({at["earth"]}+{at["height"]})^3/{at["mu"]})/60', 'min', '', '0.0')
        line('orbits', 'Orbits each day', f'=1440/{at["period"]}', '', '', '0.0')
        line('reach', 'Reach to both sides', f'=2*{at["height"]}*TAN(RADIANS({at["look"]}))', 'km', 'Flat ground', '0')
        line('visit', 'Best time between two chances', f'={at["around"]}/{at["orbits"]}/{at["reach"]}', 'days', 'At the equator, without clouds. Compare with S-4', '0.0')
        line('day', 'Data each day', f'={at["px"]}^2*{at["bands"]}*{at["bits"]}/1000000*{at["scenes"]}', 'Mbit', 'Unit 5 finds a radio link for this', '0')
        part('Margins')
        line('m1', 'Margin on the pixel size', f'=({at["need_gsd"]}-{at["gsd"]})/{at["gsd"]}', '', 'Red means the requirement is not met', '0.0%')
        line('m2', 'Margin on the wait', f'=({at["need_visit"]}-{at["visit"]})/{at["visit"]}', '', 'Red means the requirement is not met', '0.0%')
    ws.conditional_formatting.add(f'{at["m1"]}:{at["m2"]}', CellIsRule(operator='lessThan', formula=['0'], font=Font(name='Arial', color='C00000', bold=True)))
    return at


def linked(p, no, text, at):
    """a requirement whose number lives on the First numbers or Mass budget sheet follows that cell"""
    n = lambda k, f='0': f'"&TEXT(\'First numbers\'!{at[k]},"{f}")&"'  # noqa: E731
    mass = '"&TEXT(\'Mass budget\'!$B$4,"0.0")&"'
    swap = ({'D-1': [('1.5 km', f'"&TEXT(\'First numbers\'!{at["length"]}/1000,"0.0")&" km'), ('600 m', n('width') + ' m')], 'D-2': [('3.0 cm', n('need_gsd', '0.0') + ' cm'), ('100 m', n('height') + ' m')],
             'D-4': [('40 min', n('need_time') + ' min'), ('18 m/s', n('speed') + ' m/s')], 'D-7': [('5.0 kg', mass + ' kg')]} if p is V.DRONE else
            {'S-1': [('200 ha', n('scar') + ' ha')], 'S-2': [('60 m', n('need_gsd') + ' m')], 'S-4': [('10 days', n('need_visit') + ' days')], 'S-5': [('20 pictures', n('scenes') + ' pictures')], 'S-6': [('5.0 kg', mass + ' kg')]})
    if no not in swap:
        return text
    for a, b in swap[no]:
        assert text.count(a) == 1, (no, a)
        text = text.replace(a, b)
    return f'="{text}"'.replace('&""&', '&')


def make(p):
    wb = Workbook()
    wb.remove(wb.active)
    ws = sheet(wb, 'Start here', f'Capstone workbook: {p["title"]}', 'Free self-study by Saving Planets. No credit and no degree. It covers all ten units. Every sheet reads from the ones before it.', (26, 90))
    rows = [('How to use it', 'The example design is filled in. Change the yellow cells to make it yours. Leave the white cells alone: they are formulas or labels.'),
            ('Mission', 'The need, the mission statement, the people, the mission story and the measures of success.'), ('Requirements', '10 to 15 requirements. Four columns check each one for you.'),
            ('First numbers', 'The arithmetic behind the requirements. Some requirement sentences take their number from here or from the mass budget.'), ('Mass budget', 'The mass of every part and the margin.'),
            ('Concepts to Margins', 'Units 2 to 6. A change on an early sheet shows up on every later one. “Margins” puts all results on one page for your review.'), ('Safety to Final', 'Units 7 to 10: hazards, plan, tests, proof and the numbers for your report.'), ('Checklist', 'The Unit 1 scoring guide. The other guides are on the course page.'), ('Learning log', 'What you taught yourself, and where.'), ('Safety', 'This is a paper design. Do not build, fly, launch or charge anything for this course.'),
            ('Values', 'Numbers without a named source are sample values. Rules are those of the United States, read on December 29, 2026.')]
    for i, (a, b) in enumerate(rows, 4):
        put(ws, f'A{i}', a, bold=True); put(ws, f'B{i}', b); height(ws, i, ((b, 90),))

    ws = sheet(wb, 'Mission', 'Mission', 'Steps 1 to 4 of the walk-through. Start with the problem, not with the vehicle.', (40, 80))
    r = 4
    for a, b in (('The problem', p['need']), ('Mission statement: who needs what, so that…', p['mission'])):
        put(ws, f'A{r}', a, bold=True); put(ws, f'B{r}', b, edit=True); height(ws, r, ((b, 80), (a, 40))); r += 1
    for title, rows in (('Goals', [(f'Goal {i}', g) for i, g in enumerate(p['goals'], 1)]), ('People and what they need', p['people']),
                        ('Mission story', [(f'Step {i}', t) for i, t in enumerate(p['conops'], 1)] + [('A bad day', p['bad'])]), ('Measures of success', p['moe'])):
        r += 1
        row(ws, r, (title, 'Value that counts as success' if title.startswith('Meas') else ''), head=True); r += 1
        for a, b in rows + ([('', ''), ('', '')] if title != 'Goals' else []):
            put(ws, f'A{r}', a, edit=not a.startswith(('Goal', 'Step', 'A bad'))); put(ws, f'B{r}', b, edit=True); height(ws, r, ((b, 80), (a, 40))); r += 1

    wr = sheet(wb, 'Requirements', 'Requirements', 'Step 6. One thought each, with “shall”, a number or a named standard, a source, a reason and a way to check it. The last four columns look at every row; they cannot tell whether the number is wise.',
               (9, 58, 20, 44, 16, 13, 18, 12, 14))
    wn = sheet(wb, 'First numbers', 'First numbers', 'Step 5. Change a yellow value and watch the results, the margins and the requirement sentences follow.', (44, 14, 11, 52))
    at = numbers(wn, p)
    row(wr, 4, ('No.', 'Requirement', 'Source', 'Reason', 'Check', 'Has “shall”', 'Word to avoid', 'Has a source', 'Check chosen'), head=True)
    lists = ';'.join(f'"{w}"' for w in WORDS)
    dv = DataValidation(type='list', formula1='"Test,Analysis,Inspection,Demonstration"', allow_blank=True)
    wr.add_data_validation(dv)
    for i in range(18):
        r = 5 + i
        a, b, s, why, v = p['reqs'][i] if i < len(p['reqs']) else ('',) * 5
        for col, x in zip('ABCDE', (a, linked(p, a, b, at) if a else '', s, why, v)):
            put(wr, f'{col}{r}', x or None, edit=True)
        dv.add(f'E{r}')
        put(wr, f'F{r}', f'=IF(B{r}="","",IF(ISNUMBER(SEARCH("shall",B{r})),"yes","missing"))')
        put(wr, f'G{r}', f'=IF(B{r}="","",IF(SUMPRODUCT(--ISNUMBER(SEARCH({{{lists}}},B{r})))>0,"look again","none"))')
        put(wr, f'H{r}', f'=IF(B{r}="","",IF(C{r}="","missing","yes"))')
        put(wr, f'I{r}', f'=IF(B{r}="","",IF(E{r}="","missing","yes"))')
        height(wr, r, ((b, 58), (why, 44), (s, 20)))
    put(wr, 'B24', 'Requirements written', bold=True); put(wr, 'C24', '=COUNTIF(F5:F22,"?*")', bold=True)
    put(wr, 'B25', 'Still to fix', bold=True); put(wr, 'C25', '=COUNTIF(F5:I22,"missing")+COUNTIF(G5:G22,"look again")', bold=True)
    put(wr, 'B26', 'Still to confirm (TBR)', bold=True); put(wr, 'C26', '=COUNTIF(B5:B22,"*TBR*")', bold=True)
    wr.conditional_formatting.add('F5:I22', FormulaRule(formula=['OR(F5="missing",F5="look again")'], font=Font(name='Arial', color='C00000', bold=True)))
    wr.freeze_panes = 'C5'

    M = V.D if p is V.DRONE else V.S
    ws = sheet(wb, 'Mass budget', 'Mass budget', 'Step 7. Estimate every main part. The margin turns red below 10%.', (40, 16, 60))
    row(ws, 4, ('Mass limit we set (kg)', M['alloc'], 'Yellow: change it here, and the mass requirement follows'))
    put(ws, 'B4', M['alloc'], edit=True, fmt='0.00')
    row(ws, 6, ('Part', 'Estimate (kg)', 'Where the estimate comes from'), head=True)
    for i in range(12):
        a, m = M['mass'][i] if i < len(M['mass']) else (None, None)
        put(ws, f'A{7 + i}', a, edit=True); put(ws, f'B{7 + i}', m, edit=True, fmt='0.00'); put(ws, f'C{7 + i}', 'Sample value' if a else None, edit=True)
    put(ws, 'A19', 'Total', bold=True); put(ws, 'B19', '=SUM(B7:B18)', bold=True, fmt='0.00'); put(ws, 'C19', None)
    put(ws, 'A20', 'Margin (A − E)/E', bold=True); put(ws, 'B20', '=IF(B19=0,"",(B4-B19)/B19)', bold=True, fmt='0.0%'); put(ws, 'C20', None)
    if p is V.SAT:
        put(ws, 'A21', 'Margin to the 3U limit of 6.00 kg'); put(ws, 'B21', '=IF(B19=0,"",(6-B19)/B19)', fmt='0.0%'); put(ws, 'C21', 'CubeSat Design Specification, Rev. 14.1, Table 1')
    ws.conditional_formatting.add('B20', CellIsRule(operator='lessThan', formula=['0.1'], font=Font(name='Arial', color='C00000', bold=True)))

    names = MORE.add(wb, p, at, sheet, put, row, height, GREY)
    MORE.later(wb, p, names, sheet, put, row, height, GREY)

    ws = sheet(wb, 'Checklist', 'Checklist for Unit 1', 'Mark each row “not yet”, “acceptable” or “excellent”. Aim for “acceptable” everywhere before you start Unit 2.', (24, 52, 58, 16))
    row(ws, 4, ('Part', 'Acceptable', 'Excellent', 'My mark'), head=True)
    dv = DataValidation(type='list', formula1='"not yet,acceptable,excellent"', allow_blank=True)
    ws.add_data_validation(dv)
    for i, (a, b, d) in enumerate(X.RUBRIC, 5):
        row(ws, i, (a, b, d)); put(ws, f'D{i}', 'not yet', edit=True); dv.add(f'D{i}'); height(ws, i, ((b, 52), (d, 58)))
    n = 4 + len(X.RUBRIC)
    put(ws, f'C{n + 2}', 'Rows that are at least acceptable', bold=True); put(ws, f'D{n + 2}', f'=COUNTIF(D5:D{n},"acceptable")+COUNTIF(D5:D{n},"excellent")', bold=True)

    ws = sheet(wb, 'Learning log', 'Learning log and team notes', 'Step 8. In every unit, note one thing that you taught yourself. The first row is an example.', (10, 46, 56, 30))
    row(ws, 4, ('Unit', 'What I learned', 'Where I learned it', 'Used for'), head=True)
    row(ws, 5, (1, 'What a ground sample distance is', 'Example 1.1 and the data sheet of a camera', 'D-2' if p is V.DRONE else 'S-2'), edit=True)
    height(ws, 5, (('Example 1.1 and the data sheet of a camera', 56),))
    for r in range(6, 21):
        row(ws, r, (None,) * 4, edit=True)
    row(ws, 23, ('', 'How we work', 'Our answer', ''), head=True)
    for i, t in enumerate(X.CHARTER, 24):
        row(ws, i, (None, t)); put(ws, f'C{i}', None, edit=True); put(ws, f'D{i}', None); height(ws, i, ((t, 46),))
    wb.properties.title, wb.properties.creator = f'Capstone workbook: {p["title"]}', 'Saving Planets'
    return wb


def main():
    OUT.mkdir(exist_ok=True)
    for p in V.PROJECTS:
        with tempfile.TemporaryDirectory() as t:
            a = Path(t) / p['file']
            make(p).save(a)
            subprocess.run(['soffice', '--headless', '--calc', '--convert-to', 'xlsx:Calc MS Excel 2007 XML', '--outdir', f'{t}/out', str(a)], check=True, capture_output=True)
            values = load_workbook(Path(t) / 'out' / p['file'], data_only=True)
            bad = [(ws.title, x.coordinate, x.value) for ws in values for r in ws.iter_rows() for x in r if isinstance(x.value, str) and x.value.startswith(('#', 'Err:'))]
            assert not bad, bad
            (OUT / p['file']).write_bytes((Path(t) / 'out' / p['file']).read_bytes())
        print(p['file'], (OUT / p['file']).stat().st_size)


if __name__ == '__main__':
    main()
