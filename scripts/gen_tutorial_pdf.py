#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Generate COMSOL hydrogen embrittlement tutorial PDF."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.lib.colors import HexColor, black, white
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, PageBreak, Table, TableStyle
)
from reportlab.platypus.flowables import HRFlowable
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import os

FONT_DIR = r"C:\Windows\Fonts"
pdfmetrics.registerFont(TTFont("SimSun", os.path.join(FONT_DIR, "simsun.ttc"), subfontIndex=0))
pdfmetrics.registerFont(TTFont("SimHei", os.path.join(FONT_DIR, "simhei.ttf")))
pdfmetrics.registerFont(TTFont("SimKai", os.path.join(FONT_DIR, "simkai.ttf")))

OUTPUT = r"D:\cursor cc\first-cc\COMSOL氢脆仿真教程.pdf"

ST = {
    "cover_title": ParagraphStyle("cover_title", fontName="SimHei", fontSize=26, leading=36, alignment=TA_CENTER, spaceAfter=10*mm),
    "cover_sub": ParagraphStyle("cover_sub", fontName="SimHei", fontSize=14, leading=20, alignment=TA_CENTER, spaceAfter=5*mm, textColor=HexColor("#555555")),
    "cover_info": ParagraphStyle("cover_info", fontName="SimSun", fontSize=12, leading=18, alignment=TA_CENTER, spaceAfter=3*mm),
    "h1": ParagraphStyle("h1", fontName="SimHei", fontSize=18, leading=26, spaceBefore=10*mm, spaceAfter=4*mm, textColor=HexColor("#1A5276")),
    "h2": ParagraphStyle("h2", fontName="SimHei", fontSize=14, leading=20, spaceBefore=6*mm, spaceAfter=3*mm, textColor=HexColor("#2471A3")),
    "body": ParagraphStyle("body", fontName="SimSun", fontSize=10.5, leading=17, alignment=TA_JUSTIFY, spaceBefore=1*mm, spaceAfter=2*mm, firstLineIndent=21),
    "body0": ParagraphStyle("body0", fontName="SimSun", fontSize=10.5, leading=17, alignment=TA_JUSTIFY, spaceBefore=1*mm, spaceAfter=2*mm),
    "step": ParagraphStyle("step", fontName="SimHei", fontSize=10.5, leading=17, spaceBefore=3*mm, spaceAfter=1*mm, leftIndent=5*mm, textColor=HexColor("#C0392B")),
    "code": ParagraphStyle("code", fontName="Courier", fontSize=9, leading=13, spaceBefore=1*mm, spaceAfter=2*mm, leftIndent=10*mm, rightIndent=5*mm, backColor=HexColor("#F4F6F7"), borderWidth=0.5, borderColor=HexColor("#CCCCCC"), borderPadding=4),
    "note": ParagraphStyle("note", fontName="SimKai", fontSize=10, leading=15, spaceBefore=2*mm, spaceAfter=2*mm, leftIndent=8*mm, rightIndent=5*mm, backColor=HexColor("#FEF9E7"), borderWidth=0.5, borderColor=HexColor("#F1C40F"), borderPadding=4),
    "th": ParagraphStyle("th", fontName="SimHei", fontSize=10, leading=14, alignment=TA_CENTER, textColor=white),
    "tc": ParagraphStyle("tc", fontName="SimSun", fontSize=9.5, leading=14),
}

def hr():
    return HRFlowable(width="100%", thickness=0.5, color=HexColor("#CCCCCC"), spaceBefore=3*mm, spaceAfter=3*mm)

def make_table(headers, rows, col_widths=None):
    data = [[Paragraph(h, ST["th"]) for h in headers]]
    for row in rows:
        data.append([Paragraph(str(c), ST["tc"]) for c in row])
    t = Table(data, colWidths=col_widths, repeatRows=1)
    cmds = [
        ('BACKGROUND', (0,0), (-1,0), HexColor("#2471A3")),
        ('TEXTCOLOR', (0,0), (-1,0), white),
        ('GRID', (0,0), (-1,-1), 0.5, HexColor("#BDC3C7")),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [white, HexColor("#F8F9F9")]),
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
        ('TOPPADDING', (0,0), (-1,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
    ]
    t.setStyle(TableStyle(cmds))
    return t

print("Imports and styles OK")

def build_story():
    story = []

    # ======== COVER ========
    story.append(Spacer(1, 40*mm))
    story.append(Paragraph("COMSOL Multiphysics 6.4", ST["cover_title"]))
    story.append(Paragraph("氢致开裂仿真教程", ST["cover_title"]))
    story.append(Spacer(1, 8*mm))
    story.append(hr())
    story.append(Spacer(1, 8*mm))
    story.append(Paragraph("基于应力辅助氢扩散理论的固体力学-稀物质传递耦合模型", ST["cover_sub"]))
    story.append(Spacer(1, 5*mm))
    story.append(Paragraph("参照文献：Diaz et al. (2025) - A COMSOL framework for predicting hydrogen embrittlement, Part II", ST["cover_sub"]))
    story.append(Spacer(1, 20*mm))
    story.append(Paragraph("试件：45号钢狗骨形拉伸试件（2D平面应力）", ST["cover_info"]))
    story.append(Paragraph("COMSOL版本：6.4 中文界面", ST["cover_info"]))
    story.append(Paragraph("方案类型：Purpose A - 固体力学 + 稀物质传递（不含相场断裂）", ST["cover_info"]))
    story.append(Spacer(1, 10*mm))
    story.append(Paragraph("2026年5月", ST["cover_info"]))
    story.append(PageBreak())

    # ======== TOC ========
    story.append(Paragraph("目  录", ST["h1"]))
    story.append(Spacer(1, 5*mm))
    for item in [
        "一、概述与理论基础", "二、新建工程与全局参数定义", "三、几何建模 - 狗骨形拉伸试件",
        "四、材料定义", "五、物理场1：固体力学", "六、变量定义 - 静水应力与耦合变量",
        "七、物理场2：稀物质传递", "八、网格划分", "九、研究设置",
        "十、求解器配置", "十一、结果后处理", "十二、结果分析与验证",
        "附录 A：完整参数与变量表", "附录 B：常见错误与解决方案",
    ]:
        story.append(Paragraph(item, ST["body0"]))
    story.append(PageBreak())

    # ======== SECTION 1: Overview ========
    story.append(Paragraph("一、概述与理论基础", ST["h1"]))
    story.append(hr())
    story.append(Paragraph("1.1 教程目标", ST["h2"]))
    story.append(Paragraph(
        "本教程将指导您使用 COMSOL Multiphysics 6.4 中文版，从零开始建立一个 2D 氢致开裂仿真模型。"
        "模型采用固体力学（Solid Mechanics）与稀物质传递（Transport of Diluted Species）两个物理场接口，"
        "在不引入相场断裂模型（Phase Field Fracture）的情况下，研究氢在应力梯度驱动下的扩散-聚集行为。"
        "这种方案（Purpose A）适合 COMSOL 初学者快速上手，计算收敛性好，且能捕捉氢脆的核心物理机制。",
        ST["body"]
    ))
    story.append(Paragraph("1.2 核心耦合逻辑", ST["h2"]))
    story.append(Paragraph(
        "1) 施加外载荷 → 产生非均匀应力场 → 静水应力 σh 的梯度分布。"
        "2) 静水应力梯度驱动氢扩散 → 氢在高应力区聚集，形成浓度峰值。"
        "3) 氢浓度分布 → 可用于后续分析氢致材料退化。",
        ST["body"]
    ))
    story.append(Paragraph("1.3 关键控制方程", ST["h2"]))
    story.append(Paragraph("氢扩散的对流-扩散方程（保守形式）：", ST["body"]))
    story.append(Paragraph("  dC/dt + div(-D_L * grad(C) + v * C) = 0", ST["code"]))
    story.append(Paragraph("应力辅助对流速度：", ST["body"]))
    story.append(Paragraph("  v = (D_L * V_H) / (R_gas * T0) * grad(Sh)", ST["code"]))
    story.append(Paragraph("静水应力：", ST["body"]))
    story.append(Paragraph("  Sh = -solid.pm", ST["code"]))
    story.append(Paragraph("1.4 试件规格", ST["h2"]))
    story.append(make_table(
        ["参数", "值"],
        [["材料", "45号钢"], ["形状", "狗骨形（Dog-bone）"], ["总长度", "170 mm"],
         ["夹持段", "35 mm x 35 mm（两端各一）"], ["标距段", "100 mm x 15 mm"],
         ["过渡圆角", "R10"], ["厚度", "3 mm"], ["模型维度", "2D 平面应力"]],
        [50*mm, 100*mm]
    ))
    story.append(PageBreak())
    print("Section 1 done")

    # ======== SECTION 2: Parameters ========
    story.append(Paragraph("二、新建工程与全局参数定义", ST["h1"]))
    story.append(hr())
    story.append(Paragraph("2.1 新建工程", ST["h2"]))
    story.append(Paragraph(
        "打开 COMSOL Multiphysics 6.4 → 点击「新建」→ 在模型向导中选择「二维」→ 点击「完成」（不预先添加物理场，后续手动添加）。",
        ST["body"]
    ))
    story.append(Paragraph(
        "说明：先建空白模型再逐步添加物理场，可以避免自动创建的多物理场耦合节点产生干扰。",
        ST["note"]
    ))
    story.append(Paragraph("2.2 定义全局参数", ST["h2"]))
    story.append(Paragraph(
        "操作路径：在模型开发器中，右键「全局定义」→ 选择「参数」。在参数表中逐行输入以下 15 个参数。",
        ST["body"]
    ))
    story.append(make_table(
        ["名称", "表达式", "描述"],
        [
            ["E0", "210[GPa]", "杨氏模量"],
            ["nu", "0.3", "泊松比（后续需重命名为 nup）"],
            ["sigma_y0", "355[MPa]", "初始屈服强度"],
            ["H_hard", "1.5[GPa]", "线性硬化模量"],
            ["rho_steel", "7850[kg/m^3]", "45钢密度"],
            ["D_L", "1.27e-8[m^2/s]", "晶格氢扩散系数"],
            ["V_H", "2e-6[m^3/mol]", "氢偏摩尔体积"],
            ["R_gas", "8.314[J/(mol*K)]", "气体常数"],
            ["T0", "293[K]", "温度（20℃）"],
            ["C_env", "1", "环境氢浓度（wt ppm）"],
            ["C_init", "0", "初始氢浓度（wt ppm）"],
            ["u_dot", "0.001[mm/s]", "拉伸速率"],
            ["u_max", "5[mm]", "最大位移"],
            ["t_max", "u_max/u_dot", "总时间（=5000 s）"],
            ["conv", "rho_steel*1e-6/0.001008[kg/mol]", "浓度单位转换系数"],
        ],
        [40*mm, 55*mm, 55*mm]
    ))
    story.append(Paragraph(
        "注意：nu 在 COMSOL 中是保留变量名（用于频率分析等），后续如果报错「检测到变量 nu 的循环」，需要将其重命名为 nup。本教程已在后续步骤中做了重命名处理。",
        ST["note"]
    ))
    story.append(Paragraph("2.3 参数说明", ST["h2"]))
    story.append(Paragraph(
        "总时间 t_max = u_max / u_dot = 5 mm / 0.001 mm/s = 5000 s。"
        "在 5000 秒内试件被拉伸 5 mm，工程应变速率约为 5%（标距段 100 mm）。"
        "浓度转换系数 conv 将 wt ppm 转换为 mol/m^3：conv = 7850 * 1e-6 / 0.001008 ≈ 7.79 mol/m^3 per wt ppm。",
        ST["body"]
    ))
    story.append(PageBreak())
    print("Section 2 done")


    # ======== SECTION 3: Geometry ========
    story.append(Paragraph("三、几何建模 — 狗骨形拉伸试件", ST["h1"]))
    story.append(hr())
    story.append(Paragraph("3.1 建模策略", ST["h2"]))
    story.append(Paragraph(
        "采用「三矩形 + 合并 + 圆角 + 分割线」的方式构建狗骨形几何。"
        "先用三个矩形分别代表左夹持段、标距段、右夹持段，再通过并集操作合为一体，"
        "最后在标距段与夹持段的四个过渡角处添加 R10 圆角。"
        "为便于后续施加载荷与边界条件，在四个圆角过渡位置添加分割线，将边界分段。",
        ST["body"]
    ))
    story.append(Paragraph("3.2 创建左夹持段矩形", ST["h2"]))
    story.append(Paragraph(
        "操作路径：在「几何 1」节点上右键 → 选择「矩形」。在设置窗口中："
        "宽度 35 mm，高度 35 mm，基准点选择「中心」，位置 x = -85 mm, y = 0。"
        "标签改为「左夹持段」。随后点击「构建选定对象」。",
        ST["body"]
    ))
    story.append(Paragraph("3.3 创建右夹持段矩形", ST["h2"]))
    story.append(Paragraph(
        "操作路径：右键「几何 1」→ 选择「矩形」。宽度 35 mm，高度 35 mm，"
        "基准点「中心」，位置 x = 85 mm, y = 0。标签改为「右夹持段」。"
        "点击「构建选定对象」。",
        ST["body"]
    ))
    story.append(Paragraph("3.4 创建标距段矩形", ST["h2"]))
    story.append(Paragraph(
        "操作路径：右键「几何 1」→ 选择「矩形」。宽度 100 mm，高度 15 mm，"
        "基准点「中心」，位置 x = 0, y = 0。标签改为「标距段」。"
        "点击「构建选定对象」。",
        ST["body"]
    ))
    story.append(Paragraph("3.5 并集操作", ST["h2"]))
    story.append(Paragraph(
        "操作路径：右键「几何 1」→ 选择「布尔运算和分割」→ 选择「并集」。"
        "在「输入对象」中，勾选 r1、r2、r3（三个矩形）。取消勾选「保留内部边界」。"
        "点击「构建选定对象」。此时三个矩形合并为一个对象 uni1。",
        ST["body"]
    ))
    story.append(Paragraph("3.6 添加过渡圆角", ST["h2"]))
    story.append(Paragraph(
        "操作路径：右键「几何 1」→ 选择「圆角」。在「要倒角的顶点」中，"
        "选择标距段与夹持段交界处的四个拐角点（uni1 的点 4, 5, 8, 9）。"
        "设置圆角半径为 10 mm。点击「构建选定对象」。",
        ST["body"]
    ))
    story.append(Paragraph("3.7 添加边界分割线", ST["h2"]))
    story.append(Paragraph(
        "为了在夹持段端面单独施加边界条件（固定约束和指定位移），需要在四个圆角过渡处添加分割线：",
        ST["body"]
    ))
    story.append(Paragraph(
        "操作路径：右键「几何 1」→ 选择「线段」。分别创建四条线段 ls1~ls4，"
        "每条线段的起点和终点分别为相邻圆角的端点。"
        "这些分割线将外边界划分为 12 个独立的边界段，方便后续精确选取。",
        ST["body"]
    ))
    story.append(Paragraph(
        "提示：分割线创建后，模型的几何域被划分为 5 个区域（域1~5），"
        "其中域2、3、4 为标距段区域，域1 和域5 为左右夹持段区域。",
        ST["note"]
    ))
    story.append(make_table(
        ["几何对象", "类型", "尺寸/参数", "位置"],
        [
            ["r1 (左夹持段)", "矩形", "35 x 35 mm", "中心 x=-85 mm"],
            ["r2 (右夹持段)", "矩形", "35 x 35 mm", "中心 x=85 mm"],
            ["r3 (标距段)", "矩形", "100 x 15 mm", "中心 x=0"],
            ["uni1", "并集", "合并 r1, r2, r3", "-"],
            ["fil1", "圆角", "R10", "四个过渡角"],
            ["ls1~ls4", "线段", "-", "圆角端点连接"],
        ],
        [45*mm, 30*mm, 50*mm, 40*mm]
    ))
    story.append(PageBreak())
    print("Section 3 done")

    # ======== SECTION 4: Material ========
    story.append(Paragraph("四、材料定义", ST["h1"]))
    story.append(hr())
    story.append(Paragraph("4.1 新建材料", ST["h2"]))
    story.append(Paragraph(
        "操作路径：右键「组件 1 (comp1)」→ 选择「材料」→ 在弹出的材料库窗口中选择「空材料」。"
        "将材料标签改为「45号钢」。",
        ST["body"]
    ))
    story.append(Paragraph("4.2 设置材料属性", ST["h2"]))
    story.append(Paragraph(
        "在材料属性表中，依次设置：杨氏模量 = E0，泊松比 = nup，密度 = rho_steel。"
        "注意：泊松比参数名 nu 在 COMSOL 中是保留变量名（用于频率分析），"
        "需要先将参数 nu 重命名为 nup，否则后续求解会报错「检测到变量 nu 的循环」。",
        ST["body"]
    ))
    story.append(Paragraph("4.3 重命名泊松比参数", ST["h2"]))
    story.append(Paragraph(
        "操作路径：在模型开发器中展开「全局定义」→ 右键「参数」→ 选择 nu 所在行 → "
        "右键 → 选择「重命名」→ 输入 nup。然后将材料中的泊松比引用更新为 nup。",
        ST["body"]
    ))
    story.append(Paragraph(
        "此操作应在定义材料之前或同时进行，以确保材料属性正确引用参数。",
        ST["note"]
    ))
    story.append(make_table(
        ["属性", "变量", "值"],
        [
            ["杨氏模量", "E", "E0 = 210 GPa"],
            ["泊松比", "ν", "nup = 0.3"],
            ["密度", "ρ", "rho_steel = 7850 kg/m³"],
        ],
        [60*mm, 40*mm, 55*mm]
    ))
    story.append(PageBreak())
    print("Section 4 done")

    # ======== SECTION 5: Solid Mechanics ========
    story.append(Paragraph("五、物理场1：固体力学", ST["h1"]))
    story.append(hr())
    story.append(Paragraph("5.1 添加固体力学物理场", ST["h2"]))
    story.append(Paragraph(
        "操作路径：在「组件 1 (comp1)」上右键 → 选择「添加物理场」→ "
        "展开「结构力学」→ 选择「固体力学」→ 点击「添加到组件」。",
        ST["body"]
    ))
    story.append(Paragraph("5.2 设置二维平面应力", ST["h2"]))
    story.append(Paragraph(
        "在固体力学设置窗口中：展开「厚度」设置项，输入厚度 d = 3 mm。"
        "在「结构瞬态行为」中，选择「准静态」（忽略惯性效应，仅考虑载荷的缓慢变化）。",
        ST["body"]
    ))
    story.append(Paragraph("5.3 定义塑性材料模型", ST["h2"]))
    story.append(Paragraph(
        "操作路径：右键「线弹性材料 1」→ 选择「塑性」。"
        "在塑性节点设置中：屈服应力来源选择「用户定义」，输入 sigma_y0 (= 355 MPa)；"
        "切线模量来源选择「用户定义」，输入 H_hard (= 1.5 GPa)。"
        "这定义了 von Mises 屈服准则 + 线性各向同性硬化模型。",
        ST["body"]
    ))
    story.append(Paragraph(
        "von Mises 屈服准则 + 线性各向同性硬化被广泛用于模拟45号钢等韧性金属的塑性行为。"
        "线性硬化模量 H_hard = 1.5 GPa 约为杨氏模量的 0.7%，对应中等硬化速率。",
        ST["note"]
    ))
    story.append(Paragraph("5.4 设置固定约束（左端）", ST["h2"]))
    story.append(Paragraph(
        "操作路径：右键「固体力学」→ 选择「固定约束」。"
        "在「边界选择」中，选择左夹持段的左侧端面（边界 1~4）。"
        "此操作将完全固定左端面的所有位移自由度。",
        ST["body"]
    ))
    story.append(Paragraph("5.5 设置指定位移（右端）", ST["h2"]))
    story.append(Paragraph(
        "操作路径：右键「固体力学」→ 选择「指定位移」。"
        "在「边界选择」中，选择右夹持段的右侧端面（边界 9~12）。"
        "在指定位移设置中：X 方向位移 = u_dot*t（线性斜坡加载），Y 方向位移 = 0。"
        "位移在 5000 秒内从 0 线性增加到 5 mm。",
        ST["body"]
    ))
    story.append(make_table(
        ["节点", "类型", "设置"],
        [
            ["固体力学 (solid)", "物理场", "2D 平面应力，d=3 mm，准静态"],
            ["线弹性材料 1", "材料模型", "E=E0, ν=nup, ρ=rho_steel"],
            ["塑性 1", "塑性模型", "σys = sigma_y0, ET = H_hard"],
            ["固定约束 1", "边界条件", "边界 1~4，所有位移 = 0"],
            ["指定位移 1", "边界条件", "边界 9~12，Ux = u_dot*t, Uy = 0"],
        ],
        [40*mm, 40*mm, 75*mm]
    ))
    story.append(PageBreak())
    print("Section 5 done")

    # ======== SECTION 6: Variables ========
    story.append(Paragraph("六、变量定义 — 静水应力与耦合变量", ST["h1"]))
    story.append(hr())
    story.append(Paragraph("6.1 定义静水应力变量", ST["h2"]))
    story.append(Paragraph(
        "操作路径：右键「组件 1 (comp1)」→ 选择「定义」→ 选择「变量」。"
        "在变量表中，新建变量：名称 = Sh，表达式 = -solid.pm。"
        "描述：静水应力。",
        ST["body"]
    ))
    story.append(Paragraph(
        "静水应力 σh 的定义为平均正应力：σh = (σx + σy + σz) / 3。"
        "在 COMSOL 中，solid.pm 表示 p_mean = -(σx + σy + σz) / 3 = -σh，"
        "因此 Sh = -solid.pm = σh。正值表示拉伸静水应力，负值表示压缩。",
        ST["body"]
    ))
    story.append(Paragraph("6.2 静水应力的物理意义", ST["h2"]))
    story.append(Paragraph(
        "在氢致开裂研究中，静水应力 σh 是氢扩散的核心驱动力。"
        "根据应力辅助扩散理论，氢原子倾向于从低静水应力区向高静水应力区迁移。"
        "在狗骨形试件中，标距段中心由于颈缩效应将产生最大的静水应力，"
        "从而成为氢聚集的「陷阱」区域。",
        ST["body"]
    ))
    story.append(Paragraph(
        "变量 Sh 是连接固体力学和稀物质传递两个物理场的耦合桥梁。"
        "它不直接出现在固体力学方程中，但被稀物质传递模块的 convection velocity 引用。",
        ST["note"]
    ))
    story.append(PageBreak())
    print("Section 6 done")


    # ======== SECTION 7: TDS ========
    story.append(Paragraph("七、物理场2：稀物质传递", ST["h1"]))
    story.append(hr())
    story.append(Paragraph("7.1 添加稀物质传递物理场", ST["h2"]))
    story.append(Paragraph(
        "操作路径：在「组件 1 (comp1)」上右键 → 选择「添加物理场」→ "
        "展开「化学物质传输」→ 选择「稀物质传递 (tds)」→ 点击「添加到组件」。",
        ST["body"]
    ))
    story.append(Paragraph("7.2 设置扩散系数", ST["h2"]))
    story.append(Paragraph(
        "操作路径：展开「稀物质传递 (tds)」→ 点击「扩散」子节点。"
        "在设置窗口中，扩散系数矩阵输入：D_L（各向同性扩散）。"
        "扩散系数 D_L = 1.27×10⁻⁸ m²/s，为室温下氢在 α-Fe 中的晶格扩散系数。",
        ST["body"]
    ))
    story.append(Paragraph("7.3 设置应力驱动对流速度", ST["h2"]))
    story.append(Paragraph(
        "操作路径：点击「对流」子节点。在设置窗口中设置对流速度 u：",
        ST["body"]
    ))
    story.append(Paragraph("  u_x = (D_L*V_H/(R_gas*T0))*d(Sh,x)", ST["code"]))
    story.append(Paragraph("  u_y = (D_L*V_H/(R_gas*T0))*d(Sh,y)", ST["code"]))
    story.append(Paragraph(
        "此速度为应力辅助对流速度，其中 d(Sh,x) 和 d(Sh,y) 分别为静水应力在 x 和 y 方向的梯度。"
        "V_H = 2e-6 m³/mol 为氢的偏摩尔体积，R_gas = 8.314 J/(mol·K) 为气体常数，T0 = 293 K。",
        ST["body"]
    ))
    story.append(Paragraph(
        "氢在金属中的扩散速度受静水应力梯度影响：高应力区吸引氢原子，"
        "低应力区排斥氢原子。这类似于热扩散中温度梯度驱动热流的机制。",
        ST["note"]
    ))
    story.append(Paragraph("7.4 设置初始浓度", ST["h2"]))
    story.append(Paragraph(
        "操作路径：点击「初始值」子节点。设置初始浓度 c = C_init = 0 wt ppm。"
        "试件初始状态下不含氢，所有氢均来自环境。",
        ST["body"]
    ))
    story.append(Paragraph("7.5 设置环境浓度边界条件", ST["h2"]))
    story.append(Paragraph(
        "操作路径：右键「稀物质传递」→ 选择「浓度」。"
        "在「边界选择」中，选择标距段的外表面（边界 5~8）。"
        "设置浓度：c₀ = C_env * conv = 1 * conv mol/m³。"
        "这意味着标距段表面始终暴露在 1 wt ppm 的氢环境中。",
        ST["body"]
    ))
    story.append(Paragraph(
        "conv = rho_steel * 1e-6 / 0.001008 kg/mol ≈ 7.79。"
        "此系数将重量 ppm 转换为摩尔浓度单位 mol/m³。"
        "乘以 C_env = 1 后，表面浓度约为 7.79 mol/m³。",
        ST["body"]
    ))
    story.append(make_table(
        ["节点", "设置", "值"],
        [
            ["扩散", "各向同性扩散系数", "D_L = 1.27e-8 m²/s"],
            ["对流", "对流速度 ux", "(D_L*V_H/(R_gas*T0))*d(Sh,x)"],
            ["对流", "对流速度 uy", "(D_L*V_H/(R_gas*T0))*d(Sh,y)"],
            ["初始值", "全场初始浓度", "C_init = 0 wt ppm"],
            ["浓度 1", "边界浓度 (边界 5~8)", "C_env*conv ≈ 7.79 mol/m³"],
        ],
        [35*mm, 60*mm, 60*mm]
    ))
    story.append(PageBreak())
    print("Section 7 done")

    # ======== SECTION 8: Mesh ========
    story.append(Paragraph("八、网格划分", ST["h1"]))
    story.append(hr())
    story.append(Paragraph("8.1 网格策略", ST["h2"]))
    story.append(Paragraph(
        "采用分区网格控制策略：标距段（域 2、3、4）应力梯度大、氢浓度变化剧烈，需细化网格；"
        "夹持段（域 1、5）远离关注区域，可粗化以减少计算量。",
        ST["body"]
    ))
    story.append(Paragraph("8.2 设置全局网格尺寸", ST["h2"]))
    story.append(Paragraph(
        "操作路径：在「网格 1」节点上点击「大小」。设置参数："
        "最大单元大小 hmax = 0.5 mm，最小单元大小 hmin = 0.1 mm。"
        "这为标距段设定基准网格精细度。",
        ST["body"]
    ))
    story.append(Paragraph("8.3 添加局部尺寸控制", ST["h2"]))
    story.append(Paragraph(
        "操作路径：右键「网格 1」→ 选择「大小」。分别创建两个局部尺寸控制节点：",
        ST["body"]
    ))
    story.append(Paragraph(
        "Size 1（标距段细化）：几何实体层级选择「域」，选择标距段域（2, 3, 4）。"
        "勾选「自定义」，hmax = 0.5 mm，hmin = 0.1 mm。",
        ST["body"]
    ))
    story.append(Paragraph(
        "Size 2（夹持段粗化）：几何实体层级选择「域」，选择夹持段域（1, 5）。"
        "勾选「自定义」，hmax = 2 mm（不设置 hmin）。",
        ST["body"]
    ))
    story.append(Paragraph("8.4 生成网格", ST["h2"]))
    story.append(Paragraph(
        "点击「全部构建」按钮，COMSOL 将自动生成自由三角形网格。"
        "网格质量可通过「网格统计」检查：标距段域内单元应较细密，夹持段域内较粗大。"
        "预计单元总数在数千至一万个之间。",
        ST["body"]
    ))
    story.append(make_table(
        ["网格控制", "区域", "hmax", "hmin", "单元类型"],
        [
            ["全局大小", "全部域", "0.5 mm", "0.1 mm", "自由三角形"],
            ["Size 1", "域 2,3,4 (标距段)", "0.5 mm", "0.1 mm", "自由三角形"],
            ["Size 2", "域 1,5 (夹持段)", "2 mm", "-", "自由三角形"],
        ],
        [30*mm, 40*mm, 22*mm, 22*mm, 30*mm]
    ))
    story.append(PageBreak())
    print("Section 8 done")

    # ======== SECTION 9: Study ========
    story.append(Paragraph("九、研究设置", ST["h1"]))
    story.append(hr())
    story.append(Paragraph("9.1 添加瞬态研究", ST["h2"]))
    story.append(Paragraph(
        "操作路径：右键「研究 1」→ 选择「添加研究」→ 选择「瞬态」。"
        "本问题为时间依赖问题：位移随时间线性增加，氢浓度在应力驱动下随时间演化。",
        ST["body"]
    ))
    story.append(Paragraph("9.2 设置时间步", ST["h2"]))
    story.append(Paragraph(
        "在「瞬态」研究步骤设置中，时间列表输入：range(0, 100, t_max)。"
        "COMSOL 的 range(start, step, stop) 函数将从 t=0 开始，以 Δt=100 s 为步长，"
        "计算至 t=t_max=5000 s，共 51 个时间步。",
        ST["body"]
    ))
    story.append(Paragraph(
        "时间步的选择基于：总时间 5000 s / 100 s 步长 = 50 步，足以捕捉氢扩散的瞬态行为。"
        "如需更精细的时间分辨，可将步长减小至 50 s 或 20 s，但会增加计算时间。",
        ST["note"]
    ))
    story.append(make_table(
        ["设置项", "值", "说明"],
        [
            ["研究类型", "瞬态", "时间依赖问题"],
            ["时间列表", "range(0, 100, t_max)", "0~5000 s, 步长 100 s"],
            ["输出时间步数", "51", "含 t=0"],
        ],
        [45*mm, 55*mm, 55*mm]
    ))
    story.append(PageBreak())
    print("Section 9 done")

    # ======== SECTION 10: Solver ========
    story.append(Paragraph("十、求解器配置", ST["h1"]))
    story.append(hr())
    story.append(Paragraph("10.1 显示默认求解器", ST["h2"]))
    story.append(Paragraph(
        "操作路径：右键「研究 1」→ 选择「显示默认求解器」。"
        "这将展开「求解器配置」节点，允许我们自定义求解器设置。",
        ST["body"]
    ))
    story.append(Paragraph("10.2 设置全耦合求解器", ST["h2"]))
    story.append(Paragraph(
        "操作路径：展开「求解器 1」→ 展开「瞬态求解器 1」→ 点击「全耦合 1」。"
        "在线性求解器设置中，将求解器类型设为「直接」。"
        "直接求解器（PARDISO）适合中小规模的二维多物理场耦合问题，收敛性好。",
        ST["body"]
    ))
    story.append(Paragraph("10.3 设置最大迭代次数", ST["h2"]))
    story.append(Paragraph(
        "在全耦合 1 节点中，将「最大迭代次数」设为 50（默认通常为 25）。"
        "增加迭代次数上限可提高非线性问题（塑性 + 对流扩散）的收敛成功率。"
        "如果计算在 50 步内仍未收敛，可检查网格质量和时间步长。",
        ST["body"]
    ))
    story.append(make_table(
        ["设置项", "值", "说明"],
        [
            ["求解器类型", "全耦合 (Fully Coupled)", "同时求解所有物理场"],
            ["线性求解器", "直接 (PARDISO)", "适合中小规模问题"],
            ["最大迭代次数", "50", "每个时间步内牛顿迭代上限"],
            ["瞬态求解器", "BDF", "向后差分公式，自动调整时间步"],
        ],
        [45*mm, 55*mm, 55*mm]
    ))
    story.append(PageBreak())
    print("Section 10 done")


    # ======== SECTION 11: Results ========
    story.append(Paragraph("十一、结果后处理", ST["h1"]))
    story.append(hr())
    story.append(Paragraph(
        "计算完成后，COMSOL 将自动生成默认的应力分布图。为了全面分析氢致开裂行为，需要创建以下 7 个结果绘图组。",
        ST["body"]
    ))
    story.append(Paragraph("11.1 von Mises 应力分布图（pg1）", ST["h2"]))
    story.append(Paragraph(
        "操作路径：右键「结果」→ 选择「二维绘图组」。标签设为「应力 (solid)」。右键该绘图组 → 选择「表面」，设置表达式为 solid.misesGp，颜色表选择 Prism。再右键表面 → 选择「变形」，设置表达式 u, v，显示试件变形形状。",
        ST["body"]
    ))
    story.append(Paragraph(
        "von Mises 应力在标距段中心达到最大值，随着塑性变形发展，应力分布从弹性阶段的均匀分布过渡到塑性阶段的颈缩区集中。",
        ST["body"]
    ))
    story.append(Paragraph("11.2 氢浓度分布图（pg2）", ST["h2"]))
    story.append(Paragraph(
        "操作路径：右键「结果」→ 选择「二维绘图组」。标签设为「浓度 (tds)」。右键该绘图组 → 选择「表面」，设置表达式为 c。再右键 → 选择「面上箭头」，设置表达式为 tds.tflux_cx 和 tds.tflux_cy，颜色选黑色，X 和 Y 网格点数均设为 10。此图通过箭头显示氢扩散通量的方向和大小。",
        ST["body"]
    ))

    story.append(Paragraph("11.3 静水应力分布图（pg3）", ST["h2"]))
    story.append(Paragraph(
        "操作路径：右键「结果」→ 选择「二维绘图组」。标签设为「静水应力」。右键该绘图组 → 选择「表面」，设置表达式为 Sh（此前定义的变量）。添加变形子节点显示试件变形。静水应力的分布模式应与氢浓度高度相关——高静水应力区对应高氢浓度区。",
        ST["body"]
    ))
    story.append(Paragraph("11.4 等效塑性应变分布图（pg4）", ST["h2"]))
    story.append(Paragraph(
        "操作路径：右键「结果」→ 选择「二维绘图组」。标签设为「等效塑性应变」。右键该绘图组 → 选择「表面」，设置表达式为 solid.epeGp。添加变形子节点。等效塑性应变反映试件中已发生塑性变形的区域和程度。",
        ST["body"]
    ))
    story.append(Paragraph("11.5 力-位移曲线（pg5）", ST["h2"]))
    story.append(Paragraph(
        "操作路径：右键「结果」→ 选择「一维绘图组」。标签设为「力-位移曲线」。右键该绘图组 → 选择「全局」，设置表达式为 solid.RFtotalx，单位为 N。X 轴数据来源选「表达式」，输入 u_dot*t，单位 mm。此曲线显示拉伸过程中右端反力与位移的关系。",
        ST["body"]
    ))
    story.append(Paragraph("11.6 标距段中心氢浓度-时间曲线（pg6）", ST["h2"]))
    story.append(Paragraph(
        "操作路径：右键「结果」→ 选择「一维绘图组」。标签设为「标距段中心氢浓度-时间」。右键该绘图组 → 选择「点图」，设置表达式为 c。选择标距段中心点（可用几何中的中心点 pt1）。此曲线展示了氢在应力驱动下向试件中心聚集的时间历程。",
        ST["body"]
    ))
    story.append(Paragraph("11.7 氢浓度沿X轴分布（pg7）", ST["h2"]))
    story.append(Paragraph(
        "操作路径：右键「结果」→ 选择「一维绘图组」。标签设为「氢浓度沿X轴分布」。右键该绘图组 → 选择「线图」，表达式为 c。选择沿试件中轴的水平线段（从 pt2 到 pt3），X 轴数据设为表达式 x，单位为 mm。此图展示了氢浓度从标距段外表面到中心的扩散梯度。",
        ST["body"]
    ))

    story.append(make_table(
        ["绘图组", "类型", "表达式", "说明"],
        [
            ["应力 (solid)", "2D 表面+变形", "solid.misesGp", "von Mises 应力云图"],
            ["浓度 (tds)", "2D 表面+箭头", "c + tds.tflux_cx/y", "氢浓度 + 扩散通量"],
            ["静水应力", "2D 表面+变形", "Sh", "静水应力分布"],
            ["等效塑性应变", "2D 表面+变形", "solid.epeGp", "塑性区范围"],
            ["力-位移曲线", "1D 全局", "solid.RFtotalx vs u_dot*t", "加载反力与位移"],
            ["中心浓度-时间", "1D 点图", "c 于中心点", "氢聚集时序"],
            ["沿X轴浓度", "1D 线图", "c vs x 沿中轴", "氢浓度空间梯度"],
        ],
        [35*mm, 30*mm, 45*mm, 45*mm]
    ))
    story.append(PageBreak())
    print("Section 11 done")

    # ======== SECTION 12: Analysis ========
    story.append(Paragraph("十二、结果分析与验证", ST["h1"]))
    story.append(hr())
    story.append(Paragraph("12.1 应力分布验证", ST["h2"]))
    story.append(Paragraph(
        "检查 von Mises 应力分布是否在标距段内均匀，最大应力是否出现在颈缩区域。在弹性阶段，应力应均匀分布在整个标距段（σ ≈ F/A）。进入塑性后，应力在试件中心集中，标距段两侧出现卸载。",
        ST["body"]
    ))
    story.append(Paragraph("12.2 氢浓度分布验证", ST["h2"]))
    story.append(Paragraph(
        "氢浓度应从标距段表面向中心呈梯度分布，中心处浓度最高。这是因为静水应力 σh 在标距段中心最大，驱动氢向中心扩散（应力诱导氢聚集）。检查氢扩散通量箭头是否指向高静水应力区域。",
        ST["body"]
    ))

    story.append(Paragraph("12.3 静水应力-氢浓度耦合验证", ST["h2"]))
    story.append(Paragraph(
        "对比静水应力云图（pg3）和氢浓度云图（pg2），两者应呈正相关：σh 最大的区域同时也是 c 最大的区域。如果相关性不明显，检查 convection velocity 的符号和表达式是否正确。",
        ST["body"]
    ))
    story.append(Paragraph("12.4 塑性变形验证", ST["h2"]))
    story.append(Paragraph(
        "力-位移曲线（pg5）应呈现典型的弹-塑性特征：初始线性段（弹性加载），然后斜率逐渐减小（塑性屈服 + 硬化）。等效塑性应变图（pg4）中，塑性区应集中在标距段中心，与应力集中区吻合。",
        ST["body"]
    ))
    story.append(Paragraph("12.5 量级检查", ST["h2"]))
    story.append(Paragraph(
        "氢浓度的典型量级应在 0~10 mol/m³ 范围内（环境浓度约 7.79 mol/m³）。如果浓度出现负值或极端大值（> 10⁶），通常意味着边界条件设置有误。von Mises 应力的典型值在 0~500 MPa 范围内。如果应力超过屈服强度多个量级，检查载荷步长和硬化参数。",
        ST["body"]
    ))
    story.append(make_table(
        ["结果", "预期特征", "异常排查"],
        [
            ["von Mises 应力", "0~500 MPa，中心集中", "检查载荷和材料参数"],
            ["氢浓度 c", "0~10 mol/m³，中心最大", "检查 convection u 表达式"],
            ["静水应力 Sh", "正值，中心最大", "检查 Sh = -solid.pm"],
            ["等效塑性应变", "中心最大，两侧为 0", "检查屈服强度 sigma_y0"],
            ["力-位移曲线", "线性→非线性", "检查步长和收敛性"],
            ["中心浓度-时间", "单调增加，渐近饱和", "检查扩散系数 D_L"],
        ],
        [30*mm, 55*mm, 70*mm]
    ))
    story.append(PageBreak())
    print("Section 12 done")


    # ======== APPENDIX A ========
    story.append(Paragraph("附录 A：完整参数与变量表", ST["h1"]))
    story.append(hr())
    story.append(make_table(
        ["名称", "表达式", "值", "描述"],
        [
            ["E0", "210[GPa]", "210 GPa", "杨氏模量"],
            ["nup", "0.3", "0.3", "泊松比（原 nu 重命名）"],
            ["sigma_y0", "355[MPa]", "355 MPa", "初始屈服强度"],
            ["H_hard", "1.5[GPa]", "1.5 GPa", "线性硬化模量"],
            ["rho_steel", "7850[kg/m^3]", "7850 kg/m³", "45号钢密度"],
            ["D_L", "1.27e-8[m^2/s]", "1.27e-8 m²/s", "晶格氢扩散系数"],
            ["V_H", "2e-6[m^3/mol]", "2e-6 m³/mol", "氢偏摩尔体积"],
            ["R_gas", "8.314[J/(mol*K)]", "8.314 J/(mol*K)", "气体常数"],
            ["T0", "293[K]", "293 K", "温度 (20°C)"],
            ["C_env", "1", "1", "环境氢浓度 (wt ppm)"],
            ["C_init", "0", "0", "初始氢浓度 (wt ppm)"],
            ["u_dot", "0.001[mm/s]", "0.001 mm/s", "拉伸速率"],
            ["u_max", "5[mm]", "5 mm", "最大位移"],
            ["t_max", "u_max/u_dot", "5000 s", "总时间"],
            ["conv", "rho_steel*1e-6/0.001008[kg/mol]", "≈ 7.79", "浓度单位转换系数"],
            ["Sh", "-solid.pm", "(变量)", "静水应力"],
        ],
        [32*mm, 50*mm, 32*mm, 45*mm]
    ))
    story.append(PageBreak())


    # ======== APPENDIX B ========
    story.append(Paragraph("附录 B：常见错误与解决方案", ST["h1"]))
    story.append(hr())
    story.append(Paragraph("B.1 错误：检测到变量 nu 的循环", ST["h2"]))
    story.append(Paragraph(
        "原因：COMSOL 中 nu 是保留变量名（用于频率分析），不能用作全局参数名。解决方案：将参数 nu 重命名为 nup，并更新材料属性和固体力学中所有引用 nu 的位置。",
        ST["body"]
    ))
    story.append(Paragraph("B.2 求解不收敛", ST["h2"]))
    story.append(Paragraph(
        "可能原因 1：网格过于粗糙，无法准确捕捉塑性变形 → 细化标距段网格。可能原因 2：时间步长过大，非线性迭代发散 → 减小时间步长（如改为 range(0, 50, t_max)）。可能原因 3：最大迭代次数不足 → 在「全耦合 1」中增加 maxiter 至 100。可能原因 4：初始值设置不合理 → 确保所有物理场的初始条件都正确设置。",
        ST["body"]
    ))
    story.append(Paragraph("B.3 氢浓度不变化或无梯度", ST["h2"]))
    story.append(Paragraph(
        "原因：对流速度未正确耦合静水应力梯度。解决方案：检查「对流」节点中的 u 表达式，确认引用了正确的变量 Sh（而非 solid.pm）。表达式应为：(D_L*V_H/(R_gas*T0))*d(Sh,x) 和 (D_L*V_H/(R_gas*T0))*d(Sh,y)。",
        ST["body"]
    ))
    story.append(Paragraph("B.4 应力分布不对称或异常", ST["h2"]))
    story.append(Paragraph(
        "原因：边界条件施加不对称，或几何体不正。解决方案：检查固定约束和指定位移的边界选择是否正确（左端 1~4，右端 9~12）。确认几何体关于 x=0 对称，且网格对称分布。",
        ST["body"]
    ))
    story.append(Paragraph("B.5 塑性变形未出现", ST["h2"]))
    story.append(Paragraph(
        "原因：载荷不足，应力未达到屈服强度。解决方案：检查 u_max 是否足够大（5 mm 对应约 5% 工程应变），sigma_y0 是否正确（355 MPa）。在 5 mm 位移下，试件应在 1~2 mm 位移时进入屈服。",
        ST["body"]
    ))
    story.append(PageBreak())


    # ======== CONCLUSION ========
    story.append(Paragraph("结  语", ST["h1"]))
    story.append(hr())
    story.append(Paragraph(
        "本教程完整介绍了使用 COMSOL Multiphysics 6.4 中文版建立 2D 氢致开裂仿真模型的步骤，涵盖了从全局参数定义、几何建模、材料设置、多物理场耦合、网格划分到求解器配置和结果后处理的全部过程。模型基于 Diaz et al. (2025) 的 Purpose A 方案（固体力学 + 稀物质传递），在不引入相场断裂模型的前提下，成功捕捉了应力辅助氢扩散的关键物理机制。",
        ST["body"]
    ))
    story.append(Paragraph("后续可扩展方向：", ST["h2"]))
    story.append(Paragraph(
        "1) 引入氢致材料退化模型（如氢致屈服下降、氢致断裂韧性退化）。2) 添加陷阱介导的氢扩散（区分晶格氢和陷阱氢）。3) 扩展到 3D 模型，考虑厚度方向的氢扩散梯度。4) 引入相场断裂模型（Purpose B），模拟氢致裂纹萌生和扩展。5) 考虑不同加载速率和温度对氢脆行为的影响。",
        ST["body"]
    ))
    story.append(Spacer(1, 10*mm))
    story.append(Paragraph("参考", ST["h2"]))
    story.append(Paragraph(
        "Diaz, A., Alegre, J.M., & Cuesta, I.I. (2025). A COMSOL framework for predicting hydrogen embrittlement — Part II: H transport by stress-assisted diffusion. (Purpose A methodology)",
        ST["body"]
    ))
    story.append(Paragraph("2026年5月", ST["cover_info"]))
    story.append(Spacer(1, 5*mm))

    return story


print("Building story...")
story = build_story()
print(f"Story built with {len(story)} flowables")

doc = SimpleDocTemplate(
    OUTPUT,
    pagesize=A4,
    leftMargin=20*mm,
    rightMargin=20*mm,
    topMargin=15*mm,
    bottomMargin=15*mm,
    title="COMSOL 6.4 氢致开裂仿真教程",
    author="COMSOL Tutorial",
    subject="Hydrogen Embrittlement Simulation — Purpose A"
)

print("Building PDF...")
doc.build(story)
print(f"PDF saved to: {OUTPUT}")
