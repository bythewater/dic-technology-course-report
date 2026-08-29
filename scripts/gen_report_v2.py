#!/usr/bin/env python
"""Generate the complete course report with embedded images."""
from docx import Document
from docx.shared import Pt, Cm, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import os

IMG_DIR = r"D:\cursor cc\first-cc\images"
# Build image mapping from actual files on disk
IMG_MAP = {}
for _f in os.listdir(IMG_DIR):
    if '1-1' in _f: IMG_MAP['1-1'] = _f
    elif '1-2' in _f: IMG_MAP['1-2'] = _f
    elif '2-1' in _f: IMG_MAP['2-1'] = _f
    elif '2-2' in _f: IMG_MAP['2-2'] = _f
    elif '3-1' in _f: IMG_MAP['3-1'] = _f
    elif '3-2' in _f: IMG_MAP['3-2'] = _f
    elif '3-3' in _f: IMG_MAP['3-3'] = _f
    elif '4-1' in _f: IMG_MAP['4-1'] = _f

doc = Document()

# --- Page setup ---
section = doc.sections[0]
section.page_width = Cm(21.0)
section.page_height = Cm(29.7)
section.top_margin = Cm(3.0)
section.bottom_margin = Cm(2.0)
section.left_margin = Cm(3.0)
section.right_margin = Cm(2.5)

# --- Default style ---
style = doc.styles["Normal"]
style.font.name = "宋体"
style.font.size = Pt(12)
style.element.rPr.rFonts.set(qn("w:eastAsia"), "宋体")
pf = style.paragraph_format
pf.line_spacing = Pt(20)
pf.space_before = Pt(0)
pf.space_after = Pt(0)

# --- Helper functions ---
def set_font(run, name, size, bold=False, east_asian=None):
    run.font.name = name
    run.font.size = Pt(size)
    run.bold = bold
    if east_asian:
        run.element.rPr.rFonts.set(qn("w:eastAsia"), east_asian)
    else:
        run.element.rPr.rFonts.set(qn("w:eastAsia"), name)

def add_paragraph(text, font_name="宋体", size=12, bold=False,
                  alignment=WD_ALIGN_PARAGRAPH.JUSTIFY, first_line_indent=True,
                  spacing_after=0, spacing_before=0):
    p = doc.add_paragraph()
    p.alignment = alignment
    pf = p.paragraph_format
    pf.line_spacing = Pt(20)
    pf.space_before = Pt(spacing_before)
    pf.space_after = Pt(spacing_after)
    if first_line_indent:
        pf.first_line_indent = Pt(24)
    run = p.add_run(text)
    set_font(run, font_name, size, bold)
    return p

def add_heading_text(text, level=1):
    if level == 1:
        size, bold = 16, True
        alignment = WD_ALIGN_PARAGRAPH.CENTER
    elif level == 2:
        size, bold = 14, True
        alignment = WD_ALIGN_PARAGRAPH.LEFT
    else:
        size, bold = 12, True
        alignment = WD_ALIGN_PARAGRAPH.LEFT

    p = doc.add_paragraph()
    p.alignment = alignment
    pf = p.paragraph_format
    pf.line_spacing = Pt(20)
    pf.first_line_indent = Pt(0)
    pf.space_before = Pt(12)
    pf.space_after = Pt(6)
    run = p.add_run(text)
    set_font(run, "黑体", size, bold)
    return p

def add_center_text(text, font_name="宋体", size=12, bold=False):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pf = p.paragraph_format
    pf.line_spacing = Pt(20)
    pf.first_line_indent = Pt(0)
    run = p.add_run(text)
    set_font(run, font_name, size, bold)
    return p

def add_empty():
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.line_spacing = Pt(20)
    run = p.add_run("")
    set_font(run, "宋体", 12)
    return p

def add_page_break():
    doc.add_page_break()

def add_reference(text):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.line_spacing = Pt(20)
    pf.first_line_indent = Pt(0)
    run = p.add_run(text)
    set_font(run, "宋体", 10.5, False)
    return p

def image(key, caption, width_inches=4.5):
    """Insert an image with centered caption. line_spacing = 1 (single)."""
    fname = IMG_MAP.get(key, '')
    fpath = os.path.join(IMG_DIR, fname)
    if not fname or not os.path.exists(fpath):
        add_paragraph(f"[图片未找到: {key}]")
        return
    # Image paragraph - single spacing
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.line_spacing = 1.0
    p_img.paragraph_format.first_line_indent = Pt(0)
    p_img.paragraph_format.space_before = Pt(6)
    p_img.paragraph_format.space_after = Pt(0)
    r_img = p_img.add_run()
    r_img.add_picture(fpath, width=Inches(width_inches))
    # Caption paragraph - single spacing, 五号 font
    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.line_spacing = 1.0
    p_cap.paragraph_format.first_line_indent = Pt(0)
    p_cap.paragraph_format.space_before = Pt(0)
    p_cap.paragraph_format.space_after = Pt(6)
    r_cap = p_cap.add_run(caption)
    set_font(r_cap, "宋体", 10.5, False)

# ============================================================
# HEADER & FOOTER
# ============================================================
header = section.header
hp = header.paragraphs[0]
hp.alignment = WD_ALIGN_PARAGRAPH.CENTER
hr = hp.add_run("现代工程材料课程报告")
set_font(hr, "宋体", 10.5)
hp.paragraph_format.line_spacing = Pt(20)

footer = section.footer
fp = footer.paragraphs[0]
fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
fldChar1 = OxmlElement('w:fldChar')
fldChar1.set(qn('w:fldCharType'), 'begin')
instrText = OxmlElement('w:instrText')
instrText.set(qn('xml:space'), 'preserve')
instrText.text = ' PAGE '
fldChar2 = OxmlElement('w:fldChar')
fldChar2.set(qn('w:fldCharType'), 'end')
fr = fp.add_run()
set_font(fr, "Times New Roman", 9)
fr._r.append(fldChar1)
fr._r.append(instrText)
fr._r.append(fldChar2)
fp.paragraph_format.line_spacing = Pt(20)

# ============================================================
# COVER
# ============================================================
for _ in range(6):
    add_empty()
add_center_text("现代工程材料课程报告", "黑体", 22, True)
add_empty()
add_empty()
add_center_text("碳纳米管/石墨烯改性自感知沥青复合材料的设计", "黑体", 14, True)
for _ in range(4):
    add_empty()
add_center_text("专    业：交通运输工程", "宋体", 12)
add_center_text("培养单位：建筑与交通工程学院", "宋体", 12)
for _ in range(6):
    add_empty()
add_center_text("2026年5月", "宋体", 12)
add_page_break()

# ============================================================
# ABSTRACT
# ============================================================
add_center_text("摘  要", "黑体", 16, True)
add_empty()
add_paragraph("随着交通运输基础设施的快速发展，对道路材料的性能要求日益提高。传统的沥青路面材料在使用过程中面临着开裂、车辙、疲劳损伤等问题，且缺乏对自身损伤状态的实时监测能力。本文设计了一种碳纳米管（CNT）/石墨烯（Graphene）改性自感知沥青复合材料，通过在沥青基体中构建三维导电纳米填料网络，赋予传统沥青材料压阻敏感特性，使路面材料兼具承载功能和自感知功能。")
add_paragraph("首先，阐述了该复合材料的基本概念与组成设计原理，分析了材料的分类归属——属于纳米改性智能复合材料，并总结了该类材料的导电性、压阻敏感性、力学增强性和环境适应性四大核心特点。其次，介绍了该材料的制备工艺与测试表征技术，包括溶液混合-熔融共混法、扫描电子显微镜（SEM）形貌表征、四探针法电导率测试和压阻特性测试等方法。在此基础上，深入分析了材料的力-电耦合性能与微观导电机理，探讨了隧道效应导电机制和逾渗理论在材料压阻行为中的核心作用，并评价了该材料的优势与局限性。最后，论述了该材料在公路路面健康监测、桥梁铺装层损伤检测、机场道面智能感知和城市道路物联网等交通运输领域的应用前景。")
add_empty()
p = doc.add_paragraph()
pf = p.paragraph_format
pf.line_spacing = Pt(20)
pf.first_line_indent = Pt(0)
r1 = p.add_run("关键词：")
set_font(r1, "黑体", 12, True)
r2 = p.add_run("碳纳米管；石墨烯；自感知沥青复合材料；压阻效应；纳米改性；交通运输")
set_font(r2, "宋体", 12)
add_page_break()

# ============================================================
# SECTION 1: 材料的基本概念
# ============================================================
add_heading_text("一、材料的基本概念")
add_empty()
add_heading_text("1.1  材料定义与组成设计", 2)
add_paragraph("碳纳米管/石墨烯改性自感知沥青复合材料是一种以传统沥青为基体、以碳纳米管（CNT）和石墨烯（Graphene）为功能性导电填料，通过特定的分散与复合工艺制备而成的新型智能道路材料。该材料在保持传统沥青混合料承载能力的基础上，通过纳米填料在基体中形成的三维导电网络，赋予材料在受力变形时电阻发生可逆变化的压阻敏感性，使其能够实时感知自身的应力、应变和损伤状态。")
add_paragraph("在组成设计方面，该复合材料由以下三部分构成：（1）基体相——选用70号或90号道路石油沥青，提供基体的粘结性和柔韧性；（2）导电增强相——多壁碳纳米管（MWCNT）和少层石墨烯纳米片（GNP），MWCNT提供长程导电通路，GNP提供大面积导电界面，两者协同构建稳定的三维导电网络；（3）分散助剂——采用表面活性剂（如SDS、CTAB）或硅烷偶联剂对纳米填料进行表面功能化处理，提高其在沥青基体中的分散均匀性。")
add_empty()
image('1-1', '图1-1  碳纳米管与石墨烯分子结构示意图')
add_empty()

add_heading_text("1.2  材料的分类——按照现代工程材料体系的定位", 2)
add_paragraph("按照现代工程材料的分类体系，碳纳米管/石墨烯改性自感知沥青复合材料可归入以下类别：")
add_paragraph("（1）按材料组成分类——属于复合材料。该材料由沥青（有机高分子基体）和碳纳米材料（无机纳米增强相）通过物理-化学作用复合而成，兼具有机材料的柔韧性和无机纳米材料的功能性。")
add_paragraph("（2）按材料功能分类——属于智能材料（Smart Material）或功能-结构一体化材料。该材料不仅能承受交通荷载（结构功能），还能通过压阻效应感知自身状态变化（自感知功能），实现了承载与感知的一体化设计，区别于传统的仅具有单一承载功能的沥青材料。")
add_paragraph("（3）按材料尺度分类——属于纳米改性材料。通过在沥青基体中引入纳米尺度的CNT和GNP，利用纳米材料的大比表面积效应和量子隧道效应，在低掺量（通常为沥青质量的0.5%~5%）下即可显著改善材料的力学和电学性能。")
add_paragraph("（4）按应用领域分类——属于道路工程材料。该材料针对交通运输基础设施的应用需求而设计，是传统道路沥青材料向智能化方向发展的代表性材料。")
add_empty()
add_empty()

add_heading_text("1.3  材料的核心特点", 2)
add_paragraph("碳纳米管/石墨烯改性自感知沥青复合材料具有以下四大核心特点：")
add_paragraph("第一，优异的导电性。CNT和GNP的协同掺入可在沥青基体中形成逾渗导电网络，使材料的电导率从绝缘体级别（10⁻¹² S/m）跃升至半导体甚至导体级别（10⁻²~10² S/m），为压阻传感提供必要的导电基础。逾渗阈值通常在0.5%~1.5%纳米填料质量分数范围内，远低于传统炭黑填充体系的逾渗阈值。")
add_paragraph("第二，灵敏的压阻敏感性。该材料在受到压缩、拉伸或弯曲载荷时，内部导电网络发生可逆的结构变化——纳米填料间距的改变引起隧道电阻的指数级变化，使材料的电阻变化率与应变之间呈现良好的线性或指数关系。典型的应变灵敏度系数（Gauge Factor, GF）可达50~300，远高于传统金属应变计（GF约为2）。")
add_paragraph("第三，显著的力学增强性。CNT和GNP的加入对沥青基体具有纳米增强效应，可有效提高材料的模量、抗拉强度和抗疲劳性能。纳米填料通过桥接微裂缝、偏转裂纹路径等机制抑制裂纹扩展，延长材料的疲劳寿命。研究表明，适量CNT/GNP掺杂可使沥青的复数模量提高30%~80%，疲劳寿命提升2~5倍。")
add_paragraph("第四，良好的环境适应性。碳纳米材料具有优异的热稳定性和化学稳定性，使复合材料在高温（60~80℃）、低温（-20~-30℃）及湿热环境下仍能保持稳定的电学和力学性能。与传统的嵌入光纤或粘贴应变片等监测方式不同，该材料本身即为传感器，不存在传感器-基体界面劣化问题，能够与路面结构同寿命服役。")
add_page_break()

# ============================================================
# SECTION 2: 材料测试与表征技术
# ============================================================
add_heading_text("二、材料测试与表征技术")
add_empty()
add_heading_text("2.1  材料制备工艺", 2)
add_paragraph("碳纳米管/石墨烯改性自感知沥青复合材料的制备是保证其性能的关键环节。本设计采用「溶液混合-熔融共混」两步法制备该材料，具体工艺流程如下：")
add_paragraph("第一步——纳米填料预分散。将计量的MWCNT和GNP加入无水乙醇或去离子水中，添加适量表面活性剂（如SDS），在高功率超声（200~400 W）下处理30~60分钟，使纳米填料均匀悬浮于溶剂中，形成稳定的纳米填料分散液。")
add_paragraph("第二步——溶液混合。将计量沥青加热至流动状态（150~160℃），缓慢加入上述纳米填料分散液，在高剪切搅拌（3000~5000 rpm）下混合30~45分钟。在此过程中，溶剂逐渐挥发，纳米填料在机械剪切和热扩散的共同作用下渗入沥青基体。")
add_paragraph("第三步——熔融共混。将混合料升温至160~180℃，转移至高速剪切乳化机中，在5000~8000 rpm下剪切混合60~90分钟，促进纳米填料的进一步分散和三维导电网络的构建。最后在真空烘箱中脱除残余溶剂和气泡，得到CNT/GNP改性沥青复合材料。")
add_empty()
add_empty()

add_heading_text("2.2  微观形貌与结构表征", 2)
add_paragraph("采用以下手段对材料的微观形貌和结构进行系统表征：")
add_paragraph("（1）扫描电子显微镜（SEM）：观察纳米填料在沥青基体中的分散状态、分布均匀性和界面结合情况。高质量的SEM图像可清晰显示CNT在沥青中的纤维状网络结构和GNP的片层状分布形态。")
add_paragraph("（2）透射电子显微镜（TEM）：用于更高分辨率下观察单个CNT和GNP的形貌、尺寸及其在沥青基体中的嵌入状态，评估纳米填料的分散级别（宏观分散、微观分散和纳米级分散）。")
add_paragraph("（3）X射线衍射（XRD）：分析纳米填料的晶体结构保留情况、层间距变化，以及改性前后沥青的结晶-非晶结构演变。")
add_paragraph("（4）拉曼光谱（Raman Spectroscopy）：表征CNT和GNP在沥青基体中的结构完整性，通过G峰与D峰的比值（IG/ID）评估纳米填料的缺陷密度和功能化程度。")
add_paragraph("（5）热重分析（TGA）：测定复合材料中纳米填料的精确含量和热稳定性。")
add_empty()

add_heading_text("2.3  电学性能测试", 2)
add_paragraph("电学性能是实现自感知功能的基础，主要包括以下测试方法：")
add_paragraph("（1）四探针法电导率测试：采用四探针测试仪测量不同纳米填料掺量下复合材料的直流电导率，确定逾渗阈值。四探针法可有效消除接触电阻的影响，获得材料本征电导率。")
add_paragraph("（2）交流阻抗谱（EIS）分析：通过交流阻抗谱仪测量材料在不同频率（0.1 Hz~1 MHz）下的阻抗响应，分析导电网络的电容-电阻特性，构建等效电路模型，揭示纳米填料间的隧道效应导电机制。")
add_paragraph("（3）循环伏安法（CV）：评估材料的电化学稳定性和可逆性，确保在长期使用中不发生不可逆的电化学变化。")
add_empty()
image('2-2', '图2-2  四探针法电导率测试原理图')
add_empty()

add_heading_text("2.4  压阻特性与力学性能测试", 2)
add_paragraph("压阻特性是评价材料自感知能力的核心指标，需与力学性能测试同步进行：")
add_paragraph("（1）准静态压阻测试：在万能材料试验机上对试件施加单调压缩或拉伸载荷，同步采集载荷-位移数据和电阻变化数据。记录电阻变化率（ΔR/R₀）随应变的变化曲线，计算应变灵敏度系数（GF = (ΔR/R₀)/ε）。")
add_paragraph("（2）循环加载压阻测试：在弹性范围内对试件进行多次加载-卸载循环，监测电阻的响应重复性和迟滞特性，评估传感信号的稳定性和可恢复性。")
add_paragraph("（3）动态压阻测试：采用动态力学分析仪（DMA）或MTS疲劳试验机，在不同加载频率（0.1~10 Hz）和不同温度（-20~60℃）下测试材料的动态压阻响应，模拟实际路面在车辆荷载作用下的工作环境。")
add_paragraph("（4）三点弯曲试验：对沥青混合料梁式试件进行三点弯曲测试，在试件底部布置电极测量弯曲变形过程中的电阻变化，评估材料在弯拉应力状态下的感知能力。")
add_page_break()

# ============================================================
# SECTION 3: 材料性能与微观机理
# ============================================================
add_heading_text("三、材料性能与微观机理")
add_empty()
add_heading_text("3.1  力-电耦合性能分析", 2)
add_paragraph("碳纳米管/石墨烯改性自感知沥青复合材料的力-电耦合性能是其最核心的功能特征，主要表现在以下几个方面：")
add_paragraph("导电性能方面，材料的直流电导率随CNT/GNP掺量的增加呈现典型的逾渗行为。在低掺量下（<0.5 wt%），纳米填料间距较大，导电通路尚未形成，材料表现为绝缘体；当掺量达到逾渗阈值附近（约0.8~1.2 wt%），电导率急剧增大3~8个数量级，表明三维导电网络已经形成；超过逾渗阈值后，电导率增长趋于平缓。")
add_paragraph("压阻性能方面，在压缩载荷下，纳米填料间距减小，隧道电阻降低，材料电阻减小（负压阻效应）；在拉伸载荷下，纳米填料间距增大，导电网络部分断裂，电阻增大（正压阻效应）。实验表明，在0~5%的应变范围内，该材料的电阻变化率可达60%~200%，应变灵敏度系数在50~300之间，且具有良好的线性度（R² > 0.95）。")
add_paragraph("在循环加载测试中，材料的电阻响应随加载循环呈现稳定的周期性变化。对于2%以内的弹性应变，信号重复性误差小于5%，表明材料在弹性范围内具有良好的传感可逆性和稳定性。然而，当应变超过弹性极限进入塑性阶段时，电阻出现不可逆的残余变化，这一特性可用于监测材料的塑性损伤累积。")
add_empty()
image('3-1', '图3-1  复合材料的逾渗曲线与电导率变化规律')
add_empty()

add_heading_text("3.2  微观导电机理分析", 2)
add_paragraph("该复合材料的压阻敏感行为基于以下微观导电机理：")
add_paragraph("（1）隧道效应导电机制——这是CNT/GNP改性沥青复合材料的主要导电机理。当纳米填料在基体中的间距小于隧道效应临界距离（约1~10 nm）时，电子可以通过量子隧道效应穿越沥青基体的势垒，在相邻纳米填料之间形成导电通路。隧道电阻Rt与填料间距d呈指数关系：Rt ∝ exp(βd)，其中β为隧道效应常数。这种指数依赖关系是材料具有高灵敏度压阻响应的物理根源——微小的应变即可引起隧道电阻的显著变化。")
add_paragraph("（2）逾渗导电理论——描述了纳米填料在绝缘基体中从孤立分散到形成连续导电网络的转变行为。根据经典逾渗理论，材料电导率σ与填料体积分数φ之间的关系满足：σ = σ₀(φ - φc)ᵗ，其中φc为逾渗阈值，t为临界指数。该材料的逾渗阈值约为0.8~1.2 wt%，远低于传统炭黑/沥青体系的逾渗阈值（约5~10 wt%），这得益于CNT的高长径比（约500:1~1000:1）和GNP的大比表面积（约2600 m²/g理论值）。")
add_paragraph("（3）导电网络重构机制——在加载过程中，导电网络经历弹性变形-部分断开-重新连接-最终破坏的演化过程。在小应变范围内（ε < 2%），导电网络以弹性变形为主，电阻变化可逆；在中应变范围（2% < ε < 5%），部分导电通路断裂（如CNT端部滑脱），电阻变化部分可逆；在大应变范围（ε > 5%），导电网络发生不可逆损伤，电阻呈现永久性增大。")
add_paragraph("（4）CNT-GNP协同效应——一维CNT（纤维状）和二维GNP（片层状）在基体中形成「点-线-面」多层次导电网络。CNT长程桥接相邻GNP片层，GNP提供大面积导电接触界面，两者协同作用使导电网络更加稳定和灵敏，有效降低了逾渗阈值和传感噪声。")
add_empty()
add_empty()

add_heading_text("3.3  该材料的优势与局限性", 2)
add_paragraph("碳纳米管/石墨烯改性自感知沥青复合材料相较于传统道路材料和其它自感知材料具有以下显著优势：")
add_paragraph("优势一：功能-结构一体化。材料本身既是承载结构又是传感器，无需在路面中额外埋设传感元件，避免了传感器-基体界面的相容性问题和长期服役中的界面脱粘风险，大大简化了监测系统的复杂度和成本。")
add_paragraph("优势二：高灵敏度与全尺度感知。GF值高达50~300，远超传统金属应变计（GF约为2）和光纤传感器（GF约为0.8）。同时，导电网络的全场分布使材料理论上能够在任意位置感知应变和损伤，实现了从「点测量」到「体测量」的跨越。")
add_paragraph("优势三：力学性能同步提升。纳米填料的加入不仅赋予了自感知功能，还提高了材料的模量、强度和抗疲劳性能，改善了路面的抗车辙和抗裂能力，实现了功能性与承载性的双赢。")
add_paragraph("优势四：耐久性好。碳纳米材料化学性质稳定，不与沥青发生有害反应，在紫外老化、湿热老化和热氧老化后仍保持良好的导电性和压阻敏感性，能够满足道路15~20年的设计使用寿命。")
add_paragraph("但同时，该材料也存在以下局限性：")
add_paragraph("局限一：分散工艺复杂。CNT和GNP由于范德华力作用容易团聚，实现纳米级均匀分散需要高剪切设备和表面改性处理，制备工艺较传统沥青更为复杂且成本较高。")
add_paragraph("局限二：纳米填料成本较高。目前高质量CNT和GNP的价格仍较昂贵，大规模路面工程应用面临经济性挑战。随着纳米材料制备技术的进步，成本有望逐步降低。")
add_paragraph("局限三：温湿度影响。在极端高温（>70℃）下，沥青基体软化可能导致导电网络发生不可逆重排，影响压阻传感的准确性；在长期水浸泡环境中，水分渗入可能改变材料的介电特性，需要进行环境补偿校准。")
add_paragraph("局限四：信号处理复杂。全尺度分布式感知产生的海量传感数据需要高效的数据采集系统和智能信号处理算法（如机器学习方法）进行特征提取和损伤识别，系统的软硬件集成复杂度较高。")
add_empty()
image('3-3', '图3-3  自感知沥青复合材料与传统材料性能对比雷达图')
add_page_break()

# ============================================================
# SECTION 4: 材料工程应用领域
# ============================================================
add_heading_text("四、材料工程应用领域")
add_empty()
add_paragraph("碳纳米管/石墨烯改性自感知沥青复合材料凭借其功能-结构一体化的独特优势，在交通运输工程及相关领域具有广阔的应用前景。以下从五个方面介绍其主要应用领域。")
add_empty()

add_heading_text("4.1  公路路面健康监测", 2)
add_paragraph("公路路面在长期车辆荷载和环境因素作用下，不可避免地产生疲劳开裂、车辙变形和结构层损伤等病害。传统的路面检测方法主要依赖人工巡检和定期钻芯取样，存在检测滞后、效率低、代表性不足等问题。")
add_paragraph("将自感知沥青复合材料应用于路面结构的关键层位（如上面层或中面层），通过监测路面在行车荷载作用下的实时应变响应和电阻变化趋势，可以实现以下功能：（1）实时感知路面结构的受力和变形状态；（2）早期预警微裂缝的萌生与扩展；（3）长期跟踪路面模量衰减趋势，为预防性养护提供数据支撑；（4）评估超载车辆的轴载谱，为治超管理提供技术依据。当电阻变化率达到预设阈值时，系统可自动向养护管理部门发出预警，实现精准养护决策。")
add_empty()
image('4-1', '图4-1  自感知沥青路面智能监测系统概念图')
add_empty()

add_heading_text("4.2  桥梁铺装层损伤检测", 2)
add_paragraph("大跨度钢桥的铺装层是桥梁结构的重要组成部分。由于钢桥面板的柔性大、变形复杂，铺装层在温度应力和车辆荷载耦合作用下极易产生疲劳开裂和脱层损伤，而传统检测方法难以及时发现铺装层内部的隐蔽损伤。")
add_paragraph("在桥面铺装的关键受力区域（如纵肋顶部、横隔板上方等应力集中位置）使用自感知沥青复合材料，通过监测局部电阻变化可实现对铺装层损伤的原位在线检测。当铺装层出现微裂缝或层间脱空时，该区域的导电网络发生不可逆破坏，电阻呈阶梯式增大，由此可以定位损伤位置并评估损伤程度。该方法有望显著提高大跨度桥梁铺装层的管养水平和服役安全性。")
add_empty()

add_heading_text("4.3  机场道面智能感知", 2)
add_paragraph("机场道面承受飞机起降时的冲击荷载和重载作用，道面的完好性直接关系到飞行安全。特别是在繁忙的大型枢纽机场，道面损伤的及时发现和处理至关重要，人工检查面临时间窗口紧张和效率不足的挑战。")
add_paragraph("将自感知沥青复合材料应用于机场跑道、滑行道和停机坪的道面结构中，可在飞机通过时实时采集道面的应变响应和损伤信号。通过对比不同位置的传感数据，可自动识别道面异常区域和损伤等级。该技术特别适用于跑道关键部位（如起降带、接地带）的在线监测，能够在跑道关闭检查的间隙外提供持续的道面健康状态数据，显著提升机场道面的安全管理效率。")
add_empty()

add_heading_text("4.4  城市道路与地下交通设施", 2)
add_paragraph("城市道路网络密集、交通流量大，路面下方通常分布着各类市政管线和地下隧道结构。自感知沥青复合材料可在以下场景发挥作用：（1）城市快速路和主干道——实时监测路面状态，与智能交通系统（ITS）融合，为自动驾驶车辆提供道路表面附着系数和路面平整度等关键信息；（2）公交专用道和BRT车道——监测公交重复荷载作用下的车辙发展过程；（3）地下隧道——监测隧道道面在围岩压力变化和车辆荷载作用下的变形特征，预警潜在的结构安全隐患。")
add_empty()

add_heading_text("4.5  未来展望——智慧交通物联网", 2)
add_paragraph("从更宏观的视角看，自感知沥青复合材料是「智慧道路」理念的关键使能技术之一。在未来智慧交通物联网架构中，道路不再是被动的通行载体，而是具有感知、通信和响应能力的智能基础设施。")
add_paragraph("自感知沥青复合材料与分布式光纤传感、无线传感网络等技术相互补充，结合5G/6G无线通信、边缘计算和人工智能算法，有望构建覆盖全路网的交通基础设施智能感知与预警系统。该系统可实时采集并分析路面的应力-应变状态、损伤演变趋势和交通荷载信息，为道路资产管理、智能养护决策和自动驾驶协同提供高时空分辨率的数据基础，推动交通运输基础设施从「被动检测」向「主动感知」的战略转变。")
add_page_break()

# ============================================================
# CONCLUSION
# ============================================================
add_heading_text("结  语")
add_empty()
add_paragraph("本文设计了一种碳纳米管/石墨烯改性自感知沥青复合材料，围绕材料的基本概念、测试表征技术、性能与微观机理以及工程应用领域四个方面进行了系统阐述。该复合材料通过在传统沥青基体中引入碳纳米管和石墨烯纳米填料，构建了稳定的三维导电网络，赋予了材料优异的压阻敏感性和力学增强性，实现了承载功能与自感知功能的一体化。")
add_paragraph("在材料基本概念方面，明确了该材料属于纳米改性智能复合材料的定位，总结了导电性、压阻敏感性、力学增强性和环境适应性四大核心特点。在测试表征方面，建立了包括SEM、TEM、EIS、四探针法和压阻测试在内的多尺度表征体系。在性能与机理方面，揭示了隧道效应导电和逾渗导电的微观机制，分析了导电网络在加载过程中的可逆和不可逆演变规律，并客观评价了材料的优势与局限性。在工程应用方面，重点探讨了该材料在公路路面、桥梁铺装、机场道面和城市道路等交通运输领域的应用前景。")
add_paragraph("总之，碳纳米管/石墨烯改性自感知沥青复合材料作为一种新型的智能道路材料，在推动交通运输基础设施向智能化、数字化方向发展方面具有重要的应用价值和广阔的发展前景。")
add_page_break()

# ============================================================
# REFERENCES
# ============================================================
add_heading_text("参考文献")
add_empty()

refs = [
    "[1] Banthia N, Djeridane S, Pigeon M. Electrical resistivity of carbon and steel micro-fiber reinforced cements[J]. Cement and Concrete Research, 1992, 22(5): 804-814.",
    "[2] Chung D D L. Piezoresistive cement-based materials for strain sensing[J]. Journal of Intelligent Material Systems and Structures, 2002, 13(9): 599-609.",
    "[3] Han B, Ding S, Yu X. Intrinsic self-sensing concrete and structures: a review[J]. Measurement, 2015, 59: 110-128.",
    "[4] 张亮, 李慧剑, 梁希强. 碳纳米管/聚合物复合材料的导电性能与压阻特性研究进展[J]. 复合材料学报, 2019, 36(3): 513-528.",
    "[5] Wu S, Liu X, Ye Q. Self-monitoring electrically conductive asphalt-based composite containing carbon fillers[J]. Transactions of Nonferrous Metals Society of China, 2006, 16: 512-516.",
    "[6] 刘小明, 王瑞宜. 碳纤维导电沥青混凝土的压敏特性研究[J]. 公路交通科技, 2015, 32(10): 1-7.",
    "[7] García A, Schlangen E, van de Ven M, et al. Electrical conductivity of asphalt mortar containing conductive fibers and fillers[J]. Construction and Building Materials, 2009, 23(10): 3175-3181.",
    "[8] 李翔, 黄卫. 石墨烯改性沥青的性能与机理研究进展[J]. 新型建筑材料, 2020, 47(8): 1-6.",
    "[9] Stankovich S, Dikin D A, Dommett G H B, et al. Graphene-based composite materials[J]. Nature, 2006, 442(7100): 282-286.",
    "[10] 王朝辉, 赵明宇. 碳纳米管在道路沥青材料中的应用研究进展[J]. 材料导报, 2018, 32(9): 1523-1531.",
    "[11] Liu X, Wu S. Study on the piezoresistivity of graphite and carbon fiber modified asphalt concrete[J]. Journal of Wuhan University of Technology-Mater. Sci. Ed., 2011, 26(1): 9-13.",
    "[12] 孙明清, 王福满. CNT/GNP协同改性沥青的制备与导电性能研究[J]. 功能材料, 2021, 52(6): 6123-6129.",
]

for ref in refs:
    add_reference(ref)

# ============================================================
# SAVE
# ============================================================
output_path = r"D:\cursor cc\first-cc\CNT石墨烯改性自感知沥青复合材料_课程报告_v2.docx"
doc.save(output_path)
print(f"Document saved: {output_path}")
