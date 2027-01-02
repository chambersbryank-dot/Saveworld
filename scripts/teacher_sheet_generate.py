#!/usr/bin/env python3
"""Single-source teacher-sheet generator (Dec 29, 2026 efficiency amendment).

data/teacher-sheets/en/<Sheet>.json is the one authoritative source. From it this script produces:
  * the English site page For Teachers block and SEO head   (scripts/teacher-sheet-v2.py)
  * the English site PDF   assets/teacher-sheets/<Sheet>-teacher-sheet.pdf
  * the Tes edition PDF/HTML docs/tes/<slug>.pdf            (overlay may not override source content)
  * the Tes Word file      docs/tes/<slug>.docx             (pandoc, from the Tes HTML)
Translations (ar, es, it, fr, he) are linked, versioned derivatives: they are not rewritten here,
but data/teacher-sheets/derivatives.json records which source version each one was translated from.

Usage
  --sheet Argo            one sheet (repeatable). Default: every English source.
  --check                 (default) build into a temporary folder and compare with the committed
                          editions; report differences; never writes into the repository.
  --write                 write the generated editions into the repository (release step).
  --record-derivatives    write data/teacher-sheets/derivatives.json (keeps any recorded
                          translated_from values already stored there).
  --candidate-build       update only candidate records and refresh the derivative inventory.
  --skip-pdf              compare JSON/HTML only (no Chrome needed).

Nothing here edits sheet wording. A generated edition that differs from the committed one is
reported so the release worker can decide; it is not silently replaced unless --write is given.
"""
import argparse
import hashlib
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from teacher_sheet_source import apply_tes_overlay, load_overlay, overlay_drift  # noqa: E402

LANGS = ("ar", "es", "it", "fr", "he")


def docx_words(path):
    import zipfile, re
    x = zipfile.ZipFile(path).read("word/document.xml").decode("utf-8")
    return re.sub(r"<[^>]+>", " ", x).split()


def sha(path):
    p = Path(path)
    return hashlib.sha256(p.read_bytes()).hexdigest() if p.exists() else None


def source_version(sheet):
    p = ROOT / "data/teacher-sheets/en" / f"{sheet}.json"
    d = json.loads(p.read_text(encoding="utf-8"))
    return {"source": str(p.relative_to(ROOT)), "source_version": d.get("version"),
            "source_sha256": sha(p)}


def sheets(selected):
    all_ = sorted(p.stem for p in (ROOT / "data/teacher-sheets/en").glob("*.json"))
    if not selected:
        return all_
    bad = [s for s in selected if s not in all_]
    if bad:
        raise SystemExit(f"unknown sheet(s): {bad}; known: {', '.join(all_)}")
    return selected


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def tes_slug(sheet):
    ov = load_overlay(ROOT, sheet)
    return ov.get("slug") if ov else None


def build_pdfs(sheet, work, skip_pdf):
    """Build site PDF and Tes PDF/HTML for one sheet inside work (a copy of the needed tree)."""
    made = {}
    if skip_pdf:
        return made
    env = dict(os.environ)
    cmds = [(["python3", "scripts/teacher-sheet-v2-pdf.py", f"{sheet}.html"],
             f"assets/teacher-sheets/{sheet}-teacher-sheet.pdf")]
    slug = tes_slug(sheet)
    if slug:
        cmds.append((["python3", "scripts/teacher-sheet-v2-pdf.py", "--tes", f"{sheet}.html"],
                     f"docs/tes/{slug}.pdf"))
    for cmd, out in cmds:
        r = subprocess.run(cmd, cwd=work, capture_output=True, text=True, env=env)
        if r.returncode != 0:
            made[out] = {"error": (r.stderr or r.stdout)[-400:]}
        else:
            made[out] = {"built": True}
    if slug and shutil.which("pandoc") and (work / f"docs/tes/{slug}.html").exists():
        r = subprocess.run(["python3", "scripts/teacher-sheet-tes-docx.py", f"docs/tes/{slug}.html"],
                           cwd=work, capture_output=True, text=True)
        made[f"docs/tes/{slug}.docx"] = {"built": r.returncode == 0} if r.returncode == 0 else {"error": r.stderr[-300:]}
    elif slug:
        made[f"docs/tes/{slug}.docx"] = {"skipped": "pandoc not installed" if not shutil.which("pandoc") else "Tes HTML not produced"}
    return made


def prepare_work(work):
    for rel in ("scripts", "data", "assets", "docs", "fonts", "images", "img"):
        src = ROOT / rel
        if src.exists():
            shutil.copytree(src, work / rel, dirs_exist_ok=True)
    for p in ROOT.glob("*.html"):
        shutil.copy2(p, work / p.name)
    for p in ROOT.glob("*.css"):
        shutil.copy2(p, work / p.name)
    for p in ROOT.glob("*.js"):
        shutil.copy2(p, work / p.name)


def check_html(sheet, work):
    page = f"{sheet}.html"
    if not (work / page).exists():
        return {"status": "no site page"}
    before = (work / page).read_text(encoding="utf-8")
    r = subprocess.run(["python3", "-c",
                        "import sys; sys.path.insert(0, 'scripts'); import importlib.util;"
                        "spec=importlib.util.spec_from_file_location('v2','scripts/teacher-sheet-v2.py');"
                        "m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);m.apply(sys.argv[1])", page],
                       cwd=work, capture_output=True, text=True)
    if r.returncode != 0:
        return {"status": "error", "detail": (r.stderr or r.stdout)[-300:]}
    after = (work / page).read_text(encoding="utf-8")
    return {"status": "matches source" if after == before else "differs from source",
            "committed_sha256": hashlib.sha256(before.encode()).hexdigest(),
            "generated_sha256": hashlib.sha256(after.encode()).hexdigest()}


def derivatives(selected):
    path = ROOT / "data/teacher-sheets/derivatives.json"
    old = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {"derivatives": []}
    kept = {(d["path"]): d for d in old.get("derivatives", [])}
    rows = []
    for sheet in sheets(selected if not selected else None):
        sv = source_version(sheet)
        for lang in LANGS:
            p = ROOT / "data/teacher-sheets" / lang / f"{sheet}.json"
            if not p.exists():
                continue
            rel = str(p.relative_to(ROOT))
            prev = kept.get(rel, {})
            d = json.loads(p.read_text(encoding="utf-8"))
            recorded = prev.get("translated_from_source_sha256") or d.get("translated_from_source_sha256")
            rows.append({
                "sheet": sheet, "lang": lang, "path": rel, "kind": "translation source",
                "source": sv["source"], "source_version_now": sv["source_version"],
                "source_sha256_now": sv["source_sha256"],
                "derivative_sha256": sha(p),
                "translated_from_source_sha256": recorded,
                "translated_from_source_version": prev.get("translated_from_source_version") or d.get("translated_from_source_version"),
                "link_status": ("linked, current" if recorded == sv["source_sha256"] else
                                "linked, source changed since translation" if recorded else
                                "unlinked: translated-from source version not recorded"),
            })
    # Tes overlay is an edition derivative of the English source, not a translation.
    for sheet in sheets(None):
        ov = ROOT / "data/teacher-sheets/tes" / f"{sheet}.json"
        if ov.exists():
            sv = source_version(sheet)
            rows.append({"sheet": sheet, "lang": "en", "path": str(ov.relative_to(ROOT)),
                         "kind": "Tes edition overlay (cannot override source content)",
                         "source": sv["source"], "source_version_now": sv["source_version"],
                         "source_sha256_now": sv["source_sha256"], "derivative_sha256": sha(ov)})
    return rows


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--sheet", action="append", default=[])
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--record-derivatives", action="store_true")
    ap.add_argument("--candidate-build", action="store_true")
    ap.add_argument("--skip-pdf", action="store_true")
    args = ap.parse_args()
    os.chdir(ROOT)
    chosen = sheets(args.sheet)

    if args.candidate_build:
        from teacher_sheet_release import candidate_build
        result = candidate_build(ROOT, args.sheet)
        print(f"candidate records: {len(result['candidate_records']['sheets'])} sheets")
        print(f"derivatives: {result['derivatives']['unlinked']} unlinked, {result['derivatives']['stale']} stale")
        return 0

    if args.record_derivatives:
        rows = derivatives(None)
        out = {"title": "Teacher-sheet derivatives linked to the English source",
               "rule": "data/teacher-sheets/en/<Sheet>.json is authoritative. Each translation records the source sha256 it was translated from. Unlinked means that version was never recorded.",
               "derivatives": rows}
        (ROOT / "data/teacher-sheets/derivatives.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        unlinked = sum(1 for r in rows if str(r.get("link_status", "")).startswith("unlinked"))
        print(f"wrote data/teacher-sheets/derivatives.json: {len(rows)} derivatives, {unlinked} translations unlinked")
        return 0

    problems = 0
    with tempfile.TemporaryDirectory(prefix="ts-gen-") as td:
        work = Path(td)
        prepare_work(work)
        for sheet in chosen:
            sv = source_version(sheet)
            print(f"== {sheet}  source {sv['source']} version {sv['source_version']} sha256 {sv['source_sha256'][:12]}")
            en = json.loads((ROOT / sv["source"]).read_text(encoding="utf-8"))
            ov = load_overlay(ROOT, sheet)
            if ov is not None:
                _, notes = apply_tes_overlay(en, ov)
                drift = overlay_drift(en, ov)
                print(f"   Tes overlay: filled from overlay {notes['filled_from_overlay'] or '-'}; "
                      f"ignored because source wins {notes['ignored_overlay_keys'] or '-'}; drift items {len(drift)}")
                for d in drift:
                    print(f"     DRIFT {d['key']}: {d['kind']}" + (f" ({d.get('old')})" if d.get("old") else ""))
            html = check_html(sheet, work)
            print(f"   site HTML: {html['status']}")
            if html["status"] not in ("matches source",):
                problems += 1
            built = build_pdfs(sheet, work, args.skip_pdf)
            for rel, info in built.items():
                if "error" in info:
                    print(f"   {rel}: BUILD ERROR {info['error'].strip()[:200]}")
                    problems += 1
                    continue
                if "skipped" in info:
                    print(f"   {rel}: skipped ({info['skipped']})")
                    continue
                gen_sha, com_sha = sha(work / rel), sha(ROOT / rel)
                same = gen_sha == com_sha
                # PDF bytes can differ by creation metadata; compare extracted text too.
                text_same = None
                if rel.endswith(".docx") and (ROOT / rel).exists() and (work / rel).exists():
                    text_same = docx_words(work / rel) == docx_words(ROOT / rel)
                if rel.endswith(".pdf") and shutil.which("pdftotext") and (ROOT / rel).exists() and (work / rel).exists():
                    a = subprocess.run(["pdftotext", "-layout", str(work / rel), "-"], capture_output=True).stdout
                    b = subprocess.run(["pdftotext", "-layout", str(ROOT / rel), "-"], capture_output=True).stdout
                    text_same = a == b
                state = "identical" if same else ("same text, different bytes" if text_same else "DIFFERS")
                print(f"   {rel}: {state}")
                if state == "DIFFERS":
                    problems += 1
                if args.write and (work / rel).exists():
                    shutil.copy2(work / rel, ROOT / rel)
                    print(f"     wrote {rel}")
            if args.write:
                page = work / f"{sheet}.html"
                if page.exists():
                    shutil.copy2(page, ROOT / page.name)
                    print(f"     wrote {sheet}.html")
    print(f"differences or errors: {problems}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
