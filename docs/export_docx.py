"""
Export the project documentation (Markdown sections) to a Word .docx file.

Usage:
  python docs/export_docx.py

Outputs:
  docs/Loan_Approval_Prediction_Documentation.docx

Notes:
  - This is a simple Markdown -> docx renderer (headings, paragraphs, bullets, code blocks).
  - For a perfect conversion (tables, images, TOC fields), Pandoc is best, but this script
    avoids external dependencies beyond python-docx.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH


ROOT = Path(__file__).resolve().parents[1]
SECTIONS_DIR = ROOT / "docs" / "sections"
OUT_PATH = ROOT / "docs" / "Loan_Approval_Prediction_Documentation.docx"


@dataclass(frozen=True)
class ParseState:
    in_code_block: bool = False


def add_title_page(doc: Document) -> None:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run("Loan Approval Prediction System\n")
    run.bold = True
    run.font.size = 240000  # 24pt (in EMU-like units used by python-docx)

    p2 = doc.add_paragraph()
    p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p2.add_run("Project Documentation (40+ page report format)\n").italic = True

    p3 = doc.add_paragraph()
    p3.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p3.add_run("\nGenerated from repository sources\n")

    doc.add_page_break()


def add_toc_placeholder(doc: Document) -> None:
    doc.add_heading("Table of Contents", level=1)
    doc.add_paragraph(
        "Note: This document is generated. If you need an auto-updating TOC, "
        "open this .docx in Microsoft Word and insert a Table of Contents, "
        "or export using Pandoc."
    )
    doc.add_page_break()


def render_markdown(doc: Document, md_text: str) -> None:
    state = ParseState(in_code_block=False)
    code_lines: list[str] = []

    def flush_code():
        nonlocal code_lines
        if not code_lines:
            return
        para = doc.add_paragraph()
        run = para.add_run("\n".join(code_lines))
        run.font.name = "Courier New"
        code_lines = []

    for raw in md_text.splitlines():
        line = raw.rstrip("\n")

        if line.strip().startswith("```"):
            if not state.in_code_block:
                state = ParseState(in_code_block=True)
            else:
                state = ParseState(in_code_block=False)
                flush_code()
            continue

        if state.in_code_block:
            code_lines.append(line)
            continue

        if not line.strip():
            doc.add_paragraph("")
            continue

        # Headings
        if line.startswith("### "):
            doc.add_heading(line[4:].strip(), level=3)
            continue
        if line.startswith("## "):
            doc.add_heading(line[3:].strip(), level=2)
            continue
        if line.startswith("# "):
            doc.add_heading(line[2:].strip(), level=1)
            continue

        # Bullets
        if line.lstrip().startswith("- "):
            doc.add_paragraph(line.lstrip()[2:], style="List Bullet")
            continue
        if line.lstrip().startswith("* "):
            doc.add_paragraph(line.lstrip()[2:], style="List Bullet")
            continue

        # Default paragraph
        doc.add_paragraph(line)

    if state.in_code_block:
        flush_code()


def main() -> None:
    if not SECTIONS_DIR.exists():
        raise SystemExit(f"Missing docs sections folder: {SECTIONS_DIR}")

    doc = Document()
    add_title_page(doc)
    add_toc_placeholder(doc)

    section_files = sorted(SECTIONS_DIR.glob("*.md"))
    if not section_files:
        raise SystemExit(f"No .md files found in: {SECTIONS_DIR}")

    for path in section_files:
        md = path.read_text(encoding="utf-8")
        render_markdown(doc, md)
        doc.add_page_break()

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(OUT_PATH))
    print(f"Wrote: {OUT_PATH}")


if __name__ == "__main__":
    main()

