#!/usr/bin/env python3
"""
Convert three Chinese PDFs to Word documents using OCR.
All PDFs are processed via OCR for best Chinese text quality.
"""
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn, nsdecls
from docx.oxml import parse_xml
import re
import os
import sys


# ============================================================
# DOCUMENT HELPERS
# ============================================================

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
    style.element.rPr.rFonts.set(qn('w:eastAsia'), u'宋体')  # 宋体
    style.paragraph_format.line_spacing = 1.5
    return doc


def add_p(doc, text, font_name=None, size=12, bold=False,
          align=WD_ALIGN_PARAGRAPH.JUSTIFY, indent=None,
          sb=0, sa=0, ls=1.5):
    if not text or not text.strip():
        return
    p = doc.add_paragraph()
    r = p.add_run(text.strip())
    r.font.name = font_name or 'Times New Roman'
    r.font.size = Pt(size)
    r.bold = bold
    r._element.rPr.rFonts.set(qn('w:eastAsia'), u'宋体')
    pf = p.paragraph_format
    pf.alignment = align
    pf.line_spacing = ls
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
        r1._r.append(parse_xml(f'<w:fldChar {nsdecls("w")} w:fldCharType="begin"/>'))
        r2 = fp.add_run()
        r2._r.append(parse_xml(f'<w:instrText {nsdecls("w")} xml:space="preserve"> PAGE </w:instrText>'))
        r3 = fp.add_run()
        r3._r.append(parse_xml(f'<w:fldChar {nsdecls("w")} w:fldCharType="end"/>'))


# ============================================================
# OCR PIPELINE
# ============================================================

def ocr_pdf(pdf_path):
    """Convert PDF to text via OCR. Returns list of text lines."""
    import fitz
    import easyocr

    reader = easyocr.Reader(['ch_sim', 'en'], gpu=False)
    doc = fitz.open(pdf_path)
    total = len(doc)
    all_lines = []

    for i in range(total):
        print(f"  OCR {i+1}/{total}...")
        page = doc[i]
        # Render at 300 DPI for good OCR quality
        mat = fitz.Matrix(300/72, 300/72)
        pix = page.get_pixmap(matrix=mat)
        img_path = f"/tmp/pdf_ocr_{os.getpid()}_{i}.png"
        pix.save(img_path)

        results = reader.readtext(img_path, detail=1, paragraph=True)
        # Sort top-to-bottom
        results.sort(key=lambda r: (r[0][0][1], r[0][0][0]))

        for _, text, conf in results:
            t = text.strip()
            if t and conf > 0.3:
                all_lines.append(t)

        try:
            os.remove(img_path)
        except:
            pass

    doc.close()
    return all_lines


def detect_line_type(line):
    """Classify a text line for formatting."""
    if not line:
        return 'normal'

    # Main heading: 一、二、三、...
    if re.match(r'^[一二三四五六七八九十]+[、]', line):
        return 'h1'
    # Sub heading: （一）（二）...
    if re.match(r'^[（(][一二三四五六七八九十]+[）)]', line):
        return 'h2'
    # Numbered: 1. 2. 3. (1) (2) ...
    if re.match(r'^(?:\d+[\.\、]|[（(]\d+[）)])', line):
        return 'num'
    # Short header lines
    if u'文件' in line and len(line) < 15:  # 文件
        return 'doc_header'
    if u'请示' in line and len(line) < 20:  # 请示
        return 'qingshi'
    if line.startswith(u'附件'):  # 附件
        return 'attach'
    if any(kw in line for kw in [u'联系人', u'印发', u'抄送']):
        return 'footer'
    # Document number
    if re.match(r'^[一-鿿]+[\[\(（〔]', line[:5]):
        return 'doc_num'

    return 'normal'


def build_docx(lines, title, output_path):
    """Build formatted Word doc from OCR lines."""
    doc = create_doc()

    if title:
        add_p(doc, title, u'宋体', 16, True,
              WD_ALIGN_PARAGRAPH.CENTER, sa=12)

    for line in lines:
        t = line.strip()
        if not t:
            continue
        t = re.sub(r'\s+', '', t)
        dtype = detect_line_type(t)

        if dtype == 'h1':
            add_p(doc, t, u'宋体', 12, True,
                  WD_ALIGN_PARAGRAPH.LEFT, sb=6, sa=3)
        elif dtype == 'h2':
            add_p(doc, t, u'宋体', 12, True,
                  WD_ALIGN_PARAGRAPH.LEFT, indent=Cm(0.74), sb=3, sa=3)
        elif dtype == 'num':
            add_p(doc, t, u'宋体', 12, indent=Cm(0.74))
        elif dtype == 'doc_header':
            add_p(doc, t, u'宋体', 14, True,
                  WD_ALIGN_PARAGRAPH.CENTER, sb=6)
        elif dtype == 'qingshi':
            add_p(doc, t, u'宋体', 15, True,
                  WD_ALIGN_PARAGRAPH.CENTER, sb=6, sa=12)
        elif dtype == 'attach':
            add_p(doc, t, u'宋体', 12, True,
                  WD_ALIGN_PARAGRAPH.LEFT)
        elif dtype == 'footer':
            add_p(doc, t, u'宋体', 12, WD_ALIGN_PARAGRAPH.LEFT)
        elif dtype == 'doc_num':
            add_p(doc, t, u'宋体', 12, align=WD_ALIGN_PARAGRAPH.CENTER)
        else:
            add_p(doc, t, u'宋体', 12, indent=Cm(0.74))

    add_page_nums(doc)
    doc.save(output_path)
    print(f"  OK: {output_path}")


# ============================================================
# MAIN
# ============================================================

outdir = r"D:\cursor cc\first-cc\output"
os.makedirs(outdir, exist_ok=True)
dl = r"C:\Users\zyq\Downloads"

jobs = [
    {
        'pdf': os.path.join(dl, r"1.《 桂林电子科技大学关于申报与匈牙利欧布达大学合作举办电气工程及其自动化专业本科教育项目的请示》.pdf"),
        'docx': os.path.join(outdir, "1-桂林电子科技大学关于申报中外合作办学项目的请示.docx"),
        'title': "桂林电子科技大学关于申报与匈牙利欧布达大学合作举办\n电气工程及其自动化专业本科教育项目的请示",
    },
    {
        'pdf': os.path.join(dl, r"附件1：《党委会关于申报桂林电子科技大学中外合作办学项目的决议文件》.pdf"),
        'docx': os.path.join(outdir, "附件1-党委会决议文件.docx"),
        'title': "附件1：党委会关于申报桂林电子科技大学中外合作办学项目的决议文件",
    },
    {
        'pdf': os.path.join(dl, r"附件2：《桂林电子科技大学与匈牙利欧布达大学合作举办电气工程及其自动化专业本科教育项目党建工作方案》.pdf"),
        'docx': os.path.join(outdir, "附件2-党建工作方案.docx"),
        'title': "附件2：桂林电子科技大学与匈牙利欧布达大学\n合作举办电气工程及其自动化专业本科教育项目党建工作方案",
    },
]

for job in jobs:
    print(f"\n处理: {os.path.basename(job['pdf'])}")
    try:
        lines = ocr_pdf(job['pdf'])
        print(f"  识别 {len(lines)} 行文字")
        build_docx(lines, job['title'], job['docx'])
    except Exception as e:
        print(f"  FAILED: {e}")
        import traceback
        traceback.print_exc()

print("\n全部完成！")
