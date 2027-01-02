#!/usr/bin/env python3
"""Build semantic student-page preview PDFs for Tes editions (en, es, it).

Selects ONLY student-facing pages (whose top heading starts with a Student Page
heading in en/es/it) and fails closed if any selected page contains teacher-only
content (teacher notes, support/access table, grading rubric, answer key) or is blank.
"""
import re
from pathlib import Path
try:
    from pypdf import PdfReader, PdfWriter
except ImportError:  # CI unit tests mock PdfReader; the builder itself still needs pypdf.
    PdfReader = None
    PdfWriter = None

STUDENT_HEADING_PREFIXES = (
    "student page",
    "página a del alumnado",
    "página b del alumnado",
    "página c del alumnado",
    "página del alumnado",
    "página del estudiante",
    "pagina del estudiante",
    "pagina studente",
    "pagina dello studente",
    "scheda studente",
)
FORBIDDEN_TEACHER_MARKERS = (
    "for teachers only",
    "teacher only.",
    "solo para docentes",
    "solo para el profesorado",
    "solo per docenti",
    "solo per l’insegnante",
    "solo per l'insegnante",
    "answer key",
    "clave de respuestas",
    "chiave delle risposte",
    "how to assess it",
    "cómo evaluarlo",
    "come valutarlo",
    "support, challenge and access",
    "apoyo, reto y accesibilidad",
    "supporto, sfida e accessibilità",
    "optional hands-on extension",
    "extensión práctica opcional",
    "estensione pratica facoltativa",
    "teacher background",
    "common mistakes and how to fix them",
    "errores frecuentes y cómo corregirlos",
    "errori comuni e come correggerli",
)

def select_student_pages(pdf_path: Path):
    if PdfReader is None:
        raise RuntimeError("pypdf is required to read teacher-sheet PDFs")
    reader = PdfReader(str(pdf_path))
    selected = []
    in_student = False
    for idx, page in enumerate(reader.pages):
        raw = page.extract_text() or ""
        lines = [l.strip() for l in raw.splitlines() if l.strip()]
        low = re.sub(r"\s+", " ", raw).strip().lower()
        if len(low) < 40 or not lines:
            in_student = False
            continue
        first_line = lines[0].lower()
        is_student_start = any(first_line.startswith(h) for h in STUDENT_HEADING_PREFIXES)
        has_forbidden = any(m in low for m in FORBIDDEN_TEACHER_MARKERS)
        if is_student_start:
            if has_forbidden:
                raise RuntimeError(
                    f"{pdf_path} page {idx+1}: student page shares page with teacher-only content!"
                )
            selected.append(idx)
            in_student = True
        elif in_student:
            if has_forbidden:
                in_student = False
            else:
                selected.append(idx)
    if not selected:
        raise RuntimeError(f"{pdf_path}: no semantic student pages found!")
    return reader, selected

def build_preview(src_pdf: Path, out_pdf: Path):
    reader, indices = select_student_pages(src_pdf)
    if PdfWriter is None:
        raise RuntimeError("pypdf is required to write student preview PDFs")
    writer = PdfWriter()
    for idx in indices:
        writer.add_page(reader.pages[idx])
    out_pdf.parent.mkdir(parents=True, exist_ok=True)
    with out_pdf.open("wb") as f:
        writer.write(f)
    return [i + 1 for i in indices]

TARGETS = [
    ("docs/tes/global-fishing-watch-satellite-fishing-vessels-lesson.pdf", "docs/tes/preview/global-fishing-watch-preview-student-pages.pdf"),
    ("docs/tes/es/global-fishing-watch-satellite-fishing-vessels-lesson-es.pdf", "docs/tes/es/preview/global-fishing-watch-preview-student-pages-es.pdf"),
    ("docs/tes/it/global-fishing-watch-satellite-fishing-vessels-lesson-it.pdf", "docs/tes/it/preview/global-fishing-watch-preview-student-pages-it.pdf"),
    ("docs/tes/international-coastal-cleanup-plastic-data-lesson.pdf", "docs/tes/preview/international-coastal-cleanup-preview-student-pages.pdf"),
    ("docs/tes/es/international-coastal-cleanup-plastic-data-lesson-es.pdf", "docs/tes/es/preview/international-coastal-cleanup-preview-student-pages-es.pdf"),
    ("docs/tes/it/international-coastal-cleanup-plastic-data-lesson-it.pdf", "docs/tes/it/preview/international-coastal-cleanup-preview-student-pages-it.pdf"),
    ("docs/tes/billion-oyster-project-reef-restoration.pdf", "docs/tes/preview/billion-oyster-project-preview-student-pages.pdf"),
    ("docs/tes/es/billion-oyster-project-reef-restoration-es.pdf", "docs/tes/es/preview/billion-oyster-project-preview-student-pages-es.pdf"),
    ("docs/tes/it/billion-oyster-project-reef-restoration-it.pdf", "docs/tes/it/preview/billion-oyster-project-preview-student-pages-it.pdf"),
]

def main():
    root = Path(__file__).resolve().parent.parent
    for src_rel, out_rel in TARGETS:
        pages = build_preview(root / src_rel, root / out_rel)
        print(f"preview ok {out_rel} <- pages {pages} of {src_rel}")

if __name__ == "__main__":
    main()
