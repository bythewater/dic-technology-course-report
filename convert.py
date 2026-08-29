#!/usr/bin/env python3
"""
PDF转Word - 直接运行这个脚本即可
在VS Code终端里: python convert.py
"""
import easyocr, fitz, re, os, shutil
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn, nsdecls
from docx.oxml import parse_xml


def make_doc():
    doc = Document()
    for s in doc.sections:
        s.top_margin = Cm(2.54)
        s.bottom_margin = Cm(2.54)
        s.left_margin = Cm(3.17)
        s.right_margin = Cm(3.17)
    sty = doc.styles['Normal']
    sty.font.name = 'Times New Roman'
    sty.font.size = Pt(12)
    sty.element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
    sty.paragraph_format.line_spacing = 1.5
    return doc


def add_p(doc, text, bold=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY,
          indent=None, sb=0, sa=0, size=12):
    if not text or not text.strip(): return
    p = doc.add_paragraph()
    r = p.add_run(text.strip())
    r.font.name = '宋体'
    r.font.size = Pt(size)
    r.bold = bold
    r._element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
    pf = p.paragraph_format
    pf.alignment = align
    pf.line_spacing = 1.5
    pf.space_before = Pt(sb)
    pf.space_after = Pt(sa)
    if indent: pf.first_line_indent = indent
    return p


def add_pages(doc):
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


def classify(t):
    if re.match(r'^[一二三四五六七八九十]+[、]', t): return 'h1'
    if re.match(r'^[（(][一二三四五六七八九十]+[）)]', t): return 'h2'
    if re.match(r'^(?:\d+[\.\、]|[（(]\d+[）)])', t): return 'num'
    if '文件' in t and len(t) < 15: return 'hdr'
    if '请示' in t and len(t) < 20: return 'qs'
    if t.startswith('附件'): return 'att'
    if any(kw in t for kw in ['联系人', '印发', '抄送']): return 'ftr'
    if re.match(r'^[一-鿿A-Za-z]+[〔\[\(（]', t[:5]): return 'dnum'
    return 'norm'


def add_line(doc, t):
    t = re.sub(r'\s+', '', t)
    if not t: return
    d = classify(t)
    if d == 'h1': add_p(doc, t, True, WD_ALIGN_PARAGRAPH.LEFT, sb=6, sa=3)
    elif d == 'h2': add_p(doc, t, True, WD_ALIGN_PARAGRAPH.LEFT, Cm(0.74), 3, 3)
    elif d == 'num': add_p(doc, t, indent=Cm(0.74))
    elif d == 'hdr': add_p(doc, t, True, WD_ALIGN_PARAGRAPH.CENTER, sb=6, size=14)
    elif d == 'qs': add_p(doc, t, True, WD_ALIGN_PARAGRAPH.CENTER, sb=6, sa=12, size=15)
    elif d == 'att': add_p(doc, t, True, WD_ALIGN_PARAGRAPH.LEFT)
    elif d == 'ftr' or d == 'dnum': add_p(doc, t, align=WD_ALIGN_PARAGRAPH.LEFT)
    else: add_p(doc, t, indent=Cm(0.74))


def ocr_pdf(pdf_path, out_path, title):
    print(f"\n处理: {os.path.basename(pdf_path)}")
    pdf = fitz.open(pdf_path)
    reader = easyocr.Reader(['ch_sim', 'en'], gpu=False)
    all_text = []
    for i in range(len(pdf)):
        print(f"  第{i+1}/{len(pdf)}页...")
        pix = pdf[i].get_pixmap(matrix=fitz.Matrix(200/72, 200/72))
        img = f"/tmp/ocr_{i}.png"
        pix.save(img)
        for _, text, conf in reader.readtext(img, detail=1):
            if conf > 0.1 and text.strip():
                all_text.append(text.strip())
        os.remove(img)
    pdf.close()
    print(f"  共{len(all_text)}行")

    doc = make_doc()
    if title: add_p(doc, title, True, WD_ALIGN_PARAGRAPH.CENTER, sa=12, size=16)
    for line in all_text: add_line(doc, line)
    add_pages(doc)
    doc.save(out_path)
    print(f"  OK: {out_path}")


# === 配置 ===
DL = r"C:\Users\zyq\Downloads"  # 下载文件夹
OUT = r"C:\Users\zyq\Downloads"  # 输出目录（直接放下载文件夹）

jobs = [
    (os.path.join(DL, r"1.《 桂林电子科技大学关于申报与匈牙利欧布达大学合作举办电气工程及其自动化专业本科教育项目的请示》.pdf"),
     os.path.join(OUT, "1-桂林电子科技大学关于申报中外合作办学项目的请示.docx"),
     "桂林电子科技大学关于申报与匈牙利欧布达大学合作举办\n电气工程及其自动化专业本科教育项目的请示"),
    (os.path.join(DL, r"附件1：《党委会关于申报桂林电子科技大学中外合作办学项目的决议文件》.pdf"),
     os.path.join(OUT, "附件1-党委会决议文件.docx"),
     "附件1：党委会关于申报桂林电子科技大学中外合作办学项目的决议文件"),
    (os.path.join(DL, r"附件2：《桂林电子科技大学与匈牙利欧布达大学合作举办电气工程及其自动化专业本科教育项目党建工作方案》.pdf"),
     os.path.join(OUT, "附件2-党建工作方案.docx"),
     "附件2：桂林电子科技大学与匈牙利欧布达大学\n合作举办电气工程及其自动化专业本科教育项目党建工作方案"),
]

for pdf, docx, title in jobs:
    try:
        ocr_pdf(pdf, docx, title)
    except Exception as e:
        print(f"  失败: {e}")

print("\n全部完成！")
