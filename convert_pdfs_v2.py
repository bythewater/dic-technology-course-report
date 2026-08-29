#!/usr/bin/env python3
"""
Convert three PDFs to well-formatted Word documents.
PDFs 1-2: text-based, use pdfplumber
PDF 3: image-based, use OCR (easyocr)
"""
import pdfplumber
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn, nsdecls
from docx.oxml import parse_xml
import re
import os
import sys


# ============================================================
# DOCUMENT CREATION HELPERS
# ============================================================

def create_document():
    doc = Document()
    for section in doc.sections:
        section.top_margin = Cm(2.54)
        section.bottom_margin = Cm(2.54)
        section.left_margin = Cm(3.17)
        section.right_margin = Cm(3.17)
    style = doc.styles['Normal']
    font = style.font
    font.name = 'Times New Roman'
    font.size = Pt(12)
    style.element.rPr.rFonts.set(qn('w:eastAsia'), u'宋体')
    pf = style.paragraph_format
    pf.line_spacing = 1.5
    pf.space_after = Pt(0)
    pf.space_before = Pt(0)
    return doc


def add_para(doc, text, font_name=None, font_size=12, bold=False,
             alignment=WD_ALIGN_PARAGRAPH.JUSTIFY, first_line_indent=None,
             space_before=0, space_after=0, line_spacing=1.5):
    if not text or not text.strip():
        return
    para = doc.add_paragraph()
    run = para.add_run(text.strip())
    run.font.name = font_name if font_name else 'Times New Roman'
    run.font.size = Pt(font_size)
    run.bold = bold
    run._element.rPr.rFonts.set(qn('w:eastAsia'), u'宋体')
    pf = para.paragraph_format
    pf.alignment = alignment
    pf.line_spacing = line_spacing
    pf.space_before = Pt(space_before)
    pf.space_after = Pt(space_after)
    if first_line_indent is not None:
        pf.first_line_indent = first_line_indent
    return para


def add_page_numbers(doc):
    for section in doc.sections:
        footer = section.footer
        footer.is_linked_to_previous = False
        fp = footer.paragraphs[0] if footer.paragraphs else footer.add_paragraph()
        fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = fp.add_run()
        run._r.append(parse_xml(f'<w:fldChar {nsdecls("w")} w:fldCharType="begin"/>'))
        run2 = fp.add_run()
        run2._r.append(parse_xml(f'<w:instrText {nsdecls("w")} xml:space="preserve"> PAGE </w:instrText>'))
        run3 = fp.add_run()
        run3._r.append(parse_xml(f'<w:fldChar {nsdecls("w")} w:fldCharType="end"/>'))


# ============================================================
# TEXT-BASED PDF CONVERSION (PDFs 1 & 2)
# ============================================================

def is_doc_header(line):
    """Document header like '桂林电子科技大学文件'"""
    return len(line) < 15 and (u'文件' in line or u'通知' in line)

def is_doc_number(line):
    """Document number like '桂电报〔2026〕18号'"""
    return bool(re.match(r'^[一-鿿A-Za-z]+[〔\[\(（]', line))

def is_main_heading(line):
    """Main heading: 一、二、三、..."""
    return bool(re.match(r'^[一二三四五六七八九十]+[、]', line))

def is_sub_heading(line):
    """Sub heading: （一）（二）..."""
    return bool(re.match(r'^[（(][一二三四五六七八九十]+[）)]', line))

def is_section_num(line):
    """Numbered section: 1. 2. (1) (2)..."""
    return bool(re.match(r'^(?:\d+[\.\、]|[（(]\d+[）)])', line))

def is_qingshi_title(line):
    """请示 title line"""
    return u'请示' in line and len(line) < 20

def is_footer_info(line):
    """Footer information"""
    return any(kw in line for kw in [u'联系人', u'索引', u'印发', u'抄送', u'共印'])

def convert_text_pdf(pdf_path, output_path, doc_title=None):
    """Convert a text-based PDF to Word"""
    print(f"[文本] 处理: {os.path.basename(pdf_path)}")

    with pdfplumber.open(pdf_path) as pdf:
        raw_text = []
        for page in pdf.pages:
            t = page.extract_text()
            if t:
                raw_text.append(t)
    full_text = '\n'.join(raw_text)

    doc = create_document()

    # Add title
    if doc_title:
        add_para(doc, doc_title, u'宋体', 16, True,
                 WD_ALIGN_PARAGRAPH.CENTER, space_after=12)

    # Process line by line with intelligent paragraph joining
    lines = full_text.split('\n')
    buffer = []

    def flush_buffer(ptype='normal'):
        if not buffer:
            return
        text = ''.join(buffer).strip()
        if not text:
            buffer.clear()
            return

        if ptype == 'doc_header':
            add_para(doc, text, u'宋体', 14, True, WD_ALIGN_PARAGRAPH.CENTER, space_before=6)
        elif ptype == 'doc_number':
            add_para(doc, text, u'宋体', 12, alignment=WD_ALIGN_PARAGRAPH.CENTER)
        elif ptype == 'main_heading':
            add_para(doc, text, u'宋体', 12, True, WD_ALIGN_PARAGRAPH.LEFT, space_before=6, space_after=3)
        elif ptype == 'sub_heading':
            add_para(doc, text, u'宋体', 12, True, WD_ALIGN_PARAGRAPH.LEFT, first_line_indent=Cm(0.74), space_before=3, space_after=3)
        elif ptype == 'numbered':
            add_para(doc, text, u'宋体', 12, first_line_indent=Cm(0.74))
        elif ptype == 'qingshi_title':
            add_para(doc, text, u'宋体', 15, True, WD_ALIGN_PARAGRAPH.CENTER, space_before=6, space_after=12)
        elif ptype == 'footer':
            add_para(doc, text, u'宋体', 12, alignment=WD_ALIGN_PARAGRAPH.LEFT)
        elif ptype == 'attachment_title':
            add_para(doc, text, u'宋体', 12, True, WD_ALIGN_PARAGRAPH.LEFT)
        else:
            # Normal paragraph with two-character indent
            add_para(doc, text, u'宋体', 12, first_line_indent=Cm(0.74))
        buffer.clear()

    for line in lines:
        raw = line.strip()
        if not raw:
            flush_buffer('normal')
            continue

        stripped = re.sub(r'\s+', '', raw)

        # Determine type
        if is_doc_header(stripped):
            flush_buffer('normal')
            buffer.append(stripped)
            flush_buffer('doc_header')
        elif is_doc_number(stripped):
            flush_buffer('normal')
            buffer.append(stripped)
            flush_buffer('doc_number')
        elif is_main_heading(stripped):
            flush_buffer('normal')
            buffer.append(stripped)
            flush_buffer('main_heading')
        elif is_sub_heading(stripped):
            flush_buffer('normal')
            buffer.append(stripped)
            flush_buffer('sub_heading')
        elif is_section_num(stripped):
            flush_buffer('normal')
            buffer.append(stripped)
            flush_buffer('numbered')
        elif is_qingshi_title(stripped):
            flush_buffer('normal')
            buffer.append(stripped)
            flush_buffer('qingshi_title')
        elif is_footer_info(stripped):
            flush_buffer('normal')
            buffer.append(stripped)
            flush_buffer('footer')
        elif stripped.startswith(u'附件'):
            # Check if it's attachment title or just mention
            # Attachment titles are usually standalone short lines
            if len(stripped) < 30 or (u'党建' in stripped or u'党委' in stripped):
                flush_buffer('normal')
                buffer.append(stripped)
                flush_buffer('attachment_title')
            else:
                buffer.append(stripped)
        else:
            buffer.append(stripped)

    flush_buffer('normal')
    add_page_numbers(doc)
    doc.save(output_path)
    print(f"  OK: {output_path}")
    return True


# ============================================================
# OCR-BASED PDF CONVERSION (PDF 3 - image/scanned)
# ============================================================

def convert_ocr_pdf(pdf_path, output_path, doc_title=None):
    """Convert an image-based PDF using OCR"""
    print(f"[OCR] 处理: {os.path.basename(pdf_path)}")

    import fitz  # PyMuPDF
    import easyocr

    # Initialize EasyOCR with Chinese
    reader = easyocr.Reader(['ch_sim', 'en'], gpu=False)

    doc_pdf = fitz.open(pdf_path)
    doc = create_document()

    if doc_title:
        add_para(doc, doc_title, u'宋体', 16, True,
                 WD_ALIGN_PARAGRAPH.CENTER, space_after=12)

    all_text_lines = []

    for page_num in range(len(doc_pdf)):
        print(f"  OCR 第{page_num+1}/{len(doc_pdf)}页...")
        page = doc_pdf[page_num]

        # Render page to image at 300 DPI
        mat = fitz.Matrix(2.0, 2.0)  # 2x zoom = ~144 DPI for speed
        pix = page.get_pixmap(matrix=mat)
        img_data = pix.tobytes("png")

        # Save temp image for OCR
        temp_img = f"/tmp/page_{page_num}.png"
        pix.save(temp_img)

        # OCR
        results = reader.readtext(temp_img, detail=1, paragraph=True)

        # Sort results by vertical position (top), then horizontal (left)
        results.sort(key=lambda r: (r[0][0][1], r[0][0][0]))

        page_texts = []
        for bbox, text, conf in results:
            if text.strip():
                page_texts.append(text.strip())

        all_text_lines.extend(page_texts)

        # Clean up temp file
        try:
            os.remove(temp_img)
        except:
            pass

    doc_pdf.close()

    # Now process and add to doc
    for line in all_text_lines:
        stripped = line.strip()
        if not stripped:
            continue

        stripped = re.sub(r'\s+', '', stripped)

        if is_main_heading(stripped):
            add_para(doc, stripped, u'宋体', 12, True, WD_ALIGN_PARAGRAPH.LEFT,
                    space_before=6, space_after=3)
        elif is_sub_heading(stripped):
            add_para(doc, stripped, u'宋体', 12, True, WD_ALIGN_PARAGRAPH.LEFT,
                    first_line_indent=Cm(0.74), space_before=3, space_after=3)
        elif is_section_num(stripped):
            add_para(doc, stripped, u'宋体', 12, first_line_indent=Cm(0.74))
        elif stripped.startswith(u'附件'):
            add_para(doc, stripped, u'宋体', 12, True, WD_ALIGN_PARAGRAPH.LEFT)
        else:
            add_para(doc, stripped, u'宋体', 12, first_line_indent=Cm(0.74))

    add_page_numbers(doc)
    doc.save(output_path)
    print(f"  OK: {output_path}")
    return True


# ============================================================
# MAIN
# ============================================================

output_dir = r"D:\cursor cc\first-cc\output"
os.makedirs(output_dir, exist_ok=True)

downloads = r"C:\Users\zyq\Downloads"

conversions = [
    # PDF 1 - text-based
    {
        'pdf': os.path.join(downloads, r"1.《 桂林电子科技大学关于申报与匈牙利欧布达大学合作举办电气工程及其自动化专业本科教育项目的请示》.pdf"),
        'docx': os.path.join(output_dir, "1-桂林电子科技大学关于申报中外合作办学项目的请示.docx"),
        'title': "桂林电子科技大学关于申报与匈牙利欧布达大学合作举办\n电气工程及其自动化专业本科教育项目的请示",
        'method': 'text'
    },
    # PDF 2 - text-based
    {
        'pdf': os.path.join(downloads, r"附件1：《党委会关于申报桂林电子科技大学中外合作办学项目的决议文件》.pdf"),
        'docx': os.path.join(output_dir, "附件1-党委会决议文件.docx"),
        'title': "附件1：党委会关于申报桂林电子科技大学中外合作办学项目的决议文件",
        'method': 'text'
    },
    # PDF 3 - image-based (OCR)
    {
        'pdf': os.path.join(downloads, r"附件2：《桂林电子科技大学与匈牙利欧布达大学合作举办电气工程及其自动化专业本科教育项目党建工作方案》.pdf"),
        'docx': os.path.join(output_dir, "附件2-党建工作方案.docx"),
        'title': "附件2：桂林电子科技大学与匈牙利欧布达大学\n合作举办电气工程及其自动化专业本科教育项目党建工作方案",
        'method': 'ocr'
    },
]

for item in conversions:
    try:
        if item['method'] == 'text':
            convert_text_pdf(item['pdf'], item['docx'], item['title'])
        else:
            convert_ocr_pdf(item['pdf'], item['docx'], item['title'])
    except Exception as e:
        print(f"  FAILED: {e}")
        import traceback
        traceback.print_exc()

print("\n全部转换完成！")
