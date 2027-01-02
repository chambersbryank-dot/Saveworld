"""Checks for the three task/answer alignment defects in issue #1059.

The source row and rendered copies must contain the same corrected evidence in
the question/key/rubric section, not merely somewhere in the document.
"""
import json
import re
import shutil
from pathlib import Path


SHEETS = ("Mangroves", "Tubbataha_Reefs", "Surfrider_Foundation")


def _part(text, start, end):
    # Some rendered task titles include prefixes. The answer keys use bare
    # 'Task N', and the student tasks precede the Answer Key heading.
    i = text.find(start)
    if i < 0:
        return ""
    i += len(start)
    j = text.find(end, i)
    return text[i:j] if j >= 0 else ""


def check_task_alignment(root, sheet):
    from teacher_sheet_numbers_check import flat, html_sheet_text, pdf_text

    problems = []
    def require(label, text, *terms):
        for term in terms:
            if flat(term) not in flat(text):
                problems.append(f"{sheet}-ITEM: {label} missing {term!r}")
    def forbid(label, text, *terms):
        for term in terms:
            if flat(term) in flat(text):
                problems.append(f"{sheet}-ITEM: {label} stale {term!r}")

    root = Path(root)
    src = root / f"data/teacher-sheets/en/{sheet}.json"
    page = root / f"{sheet}.html"
    pdf = root / f"assets/teacher-sheets/{sheet}-teacher-sheet.pdf"
    if not all(p.is_file() for p in (src,page,pdf)) or not shutil.which("pdftotext"):
        return [f"{sheet}-ITEM: source, page, PDF and pdftotext required"]
    d = json.loads(src.read_text(encoding="utf-8"))
    bg = " ".join(r[1] for r in d["background"])
    tasks = dict(d["tasks"])
    key = dict(d["answers"])
    rubric = " ".join(" ".join(r) for r in d["rubric"]["rows"])
    table = " ".join(" ".join(r) for r in d["data_table"]["rows"])
    if sheet == "Mangroves":
        require("source Task 1.1", tasks["Task 1: lower bounds and tides"][0],
                "At least 46", "strict lower bound", "reference value")
        require("source Task 1 key", key["Task 1"], "46 × 250 million = 11,500 million",
                "exceeds $11.5 billion", "17.7 percent", "actual worldwide share cannot be inferred")
        require("source rubric",rubric,"More than $11.5 billion","actual worldwide share unknown")
        for phrase in ("2-D hydrodynamic analyses coupled with economic models","to estimate","if they were lost"):
            require("source background",bg,phrase)
            require("source Task 2 key",key["Task 2"],'"'+phrase+'"')
        require("source Task 2 key",key["Task 2"],"estimate of property damage avoided")
        forbid("source Task 2 key",key["Task 2"],"probabilistic, process-based valuation")
        forbid("source Task 1 key",key["Task 1"],"$11.25 billion","at least about 17 percent")
    elif sheet=="Tubbataha_Reefs":
        require("source Task 3.1",tasks["Task 3: two sources, two numbers"][0],"in the background and data table")
        require("source background",bg,"96,828 hectares")
        require("source table",table,"130,028")
        require("source Task 3 key",key["Task 3"],"96,828 hectares","130,028 hectares")
    elif sheet=="Surfrider_Foundation":
        require("source Task 2.2",tasks["Task 2: the top ten"][1],"Assume for practice","conditional lower bound")
        require("source Task 2 key",key["Task 2"],"196,283 ÷ 0.25 = 785,132","conditional lower bound","not the actual minimum","may be rounded")
        require("source rubric",rubric,"conditional lower bound (not the actual minimum)")
        for phrase in ("bring volunteers into coastal conservation","practical lessons about pollution","California’s plastic bag ban"):
            # 'brings' in the background, 'bring' in answer are grammatical.
            require("source background",bg,phrase.replace("bring volunteers","brings volunteers"))
            require("source Task 3 key",key["Task 3"],phrase)
        require("source Task 3.2",tasks["Task 3: scale and purpose"][1],"two reasons from the background")
        forbid("source Task 2 key",key["Task 2"],"cataloged items at the smallest")
    # Require the item itself in the corresponding rendered section, not any
    # repeated number elsewhere. Footer text and source superscripts can
    # interrupt layout lines, so use stable phrases within the relevant section.
    raw = page.read_text(encoding="utf-8")
    copies=((page.name,flat(html_sheet_text(raw) or "")),(pdf.name,flat(pdf_text(pdf))))
    for label, text in copies:
        if not text:
            problems.append(f"{sheet}-ITEM: {label} empty teacher-sheet text")
            continue
        before, sep, after = text.partition("Answer Key")
        if not sep:
            problems.append(f"{sheet}-ITEM: {label} missing Answer Key")
            continue
        if sheet=="Mangroves":
            rendered_bg=_part(before,"Teacher background","Words to teach")
            require(label+" background",rendered_bg,"2-D hydrodynamic analyses coupled with economic models","to estimate","if they were lost")
            q1=_part(before,"Task 1: lower bounds and tides","Task 2: what does the number mean?")
            a1=_part(after,"Task 1","Task 2")
            a2=_part(after,"Task 2","Task 3")
            require(label+" Task 1.1",q1,"At least 46","strict lower bound","reference value")
            require(label+" Task 1 key",a1,"46 × 250 million = 11,500 million","exceeds $11.5 billion","17.7 percent","actual worldwide share cannot be inferred")
            require(label+" Task 2 key",a2,"2-D hydrodynamic analyses coupled with economic models","to estimate","if they were lost","estimate of property damage avoided")
            forbid(label+" Task 2 key",a2,"probabilistic, process-based valuation")
            forbid(label+" Task 1 key",a1,"$11.25 billion")
            require(label+" rubric",_part(after,"How to assess it","Sources and further reading"),"More than $11.5 billion","17.7 percent")
        elif sheet=="Tubbataha_Reefs":
            rendered_bg=_part(before,"Teacher background","Words to teach")
            require(label+" background",rendered_bg,"96,828 hectares")
            require(label+" data table",_part(before,"Student tasks","Task 1: units and ratios"),"130,028")
            q3=_part(before,"Task 3: two sources, two numbers","Exit task:")
            a3=_part(after,"Task 3","Exit task")
            require(label+" Task 3.1",q3,"in the background and data table")
            require(label+" Task 3 key",a3,"96,828 hectares","130,028 hectares")
        elif sheet=="Surfrider_Foundation":
            rendered_bg=_part(before,"Teacher background","Words to teach")
            require(label+" background",rendered_bg,"brings volunteers into coastal conservation","practical lessons about pollution","California’s plastic bag ban")
            q2=_part(before,"Task 2: the top ten","Task 3: scale and purpose")
            a2=_part(after,"Task 2","Task 3")
            a3=_part(after,"Task 3","Exit task")
            require(label+" Task 2.2",q2,"Assume for practice","conditional lower bound")
            require(label+" Task 2 key",a2,"196,283 ÷ 0.25 = 785,132","conditional lower bound","not the actual minimum","may be rounded")
            require(label+" Task 3 key",a3,"bring volunteers into coastal conservation","practical lessons about pollution","California’s plastic bag ban")
            forbid(label+" Task 2 key",a2,"cataloged items at the smallest")
            require(label+" rubric",_part(after,"How to assess it","Sources and further reading"),"conditional lower bound")
    return problems
