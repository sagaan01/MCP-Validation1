"""Build a Word copy of the rapid-revision handbook."""

from pathlib import Path

from docx import Document
from docx.enum.text import WD_LINE_SPACING
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "01-rapid-revision-handbook.md"
OUTPUT = ROOT / "DQ-Automation-Tester-Revision-Handbook.docx"


def set_run_font(run, size=11, bold=False, code=False):
    run.bold = bold
    run.font.size = Pt(size)
    run.font.name = "Consolas" if code else "Calibri"
    run._element.rPr.rFonts.set(qn("w:eastAsia"), run.font.name)
    if code:
        run.font.color.rgb = RGBColor(0x1F, 0x3A, 0x5F)


def add_text(paragraph, text, size=11, code=False):
    parts = text.split("**")
    for index, part in enumerate(parts):
        if not part:
            continue
        run = paragraph.add_run(part.replace("`", ""))
        set_run_font(run, size=size, bold=index % 2 == 1, code=code)


def add_table(doc, rows):
    table = doc.add_table(rows=len(rows), cols=len(rows[0]))
    table.style = "Table Grid"
    for r_index, row in enumerate(rows):
        for c_index, value in enumerate(row):
            cell = table.rows[r_index].cells[c_index]
            cell.text = ""
            paragraph = cell.paragraphs[0]
            add_text(paragraph, value, size=9, code=False)
            if r_index == 0:
                for run in paragraph.runs:
                    run.bold = True
    doc.add_paragraph()


def main():
    doc = Document()
    section = doc.sections[0]
    section.top_margin = Inches(0.8)
    section.bottom_margin = Inches(0.8)
    section.left_margin = Inches(0.85)
    section.right_margin = Inches(0.85)

    lines = SOURCE.read_text(encoding="utf-8").splitlines()
    index = 0
    while index < len(lines):
        line = lines[index]
        if line.startswith("```"):
            index += 1
            block = []
            while index < len(lines) and not lines[index].startswith("```"):
                block.append(lines[index])
                index += 1
            paragraph = doc.add_paragraph()
            paragraph.paragraph_format.space_after = Pt(8)
            paragraph.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
            run = paragraph.add_run("\n".join(block))
            set_run_font(run, size=9, code=True)
            index += 1
            continue
        if line.startswith("|"):
            rows = []
            while index < len(lines) and lines[index].startswith("|"):
                cells = [cell.strip() for cell in lines[index].strip("|").split("|")]
                if not all(set(cell) <= {"-", " "} for cell in cells):
                    rows.append(cells)
                index += 1
            if rows:
                add_table(doc, rows)
            continue
        if line.startswith("# "):
            doc.add_heading(line[2:], level=0)
        elif line.startswith("## "):
            doc.add_heading(line[3:], level=1)
        elif line.startswith("### "):
            doc.add_heading(line[4:], level=2)
        elif line.startswith("- "):
            paragraph = doc.add_paragraph(style="List Bullet")
            add_text(paragraph, line[2:])
        elif line[:3].rstrip(".").isdigit() and ". " in line[:4]:
            paragraph = doc.add_paragraph(style="List Number")
            add_text(paragraph, line.split(". ", 1)[1])
        elif line.strip() == "---" or not line.strip():
            pass
        else:
            paragraph = doc.add_paragraph()
            add_text(paragraph, line)
        index += 1

    footer = section.footer.paragraphs[0]
    footer.text = "Data Quality Automation Tester revision handbook"
    doc.save(OUTPUT)
    print(f"wrote {OUTPUT} ({OUTPUT.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
