"""
Add equations and table to the revised document - final fixed version.
Uses XML numeric character references for Greek symbols.
"""
from docx import Document
from docx.oxml.ns import nsdecls
from docx.oxml import parse_xml

doc = Document("d:/1yanjiusheng/作业/工程数值/Zhao_Yeqi_DEM_Concrete_Fracture_Revised.docx")

# ====== FIND TARGETS ======
target_eq = target_tbl = None
for i, p in enumerate(doc.paragraphs):
    t = p.text
    if "ultimately to complete fragmentation" in t:
        target_eq = p; print(f"Equations after para {i}")
    if "linear softening mode found to be optimal" in t:
        target_tbl = p; print(f"Table after para {i}")

# ====== HELPER: make equation paragraph ======
def eq_para(text, number=None):
    """Create equation paragraph. text can contain XML entities like &#x3C3;"""
    num_xml = ""
    if number:
        num_xml = (
            f'<w:r><w:tab/></w:r>'
            f'<w:r><w:rPr><w:rFonts w:ascii="Times New Roman"/><w:sz w:val="22"/></w:rPr>'
            f'<w:t xml:space="preserve">({number})</w:t></w:r>'
        )
    xml = (
        f'<w:p {nsdecls("w")}>'
        f'<w:pPr><w:jc w:val="center"/><w:spacing w:before="60" w:after="60" w:line="300"/>'
        f'<w:rPr><w:rFonts w:ascii="Times New Roman"/><w:i/><w:sz w:val="22"/></w:rPr></w:pPr>'
        f'<w:r><w:rPr><w:rFonts w:ascii="Times New Roman"/><w:i/><w:sz w:val="22"/></w:rPr>'
        f'<w:t xml:space="preserve">{text}</w:t></w:r>{num_xml}</w:p>'
    )
    return parse_xml(xml)

def spacer():
    return parse_xml(f'<w:p {nsdecls("w")}><w:pPr><w:spacing w:line="300"/></w:pPr></w:p>')

# ====== 1. EQUATIONS ======
# Insert in REVERSE order (each addnext puts element right after target)

# Last equation (right after target): text explanation
eq_text = eq_para("where F_i is the resultant force, m_i is the particle mass, a_i is the acceleration; F_n and F_s are the normal and shear contact forces; K_n and K_s are the normal and shear stiffness; U_n and &#x394;U_s are the normal overlap and shear displacement increment; &#x3C3;_b and &#x3C4;_b are the bond tensile and shear strengths respectively.", number="3")
target_eq._element.addnext(eq_text)

# 3rd: Bond failure criterion
eq3 = eq_para("&#x3C3; &#x2264; &#x3C3;_b  (tension)    or    &#x3C4; &#x2264; &#x3C4;_b  (shear)")
target_eq._element.addnext(eq3)

# 2nd: Force-displacement law
eq2 = eq_para("F_n = K_n &#x22C5; U_n,    F_s = K_s &#x22C5; &#x394;U_s", number="2")
target_eq._element.addnext(eq2)

# 1st: Newton's second law
eq1 = eq_para("F_i = m_i &#x22C5; a_i", number="1")
target_eq._element.addnext(eq1)

# Spacer before equations
target_eq._element.addnext(spacer())
print("Equations OK")

# ====== 2. TABLE ======
if target_tbl:
    headers = ["Model", "Key Features", "Advantages", "Limitations"]
    rows = [
        ["Parallel-Bond\nModel (PBM)",
         "Cement-like bonds\nwith finite stiffness\nand strength; transmits\nforces and moments",
         "Simple and well-\nestablished; captures\nbrittle and quasi-brittle\nfracture; efficient",
         "Point contact assumption;\nlimited residual strength;\nunderestimates shear\nresistance"],
        ["Flat-Joint\nModel (FJM)",
         "Finite-sized interface\ndivided into multiple\nsectors; each sector can\nfail independently",
         "Better residual strength;\nimproved Poisson's ratio;\ncaptures Modes I, II,\nand III fracture",
         "More complex calibration;\nhigher computational\ncost than PBM"],
        ["Softening\nContact Model",
         "Strain-softening after\npeak strength; linear,\nbilinear, or exponential\nsoftening laws",
         "Realistic fracture process\nzone; reduced mesh\nsensitivity; better\npost-peak behavior",
         "More parameters to\ncalibrate; convergence\ndifficulties in some cases"],
    ]
    widths = [1600, 2400, 2400, 2600]

    # Build table
    tbl = f'<w:tbl {nsdecls("w")}>'
    tbl += '<w:tblPr><w:tblW w:w="9000" w:type="dxa"/><w:jc w:val="center"/>'
    tbl += '<w:tblBorders>'
    for b in ["top","left","bottom","right","insideH","insideV"]:
        tbl += f'<w:{b} w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
    tbl += '</w:tblBorders><w:tblLook w:val="04A0"/></w:tblPr>'
    # Grid
    tbl += '<w:tblGrid>'
    for w in widths:
        tbl += f'<w:gridCol w:w="{w}"/>'
    tbl += '</w:tblGrid>'
    # Header row
    tbl += '<w:tr><w:trPr><w:trHeight w:val="400"/></w:trPr>'
    for ci, h in enumerate(headers):
        tbl += (f'<w:tc><w:tcPr><w:tcW w:w="{widths[ci]}" w:type="dxa"/>'
                f'<w:shd w:val="clear" w:color="auto" w:fill="D9E2F3"/>'
                f'<w:vAlign w:val="center"/></w:tcPr>'
                f'<w:p><w:pPr><w:jc w:val="center"/></w:pPr>'
                f'<w:r><w:rPr><w:rFonts w:ascii="Times New Roman"/><w:b/><w:sz w:val="18"/></w:rPr>'
                f'<w:t>{h}</w:t></w:r></w:p></w:tc>')
    tbl += '</w:tr>'
    # Data rows
    for row in rows:
        tbl += '<w:tr><w:trPr><w:trHeight w:val="1100"/></w:trPr>'
        for ci, cell in enumerate(row):
            tbl += f'<w:tc><w:tcPr><w:tcW w:w="{widths[ci]}" w:type="dxa"/></w:tcPr>'
            for line in cell.split('\n'):
                bold = 1 if ci == 0 else 0
                tbl += (f'<w:p><w:pPr><w:jc w:val="center"/><w:spacing w:line="220"/></w:pPr>'
                        f'<w:r><w:rPr><w:rFonts w:ascii="Times New Roman"/><w:sz w:val="16"/>'
                        + ('<w:b/>' if bold else '') +
                        f'</w:rPr><w:t xml:space="preserve">{line}</w:t></w:r></w:p>')
            tbl += '</w:tc>'
        tbl += '</w:tr>'
    tbl += '</w:tbl>'
    table_elem = parse_xml(tbl)

    # Caption
    cap = parse_xml(
        f'<w:p {nsdecls("w")}><w:pPr><w:jc w:val="center"/><w:spacing w:before="120" w:after="60" w:line="300"/></w:pPr>'
        f'<w:r><w:rPr><w:rFonts w:ascii="Times New Roman"/><w:b/><w:sz w:val="20"/></w:rPr>'
        f'<w:t>Table 1: Comparison of DEM Contact Models for Concrete Fracture Simulation</w:t></w:r></w:p>'
    )
    target_tbl._element.addnext(spacer())
    target_tbl._element.addnext(table_elem)
    target_tbl._element.addnext(cap)
    print("Table OK")
else:
    print("WARNING: target_tbl not found")

# ====== SAVE ======
out = "d:/1yanjiusheng/作业/工程数值/Zhao_Yeqi_DEM_Concrete_Fracture_Revised.docx"
doc.save(out)
print(f"Saved: {out}")
