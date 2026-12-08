"""Convert a simple Markdown brief to a styled A4 .docx with python-docx.

Usage: python3 -E research-kit/tools/md2docx.py input.md output.docx
Supports: # / ## / ### headings, paragraphs, - and nested - bullets, 1. numbered items,
pipe tables (header shaded and repeated, rows never split), ``` code blocks, --- rules,
**bold**, *italic*, `code`, [text](url) links. Footer: confidentiality line + page number.
"""
import os as _os, sys as _sys
# research-kit/tools holds select.py, which would shadow the standard library "select" module
# when this script runs without -I; drop this folder from the import path first.
_HERE = _os.path.dirname(_os.path.abspath(__file__))
_sys.path[:] = [p for p in _sys.path if _os.path.abspath(p or _os.getcwd()) != _HERE]
import re
import sys

from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

SRC, OUT = sys.argv[1], sys.argv[2]
FONT = "Arial"
MONO = "Courier New"
BODY_PT = 10.5
TABLE_PT = 9
NAVY = RGBColor(0x1F, 0x3A, 0x5F)
LINK = "0563C1"
PAGE_W_CM = 21.0 - 2 * 2.0
FOOTER = "Confidential: client data. Internal team use only.   Page "

doc = Document()
sec = doc.sections[0]
sec.orientation = WD_ORIENT.PORTRAIT
sec.page_width, sec.page_height = Cm(21.0), Cm(29.7)
sec.left_margin = sec.right_margin = Cm(2.0)
sec.top_margin = sec.bottom_margin = Cm(1.8)


def set_font(style, size, bold=None, color=None, font=FONT):
    style.font.name = font
    style.font.size = Pt(size)
    rpr = style.element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.append(rfonts)
    for a in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rfonts.set(qn(a), font)
    if bold is not None:
        style.font.bold = bold
    if color is not None:
        style.font.color.rgb = color


styles = doc.styles
set_font(styles["Normal"], BODY_PT)
styles["Normal"].paragraph_format.space_after = Pt(4)
styles["Normal"].paragraph_format.line_spacing = 1.12
for name, size, before, after in (("Title", 20, 0, 6), ("Heading 1", 15, 16, 6), ("Heading 2", 12.5, 12, 4), ("Heading 3", 11, 10, 3)):
    st = styles[name]
    set_font(st, size, bold=True, color=NAVY)
    st.paragraph_format.space_before = Pt(before)
    st.paragraph_format.space_after = Pt(after)
    st.paragraph_format.keep_with_next = True
    st.font.italic = False
for name in ("List Bullet", "List Bullet 2", "List Number"):
    set_font(styles[name], BODY_PT)
    styles[name].paragraph_format.space_after = Pt(2)

fp = sec.footer.paragraphs[0]
fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = fp.add_run(FOOTER)
r.font.size = Pt(8)
r.font.color.rgb = RGBColor(0x66, 0x66, 0x66)
for kind, text in (("begin", None), (None, "PAGE"), ("end", None)):
    run = fp.add_run()
    run.font.size = Pt(8)
    if kind:
        el = OxmlElement("w:fldChar")
        el.set(qn("w:fldCharType"), kind)
    else:
        el = OxmlElement("w:instrText")
        el.set(qn("xml:space"), "preserve")
        el.text = text
    run._r.append(el)

TOKEN = re.compile(r"(\*\*.+?\*\*|\*[^*\s][^*]*?\*|`[^`]+`|\[[^\]]+\]\([^)\s]+\))")
LINK_RE = re.compile(r"^\[([^\]]+)\]\(([^)\s]+)\)$")


def add_link(par, url, text, size=None, bold=False):
    r_id = par.part.relate_to(url, RT.HYPERLINK, is_external=True)
    h = OxmlElement("w:hyperlink")
    h.set(qn("r:id"), r_id)
    run = OxmlElement("w:r")
    rpr = OxmlElement("w:rPr")
    rfonts = OxmlElement("w:rFonts")
    for a in ("w:ascii", "w:hAnsi", "w:cs"):
        rfonts.set(qn(a), FONT)
    rpr.append(rfonts)
    if bold:
        rpr.append(OxmlElement("w:b"))
    col = OxmlElement("w:color")
    col.set(qn("w:val"), LINK)
    rpr.append(col)
    u = OxmlElement("w:u")
    u.set(qn("w:val"), "single")
    rpr.append(u)
    if size:
        sz = OxmlElement("w:sz")
        sz.set(qn("w:val"), str(int(size * 2)))
        rpr.append(sz)
    run.append(rpr)
    t = OxmlElement("w:t")
    t.set(qn("xml:space"), "preserve")
    t.text = text
    run.append(t)
    h.append(run)
    par._p.append(h)


def add_inline(par, text, size=None, bold_all=False):
    for part in TOKEN.split(text):
        if not part:
            continue
        if part.startswith("**") and part.endswith("**"):
            inner = part[2:-2]
            sub = LINK_RE.match(inner)
            if sub:
                add_link(par, sub.group(2), sub.group(1), size, bold=True)
                continue
            r = par.add_run(inner)
            r.bold = True
        elif part.startswith("*") and part.endswith("*") and len(part) > 2:
            r = par.add_run(part[1:-1])
            r.italic = True
            if bold_all:
                r.bold = True
        elif part.startswith("`") and part.endswith("`"):
            r = par.add_run(part[1:-1])
            r.font.name = MONO
            if bold_all:
                r.bold = True
        elif part.startswith("[") and "](" in part:
            m = LINK_RE.match(part)
            add_link(par, m.group(2), m.group(1), size, bold=bold_all)
            continue
        else:
            r = par.add_run(part)
            if bold_all:
                r.bold = True
        if size:
            r.font.size = Pt(size)


def shade(cell, fill):
    tcpr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)
    tcpr.append(shd)


def split_row(line):
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|"):
        line = line[:-1]
    return [c.strip() for c in line.split("|")]


def visible_len(s):
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
    return len(s.replace("**", "").replace("`", ""))


def add_table(rows):
    header, body = rows[0], rows[2:]
    ncol = len(header)
    body = [r + [""] * (ncol - len(r)) for r in body]
    weights = []
    for j in range(ncol):
        lens = [visible_len(header[j])] + [visible_len(r[j]) for r in body]
        weights.append(min(max(lens), 90) + 8)
    total = sum(weights)
    widths = [max(2.2, PAGE_W_CM * w / total) for w in weights]
    scale = PAGE_W_CM / sum(widths)
    widths = [w * scale for w in widths]
    t = doc.add_table(rows=1 + len(body), cols=ncol)
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    for i, row in enumerate([header] + body):
        for j, txt in enumerate(row):
            cell = t.rows[i].cells[j]
            cell.width = Cm(widths[j])
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(1)
            p.paragraph_format.line_spacing = 1.0
            add_inline(p, txt, size=TABLE_PT, bold_all=(i == 0))
            if i == 0:
                shade(cell, "DCE6F0")
    hdr = t.rows[0]._tr.get_or_add_trPr()
    el = OxmlElement("w:tblHeader")
    el.set(qn("w:val"), "true")
    hdr.append(el)
    for row in t.rows:
        trpr = row._tr.get_or_add_trPr()
        cs = OxmlElement("w:cantSplit")
        cs.set(qn("w:val"), "true")
        trpr.insert(0, cs)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)


def add_code(lines):
    for k, ln in enumerate(lines):
        p = doc.add_paragraph()
        pf = p.paragraph_format
        pf.space_after = Pt(0)
        pf.space_before = Pt(0)
        pf.line_spacing = 1.0
        pf.keep_with_next = k < len(lines) - 1
        r = p.add_run(ln if ln else " ")
        r.font.name = MONO
        r.font.size = Pt(8)
        ppr = p._p.get_or_add_pPr()
        shd = OxmlElement("w:shd")
        shd.set(qn("w:val"), "clear")
        shd.set(qn("w:color"), "auto")
        shd.set(qn("w:fill"), "F2F4F7")
        ppr.append(shd)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)


def add_rule():
    p = doc.add_paragraph()
    ppr = p._p.get_or_add_pPr()
    bdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    for k, v in (("w:val", "single"), ("w:sz", "6"), ("w:space", "1"), ("w:color", "BFC7D5")):
        bottom.set(qn(k), v)
    bdr.append(bottom)
    ppr.append(bdr)
    p.paragraph_format.space_after = Pt(6)


lines = open(SRC, encoding="utf-8").read().splitlines()
i = 0
first_heading = True
while i < len(lines):
    ln = lines[i]
    s = ln.strip()
    if not s:
        i += 1
        continue
    if s.startswith("```"):
        j = i + 1
        block = []
        while j < len(lines) and not lines[j].strip().startswith("```"):
            block.append(lines[j])
            j += 1
        add_code(block)
        i = j + 1
        continue
    if s.startswith("|"):
        rows = []
        while i < len(lines) and lines[i].strip().startswith("|"):
            rows.append(split_row(lines[i]))
            i += 1
        add_table(rows)
        continue
    if s == "---":
        add_rule()
        i += 1
        continue
    m = re.match(r"^(#{1,3})\s+(.*)$", s)
    if m:
        level = len(m.group(1))
        if level == 1 and first_heading:
            p = doc.add_paragraph(style="Title")
            first_heading = False
        else:
            p = doc.add_paragraph(style=f"Heading {max(level, 1)}")
        add_inline(p, m.group(2))
        i += 1
        continue
    m = re.match(r"^(\s*)- (.*)$", ln)
    if m:
        p = doc.add_paragraph(style="List Bullet 2" if len(m.group(1)) >= 2 else "List Bullet")
        add_inline(p, m.group(2))
        i += 1
        continue
    m = re.match(r"^(\s*)(\d+)\. (.*)$", ln)
    if m:
        p = doc.add_paragraph()
        pf = p.paragraph_format
        pf.left_indent = Cm(0.9 + (0.7 if len(m.group(1)) >= 2 else 0))
        pf.first_line_indent = Cm(-0.6)
        pf.space_after = Pt(2)
        r = p.add_run(f"{m.group(2)}.\t")
        r.bold = True
        pf.tab_stops.add_tab_stop(pf.left_indent)
        add_inline(p, m.group(3))
        i += 1
        continue
    if s.startswith("**") and s.endswith("**") and s.count("**") == 2:
        # a fully bold line (a question or a lead-in) stands on its own and stays with what follows
        p = doc.add_paragraph()
        p.paragraph_format.keep_with_next = True
        p.paragraph_format.space_before = Pt(6)
        add_inline(p, s)
        i += 1
        continue
    buf = [s]
    j = i + 1
    while j < len(lines) and lines[j].strip() and not re.match(r"^(\s*[-|#]|\s*\d+\. |```)", lines[j]):
        buf.append(lines[j].strip())
        j += 1
    p = doc.add_paragraph()
    add_inline(p, " ".join(buf))
    i = j

doc.core_properties.title = re.sub(r"^#\s*", "", lines[0]) if lines else ""
doc.core_properties.author = "Performance discussion draft"
doc.save(OUT)
print("saved", OUT)
