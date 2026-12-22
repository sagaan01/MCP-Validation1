#!/usr/bin/env python3
"""Build one Word document of the interview pack, grouped by topic."""

from __future__ import annotations

import re
from collections import defaultdict
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "BIP-Data-Quality-Automation-Engineer-Interview-Pack.docx"

TOPIC_ORDER = [
    "Python",
    "pandas",
    "Code review",
    "SQL",
    "Data quality",
    "Reconciliation",
    "ETL and batch",
    "Testing",
    "Automation",
    "Automation design",
    "Linux and CI",
    "Splunk and logs",
    "Production support",
    "Market risk",
    "Market risk and controls",
    "Spoken interview",
    "Glossary",
]

LEVEL_ORDER = {
    "Foundation": 0,
    "Practical": 1,
    "Scenario": 2,
    "Advanced": 3,
    "Senior": 4,
}

QUESTION_RE = re.compile(r"^## Q\d+\. \[([^\]]+)\] (.+)$")
INLINE_RE = re.compile(r"(\*\*[^*]+\*\*|`[^`]+`)")


def set_run_font(run, name: str, size: int, bold: bool = False, color: RGBColor | None = None) -> None:
    run.font.name = name
    run._element.rPr.rFonts.set(qn("w:eastAsia"), name)
    run.font.size = Pt(size)
    run.bold = bold
    if color is not None:
        run.font.color.rgb = color


def shade_cell(cell, hex_color: str) -> None:
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), hex_color)
    shd.set(qn("w:val"), "clear")
    tc_pr.append(shd)


def add_page_number(paragraph) -> None:
    run = paragraph.add_run()
    fld_char_begin = OxmlElement("w:fldChar")
    fld_char_begin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = " PAGE "
    fld_char_end = OxmlElement("w:fldChar")
    fld_char_end.set(qn("w:fldCharType"), "end")
    run._r.append(fld_char_begin)
    run._r.append(instr)
    run._r.append(fld_char_end)


def add_inline(paragraph, text: str, size: int = 11, font: str = "Calibri") -> None:
    parts = INLINE_RE.split(text)
    if not parts:
        parts = [text]
    for part in parts:
        if not part:
            continue
        if part.startswith("**") and part.endswith("**"):
            run = paragraph.add_run(part[2:-2])
            set_run_font(run, font, size, bold=True)
        elif part.startswith("`") and part.endswith("`"):
            run = paragraph.add_run(part[1:-1])
            set_run_font(run, "Consolas", max(size - 1, 9))
        else:
            run = paragraph.add_run(part)
            set_run_font(run, font, size)


def add_code_block(doc: Document, lines: list[str]) -> None:
    paragraph = doc.add_paragraph()
    paragraph.paragraph_format.space_before = Pt(6)
    paragraph.paragraph_format.space_after = Pt(6)
    paragraph.paragraph_format.line_spacing = 1.0
    pf = paragraph.paragraph_format
    pf.left_indent = Inches(0.15)
    code = "\n".join(lines)
    run = paragraph.add_run(code if code else " ")
    set_run_font(run, "Consolas", 9)
    p_pr = paragraph._p.get_or_add_pPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), "F4F4F4")
    shd.set(qn("w:val"), "clear")
    p_pr.append(shd)


def add_table(doc: Document, rows: list[list[str]]) -> None:
    if not rows:
        return
    width = max(len(row) for row in rows)
    table = doc.add_table(rows=len(rows), cols=width)
    table.style = "Table Grid"
    table.autofit = True
    for r_index, row in enumerate(rows):
        for c_index in range(width):
            value = row[c_index] if c_index < len(row) else ""
            cell = table.cell(r_index, c_index)
            cell.text = ""
            paragraph = cell.paragraphs[0]
            add_inline(paragraph, value.strip(), size=9)
            if r_index == 0:
                shade_cell(cell, "1F4E79")
                for run in paragraph.runs:
                    run.font.color.rgb = RGBColor(255, 255, 255)
                    run.bold = True
    doc.add_paragraph()


def parse_table_row(line: str) -> list[str]:
    stripped = line.strip().strip("|")
    return [cell.strip() for cell in stripped.split("|")]


def is_table_separator(line: str) -> bool:
    return bool(re.match(r"^\s*\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)+\|?\s*$", line))


def add_markdown(doc: Document, text: str) -> None:
    lines = text.splitlines()
    index = 0
    while index < len(lines):
        line = lines[index]
        stripped = line.strip()
        if not stripped:
            index += 1
            continue
        if stripped.startswith("```"):
            index += 1
            code: list[str] = []
            while index < len(lines) and not lines[index].strip().startswith("```"):
                code.append(lines[index])
                index += 1
            add_code_block(doc, code)
            index += 1
            continue
        if stripped.startswith("|") and index + 1 < len(lines) and is_table_separator(lines[index + 1]):
            rows = [parse_table_row(stripped)]
            index += 2
            while index < len(lines) and lines[index].strip().startswith("|"):
                rows.append(parse_table_row(lines[index]))
                index += 1
            add_table(doc, rows)
            continue
        if stripped.startswith("#"):
            level = len(stripped) - len(stripped.lstrip("#"))
            heading = stripped[level:].strip()
            style = {1: "Heading 1", 2: "Heading 2", 3: "Heading 3"}.get(level, "Heading 3")
            paragraph = doc.add_heading(heading, level=min(level, 3))
            paragraph.style = style
            index += 1
            continue
        if stripped in {"---", "***"}:
            index += 1
            continue
        if stripped.startswith(">"):
            paragraph = doc.add_paragraph()
            paragraph.paragraph_format.left_indent = Inches(0.25)
            add_inline(paragraph, stripped.lstrip(">").strip(), size=11)
            for run in paragraph.runs:
                run.italic = True
            index += 1
            continue
        if re.match(r"^[-*] ", stripped):
            paragraph = doc.add_paragraph(style="List Bullet")
            add_inline(paragraph, stripped[2:].strip())
            index += 1
            continue
        numbered = re.match(r"^(\d+)\. ", stripped)
        if numbered:
            paragraph = doc.add_paragraph(style="List Number")
            add_inline(paragraph, stripped[numbered.end():].strip())
            index += 1
            continue
        paragraph = doc.add_paragraph()
        paragraph.paragraph_format.space_after = Pt(8)
        paragraph.paragraph_format.line_spacing = 1.08
        add_inline(paragraph, stripped)
        index += 1


def load_questions() -> dict[str, list[dict]]:
    grouped: dict[str, list[dict]] = defaultdict(list)
    for path in sorted((ROOT / "questions").glob("*.md")):
        if path.name.startswith("00-"):
            continue
        lines = path.read_text(encoding="utf-8").splitlines()
        current: dict | None = None
        bucket: str | None = None

        def flush() -> None:
            nonlocal current, bucket
            if current and bucket:
                grouped[current["topic"]].append(current)
            current = None
            bucket = None

        for line in lines:
            match = QUESTION_RE.match(line.strip())
            if match:
                flush()
                current = {
                    "level": match.group(1).strip(),
                    "topic": match.group(2).strip(),
                    "question": "",
                    "answer": "",
                    "example": "",
                    "follow": "",
                }
                continue
            if current is None:
                continue
            text = line.strip()
            if text.startswith("**Question.**"):
                bucket = "question"
                current[bucket] = text.removeprefix("**Question.**").strip()
            elif text.startswith("**Answer.**"):
                bucket = "answer"
                current[bucket] = text.removeprefix("**Answer.**").strip()
            elif text.startswith("**Real example.**"):
                bucket = "example"
                current[bucket] = text.removeprefix("**Real example.**").strip()
            elif text.startswith("**Follow-up.**"):
                bucket = "follow"
                current[bucket] = text.removeprefix("**Follow-up.**").strip()
            elif text.startswith("#") or text.startswith("Each item"):
                continue
            elif bucket and text:
                current[bucket] = (current[bucket] + " " + text).strip()
        flush()
    for topic, items in grouped.items():
        items.sort(key=lambda item: (LEVEL_ORDER.get(item["level"], 9), item["question"]))
    return grouped


def configure(doc: Document) -> None:
    section = doc.sections[0]
    section.top_margin = Inches(0.75)
    section.bottom_margin = Inches(0.75)
    section.left_margin = Inches(0.75)
    section.right_margin = Inches(0.75)
    section.page_width = Inches(8.5)
    section.page_height = Inches(11)
    footer = section.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = footer.add_run("BIP Data Quality Automation Engineer interview pack  ·  page ")
    set_run_font(run, "Calibri", 9, color=RGBColor(80, 80, 80))
    add_page_number(footer)
    styles = doc.styles
    styles["Normal"].font.name = "Calibri"
    styles["Normal"].font.size = Pt(11)
    for style_name, size in (("Heading 1", 18), ("Heading 2", 14), ("Heading 3", 12)):
        style = styles[style_name]
        style.font.name = "Calibri"
        style.font.size = Pt(size)
        style.font.color.rgb = RGBColor(31, 78, 121)
        style.font.bold = True


def add_label(doc: Document, label: str, body: str) -> None:
    paragraph = doc.add_paragraph()
    paragraph.paragraph_format.space_after = Pt(2)
    paragraph.paragraph_format.line_spacing_rule = WD_LINE_SPACING.SINGLE
    run = paragraph.add_run(label)
    set_run_font(run, "Calibri", 11, bold=True, color=RGBColor(31, 78, 121))
    paragraph2 = doc.add_paragraph()
    paragraph2.paragraph_format.space_after = Pt(8)
    add_inline(paragraph2, body)


def main() -> None:
    grouped = load_questions()
    ordered = [topic for topic in TOPIC_ORDER if topic in grouped]
    ordered.extend(sorted(topic for topic in grouped if topic not in TOPIC_ORDER))
    total = sum(len(grouped[topic]) for topic in ordered)

    doc = Document()
    configure(doc)
    doc.core_properties.title = "BIP Data Quality Automation Engineer Interview Pack"
    doc.core_properties.subject = "Technical interview preparation by topic"
    doc.core_properties.category = "Interview preparation"

    title = doc.add_heading("Data Quality Automation Engineer", level=1)
    title.alignment = WD_ALIGN_PARAGRAPH.LEFT
    subtitle = doc.add_paragraph()
    add_inline(subtitle, "BIP US Consulting  ·  full technical interview pack")
    intro = doc.add_paragraph()
    add_inline(
        intro,
        "This document is the complete pack: the job-description study guide, Python and pandas, SQL and data-quality controls, production and market-risk scenarios, and every practice question with its answer, example, and follow-up. Practice questions are grouped by topic.",
    )

    doc.add_heading("How to use this document", level=1)
    add_markdown(
        doc,
        """
Read Part I once and say the project story out loud.
Then study Parts II, III, and IV with a pen. Type the code and SQL, do not only read them.
Then answer the practice questions in Part V before you read the model answer.
Use this shape every time: name the grain and business date, give count and signed amount, separate missing keys from matched amount breaks, tie the difference to evidence, and fail the official job if anything remains unexplained.
""",
    )

    doc.add_heading("Contents", level=1)
    contents = [
        ["Part", "What it covers"],
        ["I", "Interview strategy, JD map, project story, mock rounds, cheat sheet"],
        ["II", "Python and pandas, from types through merges, logging, and tests"],
        ["III", "SQL tie-outs, data-quality rules, reconciliation, ETL and batch"],
        ["IV", "Linux, CI/CD, logs, UAT, VaR, FRTB, and production incidents"],
        ["V", f"Practice by topic: {total} questions"],
    ]
    for topic in ordered:
        contents.append([topic, f"{len(grouped[topic])} questions"])
    add_table(doc, contents)

    doc.add_page_break()
    doc.add_heading("Part I — Interview strategy", level=1)
    add_markdown(doc, (ROOT / "01-interview-preparation.md").read_text(encoding="utf-8"))

    doc.add_page_break()
    doc.add_heading("Part II — Python and pandas", level=1)
    add_markdown(doc, (ROOT / "02-python-pandas-deep-dive.md").read_text(encoding="utf-8"))

    doc.add_page_break()
    doc.add_heading("Part III — SQL, data quality, and batch", level=1)
    add_markdown(doc, (ROOT / "03-sql-dq-etl-deep-dive.md").read_text(encoding="utf-8"))

    doc.add_page_break()
    doc.add_heading("Part IV — Production, risk, and incidents", level=1)
    add_markdown(doc, (ROOT / "04-production-risk-scenarios.md").read_text(encoding="utf-8"))

    doc.add_page_break()
    doc.add_heading("Part V — Practice questions by topic", level=1)
    add_markdown(
        doc,
        "Say your answer before you read the model answer. Each topic stays together. Within a topic, foundation questions come before practical, scenario, advanced, and senior questions.",
    )

    written = 0
    for topic in ordered:
        doc.add_page_break()
        doc.add_heading(f"{topic} ({len(grouped[topic])} questions)", level=1)
        for number, item in enumerate(grouped[topic], start=1):
            written += 1
            heading = doc.add_heading(f"Q{number}. {item['question']}", level=2)
            heading.paragraph_format.space_before = Pt(12)
            meta = doc.add_paragraph()
            run = meta.add_run(f"{item['level']}  ·  {topic}")
            set_run_font(run, "Calibri", 10, color=RGBColor(90, 90, 90))
            add_label(doc, "Answer", item["answer"])
            add_label(doc, "Real example", item["example"])
            add_label(doc, "Follow-up", item["follow"])

    if written != total:
        raise SystemExit(f"wrote {written} of {total}")
    doc.save(OUT)
    print(f"saved {OUT} topics={len(ordered)} questions={written} bytes={OUT.stat().st_size}")


if __name__ == "__main__":
    main()
