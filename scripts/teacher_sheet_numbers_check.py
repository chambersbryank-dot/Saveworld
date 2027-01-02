#!/usr/bin/env python3
"""Teacher-sheet number and correction-ledger check (Chief of Staff, Dec 29, 2026).

Why: teacher-sheet calculation errors kept being "found again" because corrections were
found but never applied, or applied in only some copies (English site copy, Tes edition,
Arabic/Spanish/Italian editions, the HTML For Teachers block, the Word files). This script
reads every copy of every sheet that is in the repository and reports:

  (a) consistency: worked equations ("a op b = c") and ledger values that differ between
      copies or editions of the same sheet;
  (b) recomputation: every worked equation in every copy is recomputed from its own
      operands, and every answer spec in data/teacher-sheets/answer-specs/<Sheet>.json
      (inputs + formula + expected value + tolerance) is recomputed from first principles
      and looked for in every copy;
  (c) ledger: every open entry in data/teacher-sheets/corrections-ledger.json whose wrong
      value still appears in any copy (on this checkout, or on an unmerged branch copy);
  (d) released manifest: sha256 of every teacher-sheet PDF against
      data/teacher-sheets/released-manifest.json.

Modes
  --report   print the report and always exit 0 (non-blocking)
  --strict   exit 1 if any ledger, spec, equation or manifest problem is found
  --allow-open-list  with --strict, ignore findings for OPEN ledger IDs on
             data/teacher-sheets/strict-open-allow-list.json (the list may only shrink)
  --json F   also write the full machine-readable report to F
  --root D   repository root (default: the parent of this script's folder)
  --sheet S  check one sheet only (repeatable), for per-sheet release batches

Standard library only, plus the pdftotext binary (poppler-utils) for PDF text.
It never edits any file.
"""
import argparse
import ast
import hashlib
import html
import json
import os
import re
import shutil
import subprocess
import sys
import unicodedata
import zipfile
from collections import defaultdict
from pathlib import Path

LANGS = ("en", "ar", "es", "it", "fr", "he")
BIDI = re.compile("[\u200e\u200f\u202a-\u202e\u2066-\u2069\u061c]")
ARABIC_DIGITS = str.maketrans("٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹", "01234567890123456789")


# ---------------------------------------------------------------- text loading
SUPS = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹", "0123456789")


def normalize(text):
    # Keep exponents readable: NFKC would turn 0.988⁵ into 0.9885.
    text = re.sub("[⁰¹²³⁴⁵⁶⁷⁸⁹]+", lambda m: "^" + m.group(0).translate(SUPS), text)
    text = unicodedata.normalize("NFKC", text)
    text = BIDI.sub("", text)
    text = text.translate(ARABIC_DIGITS)
    text = text.replace("\u00a0", " ").replace("\u202f", " ").replace("\u2009", " ")
    text = text.replace("\u2212", "-").replace("\u2013", "-")
    return text


def flat(text):
    return re.sub(r"\s+", " ", normalize(text))


class PdfReadError(Exception):
    """pdftotext failed or returned no text. An unread PDF must not look clean."""


def pdf_text(data_or_path):
    if isinstance(data_or_path, (bytes, bytearray)):
        p = subprocess.run(["pdftotext", "-layout", "-", "-"], input=data_or_path, capture_output=True)
        label = "PDF bytes"
    else:
        p = subprocess.run(["pdftotext", "-layout", str(data_or_path), "-"], capture_output=True)
        label = str(data_or_path)
    if p.returncode != 0:
        err = p.stderr.decode("utf-8", "replace").strip() or f"exit {p.returncode}"
        raise PdfReadError(f"{label}: pdftotext failed ({err})")
    text = p.stdout.decode("utf-8", "replace")
    if not text.strip():
        raise PdfReadError(f"{label}: pdftotext returned empty text")
    return text


def docx_text(data):
    import io
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        x = z.read("word/document.xml").decode("utf-8", "replace")
    x = re.sub(r"</w:p>", "\n", x)
    x = re.sub(r"<w:tab/>", " ", x)
    return html.unescape(re.sub(r"<[^>]+>", "", x))


def json_strings(obj, out):
    if isinstance(obj, str):
        out.append(obj)
    elif isinstance(obj, list):
        for v in obj:
            json_strings(v, out)
    elif isinstance(obj, dict):
        for k, v in obj.items():
            if k in ("review", "sources", "alignment", "released_pdf_sha256"):
                continue
            json_strings(v, out)
    return out


def html_sheet_text(page_html):
    """Text of the For Teachers block that holds the v2 teacher sheet, if the page has one."""
    m = re.search(r'<section[^>]*class="[^"]*teacher-box[^"]*"[^>]*>', page_html)
    if not m:
        return None
    start = m.start()
    end = page_html.find("</section>", start)
    chunk = page_html[start:end if end > 0 else len(page_html)]
    if "ts-" not in chunk:
        return None
    chunk = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", chunk, flags=re.S)
    chunk = re.sub(r"<[^>]+>", " ", chunk)
    return html.unescape(chunk)


def git(root, *args, binary=False):
    p = subprocess.run(["git", "-C", str(root), *args], capture_output=True)
    if p.returncode != 0:
        return None
    return p.stdout if binary else p.stdout.decode("utf-8", "replace")


# ---------------------------------------------------------------- copies
class Copy:
    def __init__(self, sheet, edition, kind, path, text, where="main", lang="en"):
        self.sheet, self.edition, self.kind, self.path = sheet, edition, kind, path
        self.where, self.lang = where, lang
        self.raw = text
        self.text = flat(text)
        self.lines = [flat(l) for l in normalize(text).splitlines()]

    @property
    def id(self):
        return self.path if self.where == "main" else f"{self.where}:{self.path}"


def slug_map(root):
    m = {}
    for p in sorted((root / "data/teacher-sheets/tes").glob("*.json")):
        try:
            m[json.loads(p.read_text(encoding="utf-8"))["slug"]] = p.stem
        except Exception:
            pass
    for lang in ("ar", "es", "it", "fr", "he"):
        for p in sorted((root / "data/teacher-sheets" / lang).glob("*.json")):
            try:
                s = json.loads(p.read_text(encoding="utf-8")).get("slug")
                if s:
                    m[s] = p.stem
            except Exception:
                pass
    # editions that live only on unmerged branches (PR #792, #793, #810)
    for lang in ("es", "it"):
        for stem, slug in (("Copernicus_Marine", "copernicus-marine-ocean-forecast-grid-lesson"),
                           ("Coral_Reef_Watch", "coral-reef-watch-satellite-heat-stress-lesson"),
                           ("Sargassum_Watch", "sargassum-seaweed-belt-satellite-tracking-lesson"),
                           ("Webb_2024_YR4", "james-webb-telescope-infrared-asteroid-lesson"),
                           ("Argo", "argo-ocean-floats-temperature-profile-lesson")):
            m.setdefault(f"{slug}-{lang}", stem)
    m.setdefault("billion-oyster-project-preview-student-pages", "Billion_Oyster_Project")
    m.setdefault("global-fishing-watch-preview-student-pages", "Global_Fishing_Watch")
    m.setdefault("international-coastal-cleanup-preview-student-pages", "International_Coastal_Cleanup")
    m.setdefault("phytoplankton-preview-student-pages", "Phytoplankton")
    return m


def classify_doc(rel, slugs):
    """Return (sheet, edition, lang) for a docs/tes PDF or DOCX path."""
    parts = rel.split("/")
    name = Path(rel).stem
    lang = "en"
    if len(parts) > 2 and parts[2] in LANGS:
        lang = parts[2]
    preview = "preview" in parts
    base = re.sub(r"-(ar|es|it|fr|he)$", "", name)
    base = re.sub(r"-(ar|es|it|fr|he)$", "", base)
    sheet = slugs.get(name) or slugs.get(base) or slugs.get(f"{base}-{lang}")
    if sheet is None:
        for s, st in slugs.items():
            if base.startswith(s):
                sheet = st
                break
    edition = f"tes-{lang}" + ("-preview" if preview else "")
    return sheet, edition, lang


def collect_copies(root, ledger):
    copies = []
    slugs = slug_map(root)
    tsd = root / "data/teacher-sheets"
    # JSON sources
    for lang in LANGS:
        for p in sorted((tsd / lang).glob("*.json")):
            d = json.loads(p.read_text(encoding="utf-8"))
            copies.append(Copy(p.stem, f"json-{lang}", "json", str(p.relative_to(root)),
                               "\n".join(json_strings(d, [])), lang=lang))
    for p in sorted((tsd / "tes").glob("*.json")):
        d = json.loads(p.read_text(encoding="utf-8"))
        copies.append(Copy(p.stem, "json-tes-overlay", "json-overlay", str(p.relative_to(root)),
                           "\n".join(json_strings(d, []))))
    # site PDFs
    for p in sorted((root / "assets/teacher-sheets").glob("*-teacher-sheet.pdf")):
        sheet = p.name[: -len("-teacher-sheet.pdf")]
        copies.append(Copy(sheet, "site-pdf-en", "pdf", str(p.relative_to(root)), pdf_text(p)))
    # Tes / edition PDFs and DOCX
    for p in sorted((root / "docs/tes").rglob("*")):
        if p.suffix.lower() not in (".pdf", ".docx"):
            continue
        rel = str(p.relative_to(root))
        sheet, edition, lang = classify_doc(rel, slugs)
        if sheet is None:
            continue
        data = p.read_bytes()
        text = pdf_text(data) if p.suffix.lower() == ".pdf" else docx_text(data)
        kind = p.suffix.lower()[1:]
        copies.append(Copy(sheet, edition + ("" if kind == "pdf" else "-docx"), kind, rel, text, lang=lang))
    # English HTML pages with the embedded sheet, plus every language topic page.
    # Topic pages can repeat a ledger phrase outside the For Teachers block.
    for p in sorted((tsd / "en").glob("*.json")):
        h = root / f"{p.stem}.html"
        if h.exists():
            raw = h.read_text(encoding="utf-8")
            t = html_sheet_text(raw)
            if t:
                copies.append(Copy(p.stem, "site-html-en", "html", h.name, t))
            copies.append(Copy(p.stem, "topic-html-en", "html", h.name, raw))
        for lang in LANGS:
            if lang == "en":
                continue
            loc = root / lang / f"{p.stem}.html"
            if loc.exists():
                copies.append(Copy(p.stem, f"topic-html-{lang}", "html",
                                   str(loc.relative_to(root)), loc.read_text(encoding="utf-8"), lang=lang))
    # unmerged branch copies named in the ledger
    refs = {}
    for e in ledger.get("entries", []):
        for c in e.get("copies", []):
            if c.get("ref"):
                refs.setdefault(c["ref"], set()).add(c["path"])
    for ref, paths in refs.items():
        sha = git(root, "rev-parse", "--verify", "-q", ref + "^{commit}")
        if not sha:
            git(root, "fetch", "-q", "origin", f"+refs/heads/{ref.replace('origin/', '')}:refs/remotes/{ref}")
            sha = git(root, "rev-parse", "--verify", "-q", ref + "^{commit}")
        for path in sorted(paths):
            if not sha:
                copies.append(Copy("?", "off-main", "missing-ref", path, "", where=ref))
                continue
            data = git(root, "show", f"{ref}:{path}", binary=True)
            if data is None:
                continue
            lang = "en"
            m = re.search(r"/(ar|es|it|fr|he)/", "/" + path)
            if m:
                lang = m.group(1)
            if path.endswith(".pdf"):
                text, kind = pdf_text(data), "pdf"
            elif path.endswith(".docx"):
                text, kind = docx_text(data), "docx"
            elif path.endswith(".json"):
                text, kind = "\n".join(json_strings(json.loads(data.decode("utf-8")), [])), "json"
            else:
                text, kind = data.decode("utf-8", "replace"), "text"
            if path.startswith("assets/teacher-sheets/"):
                sheet = Path(path).name[: -len("-teacher-sheet.pdf")]
                edition = "site-pdf-en"
            elif path.startswith("data/teacher-sheets/"):
                sheet = Path(path).stem
                edition = "json-" + path.split("/")[2]
            else:
                sheet, edition, lang = classify_doc(path, slugs)
            copies.append(Copy(sheet, edition + ("-docx" if kind == "docx" else ""), kind, path, text,
                               where=f"{ref}@{sha.strip()[:10]}", lang=lang))
    return copies


# ---------------------------------------------------------------- numbers
NUM = r"\d+(?:[.,]\d+)*"
OPS = "-+x×*÷/"
CHAIN_RE = re.compile(
    rf"(?<![\d.,^])(?<![×x*÷/+-] )({NUM}(?:\s*[{OPS}]\s*{NUM})+)\s*(=|≈|≅)\s*({NUM})\s*(%|percent|per cento|por ciento|pour cent)?")
LEFT_CONT = re.compile(rf"({NUM}|\))\s*[{OPS}]\s*$")

def parse_number(tok, lang="en"):
    tok = tok.strip().rstrip(".,")
    if "," in tok and "." in tok:
        if tok.rfind(",") > tok.rfind("."):
            tok = tok.replace(".", "").replace(",", ".")
        else:
            tok = tok.replace(",", "")
        return float(tok)
    if "," in tok:
        parts = tok.split(",")
        if len(parts) == 2 and parts[0] == "0":
            return float(tok.replace(",", "."))  # 0,264 is a decimal in every language
        if lang in ("es", "it", "fr") and len(parts) == 2:
            return float(tok.replace(",", "."))
        if all(len(x) == 3 for x in parts[1:]) and len(parts[0]) <= 3:
            return float(tok.replace(",", ""))
        if len(parts) == 2:
            return float(tok.replace(",", "."))
        return float(tok.replace(",", ""))
    if "." in tok:
        parts = tok.split(".")
        if lang in ("es", "it", "fr") and len(parts) > 1 and all(len(x) == 3 for x in parts[1:]) and parts[0] != "0":
            return float(tok.replace(".", ""))
        if len(parts) > 2:
            return float(tok.replace(".", ""))
        return float(tok)
    return float(tok)


def decimals(tok, lang="en"):
    tok = tok.rstrip(".,")
    v = parse_number(tok, lang)
    m = re.search(r"[.,](\d+)$", tok)
    if not m:
        return 0
    frac = m.group(1)
    if len(frac) == 3 and lang not in ("es", "it", "fr") and abs(v) >= 1000 and float(frac) == (v % 1000) and "," in tok:
        return 0
    if len(frac) == 3 and lang in ("es", "it", "fr") and "." in tok and v >= 1000:
        return 0
    return len(frac)


def apply_op(x, op, y):
    if op in ("x", "×", "*"):
        return x * y
    if op in ("÷", "/"):
        return None if y == 0 else x / y
    if op == "+":
        return x + y
    if op == "-":
        return x - y
    return None


def eval_chain(chain, lang):
    toks = re.findall(rf"{NUM}|[{OPS}]", chain)
    if len(toks) < 3:
        return None
    vals = [parse_number(t, lang) for t in toks[0::2]]
    ops = toks[1::2]
    # pass 1: × and ÷
    out_v, out_o = [vals[0]], []
    for op, v in zip(ops, vals[1:]):
        if op in ("x", "×", "*", "÷", "/"):
            r = apply_op(out_v[-1], op, v)
            if r is None:
                return None
            out_v[-1] = r
        else:
            out_o.append(op)
            out_v.append(v)
    r = out_v[0]
    for op, v in zip(out_o, out_v[1:]):
        r = apply_op(r, op, v)
    return r


def check_chain(chain, res, pct, lang):
    try:
        r = eval_chain(chain, lang)
        z = parse_number(res, lang)
    except (ValueError, TypeError):
        return None
    if r is None:
        return None
    d = decimals(res, lang)
    tol = 0.5 * 10 ** (-d) + 1e-9 * max(1.0, abs(z))
    cands = [r]
    if pct:
        cands.append(r * 100)
    for c in cands:
        if abs(c - z) <= tol:
            return True, r
    # rounded to tens, hundreds, thousands ... ("about 636,000", "about 5,200")
    digits = re.sub(r"\D", "", res.rstrip(".,"))
    if d == 0 and digits.endswith("0"):
        for c in cands:
            if abs(c - z) <= 0.5 * 10 ** (len(digits) - len(digits.rstrip("0"))) + 1e-9:
                return True, r
    return False, r


SAFE_FUNCS = {"round": round, "abs": abs, "min": min, "max": max, "sum": sum, "len": len}


def safe_eval(expr, names):
    node = ast.parse(expr, mode="eval")
    for n in ast.walk(node):
        if isinstance(n, (ast.Expression, ast.BinOp, ast.UnaryOp, ast.Constant, ast.Load, ast.Name,
                          ast.Add, ast.Sub, ast.Mult, ast.Div, ast.Pow, ast.USub, ast.UAdd, ast.FloorDiv,
                          ast.Mod, ast.Call, ast.Tuple, ast.List)):
            if isinstance(n, ast.Call) and (not isinstance(n.func, ast.Name) or n.func.id not in SAFE_FUNCS):
                raise ValueError("call not allowed")
            continue
        raise ValueError(f"disallowed expression element {type(n).__name__}")
    env = dict(SAFE_FUNCS)
    env.update(names)
    return eval(compile(node, "<spec>", "eval"), {"__builtins__": {}}, env)


# ---------------------------------------------------------------- checks
def rx(p):
    return re.compile(p, re.I)


def ledger_hits(entry, copies):
    wrong = [rx(p) for p in entry.get("wrong_patterns", [])]
    fixed = [rx(p) for p in entry.get("fixed_patterns", [])]
    rows = []
    for c in copies:
        if c.sheet != entry["sheet"] or c.kind == "missing-ref":
            continue
        w = [m.group(0) for p in wrong for m in p.finditer(c.text)]
        f = [m.group(0) for p in fixed for m in p.finditer(c.text)]
        if c.lang == "ar" and not w:
            # pdftotext puts stray spaces inside Arabic words; match Arabic patterns without spaces.
            tw = c.text.replace(" ", "")
            w = [m.group(0) for p in wrong if re.search("[\u0600-\u06ff]", p.pattern)
                 for m in [re.search(p.pattern.replace(" ", ""), tw, re.I)] if m]
            if not f:
                f = [m.group(0) for p in fixed if re.search("[\u0600-\u06ff]", p.pattern)
                     for m in [re.search(p.pattern.replace(" ", ""), tw, re.I)] if m]
        if w:
            state = "wrong value present"
        elif f:
            state = "fixed value present"
        else:
            state = "neither value found"
        rows.append({"copy": c.id, "edition": c.edition, "state": state,
                     "wrong_hits": len(w), "fixed_hits": len(f), "example": (w[0] if w else (f[0] if f else ""))})
    return rows


def _segment_after(text, marker, length=280):
    i = text.lower().find(marker.lower())
    if i < 0:
        return ""
    return text[i:i + length]


def check_posidonia_items(root):
    """Item-bound checks for AMD-POS-001. Whole-copy token search is not enough:
    the answer key can be correct while the rubric or a citation is stale."""
    problems = []
    src_path = root / "data/teacher-sheets/en/Posidonia_Meadows.json"
    if not src_path.exists():
        return ["POS-ITEM: English source missing"]
    data = json.loads(src_path.read_text(encoding="utf-8"))
    sources = data.get("sources") or []
    if len(sources) < 3:
        problems.append("POS-ITEM: expected press summary, field report and genetics paper as sources [1][2][3]")
    else:
        dest = [str(row[2]) if len(row) > 2 else "" for row in sources]
        if "ceab.csic.es" not in dest[0]:
            problems.append("POS-ITEM: source [1] must stay the CEAB press summary")
        if "informe-posidonia-milenaria-en-calvia.pdf" not in dest[1]:
            problems.append("POS-ITEM: source [2] must point at the Calvià field report")
        if "10.1371/journal.pone.0030454" not in dest[2]:
            problems.append("POS-ITEM: source [3] must point at the genetics paper")

    table = " ".join(" ".join(row) for row in (data.get("data_table") or {}).get("rows") or [])
    if "0.44" not in table or "5.08" not in table:
        problems.append("POS-ITEM: student table is missing Table 2 accretion 0.44 and 5.08")
    if re.search(r"0\.5 mm", table):
        problems.append("POS-ITEM: student table still gives the rounded press growth 0.5 mm")

    key = " ".join(row[1] for row in data.get("answers") or [] if row and row[0] == "Task 1")
    rubric_rows = (data.get("rubric") or {}).get("rows") or []
    rubric = " ".join(rubric_rows[0]) if rubric_rows else ""
    for label, blob in (("answer key", key), ("rubric", rubric)):
        for need in ("44 mm", "508 mm", "11.5", "25", "11.4", "25"):
            if need not in blob and not (need == "25" and ("25%" in blob or "25 percent" in blob or "25 t" in blob)):
                # 25 appears as stock difference and sample share; require both ideas in the rubric/key.
                pass
        if "44" not in blob or "508" not in blob or "11.5" not in blob or "11.4" not in blob:
            problems.append(f"POS-ITEM: {label} is missing a current Task 1 result")
        if "25" not in blob:
            problems.append(f"POS-ITEM: {label} is missing the stock difference or sample share")
        if re.search(r"1,?177\.5|640 mm|7 to 18", blob):
            problems.append(f"POS-ITEM: {label} still expects an obsolete rubric value")

    copies = []
    html_path = root / "Posidonia_Meadows.html"
    if html_path.exists():
        raw = html_path.read_text(encoding="utf-8")
        copies.append(("Posidonia_Meadows.html", html_sheet_text(raw) or raw, raw))
    pdf_path = root / "assets/teacher-sheets/Posidonia_Meadows-teacher-sheet.pdf"
    if pdf_path.exists() and shutil.which("pdftotext"):
        copies.append((str(pdf_path.relative_to(root)), pdf_text(pdf_path), ""))
    for label, text, raw in copies:
        flat_text = flat(text)
        rubric_seg = _segment_after(flat_text, "How to assess", 700)
        key_seg = _segment_after(flat_text, "100-year soil accretion model")
        table_seg = _segment_after(flat_text, "Comtesa (Illetes)")
        if not rubric_seg:
            problems.append(f"POS-ITEM: {label} rubric row not found")
        elif re.search(r"1,?177\.5|640 mm|7 to 18", rubric_seg):
            problems.append(f"POS-ITEM: {label} rubric still expects an obsolete value")
        elif not all(tok in rubric_seg for tok in ("44", "508", "11.5", "11.4")):
            problems.append(f"POS-ITEM: {label} rubric does not match the current Task 1 results")
        if key_seg and ("44" not in key_seg or "508" not in key_seg):
            problems.append(f"POS-ITEM: {label} Task 1 key is missing 44 mm or 508 mm")
        if table_seg and "0.44" not in table_seg:
            problems.append(f"POS-ITEM: {label} student table is missing 0.44 mm/year")
        hay = re.sub(r"-\s+", "-", flat_text + " " + raw)
        # Citation destination, not just the source title. PDF text may break the URL after a hyphen.
        if "informe-posidonia-milenaria-en-calvia.pdf" not in hay:
            problems.append(f"POS-ITEM: {label} is missing the field-report destination")
        if "10.1371/journal.pone.0030454" not in hay:
            problems.append(f"POS-ITEM: {label} is missing the genetics-paper destination")

    stale_public = (
        "forms meadows that are thousands of years old",
        "growing for about 2,355 years",
        "growing for more than 2,000 years",
        "Age of the Illetes meadow",
        "vieux de milliers d'années",
        "pousse depuis environ 2 355",
        "depuis environ 2 355 ans",
        "praderas de miles de años",
        "lleva unos 2.355 años creciendo",
        "lleva creciendo unos 2.355",
        "vecchie di migliaia di anni",
        "in crescita per circa 2.355",
        "in crescita da circa 2.355",
        "مروجًا عمرها آلاف",
        "مروجًا عمر بعضها أكثر من 2000",
        "عمر بعضها أكثر من 2000",
        "منذ نحو 2,355",
        "בני אלפי שנים",
        "גדל כבר כ-2,355",
        "גדלים כבר יותר מ-2,000",
    )
    langs = ("fr", "es", "ar", "it", "he")
    pages = ["Posidonia_Meadows.html"] + [f"{lang}/Posidonia_Meadows.html" for lang in langs]
    hub_names = (
        "Ways_to_Help.html", "Solutions.html", "Oceans.html", "Search.html",
        "World_Map.html", "Amazing_Facts.html",
    )
    copies = list(pages)
    for name in hub_names:
        copies.append(name)
        copies.extend(f"{lang}/{name}" for lang in langs)
    copies.extend([
        "assets/data/edu.en.json", "assets/data/edu.fr.json", "assets/data/edu.es.json",
        "assets/data/edu.ar.json", "assets/data/edu.it.json",
        "assets/data/map.en.json", "assets/data/map.fr.json", "assets/data/map.es.json",
        "assets/data/map.ar.json", "assets/data/map.it.json", "assets/data/map.he.json",
        "assets/data/match.en.json", "assets/data/match.fr.json", "assets/data/match.es.json",
        "assets/data/match.ar.json", "assets/data/match.it.json", "assets/data/match.he.json",
        "assets/data/kids-world.en.json", "assets/data/kids-world.fr.json",
        "assets/data/kids-world.es.json", "assets/data/kids-world.ar.json",
        "assets/data/kids-world.it.json", "assets/data/kids-world.he.json",
        "assets/data/solutions.json",
        "assets/data/question-bank.csv",
        "search/semantic-index.json",
    ])
    for rel in copies:
        path = root / rel
        if not path.exists():
            # Temp checkouts may omit a language folder or a data file that this tree does not ship.
            parent = rel.split("/", 1)[0]
            if "/" in rel and parent in langs and not (root / parent).exists():
                continue
            if rel.startswith(("assets/data/", "search/")) and not path.exists():
                # A planted-value checkout copies these files. If the source tree has the file
                # and the checkout does not, the scan cannot see a stale copy.
                if (Path(__file__).resolve().parent.parent / rel).exists() and root.resolve() != Path(__file__).resolve().parent.parent:
                    problems.append(f"POS-ITEM: check copy missing from this checkout: {rel}")
                continue
            if rel in pages or rel in hub_names or rel == "Posidonia_Meadows.html":
                problems.append(f"POS-ITEM: missing public page {rel}")
            continue
        text = path.read_text(encoding="utf-8")
        for stale in stale_public:
            if stale in text:
                problems.append(f"POS-ITEM: {rel} still treats 2,355 as a whole-meadow age ({stale})")
                break
        if rel == "Posidonia_Meadows.html" and 'content="noindex, follow"' not in text:
            problems.append("POS-ITEM: English Posidonia page lost its noindex hold")
    # Translation values, not the historical English keys, must not republish the old claim.
    for lang in langs:
        path = root / "i18n" / f"{lang}.json"
        if not path.exists():
            if (root / "i18n").exists():
                problems.append(f"POS-ITEM: missing translation file i18n/{lang}.json")
            continue
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            problems.append(f"POS-ITEM: i18n/{lang}.json is not valid JSON")
            continue
        for key, val in data.items():
            if not isinstance(val, str):
                continue
            for stale in stale_public:
                if stale in val:
                    problems.append(f"POS-ITEM: i18n/{lang}.json still translates a Posidonia claim as a whole-meadow age ({stale})")
                    break
            else:
                continue
            break
    return problems


def check_hwf_items(root):
    """Item-bound checks for HWF-001 / AMD-HWF-002."""
    problems = []
    src_path = root / "data/teacher-sheets/en/Hawaii_Wildlife_Fund.json"
    if not src_path.exists():
        return ["HWF-ITEM: English source missing"]
    data = json.loads(src_path.read_text(encoding="utf-8"))
    blob = json.dumps(data, ensure_ascii=False)
    if re.search(r"154,150 lb on Maui|lb on Maui", blob):
        problems.append("HWF-ITEM: English source still puts the 154,150 lb 2024 total on Maui")
    if "Kauaʻi" not in blob or "Surfrider Foundation Kauaʻi" not in blob:
        problems.append("HWF-ITEM: English source is missing Kauaʻi and Surfrider Foundation Kauaʻi")
    if re.search(r"450\s*÷\s*30\s*=\s*15|15 tons a year|15 tons/year|15 tons per year", blob):
        problems.append("HWF-ITEM: English source still uses the unsupported 15 tons/year rate")
    key = " ".join(row[1] for row in data.get("answers") or [] if row and str(row[0]).startswith("Task 3"))
    rubric = " ".join((data.get("rubric") or {}).get("rows", [[]])[0])
    prompt = " ".join((data.get("tasks") or [[None, []]])[2][1])
    for label, text in (("Task 3 prompt", prompt), ("Task 3 key", key), ("math rubric", rubric)):
        if "94.7" not in text and label != "Task 3 prompt":
            problems.append(f"HWF-ITEM: {label} is missing 94.7 metric tonnes")
        if "26.19" not in text and label != "Task 3 prompt":
            problems.append(f"HWF-ITEM: {label} is missing the 26.19% two-location share")
    if "0.45359237" not in prompt or "208,860" not in prompt:
        problems.append("HWF-ITEM: Task 3.2 prompt is missing the 208,860 lb conversion")
    task_prompts = []
    for task in data.get("tasks") or []:
        task_prompts.extend(task[1] if isinstance(task, list) and len(task) > 1 else [])
    joined = " ".join(task_prompts)
    if "Use your answers" in joined or "on the same scale?" in joined:
        problems.append("HWF-ITEM: a task still depends on an earlier question")
    for need in ("25", "2,000", "8,000", "30%", "0.05%"):
        if need not in joined:
            problems.append(f"HWF-ITEM: task prompts are missing {need}")
    teachers = root / "Teachers.html"
    if teachers.exists():
        card = teachers.read_text(encoding="utf-8")
        if "Since 1996, Hawaiʻi Wildlife Fund has protected more than 10,300 hawksbill hatchlings and removed more than 450 tons of marine debris." in card:
            problems.append("HWF-ITEM: Teachers.html still ties the 1996 founding to the cumulative cleanup total")
        if "dates its organization from 1996" not in card:
            problems.append("HWF-ITEM: Teachers.html is missing the separated founding wording")
    intro = data.get("tasks_intro") or ""
    if "[3]" not in intro:
        problems.append("HWF-ITEM: task intro does not cite [3]")
    note = data.get("alignment_note") or ""
    if "[4]" not in note or "[5]" not in note or "[3]" in note:
        problems.append("HWF-ITEM: standards note must cite [4][5], not the impact report [3]")
    sources = data.get("sources") or []
    if len(sources) < 3 or "154,150 lb Kauaʻi" not in json.dumps(sources[2], ensure_ascii=False):
        problems.append("HWF-ITEM: source [3] does not credit the Kauaʻi 154,150 lb total")
    source_blob = json.dumps(sources, ensure_ascii=False)
    if "https://www.wildhawaii.org/wp-content/uploads/2025/06/HWF-2024-impact-report-6.2.25.pdf" not in source_blob:
        problems.append("HWF-ITEM: source [3] does not use the direct 2024 impact-report PDF")
    if "hwf-2024-impact-report-6-2-25" in blob or "hwf-2024-impact-report-6-2-25" in source_blob:
        problems.append("HWF-ITEM: English source still uses the intermediate impact-report URL")
    if "only sea turtle that can survive" in blob or "diet of mostly sponges" in blob:
        problems.append("HWF-ITEM: English source still uses the unsupported exclusive sponge-diet claim")
    if "preferred food in many areas is sea sponges" not in blob or "opportunistic" not in blob:
        problems.append("HWF-ITEM: English source is missing the NOAA sponge-diet qualification")
    # Recalculate from first principles.
    share = 54710 / (54710 + 154150)
    tonnes = 208860 * 0.45359237 / 1000
    if abs(share - 0.261945801015034) > 1e-12 or round(share * 100, 2) != 26.19:
        problems.append("HWF-ITEM: 26.19% does not recalculate from 54,710 and 154,150")
    if abs(tonnes - 94.7373023982) > 1e-9 or round(tonnes, 1) != 94.7:
        problems.append("HWF-ITEM: 94.7 metric tonnes does not recalculate from 208,860 lb")

    copies = []
    html_path = root / "Hawaii_Wildlife_Fund.html"
    if html_path.exists():
        raw = html_path.read_text(encoding="utf-8")
        copies.append(("Hawaii_Wildlife_Fund.html", html_sheet_text(raw) or raw))
        if 'content="noindex, follow"' not in raw:
            problems.append("HWF-ITEM: English Hawaii_Wildlife_Fund.html lost its noindex hold")
    pdf_path = root / "assets/teacher-sheets/Hawaii_Wildlife_Fund-teacher-sheet.pdf"
    if pdf_path.exists() and shutil.which("pdftotext"):
        copies.append((str(pdf_path.relative_to(root)), pdf_text(pdf_path)))
    stale = (
        "154,150 lb on Maui",
        "lb on Maui",
        "15 tons a year",
        "15 tons/year",
        "15 tons per year",
        "450 ÷ 30 = 15",
    )
    for label, text in copies:
        for phrase in stale:
            if phrase in text:
                problems.append(f"HWF-ITEM: {label} still has stale value ({phrase})")
                break
        if "94.7" not in text or "Kaua" not in text:
            problems.append(f"HWF-ITEM: {label} is missing Kauaʻi or 94.7 metric tonnes")
        if "only sea turtle that can survive" in text or "diet of mostly sponges" in text or "feeds mainly on sea sponges" in text:
            problems.append(f"HWF-ITEM: {label} still uses the unsupported exclusive sponge-diet claim")
        if "preferred food in many areas is sea sponges" not in text or "opportunistic" not in text:
            problems.append(f"HWF-ITEM: {label} is missing the NOAA sponge-diet qualification")
        if "HWF-2024-impact-report-6.2.25.pdf" not in text:
            problems.append(f"HWF-ITEM: {label} does not use the direct 2024 impact-report PDF")
        if "hwf-2024-impact-report-6-2-25" in text:
            problems.append(f"HWF-ITEM: {label} still uses the intermediate impact-report URL")

    topic_stale = {
        "en": ("Since 1996, Hawaiʻi Wildlife Fund has protected more than 10,300 hawksbill hatchlings and removed more than 450 tons",),
        "fr": ("450 tonnes de débris marins", "450 tonnes de déchets marins"),
        "es": ("450 toneladas de desechos marinos", "450 toneladas de residuos marinos"),
        "it": ("450 tonnellate di detriti marini", "450 tonnellate di rifiuti marini"),
        "ar": ("450 طنًا من الحطام البحري",),
        "he": ("450 טונות של פסולת ימית",),
    }
    for lang, phrases in topic_stale.items():
        rel = "Hawaii_Wildlife_Fund.html" if lang == "en" else f"{lang}/Hawaii_Wildlife_Fund.html"
        path = root / rel
        if not path.exists():
            if lang != "en" and not (root / lang).exists():
                continue
            problems.append(f"HWF-ITEM: missing topic page {rel}")
            continue
        text = path.read_text(encoding="utf-8")
        for phrase in phrases:
            if phrase in text:
                problems.append(f"HWF-ITEM: {rel} still uses the old scope or metric conversion ({phrase})")
                break
        if "450 tons" not in text and "450 tons" not in text.replace("\u02bb", "ʻ"):
            # The organization's reported unit stays "tons" on every language page.
            if "450 tons" not in text:
                problems.append(f"HWF-ITEM: {rel} no longer keeps the reported unit tons")
    exit_model = " ".join(row[1] for row in data.get("answers") or [] if row and str(row[0]).startswith("Exit"))
    rubric = " ".join((data.get("rubric") or {}).get("rows", [[]])[-1])
    if "about 30%" in exit_model or "10 to 25 hawksbills nest" in exit_model:
        problems.append("HWF-ITEM: exit model still treats about 30% as the change for all hawksbills")
    for need in ("nesting females", "3 ÷ 10 = 30%", "3 ÷ 25 = 12%"):
        if need not in exit_model:
            problems.append(f"HWF-ITEM: exit model is missing {need}")
        if need not in rubric and need != "nesting females":
            problems.append(f"HWF-ITEM: reasoning rubric is missing {need}")
    if "nesting females" not in rubric and "nesting-female" not in rubric:
        problems.append("HWF-ITEM: reasoning rubric does not say nesting females")
    if abs(3 / 10 - 0.3) > 1e-12 or abs(3 / 25 - 0.12) > 1e-12:
        problems.append("HWF-ITEM: 3/10 or 3/25 does not recalculate")
    cand = data.get("candidate_status") or {}
    history = data.get("review_history") or []
    if cand.get("status") != "candidate under review":
        problems.append("HWF-ITEM: current edition is not labeled as a candidate under review")
    if not any(str(h.get("version")) == "2.1" for h in history):
        problems.append("HWF-ITEM: December 29 approval is not kept as Version 2.1 history")
    version = str(data.get("version") or "")
    review = data.get("review") or {}
    signed = all((review.get(k) or {}).get("date") for k in ("fact_check", "curriculum", "founder"))
    if version != "2.1" and signed and cand.get("status") != "candidate under review":
        problems.append("HWF-ITEM: a bumped version still carries a current checklist approval")
    html_path = root / "Hawaii_Wildlife_Fund.html"
    if html_path.exists():
        raw = html_path.read_text(encoding="utf-8")
        meta_m = re.search(r'<p class="ts-meta">(.*?)</p>', raw, re.S)
        meta = html.unescape(re.sub(r"<[^>]+>", " ", meta_m.group(1))) if meta_m else ""
        if "Candidate under review" not in meta or "Version 2.1" not in meta:
            problems.append("HWF-ITEM: Hawaii_Wildlife_Fund.html .ts-meta does not show the current edition as a candidate and Version 2.1 as history")
        if "approved under the Founder" in meta:
            problems.append("HWF-ITEM: Hawaii_Wildlife_Fund.html .ts-meta still shows a prior approval as current clearance")
        sheet = html_sheet_text(raw) or raw
        if "3 ÷ 25 = 12%" not in sheet or "nesting females" not in sheet:
            problems.append("HWF-ITEM: Hawaii_Wildlife_Fund.html is missing the nesting-female 12% endpoint")
    pdf_path = root / "assets/teacher-sheets/Hawaii_Wildlife_Fund-teacher-sheet.pdf"
    if pdf_path.exists() and shutil.which("pdftotext"):
        pdf = " ".join(pdf_text(pdf_path).split())
        if "Candidate under review" not in pdf or "Version 2.1" not in pdf:
            problems.append("HWF-ITEM: PDF does not show the current edition as a candidate and Version 2.1 as history")
        if "3 ÷ 25 = 12%" not in pdf and "3 ÷ 25 = 12 %" not in pdf:
            problems.append("HWF-ITEM: PDF is missing the nesting-female 12% endpoint")
    return problems


def check_toc_items(root):
    """Item-bound checks for TOC-001."""
    problems = []
    src_path = root / "data/teacher-sheets/en/Ocean_Cleanup.json"
    if not src_path.exists():
        return ["TOC-ITEM: English source missing"]
    data = json.loads(src_path.read_text(encoding="utf-8"))
    blob = json.dumps(data, ensure_ascii=False)
    if "the number is made up for this lesson" in blob:
        problems.append("TOC-ITEM: English source still says a practice number is made up")
    intro = data.get("tasks_intro") or ""
    if "practice input" not in intro or "sourced figure" not in intro:
        problems.append("TOC-ITEM: tasks_intro must say a practice input is a sourced figure")
    task2 = " ".join(row[1] for row in data.get("answers") or [] if row and str(row[0]) == "Task 2")
    for need in ("at least 36,340", "strictly more than", "not exact measured masses"):
        if need not in task2:
            problems.append(f"TOC-ITEM: Task 2 answer is missing the mass caveat ({need})")
    if "the nets weigh 36,340" in blob:
        problems.append("TOC-ITEM: Task 2 answer still treats 36,340 as an exact measured mass")
    if "about 56 percent of the total catch came in 2025" in blob:
        problems.append("TOC-ITEM: English source still asserts an actual 56 percent 2025 share")
    if "20 million kilograms before 2025, so 2025 was more than all earlier years together" in blob:
        problems.append("TOC-ITEM: English source still asserts that 2025 exceeded all earlier years")
    for need in ("hypothetical practice example", "more than 25,000", "more than 45,000",
                 "strictly more than", "59,250", "illustrative ratios", "36,340"):
        if need not in blob:
            problems.append(f"TOC-ITEM: English source is missing {need}")
    prompts = []
    for task in data.get("tasks") or []:
        prompts.extend(task[1] if isinstance(task, list) and len(task) > 1 else [])
    joined = " ".join(prompts)
    if "same hypothetical exact amounts" in joined or "the range you found" in joined:
        problems.append("TOC-ITEM: a task still depends on an earlier question")
    if "25 million kg" not in joined or "45 million kg" not in joined:
        problems.append("TOC-ITEM: Task 1 prompts must state 25 million kg and 45 million kg")
    if "267,000" not in joined or "900,000" not in joined:
        problems.append("TOC-ITEM: Task 3.2 must restate the one-third range")
    share = 25 / 45
    if abs(share - 0.5555555555555556) > 1e-12 or round(share * 100) != 56:
        problems.append("TOC-ITEM: hypothetical 25/45 does not round to 56 percent")
    if abs(0.46 * 79000 - 36340) > 1e-9 or abs(0.75 * 79000 - 59250) > 1e-9:
        problems.append("TOC-ITEM: 36,340 or 59,250 does not recalculate from the 79,000-tonne practice input")
    copies = []
    html_path = root / "Ocean_Cleanup.html"
    if html_path.exists():
        raw = html_path.read_text(encoding="utf-8")
        copies.append(("Ocean_Cleanup.html", html_sheet_text(raw) or raw))
        meta_m = re.search(r'<p class="ts-meta">(.*?)</p>', raw, re.S)
        meta = html.unescape(re.sub(r"<[^>]+>", " ", meta_m.group(1))) if meta_m else ""
        if "Candidate under review" not in meta or "Version 2.1" not in meta:
            problems.append("TOC-ITEM: Ocean_Cleanup.html .ts-meta does not show the current edition as a candidate and Version 2.1 as history")
        if "Reviewed by the Founder" in meta or "approved under the Founder" in meta:
            problems.append("TOC-ITEM: Ocean_Cleanup.html .ts-meta still shows a prior approval as current clearance")
    pdf_path = root / "assets/teacher-sheets/Ocean_Cleanup-teacher-sheet.pdf"
    if pdf_path.exists() and shutil.which("pdftotext"):
        copies.append((str(pdf_path.relative_to(root)), pdf_text(pdf_path)))
    for label, text in copies:
        flat_text = " ".join(text.split())
        if "about 56 percent of the total catch came in 2025" in flat_text:
            problems.append(f"TOC-ITEM: {label} still asserts an actual 56 percent 2025 share")
        if "hypothetical" not in flat_text or "59,250" not in flat_text:
            problems.append(f"TOC-ITEM: {label} is missing the hypothetical framing or the 59,250 caveat")
        if "the number is made up for this lesson" in flat_text:
            problems.append(f"TOC-ITEM: {label} still says a practice number is made up")
        if "at least 36,340" not in flat_text or "not exact measured masses" not in flat_text:
            problems.append(f"TOC-ITEM: {label} is missing the Task 2.2 exact-mass caveat")
        if "the nets weigh 36,340" in flat_text:
            problems.append(f"TOC-ITEM: {label} still treats 36,340 as an exact measured mass")
        if "at least 79" in flat_text:
            problems.append(f"TOC-ITEM: {label} still treats 79,000 tonnes as a guaranteed minimum")
        if "catch is a small share" in flat_text:
            problems.append(f"TOC-ITEM: {label} still concludes that the catch is a small share")
        if "Candidate under review" not in flat_text or "Version 2.1" not in flat_text:
            problems.append(f"TOC-ITEM: {label} does not label the current edition as a candidate and Version 2.1 as history")
        if "Reviewed by the Founder" in flat_text and "Version 2.1" not in flat_text:
            problems.append(f"TOC-ITEM: {label} still shows a Founder review as current clearance")
    if "at least 79" in blob:
        problems.append("TOC-ITEM: English source still treats 79,000 tonnes as a guaranteed minimum")
    if "about 79,000 metric tonnes of floating plastic in the study area" not in blob:
        problems.append("TOC-ITEM: English source is missing the 2018 about-79,000-tonne study wording")
    if "up to one third of river-borne plastic flow" not in blob:
        problems.append("TOC-ITEM: English source is missing the up-to-one-third 2030 aim")
    if "more than 25 million kg" not in joined:
        problems.append("TOC-ITEM: exit prompt must say more than 25 million kg")
    model = " ".join(row[1] for row in data.get("answers") or [] if row and str(row[0]).startswith("Exit"))
    for need in (
        "The organization reported more than 25 million kg across aquatic environments in 2025 [1].",
        "A 2018 study modeled about 79,000 metric tonnes of floating plastic in the patch [2].",
        "The scopes and time periods differ, so these figures do not tell us what share was removed.",
    ):
        if need not in model:
            problems.append("TOC-ITEM: exit model is missing the unknown-share wording or source numbers")
    topic_pages = ["Ocean_Cleanup.html"] + [f"{lang}/Ocean_Cleanup.html" for lang in ("ar", "es", "fr", "it", "he")]
    july = "https://theoceancleanup.com/press/press-releases/how-we-are-creating-the-largest-ever-database-on-floating-ocean-plastic-using-smart-cameras/"
    october = "https://theoceancleanup.com/press/press-releases/first-interceptor-in-philippines-successfully-operating-in-meycauayan-river/"
    review = "https://theoceancleanup.com/updates/2025-in-review-the-ocean-cleanup/"
    for rel in topic_pages:
        path = root / rel
        if not path.exists():
            problems.append(f"TOC-ITEM: missing topic page {rel}")
            continue
        text = path.read_text(encoding="utf-8")
        if "27,385,000" in text or "27 385 000" in text or "27.385.000" in text:
            problems.append(f"TOC-ITEM: {rel} still uses the unverified 27,385,000 kg 2025 figure")
        if review not in text or july not in text or october not in text:
            problems.append(f"TOC-ITEM: {rel} is missing a dated official source for the 2025 review or the 2026 totals")
        if "theoceancleanup.com/\"" in text and "65M+ kg, checked Oct 9, 2026" in text:
            problems.append(f"TOC-ITEM: {rel} still cites the homepage for the October 2026 total")
    published = []
    for name in ("index.html", "Amazing_Facts.html", "Myth_or_Fact_Arcade.html"):
        published.append(name)
        published.extend(f"{lang}/{name}" for lang in ("ar", "es", "fr", "it", "he"))
    published.extend(f"assets/data/export/facts.{lang}.csv" for lang in ("en", "ar", "es", "fr", "it", "he"))
    published.extend(f"i18n/{lang}.json" for lang in ("ar", "es", "fr", "it", "he"))
    stale_figures = ("27,385,000", "27 385 000", "27.385.000", "27 million kilograms alone", "biggest year ever")
    short_stat = re.compile(r"27\s*M\s*kg|27\s*مليون\s*كغ|27\s*מיליון\s*ק", re.I)
    for rel in published:
        path = root / rel
        if not path.exists():
            parent = rel.split("/", 1)[0]
            if "/" in rel and parent in ("ar", "es", "fr", "it", "he") and not (root / parent).exists():
                continue
            problems.append(f"TOC-ITEM: missing published copy {rel}")
            continue
        text = path.read_text(encoding="utf-8")
        for phrase in stale_figures:
            if phrase in text:
                problems.append(f"TOC-ITEM: {rel} still publishes the unverified 2025 figure ({phrase})")
                break
        else:
            if short_stat.search(text):
                problems.append(f"TOC-ITEM: {rel} still publishes the unverified 2025 short stat")
    if "catch is a small share" in blob:
        problems.append("TOC-ITEM: English source still concludes that the catch is a small share")
    cand = data.get("candidate_status") or {}
    history = data.get("review_history") or []
    if cand.get("status") != "candidate under review":
        problems.append("TOC-ITEM: current edition is not labeled as a candidate under review")
    if not any(str(h.get("version")) == "2.1" for h in history):
        problems.append("TOC-ITEM: December 29 approval is not kept as Version 2.1 history")
    version = str(data.get("version") or "")
    review = data.get("review") or {}
    signed = all((review.get(k) or {}).get("date") for k in ("fact_check", "curriculum", "founder"))
    if version != "2.1" and signed and cand.get("status") != "candidate under review":
        problems.append("TOC-ITEM: a bumped version still carries a current checklist approval")
    return problems


def check_pipa_items(root):
    """PIPA-002 date check. The 2015 closure was lifted in November 2021; commercial
    fishing was back by 2022. A copy that dates the reversal to 2022 alone, or that
    still says the area has been closed since 2015, must fail."""
    problems = []
    stale = (
        "reopened most of it in 2022",
        "mostly reopened in 2022",
        "protection reduced in 2022",
        "In 2022, Kiribati removed protection",
        "In 2022 it reopened most of it",
        "as of 2022 Kiribati removed protection",
        "reversed in 2022",
        "reversed the closure in 2022",
        "reopened in 2022",
        "has been closed to all commercial fishing",
        "rouvert la majeure partie en 2022",
        "en ont rouvert la majeure partie en 2022",
        "protection réduite en 2022",
        "En 2022, les Kiribati ont retiré la protection",
        "En 2022, le pays en a rouvert la majeure partie",
        "reabrió la mayor parte en 2022",
        "reabiertos en su mayor parte en 2022",
        "protección reducida en 2022",
        "En 2022, Kiribati retiró la protección",
        "riaperto la maggior parte",
        "in gran parte riaperti nel 2022",
        "protezione ridotta nel 2022",
        "Nel 2022 Kiribati ha tolto la protezione",
        "Nel 2022 ne ha riaperto la maggior parte",
        "أعادت فتح معظمها عام 2022",
        "أُعيد فتح معظمها عام 2022",
        "في عام 2022 رفعت كيريباتي الحماية",
        "قُلّصت الحماية عام 2022",
        "وفتحت مجددا معظمها عام 2022",
        "ופתחה מחדש את רובם ב-2022",
        "ונפתחו מחדש ברובם ב-2022",
        "ב-2022 הסירה קיריבטי את ההגנה",
        "ההגנה צומצמה ב-2022",
        "ב-2022 היא פתחה מחדש את רובו",
        "ב-2022 היא פתחה מחדש",
    )
    lifted = {
        "en": ("November 2021", "closure lifted 2021"),
        "fr": ("novembre 2021",),
        "es": ("noviembre de 2021",),
        "ar": ("نوفمبر 2021",),
        "it": ("novembre 2021",),
        "he": ("נובמבר 2021", "ב-2021"),
    }
    langs = ("fr", "es", "ar", "it", "he")
    pages = ["Phoenix_Islands_Protected_Area.html"] + [f"{lang}/Phoenix_Islands_Protected_Area.html" for lang in langs]
    copies = list(pages)
    for name in ("Ways_to_Help.html", "Solutions.html", "Oceans.html", "Search.html", "World_Map.html"):
        copies.append(name)
        copies.extend(f"{lang}/{name}" for lang in langs)
    copies.extend([
        "data/teacher-sheets/en/Phoenix_Islands_Protected_Area.json",
        "assets/data/map.en.json", "assets/data/map.he.json",
        "assets/data/match.en.json",
        "search/semantic-index.json",
    ])
    for rel in copies:
        path = root / rel
        if not path.exists():
            parent = rel.split("/", 1)[0]
            if "/" in rel and parent in langs and not (root / parent).exists():
                continue
            if rel.startswith(("assets/data/", "search/")) and not path.exists():
                if (Path(__file__).resolve().parent.parent / rel).exists() and root.resolve() != Path(__file__).resolve().parent.parent:
                    problems.append(f"PIPA-ITEM: check copy missing from this checkout: {rel}")
                continue
            if rel in pages:
                problems.append(f"PIPA-ITEM: missing public page {rel}")
            continue
        text = path.read_text(encoding="utf-8")
        for phrase in stale:
            if phrase in text:
                problems.append(f"PIPA-ITEM: {rel} still dates the PIPA reversal to 2022 alone or says the area is still closed ({phrase})")
                break
        if rel in pages:
            lang = "en" if "/" not in rel else rel.split("/", 1)[0]
            if not any(token in text for token in lifted[lang]):
                problems.append(f"PIPA-ITEM: {rel} does not say the closure was lifted in 2021")
            if "3.12" not in text and "3,12" not in text:
                problems.append(f"PIPA-ITEM: {rel} lost the 3.12 percent no-fishing share")
    for lang in langs:
        path = root / "i18n" / f"{lang}.json"
        if not path.exists():
            if (root / "i18n").exists():
                problems.append(f"PIPA-ITEM: missing translation file i18n/{lang}.json")
            continue
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            problems.append(f"PIPA-ITEM: i18n/{lang}.json is not valid JSON")
            continue
        for key, val in data.items():
            blob = f"{key}\n{val}" if isinstance(val, str) else str(key)
            for phrase in stale:
                if phrase in blob:
                    problems.append(f"PIPA-ITEM: i18n/{lang}.json still dates the PIPA reversal to 2022 alone ({phrase})")
                    break
            else:
                continue
            break
    src = root / "data/teacher-sheets/en/Phoenix_Islands_Protected_Area.json"
    if src.exists():
        raw = src.read_text(encoding="utf-8")
        if "https://whc.unesco.org/en/news/2370" not in raw:
            problems.append("PIPA-ITEM: teacher sheet is missing the UNESCO 2021 lifting source")
        if "https://worldheritageoutlook.iucn.org/node/1160" not in raw:
            problems.append("PIPA-ITEM: teacher sheet is missing the IUCN 2025 source")
        if "November 2021" not in raw and "November 15, 2021" not in raw:
            problems.append("PIPA-ITEM: teacher sheet does not say the closure was lifted in November 2021")
    return problems


BRACE = re.compile(r"\{([^{}]+)\}")


def expand_brace_path(path):
    """Expand one ledger brace path such as {ar,es}/Sheet.html into concrete paths."""
    match = BRACE.search(path)
    if not match:
        return [path]
    out = []
    for piece in match.group(1).split(","):
        out.extend(expand_brace_path(path[:match.start()] + piece.strip() + path[match.end():]))
    return out


def required_copy_problems(root, ledger, wanted):
    """Fail when a required local sheet copy is missing or its teacher-sheet block cannot be read."""
    problems = []
    tsd = root / "data/teacher-sheets"
    sheets = sorted(p.stem for p in (tsd / "en").glob("*.json"))
    if wanted:
        sheets = [s for s in sheets if s in wanted]
    for sheet in sheets:
        html_path = root / f"{sheet}.html"
        if not html_path.exists():
            problems.append(f"missing required copy {sheet}.html")
        elif not html_sheet_text(html_path.read_text(encoding="utf-8")):
            problems.append(f"unreadable teacher-sheet block in {sheet}.html")
        pdf_path = root / "assets/teacher-sheets" / f"{sheet}-teacher-sheet.pdf"
        if not pdf_path.exists():
            problems.append(f"missing required copy assets/teacher-sheets/{sheet}-teacher-sheet.pdf")
        for lang in LANGS:
            if lang == "en":
                continue
            src = tsd / lang / f"{sheet}.json"
            if not src.exists():
                continue
            topic = root / lang / f"{sheet}.html"
            if not topic.exists():
                problems.append(f"missing required copy {lang}/{sheet}.html")
    # A published copy that the baseline still has must not disappear. Ledger brace
    # paths for translations that were never published are not treated as deletions.
    baseline_ref = None
    for ref in (os.environ.get("INTEGRITY_BASE_REF"), "origin/main", "main"):
        if ref and git(root, "rev-parse", "--verify", "-q", ref + "^{commit}"):
            baseline_ref = ref
            break
    if baseline_ref:
        for entry in ledger.get("entries", []):
            for copy in entry.get("copies") or []:
                if copy.get("ref"):
                    continue
                raw = copy.get("path") or ""
                if not raw or " " in raw:
                    continue
                for rel in expand_brace_path(raw):
                    if (root / rel).exists():
                        continue
                    existed = git(root, "cat-file", "-e", f"{baseline_ref}:{rel}")
                    if existed is not None:
                        problems.append(f"missing ledger copy {entry['id']}: {rel}")
    return problems


def load_baseline_ledger(root):
    """Trusted closed-ledger baseline: INTEGRITY_BASE_REF, else origin/main, else main."""
    override = os.environ.get("INTEGRITY_BASELINE_LEDGER")
    if override:
        path = Path(override)
        if path.exists():
            return json.loads(path.read_text(encoding="utf-8"))
        return None
    for ref in (os.environ.get("INTEGRITY_BASE_REF"), "origin/main", "main"):
        if not ref:
            continue
        blob = git(root, "show", f"{ref}:data/teacher-sheets/corrections-ledger.json")
        if blob:
            return json.loads(blob)
    return None


TS_INDEX_RX = re.compile(r"<!-- TS-INDEX:START -->(.*?)<!-- TS-INDEX:END -->", re.S)
TS_TITLE_LINK_RX = re.compile(r'<a href="([^"]+\.html#teachers)">(.*?)</a>', re.S)
LTR_TITLE_RX = re.compile(r'^<bdi dir="ltr">(.+)</bdi>$', re.S)


def teacher_index_isolation_problems(root):
    """Arabic and Hebrew Teachers indexes must keep each English title left-to-right.

    A trailing question mark is a neutral character. Without dir=ltr isolation it
    follows the page direction and renders on the left of the English title.
    """
    problems = []
    for lang in ("ar", "he"):
        rel = f"{lang}/Teachers.html"
        path = root / rel
        if not path.exists():
            problems.append(f"TS-INDEX-BIDI: missing {rel}")
            continue
        raw = path.read_text(encoding="utf-8")
        match = TS_INDEX_RX.search(raw)
        if not match:
            problems.append(f"TS-INDEX-BIDI: {rel} is missing the teacher-sheet index")
            continue
        links = TS_TITLE_LINK_RX.findall(match.group(1))
        if not links:
            problems.append(f"TS-INDEX-BIDI: {rel} teacher-sheet index has no English titles")
            continue
        for href, inner in links:
            isolated = LTR_TITLE_RX.match(inner.strip())
            if isolated and isolated.group(1).strip():
                continue
            title = html.unescape(re.sub(r"<[^>]+>", "", inner)).strip()
            problems.append(
                f"TS-INDEX-BIDI: {rel} English title lacks LTR isolation: {title or href}"
            )
    return problems


def ledger_listed_html_copies(root, entry, copies):
    """Scan ledger-listed HTML copies that the sheet collector does not already read.

    The Arabic and Hebrew Teachers hubs are listed on hub corrections, but they
    are not topic pages, so a planted wrong value there would otherwise be missed.
    """
    seen = {(c.sheet, c.path) for c in copies}
    extra = []
    for copy in entry.get("copies") or []:
        if copy.get("ref"):
            continue
        raw = copy.get("path") or ""
        if not raw or " " in raw:
            continue
        for rel in expand_brace_path(raw):
            if not rel.endswith(".html") or (entry["sheet"], rel) in seen:
                continue
            path = root / rel
            if not path.is_file():
                continue
            lang = "en"
            match = re.match(r"(ar|es|it|fr|he)/", rel)
            if match:
                lang = match.group(1)
            extra.append(Copy(entry["sheet"], "ledger-html", "html", rel,
                              path.read_text(encoding="utf-8"), lang=lang))
            seen.add((entry["sheet"], rel))
    return extra


def closed_ledger_baseline_problems(root, ledger):
    """A closed correction stays closed. Reopening it or dropping its patterns fails."""
    baseline = load_baseline_ledger(root)
    if baseline is None:
        return ["closed-ledger baseline unavailable"]
    current = {e["id"]: e for e in ledger.get("entries", [])}
    problems = []

    def copy_paths(entry):
        paths = []
        for copy in entry.get("copies") or []:
            raw = copy.get("path") or ""
            if raw:
                paths.extend(expand_brace_path(raw))
        return paths

    for entry in baseline.get("entries", []):
        if entry.get("status") != "closed":
            continue
        now = current.get(entry["id"])
        if now is None:
            problems.append(f"closed correction removed: {entry['id']}")
            continue
        if now.get("status") != "closed":
            problems.append(f"closed correction reopened: {entry['id']}")
        if now.get("sheet") != entry.get("sheet"):
            problems.append(f"closed correction sheet changed: {entry['id']}")
        old_patterns = list(entry.get("wrong_patterns") or [])
        new_patterns = list(now.get("wrong_patterns") or [])
        missing = [p for p in old_patterns if p not in new_patterns]
        if missing:
            problems.append(f"closed correction patterns weakened: {entry['id']}")
        old_copies = copy_paths(entry)
        new_copies = set(copy_paths(now))
        dropped = [p for p in old_copies if p not in new_copies]
        if dropped:
            problems.append(f"closed correction copies weakened: {entry['id']}")
    return problems


def run(root, args):
    ledger_path = root / "data/teacher-sheets/corrections-ledger.json"
    ledger = json.loads(ledger_path.read_text(encoding="utf-8"))
    full_ledger = ledger
    try:
        copies = collect_copies(root, ledger)
    except PdfReadError as exc:
        copies = []
        pdf_problem = f"unreadable PDF: {exc}"
    else:
        pdf_problem = None
    wanted = set(args.sheet or [])
    if wanted:
        known = {p.stem for p in (root / "data/teacher-sheets/en").glob("*.json")}
        unknown = sorted(wanted - known)
        if unknown:
            raise SystemExit(f"unknown sheet(s): {unknown}")
        copies = [c for c in copies if c.sheet in wanted]
        ledger = dict(ledger, entries=[e for e in ledger["entries"] if e["sheet"] in wanted])
    problems = []
    if pdf_problem:
        problems.append(pdf_problem)
    problems.extend(required_copy_problems(root, ledger, wanted))
    problems.extend(closed_ledger_baseline_problems(root, full_ledger))
    out = []
    P = out.append
    head = git(root, "rev-parse", "--short=10", "HEAD") or "?"
    P(f"Teacher-sheet numbers check — checkout {head.strip()} — mode {'report' if args.report else 'strict'}")
    by_sheet = defaultdict(list)
    for c in copies:
        by_sheet[c.sheet].append(c)
    kinds = defaultdict(int)
    for c in copies:
        kinds[c.kind + ("" if c.where == "main" else " (off-main)")] += 1
    P(f"Copies scanned: {len(copies)} across {len(by_sheet)} sheets: " +
      ", ".join(f"{k} {v}" for k, v in sorted(kinds.items())))
    missing = [c for c in copies if c.kind == "missing-ref"]
    for c in missing:
        P(f"  note: unmerged ref {c.where} not available locally; its copies were not scanned")

    # (c) ledger
    P("")
    P("== (c) Corrections ledger: wrong values still present ==")
    ledger_summary = []
    for e in ledger["entries"]:
        bad_pattern = False
        for ptn in e.get("wrong_patterns") or []:
            try:
                re.compile(ptn)
            except re.error:
                problems.append(f"{e['id']}: invalid wrong_pattern")
                bad_pattern = True
        if bad_pattern:
            P(f"[invalid] {e['id']} · {e['sheet']} · invalid wrong_pattern")
            continue
        rows = ledger_hits(e, copies + ledger_listed_html_copies(root, e, copies))
        bad = [r for r in rows if r["state"] == "wrong value present"]
        status = e.get("status", "open")
        ledger_summary.append((e, rows, bad))
        flag = "OPEN" if bad and status != "closed" else ("clear" if not bad else "closed-but-present")
        P(f"[{flag}] {e['id']} · {e['sheet']} · {e['type']} · {e['title']}")
        P(f"    wrong: {e['wrong_value']}")
        P(f"    correct: {e['correct_value']}")
        for r in rows:
            mark = "WRONG" if r["state"] == "wrong value present" else ("fixed" if r["state"] == "fixed value present" else "  -  ")
            P(f"    {mark:5} {r['copy']}  [{r['edition']}]" + (f"  e.g. \"{r['example'][:90]}\"" if r["example"] else ""))
        if bad and status != "closed":
            problems.append(f"{e['id']}: wrong value still present in {len(bad)} copy/copies")
        if bad and status == "closed":
            # A closed correction stays closed. If the wrong pattern returns in any copy,
            # that is a regression, not a note, and the gate must fail.
            problems.append(f"regression of a closed correction {e['id']}")
        for pattern in e.get("wrong_patterns") or []:
            try:
                compiled = re.compile(pattern, re.I)
            except re.error:
                continue
            if compiled.search(e.get("correct_value") or ""):
                problems.append(f"{e['id']}: wrong pattern matches correct_value")
                break
        if not (e.get("wrong_patterns") or []):
            # Follow-through rows with no wrong phrase are still detectable: each
            # sheet copy must keep a recorded fixed value for its language.
            fixed = e.get("fixed_patterns") or []
            srcp = root / "data/teacher-sheets/en" / f"{e['sheet']}.json"
            src_text = srcp.read_text(encoding="utf-8") if srcp.exists() else ""
            if not fixed or not any(re.search(p, src_text, re.I) for p in fixed):
                problems.append(
                    f"{e['id']}: fixed value missing from English source "
                    f"data/teacher-sheets/en/{e['sheet']}.json"
                )
            for rel in (
                f"{e['sheet']}.html",
                f"assets/teacher-sheets/{e['sheet']}-teacher-sheet.pdf",
            ):
                copy = next((c for c in copies if c.id == rel and c.sheet == e["sheet"]), None)
                if copy is None:
                    continue
                if not fixed or not any(re.search(p, copy.text, re.I) for p in fixed):
                    problems.append(f"{e['id']}: fixed value missing from {rel}")
        if not rows:
            P("    (no copies of this sheet found)")

    # (b) recomputation of printed equations
    P("")
    P("== (b1) Worked equations recomputed from their own operands ==")
    eq_total = eq_bad = 0
    eq_results = defaultdict(lambda: defaultdict(set))
    seen_bad = set()
    for c in copies:
        if c.kind == "missing-ref" or str(c.edition).startswith("topic-html"):
            continue
        for m in CHAIN_RE.finditer(c.text):
            if LEFT_CONT.search(c.text[max(0, m.start() - 30): m.start()]):
                continue  # middle of a longer expression, e.g. "2022 − 1974 + 1 = 49"
            chain, eq, res, pct = m.groups()
            chk = check_chain(chain, res, pct, c.lang)
            if chk is None:
                continue
            ok, r = chk
            eq_total += 1
            try:
                key = re.sub(r"\s+", "", chain)
                eq_results[c.sheet][key].add((round(parse_number(res, c.lang), 6), c.id))
            except ValueError:
                pass
            if not ok:
                eq_bad += 1
                shown = re.sub(r"\s+", " ", m.group(0))
                k2 = (c.id, shown)
                if k2 in seen_bad:
                    continue
                seen_bad.add(k2)
                P(f"  FAIL {c.sheet} · {c.id}: \"{shown}\" recomputes to {r:.10g}")
                problems.append(f"equation: {c.id}: {shown} -> {r:.10g}")
    P(f"  equations checked: {eq_total}; wrong: {eq_bad}")

    # (b) answer specs
    P("")
    P("== (b2) Answer specs (inputs, formula, units, expected result, rounding) against every rendered edition ==")
    spec_dir = root / "data/teacher-sheets/answer-specs"
    n_specs = 0
    rendered_kinds = {"pdf", "docx", "html"}
    for sp in sorted(spec_dir.glob("*.json")) if spec_dir.exists() else []:
        spec = json.loads(sp.read_text(encoding="utf-8"))
        sheet = spec.get("sheet", sp.stem)
        if wanted and sheet not in wanted:
            continue
        P(f"  {sheet} ({sp.relative_to(root)})")
        for a in spec["answers"]:
            n_specs += 1
            inputs = {k: float(v) for k, v in a["inputs"].items()}
            val = safe_eval(a["formula"], inputs)
            exp = float(a["expected"])
            tol = float(a.get("tolerance", 0))
            ok = abs(val - exp) <= tol + 1e-9
            rounding = a.get("rounding") or {}
            rounded = val
            if "decimals" in rounding:
                rounded = round(val + 0.0, int(rounding["decimals"]))
            elif "significant" in rounding:
                from math import floor, log10
                sig = int(rounding["significant"])
                rounded = round(val, sig - int(floor(log10(abs(val)))) - 1) if val else 0
            if "rounded_expected" in a:
                ok = ok and abs(float(a["rounded_expected"]) - rounded) <= 1e-9
            unit = a.get("units", "")
            P(f"    {'Pass' if ok else 'FAIL'} {a['id']}: {a['formula']} = {val:.10g} {unit}; "
              f"expected {exp:.10g} ± {tol:g}; rounded {rounded:.10g} ({rounding or 'none'})")
            if not ok:
                problems.append(f"spec {sheet}/{a['id']}: formula/rounding gives {val:.10g} -> {rounded:.10g}, expected {exp:.10g}")
            wrong = [rx(p) for p in a.get("wrong_patterns", [])]
            correct = [rx(p) for p in a.get("correct_patterns", [])]
            unit_rx = [rx(p) for p in a.get("unit_patterns", [])]
            editions = [c for c in by_sheet.get(sheet, [])
                        if c.kind != "missing-ref" and "preview" not in c.edition]
            bad_w, missing_c, missing_u, seen_c = [], [], [], 0
            for c in editions:
                w = any(p.search(c.text) for p in wrong)
                if c.lang == "ar" and wrong and not w:
                    tw = c.text.replace(" ", "")
                    w = any(re.search(p.pattern.replace(" ", ""), tw, re.I) for p in wrong
                            if re.search("[\\u0600-\\u06ff]", p.pattern))
                k = any(p.search(c.text) for p in correct) if correct else None
                if w:
                    bad_w.append(c.id)
                # Every rendered edition, and the English source, must show the corrected result
                # once the spec says the result is part of that sheet. Translations are checked
                # when they carry the calculation (wrong value, or the number itself).
                english_rendered = c.lang == "en" and (c.kind in rendered_kinds or c.edition.startswith("json-en"))
                if correct and english_rendered and not k and not w:
                    missing_c.append(c.id)
                if k:
                    seen_c += 1
                    if unit_rx and english_rendered and not any(p.search(c.text) for p in unit_rx):
                        missing_u.append(c.id)
            P(f"         editions checked: {len(editions)}; showing corrected result: {seen_c}; "
              f"wrong value: {len(bad_w)}; English editions missing corrected result: {len(missing_c)}")
            for h in bad_w:
                P(f"         WRONG in {h}")
            for h in missing_c:
                P(f"         MISSING corrected result in {h}")
            for h in missing_u:
                P(f"         MISSING unit {unit} in {h}")
            if bad_w:
                problems.append(f"spec {sheet}/{a['id']}: wrong value in {len(bad_w)} edition(s)")
            if missing_c and a.get("require_correct_in_english", True):
                problems.append(f"spec {sheet}/{a['id']}: corrected result missing from {len(missing_c)} English edition(s)")
            if missing_u:
                problems.append(f"spec {sheet}/{a['id']}: unit missing from {len(missing_u)} English edition(s)")
        for cit in spec.get("citations", []):
            pats = [rx(p) for p in cit["patterns"]]
            miss = []
            for c in by_sheet.get(sheet, []):
                if c.kind == "missing-ref" or "preview" in c.edition or c.kind == "json-overlay":
                    continue
                hay = c.text + " " + c.raw
                if c.kind == "json" and c.where == "main" and (root / c.path).exists():
                    hay += " " + (root / c.path).read_text(encoding="utf-8")  # sources are kept out of the number text
                # pdftotext wraps long URLs after a hyphen; join those wraps before matching.
                hay_joined = re.sub(r"-\s+", "-", hay)
                if not any(p.search(hay) or p.search(hay_joined) for p in pats):
                    miss.append(c.id)
            P(f"    citation {cit['id']}: missing in {len(miss)} edition(s)")
            for h in miss:
                P(f"         NO CITATION {h}")
            if miss:
                problems.append(f"citation {sheet}/{cit['id']}: missing in {len(miss)} edition(s)")
    P(f"  answer specs checked: {n_specs}")

    # (a) consistency
    P("")
    P("== (a) Consistency across copies and editions of the same sheet ==")
    inc = 0
    for sheet in sorted(eq_results):
        for a, vals in sorted(eq_results[sheet].items()):
            results = defaultdict(list)
            for v, cid in vals:
                results[v].append(cid)
            if len(results) > 1:
                inc += 1
                P(f"  DIFF {sheet}: {a} = " +
                  "; ".join(f"{v:g} in {', '.join(sorted(set(ids)))}" for v, ids in sorted(results.items())))
    for e, rows, bad in ledger_summary:
        states = defaultdict(list)
        for r in rows:
            if r["state"] != "neither value found":
                states[r["state"]].append(r["copy"])
        if len(states) > 1:
            inc += 1
            P(f"  DIFF {e['sheet']} ({e['id']}): " +
              "; ".join(f"{s}: {', '.join(v)}" for s, v in states.items()))
    P(f"  inconsistencies: {inc}")

    # (d) manifest
    P("")
    P("== (d) Released-PDF manifest ==")
    man = root / "data/teacher-sheets/released-manifest.json"
    if man.exists():
        m = json.loads(man.read_text(encoding="utf-8"))
        changed, missingf, new = [], [], []
        listed = {f["path"]: f for f in m["files"]}
        if wanted:
            listed = {k: v for k, v in listed.items() if v.get("sheet") in wanted}
        for path, f in listed.items():
            fp = root / path
            if not fp.exists():
                missingf.append(path)
            elif hashlib.sha256(fp.read_bytes()).hexdigest() != f["sha256"]:
                changed.append(path)
        current = set()
        for p in (root / "assets/teacher-sheets").glob("*-teacher-sheet.pdf"):
            current.add(str(p.relative_to(root)))
        for p in (root / "docs/tes").rglob("*.pdf"):
            current.add(str(p.relative_to(root)))
        if wanted:
            from teacher_sheet_numbers_check import slug_map as _sm, classify_doc as _cd
        if wanted:
            smap = slug_map(root)
            def _sheet_of(rel):
                if rel.startswith("assets/teacher-sheets/"):
                    return Path(rel).name[: -len("-teacher-sheet.pdf")]
                return classify_doc(rel, smap)[0]
            current = {rel for rel in current if _sheet_of(rel) in wanted}
        new = sorted(current - set(listed))
        P(f"  manifest files: {len(listed)}; changed: {len(changed)}; missing: {len(missingf)}; not in manifest: {len(new)}")
        for p in changed:
            P(f"  CHANGED {p}")
        for p in missingf:
            P(f"  MISSING {p}")
        for p in new:
            P(f"  NEW     {p}")
        if changed or missingf or new:
            problems.append(f"manifest: {len(changed)} changed, {len(missingf)} missing, {len(new)} new")
    else:
        P("  released-manifest.json not found")
        problems.append("released-manifest.json not found")

    # (e) overlay precedence
    P("")
    P("== (e) Tes overlay vs English source (source must win) ==")
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from teacher_sheet_source import apply_tes_overlay, overlay_drift
    drift_n = 0
    for pth in sorted((root / "data/teacher-sheets/tes").glob("*.json")):
        sheet = pth.stem
        if wanted and sheet not in wanted:
            continue
        enp = root / "data/teacher-sheets/en" / f"{sheet}.json"
        if not enp.exists():
            continue
        en = json.loads(enp.read_text(encoding="utf-8"))
        ov = json.loads(pth.read_text(encoding="utf-8"))
        built, notes = apply_tes_overlay(en, ov)
        drift = overlay_drift(en, ov)
        # Prove the built Tes data kept the source value for every content key the source has.
        replaced_only, _ = apply_tes_overlay(en, {"replace": ov.get("replace", []), "drop": ov.get("drop", []), "set": {}})
        overwritten = [k for k in en if k in built and built[k] != replaced_only.get(k)
                       and k not in ("site_links", "review", "review_required", "license", "license_url",
                                     "slug", "lang", "keywords", "extension", "extension_required", "version",
                                     "sources_checked", "glance")
                       and k not in set(ov.get("drop", []))]
        if drift or overwritten:
            drift_n += 1
            P(f"  DRIFT {sheet}: " + "; ".join(f"{d['key']} {d['kind']}" for d in drift)
              + (f"; overlay changed source keys {overwritten}" if overwritten else ""))
        if overwritten:
            problems.append(f"overlay overwrote source content on {sheet}: {overwritten}")
    P(f"  sheets whose Tes overlay disagrees with the source: {drift_n}")

    # (f) translations linked to a source version
    P("")
    P("== (f) Translation derivatives linked to the English source version ==")
    der = root / "data/teacher-sheets/derivatives.json"
    recorded = {}
    if not der.exists():
        P("  derivatives.json missing")
        problems.append("derivatives.json missing")
    else:
        for d in json.loads(der.read_text(encoding="utf-8")).get("derivatives", []):
            recorded[d["path"]] = d
    missing_derivatives = missing_derivative_paths(root, recorded)
    for rel in missing_derivatives:
        P(f"  MISSING DERIVATIVE {rel}")
        problems.append(f"MISSING DERIVATIVE {rel}")
    unlinked = stale_der = linked = 0
    for lang in LANGS:
        if lang == "en":
            continue
        for pth in sorted((root / "data/teacher-sheets" / lang).glob("*.json")):
            if wanted and pth.stem not in wanted:
                continue
            rel = str(pth.relative_to(root))
            srcp = root / "data/teacher-sheets/en" / pth.name
            rec = recorded.get(rel, {}).get("translated_from_source_sha256")
            if not rec:
                rec = json.loads(pth.read_text(encoding="utf-8")).get("translated_from_source_sha256")
            if not srcp.exists():
                unlinked += 1
                P(f"  MISSING SOURCE {rel}: English source data/teacher-sheets/en/{pth.name} is missing")
                problems.append(f"MISSING SOURCE {rel}: English source is missing")
            elif not rec:
                unlinked += 1
                P(f"  UNLINKED {rel}: translated-from source version not recorded")
                problems.append(f"UNLINKED {rel}: translated-from source version not recorded")
            elif rec != hashlib.sha256(srcp.read_bytes()).hexdigest():
                stale_der += 1
                P(f"  STALE {rel}: English source changed since this translation was linked")
                problems.append(f"STALE {rel}: English source changed since this translation was linked")
            else:
                linked += 1
    P(f"  linked and current: {linked}; stale: {stale_der}; unlinked: {unlinked}")
    if unlinked or stale_der:
        problems.append(f"derivatives: {unlinked} unlinked, {stale_der} stale translation(s)")

    # (g) language parity of numbers
    P("")
    P("== (g) Language parity: numbers in the English source that a translation lacks ==")
    def numbers_in(text):
        """Canonical numbers. 1,440 / 1.440 / 1 440 are the same thousands form; 14,65 is a decimal comma."""
        vals = set()
        for tok in re.findall(r"\d+(?:[.,\u00a0\u202f]\d+)*", flat(text)):
            t = tok.strip("., ")
            if not t:
                continue
            if re.fullmatch(r"[1-9]\d{0,2}(?:[.,\u00a0\u202f]\d{3})+", t):
                vals.add(float(re.sub(r"\D", "", t)))
                continue
            try:
                vals.add(round(float(t.replace(",", ".").replace(" ", "")), 6))
            except ValueError:
                pass
        # A share written as a decimal in one language and as a percent in another is the same number.
        return vals

    def covered(n, pool):
        if n in pool:
            return True
        # decimal share vs percent: 0.017 and 1.7 are the same share
        if 0 < n < 1 and round(n * 100, 6) in pool:
            return True
        if 1 < n < 100 and round(n / 100, 6) in pool:
            return True
        return False
    parity_bad = 0
    for lang in LANGS:
        for pth in sorted((root / "data/teacher-sheets" / lang).glob("*.json")):
            if wanted and pth.stem not in wanted:
                continue
            enp = root / "data/teacher-sheets/en" / pth.name
            if not enp.exists():
                continue
            en_nums = numbers_in("\n".join(json_strings(json.loads(enp.read_text(encoding="utf-8")), [])))
            tr_nums = numbers_in("\n".join(json_strings(json.loads(pth.read_text(encoding="utf-8")), [])))
            # also accept the rendered translation PDFs/DOCX of this sheet and language
            for c in by_sheet.get(pth.stem, []):
                if c.lang == lang:
                    tr_nums |= numbers_in(c.text)
            missing_nums = sorted(n for n in en_nums if not covered(n, tr_nums) and (n >= 10 or n != int(n)))
            if missing_nums:
                parity_bad += 1
                shown = ", ".join(f"{n:g}" for n in missing_nums[:12])
                P(f"  PARITY {lang}/{pth.stem}: {len(missing_nums)} English number(s) not found: {shown}")
    P(f"  translations with missing English numbers: {parity_bad}")
    if parity_bad:
        problems.append(f"language parity: {parity_bad} translation(s) missing numbers from the English source")

    # (h) Posidonia item-bound check. A correct answer elsewhere, or a matching PDF hash,
    # must not hide a stale rubric value or a citation that points at the wrong source.
    if not wanted or "Posidonia_Meadows" in wanted:
        P("")
        P("== (h) Posidonia item-bound prompt, key, rubric and citation destinations ==")
        pos_problems = check_posidonia_items(root)
        if pos_problems:
            for msg in pos_problems:
                P(f"  FAIL {msg}")
                problems.append(msg)
        else:
            P("  Pass: table, Task 1 key and rubric agree; citation destinations match the claim; published copies use the basal-core age.")

    # (i) Phoenix Islands date check. A 2022-only reversal date, or a present-tense
    # "closed since 2015" claim, must fail in every language copy.
    if not wanted or "Phoenix_Islands_Protected_Area" in wanted:
        P("")
        P("== (i) Phoenix Islands closure-lifted date (November 2021; fishing back by 2022) ==")
        pipa_problems = check_pipa_items(root)
        if pipa_problems:
            for msg in pipa_problems:
                P(f"  FAIL {msg}")
                problems.append(msg)
        else:
            P("  Pass: published copies say the closure was lifted in November 2021 and commercial fishing was back by 2022.")

    # (j) Hawaiʻi Wildlife Fund item-bound check. A correct 26.19% elsewhere must not
    # hide Maui, the unsupported 15 tons/year rate, or a standards note that cites [3].
    if not wanted or "Hawaii_Wildlife_Fund" in wanted:
        P("")
        P("== (j) Hawaiʻi Wildlife Fund Kauaʻi label, 94.7 metric tonnes, and citation destinations ==")
        hwf_problems = check_hwf_items(root)
        if hwf_problems:
            for msg in hwf_problems:
                P(f"  FAIL {msg}")
                problems.append(msg)
        else:
            P("  Pass: 2024 totals are Hawaiʻi Island and Kauaʻi; Task 3.2 is 94.7 metric tonnes; standards note cites [4][5].")

    # (k) Ocean Cleanup item-bound check. Hypothetical 56 percent must be labeled as
    # practice, and the 2025 report must stay a pair of strict lower bounds.
    if not wanted or "Ocean_Cleanup" in wanted:
        P("")
        P("== (k) Ocean Cleanup lower bounds, hypothetical 56 percent, and Task 2.2/3.2 caveats ==")
        toc_problems = check_toc_items(root)
        if toc_problems:
            for msg in toc_problems:
                P(f"  FAIL {msg}")
                problems.append(msg)
        else:
            P("  Pass: 2025 figures stay lower bounds; 56 percent is hypothetical; Task 2.2 and 3.2 caveats are present.")

    # (l) Arabic and Hebrew Teachers indexes keep English titles left-to-right.
    P("")
    P("== (l) Arabic and Hebrew teacher-sheet index: English titles keep LTR isolation ==")
    bidi_problems = teacher_index_isolation_problems(root)
    if bidi_problems:
        for msg in bidi_problems:
            P(f"  FAIL {msg}")
            problems.append(msg)
    else:
        P("  Pass: every English title in the Arabic and Hebrew teacher-sheet indexes is isolated left-to-right.")

    P("")
    P(f"== Summary: {len(problems)} problem(s) ==")
    for p in problems:
        P(f"  - {p}")
    if args.report:
        P("Report mode: exit 0 regardless of findings.")
    return "\n".join(out), problems


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--report", action="store_true", help="never fail (exit 0)")
    g.add_argument("--strict", action="store_true", help="exit 1 on any finding (default)")
    ap.add_argument("--json", help="write the report text is not JSON; reserved")
    ap.add_argument("--root", default=str(Path(__file__).resolve().parent.parent))
    ap.add_argument("--sheet", action="append", default=[], help="limit to one sheet (repeatable)")
    ap.add_argument("--allow-open-list", action="store_true",
                    help="in --strict mode, ignore findings for OPEN ledger IDs on the shrinking allow-list")
    args = ap.parse_args()
    if not args.report and not args.strict:
        args.strict = True
    if shutil.which("pdftotext") is None:
        print("pdftotext (poppler-utils) is required", file=sys.stderr)
        return 0 if args.report else 2
    try:
        text, problems = run(Path(args.root).resolve(), args)
    except PdfReadError as exc:
        print(f"unreadable PDF: {exc}")
        return 0 if args.report else 1
    print(text)
    if args.report:
        return 0
    if args.allow_open_list:
        problems = apply_open_allow_list(Path(args.root).resolve(), problems)
        if problems:
            print("Allow-list filtered remaining problem(s):")
            for p in problems:
                print(f"  - {p}")
        else:
            print("Allow-list: no remaining problems.")
    return 1 if problems else 0


ALLOW_LIST_PATH = "data/teacher-sheets/strict-open-allow-list.json"


def stale_allow_paths(data):
    return [row.get("path") for row in (data.get("stale_translations") or []) if row.get("path")]


def initial_stale_allow_paths(data):
    return [row.get("path") for row in (data.get("initial_stale_translations") or []) if row.get("path")]


def missing_derivative_paths(root, recorded=None):
    """Recorded derivative files, and derivatives on the base branch, must still exist."""
    paths = set(recorded or {})
    if recorded is None:
        der = root / "data/teacher-sheets/derivatives.json"
        if der.exists():
            for row in json.loads(der.read_text(encoding="utf-8")).get("derivatives", []):
                if row.get("path"):
                    paths.add(row["path"])
    for ref in (os.environ.get("INTEGRITY_BASE_REF"), "origin/main", "main"):
        if not ref:
            continue
        blob = git(root, "show", f"{ref}:data/teacher-sheets/derivatives.json")
        if not blob:
            continue
        for row in json.loads(blob).get("derivatives", []):
            if row.get("path"):
                paths.add(row["path"])
        break
    return sorted(rel for rel in paths if rel and not (root / rel).exists())


def translation_link_state(root):
    """Return currently unlinked and stale translation paths."""
    der = root / "data/teacher-sheets/derivatives.json"
    recorded = {}
    if der.exists():
        for d in json.loads(der.read_text(encoding="utf-8")).get("derivatives", []):
            recorded[d["path"]] = d
    unlinked, stale = [], []
    for lang in LANGS:
        if lang == "en":
            continue
        folder = root / "data/teacher-sheets" / lang
        if not folder.exists():
            continue
        for pth in sorted(folder.glob("*.json")):
            rel = str(pth.relative_to(root))
            srcp = root / "data/teacher-sheets/en" / pth.name
            rec = recorded.get(rel, {}).get("translated_from_source_sha256")
            if not rec:
                rec = json.loads(pth.read_text(encoding="utf-8")).get("translated_from_source_sha256")
            if not srcp.exists() or not rec:
                unlinked.append(rel)
            elif rec != hashlib.sha256(srcp.read_bytes()).hexdigest():
                stale.append(rel)
    return unlinked, stale


def load_baseline_allow_list(root):
    """Allow-list on the trusted base branch, if that branch already has the file."""
    override = os.environ.get("INTEGRITY_BASELINE_ALLOW_LIST")
    if override:
        path = Path(override)
        if path.exists():
            return json.loads(path.read_text(encoding="utf-8"))
        return None
    for ref in (os.environ.get("INTEGRITY_BASE_REF"), "origin/main", "main"):
        if not ref:
            continue
        blob = git(root, "show", f"{ref}:{ALLOW_LIST_PATH}")
        if blob:
            return json.loads(blob)
    return None


def apply_open_allow_list(root, problems):
    """Drop findings for currently OPEN ledger IDs and known stale translations.

    Both lists may only shrink. Closed IDs, unknown IDs, and any ID or stale
    path added after the frozen initial list fail. A new stale or unlinked
    translation that is not listed stays blocking. Listed stale translations
    must not be marked current or Reviewed edition.
    """
    path = root / ALLOW_LIST_PATH
    if not path.exists():
        return problems + [f"allow-list missing: {ALLOW_LIST_PATH}"]
    data = json.loads(path.read_text(encoding="utf-8"))
    allowed = list(data.get("ids") or [])
    initial = list(data.get("initial_ids") or [])
    extra = [i for i in allowed if i not in initial]
    remaining = []
    if extra:
        remaining.append("allow-list grew: " + ", ".join(extra))
    baseline = load_baseline_allow_list(root)
    if baseline is not None:
        base_ids = list(baseline.get("ids") or [])
        grown = [i for i in allowed if i not in base_ids]
        if grown:
            remaining.append("allow-list grew past the base branch: " + ", ".join(grown))
        base_stale = stale_allow_paths(baseline)
        stale_grown = [p for p in stale_allow_paths(data) if p not in base_stale]
        if stale_grown:
            remaining.append("stale allow-list grew past the base branch: " + ", ".join(stale_grown))
    elif os.environ.get("INTEGRITY_REQUIRE_BASELINE") == "1":
        base_ref = os.environ.get("INTEGRITY_BASE_REF") or "origin/main"
        if not git(root, "rev-parse", "--verify", "-q", base_ref + "^{commit}"):
            remaining.append("allow-list baseline unavailable")
    ledger = json.loads((root / "data/teacher-sheets/corrections-ledger.json").read_text(encoding="utf-8"))
    status = {e["id"]: e.get("status", "open") for e in ledger.get("entries", [])}
    for i in allowed:
        if i not in status:
            remaining.append(f"allow-list names unknown ledger id {i}")
        elif status[i] != "open":
            remaining.append(f"allow-list names non-open ledger id {i}")
    stale_allowed = stale_allow_paths(data)
    stale_initial = initial_stale_allow_paths(data)
    stale_extra = [p for p in stale_allowed if p not in stale_initial]
    if stale_extra:
        remaining.append("stale allow-list grew: " + ", ".join(stale_extra))
    unlinked, stale = translation_link_state(root)
    known_bad = set(unlinked) | set(stale)
    der = {}
    der_path = root / "data/teacher-sheets/derivatives.json"
    if der_path.exists():
        der = {d["path"]: d for d in json.loads(der_path.read_text(encoding="utf-8")).get("derivatives", [])}
    for rel in stale_allowed:
        row = next((item for item in data.get("stale_translations") or [] if item.get("path") == rel), {})
        if row.get("status") != "STALE":
            remaining.append(f"stale allow-list item is not flagged STALE: {rel}")
        if row.get("host_release") != "blocked until refreshed":
            remaining.append(f"stale allow-list item is not blocked from host release: {rel}")
        if rel not in known_bad:
            remaining.append(f"stale allow-list must shrink: {rel} is no longer stale or unlinked")
        link_status = (der.get(rel) or {}).get("link_status") or ""
        if link_status == "linked, current":
            remaining.append(f"stale translation marked current: {rel}")
        file_path = root / rel
        if file_path.exists() and "Reviewed edition" in file_path.read_text(encoding="utf-8"):
            remaining.append(f"stale translation marked Reviewed edition: {rel}")
    allowed_set = set(allowed)
    stale_set = set(stale_allowed)
    known_listed = known_bad <= stale_set
    for p in problems:
        if p.startswith("derivatives:") and known_listed:
            continue
        if (p.startswith("STALE ") or p.startswith("UNLINKED ")) and any(rel in p for rel in stale_set):
            continue
        matched = None
        for i in allowed_set:
            if p.startswith(i + ":") or p.startswith(i + " ") or f" {i}:" in p or p.startswith(f"regression of a closed correction {i}"):
                matched = i
                break
            if p.startswith(f"spec ") and f"/{i}" in p:
                matched = i
                break
        if matched:
            continue
        remaining.append(p)
    return remaining


if __name__ == "__main__":
    sys.exit(main())
