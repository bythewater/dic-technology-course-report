#!/usr/bin/env python3
"""
Convert three Chinese PDFs to Word documents using EasyOCR OCR.
The PDFs have embedded CID fonts that can't be extracted as text,
so we render to images and OCR.
"""
import easyocr
import fitz
import re
import os
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn, nsdecls
from docx.oxml import parse_xml


# =========== Document creation helpers ===========

def create_doc():
    doc = Document()
    for s in doc.sections:
        s.top_margin = Cm(2.54)
        s.bottom_margin = Cm(2.54)
        s.left_margin = Cm(3.17)
        s.right_margin = Cm(3.17)
    style = doc.styles['Normal']
    style.font.name = 'Times New Roman'
    style.font.size = Pt(12)
    style.element.rPr.rFonts.set(qn('w:eastAsia'), u'宋体')
    style.paragraph_format.line_spacing = 1.5
    return doc


def add_p(doc, text, bold=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY,
          indent=None, sb=0, sa=0, size=12):
    if not text or not text.strip():
        return
    t = text.strip()
    p = doc.add_paragraph()
    r = p.add_run(t)
    r.font.name = u'宋体'
    r.font.size = Pt(size)
    r.bold = bold
    r._element.rPr.rFonts.set(qn('w:eastAsia'), u'宋体')
    pf = p.paragraph_format
    pf.alignment = align
    pf.line_spacing = 1.5
    pf.space_before = Pt(sb)
    pf.space_after = Pt(sa)
    if indent is not None:
        pf.first_line_indent = indent
    return p


def add_page_nums(doc):
    for s in doc.sections:
        f = s.footer
        f.is_linked_to_previous = False
        fp = f.paragraphs[0] if f.paragraphs else f.add_paragraph()
        fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r1 = fp.add_run()
        r1._r.append(parse_xml(
            f'<w:fldChar {nsdecls("w")} w:fldCharType="begin"/>'))
        r2 = fp.add_run()
        r2._r.append(parse_xml(
            f'<w:instrText {nsdecls("w")} xml:space="preserve"> PAGE </w:instrText>'))
        r3 = fp.add_run()
        r3._r.append(parse_xml(
            f'<w:fldChar {nsdecls("w")} w:fldCharType="end"/>'))


# =========== Line type detection ===========

def detect_type(line):
    if re.match(r'^[一二三四五六七八九十]+[、]', line):
        return 'h1'
    if re.match(r'^[（(][一二三四五六七八九十]+[）)]', line):
        return 'h2'
    if re.match(r'^(?:\d+[\.\、]|[（(]\d+[）)])', line):
        return 'num'
    if u'文件' in line and len(line) < 15:
        return 'hdr'
    if u'请示' in line and len(line) < 20:
        return 'qs'
    if line.startswith(u'附件'):
        return 'att'
    if any(kw in line for kw in [u'联系人', u'印发', u'抄送']):
        return 'ftr'
    if re.match(r'^[一-鿿A-Za-z]+[〔\[\(（]', line[:5]):
        return 'dnum'
    return 'norm'


def add_formatted(doc, line):
    t = re.sub(r'\s+', '', line)
    if not t:
        return
    dt = detect_type(t)
    if dt == 'h1':
        add_p(doc, t, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, sb=6, sa=3)
    elif dt == 'h2':
        add_p(doc, t, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT,
              indent=Cm(0.74), sb=3, sa=3)
    elif dt == 'num':
        add_p(doc, t, indent=Cm(0.74))
    elif dt == 'hdr':
        add_p(doc, t, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, sb=6, size=14)
    elif dt == 'qs':
        add_p(doc, t, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, sb=6, sa=12, size=15)
    elif dt == 'att':
        add_p(doc, t, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT)
    elif dt == 'ftr':
        add_p(doc, t, align=WD_ALIGN_PARAGRAPH.LEFT)
    elif dt == 'dnum':
        add_p(doc, t, align=WD_ALIGN_PARAGRAPH.CENTER)
    else:
        add_p(doc, t, indent=Cm(0.74))


# =========== OCR Conversion ===========

def ocr_pdf_to_docx(pdf_path, out_path, doc_title=None):
    print(f"\n{os.path.basename(pdf_path)}")
    pdf = fitz.open(pdf_path)
    total = len(pdf)
    all_lines = []

    for i in range(total):
        print(f"  第{i+1}/{total}页...")
        page = pdf[i]
        mat = fitz.Matrix(200/72, 200/72)
        pix = page.get_pixmap(matrix=mat)
        img_path = os.path.join("/tmp", f"ocr_{i}.png")
        pix.save(img_path)

        # OCR with filtering
        results = reader.readtext(img_path, detail=1, paragraph=False)
        results.sort(key=lambda r: (r[0][0][1], r[0][0][0]))

        page_lines = []
        for bbox, text, conf in results:
            if conf > 0.1:  # Filter low confidence
                t = text.strip()
                if t:
                    page_lines.append(t)
        all_lines.extend(page_lines)
        os.remove(img_path)

    pdf.close()
    print(f"  识别 {len(all_lines)} 行")

    # Build Word doc
    doc = create_doc()
    if doc_title:
        add_p(doc, doc_title, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER,
              sa=12, size=16)

    for line in all_lines:
        add_formatted(doc, line)

    add_page_nums(doc)
    doc.save(out_path)
    print(f"  已保存: {out_path}")


# =========== Main ===========

print("初始化EasyOCR中文模型...")
reader = easyocr.Reader(['ch_sim', 'en'], gpu=False)
print("Ready!\n")

outdir = r"D:\cursor cc\first-cc\output"
os.makedirs(outdir, exist_ok=True)
dl = r"C:\Users\zyq\Downloads"

jobs = [
    (os.path.join(dl, r"1.《 桂林电子科技大学关于申报与匈牙利欧布达大学合作举办电气工程及其自动化专业本科教育项目的请示》.pdf"),
     os.path.join(outdir, "1-桂林电子科技大学关于申报中外合作办学项目的请示.docx"),
     "桂林电子科技大学关于申报与匈牙利欧布达大学合作举办\n电气工程及其自动化专业本科教育项目的请示"),
    (os.path.join(dl, r"附件1：《党委会关于申报桂林电子科技大学中外合作办学项目的决议文件》.pdf"),
     os.path.join(outdir, "附件1-党委会决议文件.docx"),
     "附件1：党委会关于申报桂林电子科技大学中外合作办学项目的决议文件"),
    (os.path.join(dl, r"附件2：《桂林电子科技大学与匈牙利欧布达大学合作举办电气工程及其自动化专业本科教育项目党建工作方案》.pdf"),
     os.path.join(outdir, "附件2-党建工作方案.docx"),
     "附件2：桂林电子科技大学与匈牙利欧布达大学\n合作举办电气工程及其自动化专业本科教育项目党建工作方案"),
]

for pdf_path, out_path, title in jobs:
    try:
        ocr_pdf_to_docx(pdf_path, out_path, title)
    except Exception as e:
        print(f"  失败: {e}")
        import traceback
        traceback.print_exc()

print("\n全部转换完成！")
