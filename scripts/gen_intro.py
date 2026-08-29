# -*- coding: utf-8 -*-
import json, os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn

doc = Document()

style = doc.styles['Normal']
style.font.name = 'Times New Roman'
style.font.size = Pt(12)
style.paragraph_format.line_spacing = 1.5
style.paragraph_format.space_after = Pt(6)
style.element.rPr.rFonts.set(qn('w:eastAsia'), '\u5b8b\u4f53')

for section in doc.sections:
    section.top_margin = Cm(2.54)
    section.bottom_margin = Cm(2.54)
    section.left_margin = Cm(3.17)
    section.right_margin = Cm(3.17)

def add_p(text, bold=False, indent=True, size=12):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.font.name = 'Times New Roman'
    run.element.rPr.rFonts.set(qn('w:eastAsia'), '\u5b8b\u4f53')
    run.font.size = Pt(size)
    run.bold = bold
    if indent:
        p.paragraph_format.first_line_indent = Cm(0.74)
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.5
    return p

title = doc.add_paragraph()
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = title.add_run('1  Introduction')
run.font.name = 'Times New Roman'
run.bold = True
run.font.size = Pt(16)

doc.add_paragraph()

# ====== Content from JSON ======
with open('D:/cursor cc/first-cc/scripts/intro_content.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

for para in data['paragraphs']:
    add_p(para['text'])

output = r'D:\cursor cc\first-cc\论文_Introduction.docx'
doc.save(output)
print('Done: ' + output)
