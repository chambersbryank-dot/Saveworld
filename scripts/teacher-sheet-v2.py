#!/usr/bin/env python3
"""Teacher sheet v2 (Dec 6, 2026 pilot, English only). Renders the new Tes-template structure into the
For Teachers block of a topic page, from data/teacher-sheets/en/<Page>.json.

Content uses semantic markup and ts-* class names so the teacher-page restyle can style it. A small standing
print rule (in a <style> the generator inserts) starts the Answer Key at the top of a new printed page, so
future sheets inherit that without editing shared CSS. The generated STANDARDS block is kept verbatim.
The For Teachers block stays between <!-- TEACHER:START --> and <!-- TEACHER:END -->, with id="teachers",
class "teacher-box" and a .teacher-actions paragraph, so batchb.js (print, email, ?sheet=1 view, related
sheets) keeps working unchanged.

Usage: python3 scripts/teacher-sheet-v2.py [Page.html ...]   (default: every file in data/teacher-sheets/en)
Idempotent."""
import json, re, sys, os, html, glob
E = lambda s: html.escape(str(s), quote=True)
def refs(s):
    return re.sub(r'\[(\d+)\]', r'<a class="ts-ref" href="#ts-src-\1">[\1]</a>', E(s))
def table(head, rows, cls='ts-table', caption=None):
    o = [f'<div class="ts-table-wrap"><table class="{cls}">']
    if caption: o.append(f'<caption>{refs(caption)}</caption>')
    o.append('<thead><tr>' + ''.join(f'<th scope="col">{E(h)}</th>' for h in head) + '</tr></thead><tbody>')
    for r in rows:
        o.append('<tr>' + f'<th scope="row">{refs(r[0])}</th>' + ''.join(f'<td>{refs(c)}</td>' for c in r[1:]) + '</tr>')
    o.append('</tbody></table></div>')
    return ''.join(o)
def ul(items, tag='ul', cls=''):
    c = f' class="{cls}"' if cls else ''
    return f'<{tag}{c}>' + ''.join(f'<li>{refs(i)}</li>' for i in items) + f'</{tag}>'

# Standing labels and print rule (Dec 6, 2026): the Answer Key is a clear heading and starts a new printed page.
# Translations are used when a sheet is built in that language; English pages stay in English.
ANSWER_KEY_LABEL = {
    'en': 'Answer Key',
    'es': 'Clave de respuestas',
    'fr': 'Corrigé',
    'it': 'Chiave delle risposte',
    'he': 'מפתח תשובות',
    'ar': 'مفتاح الإجابات',
}
TS_PRINT_CSS = (
    '<style>\n'
    '@media print {\n'
    '  .ts-key { break-before: page; page-break-before: always; }\n'
    '  .ts-key > h3 { break-after: avoid; page-break-after: avoid; }\n'
    '}\n'
    '</style>'
)
def sheet_lang(page='', d=None):
    if d and d.get('lang') in ANSWER_KEY_LABEL:
        return d['lang']
    top = page.replace('\\', '/').split('/')[0] if page else ''
    if top in ANSWER_KEY_LABEL:
        return top
    return 'en'
def answer_key_label(page='', d=None):
    if d and d.get('answer_key_label'):
        return d['answer_key_label']
    return ANSWER_KEY_LABEL[sheet_lang(page, d)]

def render(d, head_html, actions_html, standards_html, pdf_href=None, base='', page=''):
    o = [head_html]
    o.append(f'<p class="ts-kicker">Teacher sheet</p><p class="ts-title"><strong>{E(d["title"])}</strong></p>')
    o.append(f'<p class="ts-lead">{refs(d["lead"])}</p>')
    o.append(actions_html)
    if pdf_href:
        o.append(f'<p class="ts-download"><a href="{E(pdf_href)}" download>Download the teacher sheet (PDF)</a></p>')
    o.append('<div class="ts-made" role="note"><h3>How this sheet was made and checked</h3>'
             '<p>Written and structured by Saving Planets, with SI support for research and first drafts. Every fact is traced to a numbered source in Sources and further reading. '
             'Before release, the sheet is reviewed for classroom use and curriculum fit by Saving Planets curriculum staff (Co-founder; STEM Curriculum Specialist). '
             'They review and assist with curriculum buildout. They are not the authors of the science.</p>'
             f'<p class="ts-meta">Version {E(d["version"])}. Sources checked {E(d["sources_checked"])}. Review by a person: pending.</p></div>')
    o.append('<h3>At a glance</h3>' + table(['Item', 'Details'], d['glance'], 'ts-table ts-glance'))
    o.append('<h3>Big question and learning goals</h3>')
    o.append(f'<p class="ts-bigq"><strong>Big question:</strong> {refs(d["big_question"])}</p>')
    o.append('<p>By the end of the lesson, students will be able to:</p>' + ul(d['goals'], 'ol'))
    o.append('<p>Success criteria, in student words:</p>' + ul(d['success']))
    o.append('<h3>Teacher background</h3>')
    for h, p in d['background']:
        o.append(f'<h4>{E(h)}</h4><p>{refs(p)}</p>')
    o.append('<h4>Words to teach</h4>' + table(['Word', 'Student-friendly meaning', 'Source'], d['words']))
    o.append('<h4>Common mistakes and how to fix them</h4>' + ul(d['mistakes']))
    o.append(f'<p class="ts-prereq"><strong>Skills students should already have:</strong> {refs(d["prereq"])}</p>')
    o.append(f'<h3>Lesson plan: {d["plan_minutes"]} minutes</h3>')
    o.append(table(['Stage', 'Minutes', 'What the teacher does', 'What students do and what you see'], d['plan'], 'ts-table ts-plan'))
    o.append('<h4>Before class</h4>' + ul(d['prep']))
    o.append(f'<h4>If you have less time</h4><p>{refs(d["short"])}</p>')
    o.append('<h3>Student tasks</h3>')
    o.append(f'<p class="ts-data-note">{refs(d["tasks_intro"])}</p>')
    dt = d['data_table']
    if 'row' in dt:
        o.append(table(dt['head'], [dt['row']], 'ts-table ts-data'))
    else:
        o.append(table(dt['head'], dt['rows'], 'ts-table ts-data'))
    if d.get('alert_table'):
        a = d['alert_table']; o.append(table(a['head'], a['rows'], 'ts-table ts-ref-table', a.get('caption')))
    for h, qs in d['tasks']:
        o.append(f'<h4>{E(h)}</h4>' + ul(qs, 'ol', 'ts-questions'))
    o.append(TS_PRINT_CSS)
    o.append(f'<div class="ts-key"><h3>{E(answer_key_label(page, d))}</h3>')
    for h, p in d['answers']:
        o.append(f'<h4>{E(h)}</h4><p>{refs(p)}</p>')
    o.append('</div>')
    o.append('<h3>Support, challenge and access</h3>' + table(['Need', 'What to offer'], d['support']))
    o.append('<h3>How to assess it</h3>' + table(d['rubric']['head'], d['rubric']['rows'], 'ts-table ts-rubric'))
    o.append('<h3>How this helps save planets</h3><div class="ts-planet">'
             f'<p><strong>For people:</strong> {refs(d["planet"]["people"])}</p>'
             f'<p><strong>For nature:</strong> {refs(d["planet"]["nature"])}</p></div>')
    o.append('<h3>How this lesson fits the standards</h3>')
    o.append(table(['Standard', 'Official wording', 'How well it fits', 'What is and is not covered'], d['alignment'], 'ts-table ts-align'))
    o.append(f'<p class="ts-align-note">{refs(d["alignment_note"])}</p>')
    o.append(standards_html + '<!-- STD-SLOT -->')
    o.append('<h3 id="ts-sources">Sources and further reading</h3>')
    o.append(f'<p>Each source was opened and checked on {E(d["sources_checked"])}. Source numbers match the brackets on this sheet. This sheet was not reviewed or endorsed by NOAA, NASA, or the NGSS or Common Core organizations.</p><ol class="ts-sources">')
    for i, (t, c, u, lic) in enumerate(d['sources'], 1):
        o.append(f'<li id="ts-src-{i}">&ldquo;{E(t)},&rdquo; {E(c)}. <a href="{E(u)}" target="_blank" rel="noopener">{E(u)}</a>. {E(lic)}.</li>')
    o.append('</ol>')
    if d.get('site_links'):
        o.append('<h4>On savingplanets.com</h4>' + '<ul class="ts-site-links">' + ''.join(f'<li><a href="{E(base + u)}">{E(t)}{(" (" + E(base + u) + ")") if base else ""}</a></li>' for t, u in d['site_links']) + '</ul>')
    if d.get('further'):
        o.append(f'<p>{refs(d["further"])}</p>')
    o.append('<div class="ts-review" role="note"><h3>Curriculum review</h3>'
             '<p>Before release, this sheet is reviewed for classroom use and curriculum fit by Saving Planets curriculum staff (Co-founder; STEM Curriculum Specialist). They review and assist with curriculum buildout. They are not the authors of the science.</p>'
             + table(['Step', 'Who', 'Date', 'Notes'], [
                 ['Draft and source check', 'SI tools', d['sources_checked'], 'Figures traced to the numbered sources. Not yet checked by a person.'],
                 ['Fact check by a person', '', '', ''],
                 ['Curriculum review', 'Saving Planets curriculum staff (Co-founder; STEM Curriculum Specialist)', '', 'Classroom use and curriculum fit.'],
                 ['Founder approval', '', '', ''],
                 ['Classroom trial', '', '', 'Not yet trialed.']], 'ts-table ts-log')
             + '<p>Tried this in class? Tell us how it went, or what to fix, through the <a href="' + base + 'Contact.html#dept-teachers">Teachers and Schools section of the Contact page</a>' + (' (' + base + 'Contact.html#dept-teachers)' if base else '') + '. Corrections are credited.</p></div>')
    return ''.join(o)

def standards_block(page):
    """Same output as build-standards.py block('en', page), so the two scripts agree."""
    D = json.load(open('assets/data/standards.json', encoding='utf8'))
    cs = D['pages'].get(page)
    if not cs: return None
    lis = ''.join(f'<li><a href="{D["codes"][c]["url"]}" target="_blank" rel="noopener"><strong>{E(c.replace("CCSS.ELA-LITERACY.", "CCSS "))}</strong></a> <span class="std-band">(Grade {D["codes"][c]["band"]})</span> <span lang="en">{E(D["codes"][c]["text"])}</span></li>' for c in cs)
    return ('<!-- STANDARDS:START --><div class="std-box"><h3>Standards Alignment</h3><p class="std-note">U.S. Next Generation Science Standards (NGSS) and Common Core. Official text, in English.</p>'
            f'<ul class="std-list">{lis}</ul></div><!-- STANDARDS:END -->')

def pdf_path(page):
    return 'assets/teacher-sheets/' + page.replace('.html', '') + '-teacher-sheet.pdf'

def apply(page):
    d = json.load(open(f'data/teacher-sheets/en/{page.replace(".html", "")}.json', encoding='utf8'))
    src = open(page, encoding='utf8').read()
    m = re.search(r'(<!-- TEACHER:START -->)(.*?)(<!-- TEACHER:END -->)', src, re.S)
    if not m: raise SystemExit(f'{page}: no TEACHER block')
    block = m.group(2)
    sec = re.match(r'\s*(<section[^>]*>)', block).group(1)
    if 'ts-v2' not in sec: sec = sec.replace('class="', 'class="ts-v2 ', 1)
    h2 = re.search(r'<h2[^>]*>.*?</h2>\s*(<p class="sol-top">.*?</p>)?', block, re.S).group(0)
    act = re.search(r'<p class="teacher-actions">.*?</p>', block, re.S)
    actions = act.group(0) if act else '<p class="teacher-actions"><a href="Teachers.html">All teacher sheets</a></p>'
    std = re.search(r'<!-- STANDARDS:START -->.*?<!-- STANDARDS:END -->', block, re.S)
    std = std.group(0) if std else ''
    std = standards_block(page) or std
    pdf = pdf_path(page)
    new = sec + '\n' + render(d, h2, actions, std, pdf if os.path.exists(pdf) else None, page=page) + '</section>'
    out = src[:m.start(2)] + new + src[m.end(2):]
    if out != src:
        open(page, 'w', encoding='utf8').write(out); print('updated', page)
    else: print('unchanged', page)

if __name__ == '__main__':
    pages = sys.argv[1:] or [os.path.basename(p).replace('.json', '.html') for p in sorted(glob.glob('data/teacher-sheets/en/*.json'))]
    for p in pages: apply(p)
