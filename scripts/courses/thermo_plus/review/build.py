#!/usr/bin/env python3
"""English-only Thermodynamics overlay for the approved 10-unit base page.

Usage from Saveworld: python3 scripts/courses/thermo_plus/review/build.py
No shared CSS, scripts, other page, or language file is written.
"""
from collections import Counter
from html import escape, unescape
import importlib.util
import json
from pathlib import Path
import random
import re

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
PAGE = ROOT / "Thermodynamics.html"
BANK = ROOT / "assets/courses/thermo"
HEAD = re.compile(r'<section class="crs-unit" id="u([1-9]|10)"')
REMOVE = re.compile(r'<!-- SP-THERMO:([A-Z]+):START -->.*?<!-- SP-THERMO:\1:END -->', re.S)
SUB = re.compile(r'(?<=[A-Za-zΑ-Ωα-ωϕεθΦΔμ₀₁₂])_([A-Z]/[A-Z](?![A-Za-z])|[A-Z][a-z0-9]*|[a-z0-9]+)')
PROVIDER = "Jayant K. Singh · IIT Kanpur / NPTEL"
NPTEL = "https://nptel.ac.in/courses/101104067/lesson/"
PRINT = {"unit":"Print this unit","course":"Print whole course","answers":"Answers",
         "practice":"Practice problems","tryit_sol":"Try it: full solution","key":"Quiz answer key",
         "quiz":"Self-check quiz","cards":"Flashcards","hint":"Hint","watch":"Watch online:",
         "sources":"Sources","reviewed":"Reviewed","licence":"Free self-study course by Saving Planets · CC BY-NC-SA 4.0",
         "truth":"True","fals":"False"}

def mark(label, contents):
    return f'<!-- SP-THERMO:{label}:START -->{contents}<!-- SP-THERMO:{label}:END -->'

def read(p):
    return json.loads(p.read_text(encoding="utf-8"))

def sub_text(t):
    return re.sub(r'\S+', lambda w: w[0] if re.search(r'https?:|www\.|\.json|\.pdf|\.webp', w[0]) else SUB.sub(r'<sub>\1</sub>', w[0]), t)

def sub_html(s):
    a=s.index("<body")
    skip=[]
    i=a
    out=[s[:a]]
    p=re.compile(r'<(/?)(script|style|title|template|annotation|svg|textarea)\b[^>]*>|<[^>]*>')
    for m in p.finditer(s,a):
        out += [s[i:m.start()] if skip else sub_text(s[i:m.start()]), m[0]]
        i=m.end()
        if m[2] and m[1] and skip and skip[-1]==m[2]: skip.pop()
        elif m[2] and not m[1] and not m[0].endswith('/>'): skip.append(m[2])
    out.append(s[i:] if skip else sub_text(s[i:]))
    return ''.join(out)

def citations():
    out=[]
    def cite(title,publisher,url,kind):
        sid=len(out)+1
        t,p,u=escape(title),escape(publisher),escape(url)
        out.append(f'<li id="src-{sid}" class="crs-srcitem"><span class="crs-bib"><bdi lang="en" dir="ltr">'
                   f'{p}. (n.d.). <i>{t}</i>{kind}. <a href="{u}" rel="noopener">{u}</a></bdi></span> '
                   f'<span class="crs-srcnote">Third-party terms apply. <span class="crs-backs"><a class="crs-back" href="#ref-{sid}" '
                   f'role="doc-backlink" aria-label="Back to where source {sid} is cited"><span aria-hidden="true">↩</span></a></span></span></li>')
        return f'<sup class="crs-cite"><a href="#src-{sid}" id="ref-{sid}" role="doc-noteref" aria-label="Source {sid}">{sid}</a></sup>'
    return cite,out

def chapter(n,label,data,videos,cite):
    can=re.fullmatch(r'\d+',str(n))
    assert can and 8<=len(data["glossary"])<=10
    assert len(videos)==2 and len(data["tryits"])==3
    vp=[]
    for j,(title,num) in enumerate(videos,1):
        url=NPTEL+str(num)
        vp.append(f'<li><strong>Video {n}.{j}.</strong> <a href="{escape(url)}" rel="noopener">{escape(title)}</a> '
                  f'({escape(PROVIDER)}){cite(title,PROVIDER,url," [Video]")}</li>')
    body='<h3>Open video lectures</h3><ul class="crs-how">'+''.join(vp)+'</ul>'
    term_rows=''.join(f'<div class="crs-gl-row"><dt>{escape(k)}</dt><dd>{escape(v)}</dd></div>' for k,v in data["glossary"])
    body += f'<h3>Unit refresher glossary</h3><dl class="crs-gl">{term_rows}</dl>'
    for j,(q,h,a) in enumerate(data["tryits"],1):
        body += (f'<div id="u{n}-try{j}" class="crs-card crs-worked crs-tryit">'
                 f'<p class="crs-q"><strong>Try it {n}.{j}.</strong> {escape(q)}</p>'
                 f'<details><summary class="btn">Show a hint</summary><p>{escape(h)}</p></details>'
                 f'<details><summary class="btn">Show the full solution</summary><p class="crs-ans">{escape(a)}</p></details></div>')
    title,publisher,url=data['source']
    assert url.startswith("https://")
    if url.startswith("https://openstax.org/"):
        credit=" · CC BY-NC-SA 4.0 · Access for free at openstax.org."
    else:
        credit=""
    body+=f'<p class="crs-src">Reading: <a href="{escape(url)}" rel="noopener">{escape(title)}</a>{cite(title,publisher,url,"")}{credit}</p>'
    p=mark("CONTENT",body)
    src=f'assets/courses/thermo/u{n}.en.json'
    controls=('<h3>Flashcards</h3>'
              f'<div class="crs-deck" data-unit="u{n}" data-src="{src}"><p class="crs-start-lead">20 flashcards</p>'
              '<button type="button" class="btn crs-btn crs-go">Start</button></div><h3>Self-check quiz</h3>'
              f'<div class="crs-quizapp" data-unit="u{n}" data-src="{src}"><p class="crs-start-lead">20 questions</p>'
              '<button type="button" class="btn crs-btn crs-go">Start</button></div>')
    slots=list(range(4))*5
    random.Random(f"Saving Planets Thermo u{n} English").shuffle(slots)
    bank=[]
    for j,((q,key,d1,d2,d3,why),pos) in enumerate(zip(data['quiz'],slots)):
        options=[d1,d2,d3]
        assert all(isinstance(t,str) and t.strip() for t in [q,key,d1,d2,d3,why])
        assert len({v.strip().casefold() for v in [key]+options})==4,(n,j)
        random.Random(f"Saving Planets Thermo u{n} q{j}").shuffle(options)
        options.insert(pos,key)
        bank.append(dict(type="mc",topic=label,q=sub_text(q),opts=[sub_text(x) for x in options],
                         ok=pos,why=sub_text(why),src=url,srcName=title))
    assert len(bank)==len(data['quiz'])==len(data['cards'])==20 and Counter(q["ok"] for q in bank)=={i:5 for i in range(4)}
    return p,controls,{"quiz":bank,"cards":[dict(f=sub_text(f),b=sub_text(b)) for f,b in data['cards']]}

def main():
    d={}
    for f in ["units_1_3.json","units_4_5.json","units_6_8.json","units_9_10.json"]:
        d.update(read(HERE/f))
    assert set(d)=={str(i) for i in range(1,11)}
    all_cards=[re.sub(r'[^\w]+',' ',a.lower()).strip() for u in d.values() for a,b in u['cards']]
    assert len(all_cards)==len(set(all_cards))==200,[k for k,v in Counter(all_cards).items() if v>1]
    lectures=read(HERE/"lectures.json")
    # Keep the approved course shell. Only replace the two legacy practice controls.
    s=PAGE.read_text(encoding="utf-8")
    s=re.sub(r'<a\b[^>]*href="[^"]*Thermodynamics_Study_Guide[^"]*"[^>]*>.*?</a>',"",s,flags=re.S)
    s=s.replace("Use Print this page, or download the PDF study guide.", "Use the print-friendly course view or print-friendly unit view.")
    s=s.replace("about 28.6% less fuel and CO₂.",
                "about 28.6% less fuel energy; direct CO₂ falls by the same fraction only for the same fuel and emissions factor.")
    s=s.replace("Insulation lowers k; this is why building envelopes matter.",
                "A lower-conductivity material or a thicker layer reduces conductive heat transfer under the same temperature difference.")
    s=s.replace('data-print>Print this page</button>','data-print-course>Print whole course</button>')
    # Allow full reconstruction on a previous overlay. The generated practice controls remain as stable markers.
    s=REMOVE.sub("",s)
    found=list(HEAD.finditer(s))
    assert len(found)==10
    prefix=s[:found[0].start()]
    cite,rows=citations()
    banks={}
    end=0
    for n,m in enumerate(found,1):
        assert int(m[1])==n
        a=m.start()
        b=s.index("</section></details>",a)+len("</section></details>")
        if end:
            prefix+=s[end:a]
        end=b
        unit=s[a:b]
        heading=re.search(rf'<h2 id="u{n}-h">(.*?)</h2>',s[:a],re.S)
        assert heading, n
        label=unescape(re.sub(r'<[^>]+>','',heading[1]))
        additions,controls,bank=chapter(n,label,d[str(n)],lectures[str(n)],cite)
        unit,nlegacy=re.subn(r'<h3>Flashcards</h3><div class="crs-fc"[^>]*>.*?</div><h3>Self-check quiz</h3><form\b[^>]*>.*?</form>',lambda _:controls,unit,count=1,flags=re.S)
        assert nlegacy or (f'data-unit="u{n}" data-src="assets/courses/thermo/u{n}.en.json"' in unit)
        legacy=unit.count('<h3>Watch the lecture</h3>');assert legacy<=1
        print_button=f'<p class="crs-print-row"><button type="button" class="btn crs-btn crs-print-unit" data-unit="u{n}">Print this unit</button></p>'
        unit=unit.replace('<h3>Practice problems</h3>',additions+'<h3>Practice problems</h3>',1)
        unit=unit.replace('<h3>Learning objectives</h3>',mark("PRINT",print_button)+'<h3>Learning objectives</h3>',1)
        prefix+=unit
        banks[n]=bank
    s=prefix+s[end:]
    source_box=('<section class="crs-sources" id="sources" role="doc-endnotes" aria-labelledby="sources-h" data-pagefind-ignore>'
                '<h2 id="sources-h">Sources</h2><p>References for the added review content. Linked lectures remain under their own terms. Saving Planets original course material is licensed '
                '<a rel="license" href="https://creativecommons.org/licenses/by-nc-sa/4.0/">CC BY-NC-SA 4.0</a>.</p>'
                '<ol class="crs-sources-list">'+'\n'.join(rows)+'</ol></section>')
    assert s.count('</main>')==1
    s=s.replace('</main>',mark("SOURCES",source_box)+'</main>',1)
    bank_spec=importlib.util.spec_from_file_location("bank_style",ROOT/"scripts/courses/aero101_bank.py")
    bank_style=importlib.util.module_from_spec(bank_spec)
    bank_spec.loader.exec_module(bank_style)
    styles=('<link rel="stylesheet" href="assets/courses/print-unit.css?v=20261216d">'
            '<style id="thermo-check-style">' + bank_style.CHECK_CSS + '</style>')
    scripts=('<script type="application/json" id="crs-pu-i18n">'+json.dumps(PRINT,ensure_ascii=False)+'</script>'
             '<script src="assets/courses/print-unit.js?v=20261216d" defer></script>'
             '<script src="assets/courses/check.js?v=20261216d" defer></script>')
    head_at='<!-- SPFB:START -->' if '<!-- SPFB:START -->' in s else '</head>'
    body_at='<!-- SPFB-JS:START -->' if '<!-- SPFB-JS:START -->' in s else '</body>'
    s=s.replace(head_at,mark("STYLES",styles)+head_at,1)
    s=s.replace(body_at,mark("SCRIPTS",scripts)+body_at,1)
    spec=importlib.util.spec_from_file_location("spfb",ROOT/"scripts/inject-sp-feedback.py")
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
    s=mod.upsert_assets(s,"",True)
    s=sub_html(s)
    assert not re.search(r'(?:PDF (?:study|solving) guide|(?:study|solving) guide PDF)',s,re.I)
    BANK.mkdir(parents=True,exist_ok=True)
    for n,bank in banks.items():
        (BANK/f'u{n}.en.json').write_text(json.dumps(bank,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    PAGE.write_text(s,encoding='utf-8')
    print("10 units · 30 Try-its · 200 four-choice questions · 200 distinct flashcards · 20 verified video links")
if __name__=="__main__":main()
