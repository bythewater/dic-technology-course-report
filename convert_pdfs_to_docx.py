import pdfplumber
from docx import Document
from docx.shared import Pt, Cm, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn, nsdecls
from docx.oxml import parse_xml
import re
import os


def create_document():
    """Create a new document with proper styles"""
    doc = Document()

    # Page setup
    for section in doc.sections:
        section.top_margin = Cm(2.54)
        section.bottom_margin = Cm(2.54)
        section.left_margin = Cm(3.17)
        section.right_margin = Cm(3.17)

    # Modify Normal style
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


def add_paragraph(doc, text, font_name=None, font_size=12, bold=False,
                  alignment=WD_ALIGN_PARAGRAPH.JUSTIFY, first_line_indent=None,
                  space_before=0, space_after=0, line_spacing=1.5):
    """Add a paragraph with proper formatting"""
    if not text or not text.strip():
        return

    para = doc.add_paragraph()
    run = para.add_run(text)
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


def detect_heading_pattern(text):
    """Detect heading level from text content"""
    if not text:
        return None

    if re.match(r'^[一二三四五六七八九十]+[、]', text):
        return 'heading1'

    if re.match(r'^[（(][一二三四五六七八九十]+[）)]', text):
        return 'heading2'

    if re.match(r'^\d+[\.\、\s]', text):
        return 'numbered'

    if re.match(r'^[（(]\d+[）)]', text):
        return 'numbered_item'

    return None


def extract_pdf_text(pdf_path):
    """Extract text from PDF preserving layout"""
    all_text = []
    with pdfplumber.open(pdf_path) as pdf:
        for i, page in enumerate(pdf.pages):
            text = page.extract_text()
            if text:
                all_text.append(text)
    return '\n'.join(all_text)


def convert_pdf_to_docx(pdf_path, output_path, doc_title=None):
    """Convert a PDF to well-formatted Word document"""
    print(f"Processing: {os.path.basename(pdf_path)}")

    full_text = extract_pdf_text(pdf_path)
    doc = create_document()

    if doc_title:
        add_paragraph(doc, doc_title, font_name=u'宋体', font_size=16, bold=True,
                      alignment=WD_ALIGN_PARAGRAPH.CENTER, space_after=12, line_spacing=1.5)

    lines = full_text.split('\n')
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        if not line:
            i += 1
            continue

        # Document header (e.g. "文件")
        if u'文件' in line and len(line) < 15:
            add_paragraph(doc, line, font_name=u'宋体', font_size=14, bold=True,
                          alignment=WD_ALIGN_PARAGRAPH.CENTER, space_before=6)
            i += 1
            continue

        # Document number line
        if re.match(r'^[一-鿿]+[〔\[\(（]', line) or re.match(r'^[一-鿿]+〔', line):
            add_paragraph(doc, line, font_name=u'宋体', font_size=12,
                          alignment=WD_ALIGN_PARAGRAPH.CENTER)
            i += 1
            continue

        # Heading detection
        htype = detect_heading_pattern(line)
        if htype == 'heading1':
            add_paragraph(doc, line, font_name=u'宋体', font_size=12, bold=True,
                          alignment=WD_ALIGN_PARAGRAPH.LEFT, space_before=6, space_after=3)
            i += 1
            continue
        elif htype == 'heading2':
            add_paragraph(doc, line, font_name=u'宋体', font_size=12, bold=True,
                          alignment=WD_ALIGN_PARAGRAPH.LEFT, first_line_indent=Cm(0.74),
                          space_before=3, space_after=3)
            i += 1
            continue
        elif htype in ('numbered', 'numbered_item'):
            add_paragraph(doc, line, font_name=u'宋体', font_size=12,
                          first_line_indent=Cm(0.74))
            i += 1
            continue

        # Special: "请示" title
        if u'请示' in line and len(line) < 20:
            add_paragraph(doc, line, font_name=u'宋体', font_size=15, bold=True,
                          alignment=WD_ALIGN_PARAGRAPH.CENTER, space_before=6, space_after=12)
            i += 1
            continue

        # Special: "附件" lines
        if line.startswith(u'附件'):
            add_paragraph(doc, line, font_name=u'宋体', font_size=12, bold=True,
                          alignment=WD_ALIGN_PARAGRAPH.LEFT)
            i += 1
            continue

        # Footer info
        if any(kw in line for kw in [u'联系人', u'索引', u'印发']):
            add_paragraph(doc, line, font_name=u'宋体', font_size=12,
                          alignment=WD_ALIGN_PARAGRAPH.LEFT)
            i += 1
            continue

        # Normal paragraph
        add_paragraph(doc, line, font_name=u'宋体', font_size=12,
                      first_line_indent=Cm(0.74))
        i += 1

    # Page numbers in footer
    for section in doc.sections:
        footer = section.footer
        footer.is_linked_to_previous = False
        fp = footer.paragraphs[0] if footer.paragraphs else footer.add_paragraph()
        fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = fp.add_run()
        fldChar1 = parse_xml(f'<w:fldChar {nsdecls("w")} w:fldCharType="begin"/>')
        run._r.append(fldChar1)
        run2 = fp.add_run()
        instrText = parse_xml(f'<w:instrText {nsdecls("w")} xml:space="preserve"> PAGE </w:instrText>')
        run2._r.append(instrText)
        run3 = fp.add_run()
        fldChar2 = parse_xml(f'<w:fldChar {nsdecls("w")} w:fldCharType="end"/>')
        run3._r.append(fldChar2)

    doc.save(output_path)
    print(f"  OK: {output_path}")
    return True


# Main conversion
output_dir = r"D:\cursor cc\first-cc\output"
os.makedirs(output_dir, exist_ok=True)

files = [
    (r"C:\Users\zyq\Downloads\1.《 桂林电子科技大学关于申报与匈牙利欧布达大学合作举办电气工程及其自动化专业本科教育项目的请示》.pdf",
     os.path.join(output_dir, "1-桂林电子科技大学关于申报中外合作办学项目的请示.docx"),
     "桂林电子科技大学关于申报与匈牙利欧布达大学合作举办\n电气工程及其自动化专业本科教育项目的请示"),

    (r"C:\Users\zyq\Downloads\附件1：《党委会关于申报桂林电子科技大学中外合作办学项目的决议文件》.pdf",
     os.path.join(output_dir, "附件1-党委会决议文件.docx"),
     "附件1：党委会关于申报桂林电子科技大学中外合作办学项目的决议文件"),

    (r"C:\Users\zyq\Downloads\附件2：《桂林电子科技大学与匈牙利欧布达大学合作举办电气工程及其自动化专业本科教育项目党建工作方案》.pdf",
     os.path.join(output_dir, "附件2-党建工作方案.docx"),
     "附件2：桂林电子科技大学与匈牙利欧布达大学\n合作举办电气工程及其自动化专业本科教育项目党建工作方案"),
]

for pdf_path, out_path, title in files:
    try:
        convert_pdf_to_docx(pdf_path, out_path, title)
    except Exception as e:
        print(f"  FAILED: {e}")
        import traceback
        traceback.print_exc()

print("\nAll conversions complete!")
