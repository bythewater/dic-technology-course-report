# -*- coding: utf-8 -*-
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import parse_xml

doc = Document()

style = doc.styles['Normal']
style.font.name = 'Times New Roman'
style.font.size = Pt(11)
style.paragraph_format.line_spacing = 1.5
style.paragraph_format.space_after = Pt(4)
style.element.rPr.rFonts.set(qn('w:eastAsia'), '\u5b8b\u4f53')

for section in doc.sections:
    section.top_margin = Cm(2.5)
    section.bottom_margin = Cm(2.5)
    section.left_margin = Cm(2.5)
    section.right_margin = Cm(2.5)

def set_hf(heading, size=16):
    for run in heading.runs:
        run.font.bold = True
        run.font.name = 'Times New Roman'
        run.element.rPr.rFonts.set(qn('w:eastAsia'), '\u9ed1\u4f53')
        run.font.size = Pt(size)
        run.font.color.rgb = RGBColor(0, 0, 0)

def add_h(text, level=1):
    h = doc.add_heading(text, level=level)
    sizes = {1: 16, 2: 14, 3: 12}
    set_hf(h, sizes.get(level, 12))
    return h

def add_p(text, bold=False, indent=False, size=11):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.font.name = 'Times New Roman'
    run.element.rPr.rFonts.set(qn('w:eastAsia'), '\u5b8b\u4f53')
    run.font.size = Pt(size)
    run.bold = bold
    if indent:
        p.paragraph_format.left_indent = Cm(0.75)
    return p

def add_table(headers, rows):
    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.style = 'Light Grid Accent 1'
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, h in enumerate(headers):
        cell = table.rows[0].cells[i]
        cell.text = ''
        run = cell.paragraphs[0].add_run(h)
        run.bold = True
        run.font.name = 'Times New Roman'
        run.element.rPr.rFonts.set(qn('w:eastAsia'), '\u5b8b\u4f53')
        run.font.size = Pt(9)
    for r_idx, row in enumerate(rows):
        for c_idx, val in enumerate(row):
            cell = table.rows[r_idx + 1].cells[c_idx]
            cell.text = ''
            run = cell.paragraphs[0].add_run(str(val))
            run.font.name = 'Times New Roman'
            run.element.rPr.rFonts.set(qn('w:eastAsia'), '\u5b8b\u4f53')
            run.font.size = Pt(9)
    doc.add_paragraph()
    return table

# ====== Title ======
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run('\u710a\u63a5\u63a5\u5934\u6c22\u8106\u884c\u4e3a\u7814\u7a76\u73b0\u72b6\u7efc\u8ff0')
run.font.name = 'Times New Roman'
run.element.rPr.rFonts.set(qn('w:eastAsia'), '\u9ed1\u4f53')
run.font.size = Pt(18)
run.bold = True

p2 = doc.add_paragraph()
p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
run2 = p2.add_run('\u57fa\u4e8e19\u7bc7\u56fd\u5185\u5916\u6587\u732e\u7684\u7efc\u5408\u5206\u6790')
run2.font.name = 'Times New Roman'
run2.element.rPr.rFonts.set(qn('w:eastAsia'), '\u5b8b\u4f53')
run2.font.size = Pt(12)
run2.font.color.rgb = RGBColor(100, 100, 100)

doc.add_paragraph()

# ====== Content ======
# Store all Chinese text in variables to avoid quoting issues
data = {}

# Read content from text file
import json
with open('D:/cursor cc/first-cc/scripts/review_content.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# Generate document from data structure
for item in data['content']:
    if item['type'] == 'h1':
        add_h(item['text'], level=1)
    elif item['type'] == 'h2':
        add_h(item['text'], level=2)
    elif item['type'] == 'h3':
        add_h(item['text'], level=3)
    elif item['type'] == 'p':
        add_p(item['text'], indent=item.get('indent', False), size=item.get('size', 11))
    elif item['type'] == 'table':
        add_table(item['headers'], item['rows'])
    elif item['type'] == 'refs':
        for ref in item['texts']:
            p = doc.add_paragraph()
            run = p.add_run(ref)
            run.font.name = 'Times New Roman'
            run.element.rPr.rFonts.set(qn('w:eastAsia'), '\u5b8b\u4f53')
            run.font.size = Pt(9)
            p.paragraph_format.space_after = Pt(2)

output_path = r'D:\cursor cc\first-cc\焊缝氢脆国内外研究现状综述.docx'
doc.save(output_path)
print('Done: ' + output_path)
