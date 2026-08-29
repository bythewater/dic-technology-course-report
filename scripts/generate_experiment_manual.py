"""
生成：DIC 氢脆拉伸实验操作手册（打印版）
—— 根据参考文献《45钢与310s不锈钢氢致脆性断裂实验与数值研究》修订
覆盖第5章（DIC实验技术）、第6章（拉伸实验参数）、第7章（实验注意事项清单）
"""

from docx import Document
from docx.shared import Pt, Cm, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import parse_xml
import datetime

doc = Document()

# ── 全局默认样式 ──────────────────────────────────────
style = doc.styles['Normal']
style.font.name = 'Times New Roman'
style.font.size = Pt(11)
style.paragraph_format.line_spacing = 1.5
style.paragraph_format.space_after = Pt(4)
style.element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')

for section in doc.sections:
    section.top_margin = Cm(2.5)
    section.bottom_margin = Cm(2.5)
    section.left_margin = Cm(2.5)
    section.right_margin = Cm(2.5)


def set_heading_font(heading, size=16):
    for run in heading.runs:
        run.font.bold = True
        run.font.name = 'Times New Roman'
        run.element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')
        run.font.size = Pt(size)
        run.font.color.rgb = RGBColor(0, 0, 0)


def add_heading_custom(text, level=1):
    h = doc.add_heading(text, level=level)
    sizes = {1: 16, 2: 14, 3: 12}
    set_heading_font(h, sizes.get(level, 12))
    return h


def add_para(text, bold=False, indent=False, color=None, size=11):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.font.name = 'Times New Roman'
    run.element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
    run.font.size = Pt(size)
    run.bold = bold
    if color:
        run.font.color.rgb = RGBColor(*color)
    if indent:
        p.paragraph_format.left_indent = Cm(0.75)
    return p


def add_bullet(text, level=0, bold_prefix=""):
    p = doc.add_paragraph(style='List Bullet')
    if bold_prefix:
        run = p.add_run(bold_prefix)
        run.bold = True
        run.font.name = 'Times New Roman'
        run.element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
        run.font.size = Pt(11)
        run2 = p.add_run(text)
        run2.font.name = 'Times New Roman'
        run2.element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
        run2.font.size = Pt(11)
    else:
        for r in p.runs:
            r.font.name = 'Times New Roman'
            r.element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
            r.font.size = Pt(11)
        if not p.runs:
            run = p.add_run(text)
            run.font.name = 'Times New Roman'
            run.element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
            run.font.size = Pt(11)
    return p


def add_warning_box(text):
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = table.cell(0, 0)
    cell.text = ""
    p = cell.paragraphs[0]
    run = p.add_run("⚠ " + text)
    run.bold = True
    run.font.name = 'Times New Roman'
    run.element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
    run.font.size = Pt(11)
    run.font.color.rgb = RGBColor(180, 0, 0)
    shading = parse_xml(r'<w:shd {} w:fill="FFF0F0"/>'.format(
        'xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"'))
    cell._tc.get_or_add_tcPr().append(shading)
    doc.add_paragraph()


def add_table(headers, rows, col_widths=None):
    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.style = 'Light Grid Accent 1'
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, h in enumerate(headers):
        cell = table.rows[0].cells[i]
        cell.text = ""
        run = cell.paragraphs[0].add_run(h)
        run.bold = True
        run.font.name = 'Times New Roman'
        run.element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
        run.font.size = Pt(10)
    for r_idx, row in enumerate(rows):
        for c_idx, val in enumerate(row):
            cell = table.rows[r_idx + 1].cells[c_idx]
            cell.text = ""
            run = cell.paragraphs[0].add_run(str(val))
            run.font.name = 'Times New Roman'
            run.element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
            run.font.size = Pt(10)
    if col_widths:
        for i, w in enumerate(col_widths):
            for row in table.rows:
                row.cells[i].width = Cm(w)
    doc.add_paragraph()
    return table


def add_checkbox_list(items):
    for item in items:
        p = doc.add_paragraph()
        run = p.add_run("☐  ")
        run.font.name = 'Times New Roman'
        run.font.size = Pt(11)
        run2 = p.add_run(item)
        run2.font.name = 'Times New Roman'
        run2.element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
        run2.font.size = Pt(11)
        p.paragraph_format.left_indent = Cm(1)


# ═══════════════════════════════════════════════════════
#  封面
# ═══════════════════════════════════════════════════════
for _ in range(4):
    doc.add_paragraph()

p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = p.add_run("DIC 氢脆拉伸实验操作手册")
run.font.name = 'Times New Roman'
run.element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')
run.font.size = Pt(22)
run.bold = True

p2 = doc.add_paragraph()
p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
run2 = p2.add_run("（打印版 · 实验现场参考）")
run2.font.name = 'Times New Roman'
run2.element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
run2.font.size = Pt(14)
run2.font.color.rgb = RGBColor(100, 100, 100)

doc.add_paragraph()

p3 = doc.add_paragraph()
p3.alignment = WD_ALIGN_PARAGRAPH.CENTER
run3 = p3.add_run(f"参考：45钢与310s不锈钢氢致脆性断裂实验与数值研究\n生成日期：{datetime.date.today().strftime('%Y年%m月%d日')}")
run3.font.name = 'Times New Roman'
run3.element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
run3.font.size = Pt(11)

doc.add_page_break()

# ═══════════════════════════════════════════════════════
#  目录
# ═══════════════════════════════════════════════════════
add_heading_custom("目  录", level=1)
toc_items = [
    "五、DIC 实验技术",
    "    5.1  散斑制备操作指南",
    "    5.2  硬件设置与相机参数",
    "    5.3  DIC 计算参数设置",
    "    5.4  防腐蚀保护方案",
    "    5.5  常见故障排除",
    "",
    "六、拉伸实验参数（参考 45 钢氢脆实验）",
    "    6.1  应变率选择指南",
    "    6.2  试样形式与尺寸设计",
    "    6.3  完整实验矩阵",
    "    6.4  实验流程步骤",
    "    6.5  数据分析方法",
    "",
    "七、实验前中后注意事项清单",
    "    7.1  实验前准备清单（提前1天）",
    "    7.2  实验日准备清单（实验前 2h）",
    "    7.3  实验操作清单（进行中）",
    "    7.4  实验后处理清单",
    "    7.5  常见问题与对策速查",
    "",
    "附录：实验原始记录表",
]
for item in toc_items:
    p = doc.add_paragraph()
    run = p.add_run(item)
    run.font.name = 'Times New Roman'
    run.element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
    run.font.size = Pt(11)
    p.paragraph_format.space_after = Pt(2)

doc.add_page_break()

# ═══════════════════════════════════════════════════════
#  第五章 DIC 实验技术
# ═══════════════════════════════════════════════════════
add_heading_custom("五、DIC 实验技术", level=1)
add_para("本章提供 DIC 实验从散斑制作到数据采集的完整操作指南，是实验准备阶段的核心参考。参考论文中采用电化学充氢+DIC的方法研究了45钢（铁素体+珠光体组织）的氢致脆性断裂，其实验方法对低碳钢 DIC 氢脆拉伸实验有直接借鉴意义。", size=11)

# ── 5.1 ──
add_heading_custom("5.1  散斑制备操作指南", level=2)
add_para("散斑质量直接决定 DIC 测量精度。一个好的散斑应满足：随机分布、高对比度、斑点大小 3-5 像素、覆盖率 40-60%。", size=11)

add_heading_custom("5.1.1  材料准备", level=3)
add_bullet("白色哑光喷漆 × 1 罐（底漆用）")
add_bullet("黑色哑光喷漆 × 1 罐（散斑用）")
add_bullet("丙酮或无水乙醇（去油用）")
add_bullet("无纺布或棉签（擦拭用）")
add_bullet("美纹纸胶带（保护非喷涂区域）")
add_bullet("透明亚光丙烯酸清漆（保护层用，如需要原位充氢拉伸）")
add_bullet("吹风机（加速干燥）")

add_heading_custom("5.1.2  操作步骤（7 步法）", level=3)

steps = [
    ("步骤 1：表面清洁",
     "用丙酮或无水乙醇擦拭试样标距段表面，去除油污和杂质。手不要直接接触清洁后的表面。参考论文中 45 钢试样经 300#-600#-1000#-2000#-2500# 砂纸逐级打磨后电解抛光，再做 DIC 散斑。如果低碳钢表面粗糙度较高，建议至少打磨至 1000# 砂纸。"),
    ("步骤 2：保护非喷涂区",
     "用美纹纸胶带覆盖夹持端和标距段之外的区域。参考论文中 45 钢充氢时在试样中部 25mm 范围内进行电化学充氢，其余部分用绝缘胶密封。"),
    ("步骤 3：喷涂白色底漆",
     "距离 25-30 cm，轻按喷嘴，快速平行扫过试样表面。薄而均匀，以隐约能看到金属底色为准。等待 3-5 分钟干燥（可用吹风机冷风）。"),
    ("步骤 4：喷涂黑色散斑",
     "距离 25-30 cm，快速扫过。关键技巧：短促点喷，每次只扫 1 遍，不够等干了再补。理想效果：细密小黑点随机分布在白底上。"),
    ("步骤 5：质量检查",
     "用相机或手机微距拍摄，放大检查：\n✅ 斑点边界清晰锐利\n✅ 无大片黑色连接成片\n✅ 白底上黑点分布均匀随机\n❌ 出现大块黑斑 → 擦掉重喷"),
    ("步骤 6：喷涂保护层（如需原位充氢）",
     "等待散斑完全干燥后，薄喷一层透明亚光丙烯酸清漆。参考论文的实验方法中，试样在拉伸过程中不进行原位充氢（采用预充氢后立即拉伸），因此不需要清漆保护层。如果你也采用预充氢+不原位充氢的方案，可省略此步。"),
    ("步骤 7：干燥固化",
     "自然风干至少 15 分钟，或吹风机冷风吹 3 分钟。"),
]

for title, detail in steps:
    p = doc.add_paragraph()
    run = p.add_run(title)
    run.bold = True
    run.font.name = 'Times New Roman'
    run.element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
    run.font.size = Pt(11)
    run2 = p.add_run("\n" + detail)
    run2.font.name = 'Times New Roman'
    run2.element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
    run2.font.size = Pt(11)
    p.paragraph_format.space_after = Pt(6)

add_heading_custom("5.1.3  散斑质量评价标准", level=3)
add_table(
    ["指标", "合格标准", "检测方法"],
    [
        ["斑点尺寸（图像空间）", "3-5 pixels", "用图像处理软件测量"],
        ["斑点覆盖率", "40% - 60%", "二值化后计算黑白比"],
        ["灰度梯度均值 (MIG)", "尽量高（＞30 为优）", "DIC 软件可计算"],
        ["对比度", "灰度直方图呈双峰分布", "查看图像直方图"],
        ["相关性系数", "＞0.95", "DIC 软件预处理"],
    ]
)

# ── 5.2 ──
add_heading_custom("5.2  硬件设置与相机参数", level=2)

add_heading_custom("5.2.1  相机与镜头", level=3)
add_table(
    ["参数", "建议值", "说明"],
    [
        ["相机分辨率", "5 MP 以上（2448×2048 或更高）", "分辨率越高，应变测量精度越好"],
        ["镜头焦距", "50 - 100 mm", "减少透视畸变"],
        ["光圈 (F-number)", "f/8 - f/11", "小光圈增大景深，保证标距段清晰"],
        ["工作距离", "根据镜头焦距调整", "确保试样充满画面约 2/3"],
        ["帧率 (FPS)", "1 - 10 fps（慢拉伸）", "根据应变率调整，保证断裂前 50+ 帧"],
        ["曝光时间", "尽量短（< 10 ms）", "避免振动模糊"],
        ["同步方式", "外部触发或软件同步", "DIC 和拉伸机需要时间同步"],
    ]
)

add_heading_custom("5.2.2  照明条件", level=3)
add_para("照明是 DIC 最容易被低估的因素。参见第 5.5 节常见问题。", bold=True, size=11)

add_bullet("✅ 推荐：LED 环形灯或双光源漫射光", bold_prefix="光源类型：")
add_bullet("❌ 避免：单个点光源（产生阴影和反光）")
add_bullet("❌ 避免：日光灯（50 Hz 频闪影响连续采集）")

add_bullet("实验前预热光源 10 分钟，等亮度稳定后再开始", bold_prefix="稳定性：")
add_bullet("整个实验过程中监控亮度是否变化", bold_prefix="")

add_heading_custom("5.2.3  相机位置与支架", level=3)
add_bullet("相机光轴与试样表面垂直（夹角偏差 < 5°）")
add_bullet("使用重型三脚架或光学平台")
add_bullet("如果使用 2D-DIC，标距段必须完全平行于相机像平面")

add_heading_custom("5.2.4  DIC 系统标定", level=3)
add_bullet("拍摄已知尺寸的标尺或校准板，确定像素/毫米的比例")
add_bullet("可以在试样同一平面放置比例尺拍照")

# ── 5.3 ──
add_heading_custom("5.3  DIC 计算参数设置", level=2)
add_table(
    ["参数", "英文术语", "建议值", "调整原则"],
    [
        ["子区大小", "Subset / Window", "21 - 31 pixels", "越大→平滑噪声好。保证每个子区含 4-5 个散斑"],
        ["步长", "Step", "5 - 7 pixels", "越小→应变空间分辨率越高"],
        ["应变计算窗", "Strain Window", "15 - 21 个点", "越大→应变越平滑"],
        ["相关准则", "Correlation Criterion", "ZNSSD", "归一化零均值平方差和——对照明变化最鲁棒"],
        ["形函数", "Shape Function", "一阶（Affine）", "常规拉伸实验足够"],
        ["插值方法", "Interpolation", "双三次样条 (Bicubic)", "亚像素精度需要"],
    ]
)

# ── 5.4 ──
add_heading_custom("5.4  防腐蚀保护方案", level=2)
add_para("参考论文的研究中，45 钢采用预充氢后拉伸的方案（非原位充氢），因此不做额外防腐蚀处理。如果你也采用此方案，则只需注意充氢-拉伸的时间间隔控制。", size=11)

add_heading_custom("5.4.1  方案对比", level=3)
add_table(
    ["方案", "做法", "优点", "缺点", "适用场景"],
    [
        ["A. 预充氢后立即拉伸", "充氢→取出→快速做散斑→拉伸", "简单，无需防腐蚀", "氢在制斑和装夹过程中会逸出", "充氢时间短(<6h)时可用"],
        ["B. 预充氢+散斑保护+拉伸", "充氢前先做散斑+清漆→充氢→拉伸", "氢损失最小", "清漆需验证不影响力学", "推荐！充氢时间长时必选"],
        ["C. 原位充氢拉伸", "拉伸时继续充氢", "保持氢浓度", "需光学窗口或液下DIC", "条件允许时最理想"],
    ]
)

add_para("参考论文的方法：45 钢试样充氢 1h-144h，充氢结束后取出，直接装夹拉伸（不做 DIC 散斑）。论文未使用 DIC，而是通过断口直径测量计算断裂应变。如果你要做 DIC，建议采用方案 B 或 A，具体根据充氢时间决定。", size=10, color=(100, 100, 100))

add_heading_custom("5.4.2  充氢与拉伸的时间窗口", level=3)
add_para("氢在铁素体中的扩散系数很大（约 10⁻⁶ ~ 10⁻⁵ cm²/s），这意味着：", size=11)
add_bullet("从充氢结束到拉伸开始，时间间隔越短越好（建议 < 5 min）")
add_bullet("如果采用方案 A（预充氢后喷涂散斑），整个过程需在 5-10 min 内完成")
add_bullet("参考论文中拉伸速率 1mm/min，一次实验约 15-20 min，这段时间内氢也在持续逸出")

# ── 5.5 ──
add_heading_custom("5.5  常见故障排除", level=2)
add_table(
    ["故障现象", "可能原因", "解决方法"],
    [
        ["散斑在实验中脱落", "表面清洁不彻底或油漆附着力差", "重做表面处理，用丙酮脱脂；换喷罐品牌"],
        ["DIC 相关因子低", "散斑质量差 / 照明不稳定 / 对焦不准", "检查散斑→改善照明→重新对焦"],
        ["应变场噪声大", "散斑太大或太小 / 光照不足 / 子区太小", "调整散斑尺寸 / 增加光照 / 增大子区"],
        ["试样提前断裂在标距外", "应力集中 / 夹持偏心", "检查试样同心度 / 使用对中夹头"],
        ["散斑被电解液腐蚀", "保护层不够（方案 B）", "增加清漆层数 / 改用更耐腐蚀涂料"],
        ["连续拍照时亮度变化", "光源未预热 / 环境光变化", "预热光源 10 min / 遮挡环境光"],
        ["氢气泡附着在表面干扰 DIC", "电流密度过大或毒化剂不足", "适当降低电流密度 / 补充硫脲"],
    ]
)

doc.add_page_break()

# ═══════════════════════════════════════════════════════
#  第六章 拉伸实验参数
# ═══════════════════════════════════════════════════════
add_heading_custom("六、拉伸实验参数", level=1)
add_para("本章参考 45 钢氢脆拉伸实验的设计，结合你的低碳钢 DIC 实验需求制定。参考论文中的 45 钢成分为 C 0.44-0.46%、Si 0.21%、Mn 0.62-0.63%，经 850°C 正火处理，组织为铁素体+珠光体。", size=11)

# ── 6.1 ──
add_heading_custom("6.1  应变率选择指南", level=2)

add_table(
    ["应变率 (s⁻¹)", "对应位移速率*", "氢脆效应强度", "断裂时间参考", "说明"],
    [
        ["10⁻⁵", "≈ 0.03 mm/min", "⭐⭐⭐ 最强", "3 - 6 h", "氢有充足时间扩散"],
        ["3.3×10⁻⁴", "≈ 1.0 mm/min", "⭐⭐ 明显", "15 - 20 min", "参考论文采用速率"],
        ["10⁻³", "≈ 3.0 mm/min", "⭐ 减弱", "5 - 8 min", "氢来不及充分扩散"],
        ["10⁻²", "≈ 30 mm/min", "几乎消失", "30 - 60 s", "❌ 不推荐"],
    ]
)
add_para("* 按标距 50 mm 估算。参考论文 45 钢实验采用 1mm/min（≈ 3.3×10⁻⁴ /s，标距 50mm）。", size=10, color=(100, 100, 100))

add_heading_custom("推荐：", level=3)
add_bullet("参考论文采用的 1mm/min 是一个好的起点的。如果你的标距不同，请换算为等效应变率 3.3×10⁻⁴ /s。", bold_prefix="主实验：")
add_bullet("参考论文发现 45 钢在充氢 12h 后氢脆敏感性逐渐趋于饱和。建议你做一组 10⁻⁵ /s 的慢应变率实验作为对比，考察应变率效应。", bold_prefix="可选：")

# ── 6.2 ──
add_heading_custom("6.2  试样形式与尺寸设计", level=2)

add_heading_custom("6.2.1  参考论文的试样设计", level=3)
add_para("参考论文中 45 钢的试样设计如下：", size=11)

add_bullet("光滑圆棒：直径 d=10mm，标距 l₀=50mm（即 l₀/d = 5，符合 GB/T 228 标准）", bold_prefix="光滑试样：")
add_bullet("U 型缺口圆棒：缺口根部半径 R=1mm, 2mm, 4mm, 6mm，缺口处最小直径 10mm", bold_prefix="缺口试样：")

add_heading_custom("6.2.2  低碳钢板状试样推荐尺寸", level=3)
add_para("参考论文使用的是圆棒试样（配合 MTS809 液压伺服试验机）。如果你的实验条件限制（如使用小型电子万能试验机），建议采用板状试样。", size=11)

add_table(
    ["参数", "光滑板状 (推荐)", "U-缺口板状", "参考论文圆棒"],
    [
        ["总长 L", "120 - 150 mm", "120 - 150 mm", "—"],
        ["标距段长度 l₀", "25 - 50 mm", "25 - 50 mm", "50 mm"],
        ["标距段宽度", "6 - 10 mm", "6 - 10 mm", "d = 10 mm"],
        ["厚度 t", "1 - 3 mm", "1 - 3 mm", "—"],
        ["缺口根部半径 R", "—", "1, 2, 4 mm", "1, 2, 4, 6 mm"],
        ["过渡圆弧半径", "≥ 10 mm", "≥ 10 mm", "—"],
        ["充氢区域", "整个标距段", "缺口附近 25 mm", "中部 25 mm"],
    ]
)

add_heading_custom("6.2.3  试样制备注意事项", level=3)
add_bullet("线切割 EDM 是首选的加工方式（参考论文未明确说明，但推荐使用 EDM 以减少引入氢）")
add_bullet("参考论文中 45 钢试样经 300#→600#→1000#→2000#→2500# 砂纸逐级打磨，再用 4% HNO₃ 酒精溶液腐蚀 10-15s 显示金相组织。建议你至少打磨至 1000#。")
add_bullet("标记试样编号：用记号笔在夹持端标记（不要用钢印！应力集中）")
add_bullet("参考论文中试样数量：光滑每组 2 根，缺口每组 2 根")

# ── 6.3 ──
add_heading_custom("6.3  完整实验矩阵", level=2)
add_para("以下实验矩阵综合参考论文的设计和你的 DIC 测试需求。核心变量为：充氢时间、光滑/缺口、应变率。", size=11)
add_para("参考论文发现：45 钢充氢 1h→3h→6h→12h→24h→144h，断裂应变逐渐下降，24h 后趋于稳定。氢脆敏感性指数 HE = (δ₀ - δ_H) / δ₀ 随充氢时间增加而增大。", size=10, color=(100, 100, 100))

add_table(
    ["组号", "充氢时间", "电流密度", "应变率", "试样形式", "重复数", "参考来源"],
    [
        ["1", "不充氢（对照）", "—", "3.3×10⁻⁴ /s", "光滑", "3", "论文 0h 组"],
        ["2", "不充氢（对照）", "—", "3.3×10⁻⁴ /s", "U-缺口 R=2mm", "2", "论文 0h 组"],
        ["3", "1 h", "5 mA/cm²", "3.3×10⁻⁴ /s", "光滑", "2", "论文 1h 组"],
        ["4", "3 h", "5 mA/cm²", "3.3×10⁻⁴ /s", "光滑", "2", "论文 3h 组"],
        ["5", "6 h", "5 mA/cm²", "3.3×10⁻⁴ /s", "光滑", "2", "论文 6h 组"],
        ["6", "12 h", "5 mA/cm²", "3.3×10⁻⁴ /s", "光滑", "3", "论文 12h 组"],
        ["7", "12 h", "5 mA/cm²", "3.3×10⁻⁴ /s", "U-缺口 R=2mm", "2", "论文 12h 组"],
        ["8", "12 h", "5 mA/cm²", "10⁻⁵ /s", "光滑", "2", "可选（应变率效应）"],
        ["9", "24 h", "5 mA/cm²", "3.3×10⁻⁴ /s", "光滑", "2", "论文 24h 组"],
    ]
)
add_para("总计约 20 根试样。如果材料有限，优先做 1、2、6、7（核心对照组+饱和充氢组）。", size=10, color=(100, 100, 100))

add_heading_custom("参考论文的核心发现（用于你的实验预期）：", level=3)
add_bullet("屈服强度和抗拉强度几乎不受充氢影响（变化 < 2%）")
add_bullet("断裂应变显著降低：不充氢 ~0.28，充氢 12h ~0.12，充氢 144h ~0.05")
add_bullet("断面收缩率和延伸率随充氢时间增加而持续下降")
add_bullet("缺口越尖锐（R 越小），氢致破坏效应越显著")
add_bullet("SEM 断口：不充氢为典型韧窝断口，充氢后出现准解理断裂区域")

# ── 6.4 ──
add_heading_custom("6.4  实验流程步骤", level=2)

add_heading_custom("6.4.1  单次实验时间线（参考论文方法 + DIC 扩展）", level=3)
add_table(
    ["时间", "操作", "备注"],
    [
        ["T - 若干天", "试样加工、打磨至 1000#", "参考论文逐级打磨"],
        ["T - 1 天", "试样清洗、标记编号", "丙酮去油"],
        ["T - 30 min", "喷涂散斑（白底+黑斑）", "如需 DIC"],
        ["T - 25 min", "喷涂清漆保护层（如需）", "等待干燥"],
        ["T = 0", "开始电化学充氢", "参考试验参数见上表"],
        ["T = 每 30 min", "记录电流、电压、温度", "监控充氢稳定性"],
        ["T - 5 min", "打开 DIC 相机和光源预热", "调整对焦"],
        ["T - 2 min", "停止充氢，取出试样", "快速用去离子水冲洗、吹干"],
        ["T - 1 min", "安装试样到拉伸机", "注意对中！"],
        ["T - 30 s", "开始 DIC 预采集", "拍照 2-3 张参考图"],
        ["T = 拉伸开始", "同时启动拉伸机 + DIC", "同步触发"],
        ["T = 断裂", "停止 DIC 和拉伸机", "记录断裂时间"],
        ["T + 5 min", "收集断口、干燥保存", "标记编号"],
    ]
)

add_warning_box("关键：参考论文未做 DIC，其预充氢后直接拉伸（中间无散斑制备步骤）。如果你要做 DIC，有两种选择：① 充氢前做好散斑（需清漆保护）；② 充氢后快速制斑（需在 5 min 内完成）。建议采用方案①。")

add_heading_custom("6.4.2  同步触发方法", level=3)
add_bullet("推荐用拉伸机模拟输出触发 DIC 采集")
add_bullet("或用 LED 同步标记法：拉伸开始时点亮 LED，DIC 图像中 LED 亮起那帧即为同步点")

# ── 6.5 ──
add_heading_custom("6.5  数据分析方法", level=2)
add_para("以下关键计算公式来自参考论文，供你在数据分析和论文中使用。", size=11)

add_heading_custom("6.5.1  断裂应变", level=3)
add_para("ε_f = ln(A₀ / A_f)", size=12, bold=True)
add_para("其中 A₀ 为原始横截面积，A_f 为断口处最小横截面积（测量断口直径计算）。参考论文中 45 钢不充氢时 ε_f ≈ 0.28，充氢 24h 后 ε_f ≈ 0.12。", size=10, color=(100, 100, 100))

add_heading_custom("6.5.2  氢脆敏感性指数", level=3)
add_para("HE = (δ₀ - δ_H) / δ₀ × 100%", size=12, bold=True)
add_para("其中 δ₀ 为不充氢试样的延伸率，δ_H 为充氢试样的延伸率。HE 值越大，氢脆敏感性越高。参考论文中 45 钢充氢 24h 后 HE 趋于饱和（约 70-80%）。", size=10, color=(100, 100, 100))

add_heading_custom("6.5.3  DIC 全场应变数据", level=3)
add_bullet("导出 DIC 计算得到的全场应变 ε_xx（沿拉伸方向）、ε_yy（横向）、ε_vM（von Mises 等效应变）")
add_bullet("关注应变局域化程度：用应变集中系数（最大应变/平均应变）定量描述")
add_bullet("参考论文中 45 钢的结论：氢导致塑性变形局域化加剧，DIC 应能看到非充氢试样的均匀变形 vs 充氢试样的窄带应变集中")

add_heading_custom("6.5.4  DIC 与力学数据关联分析", level=3)
add_bullet("将 DIC 应变场中裂纹萌生点对应的应变值与拉伸曲线上的特征点关联")
add_bullet("比较不同充氢条件下：裂纹萌生应变量、裂纹扩展速率的差异")
add_bullet("可以用 DIC 数据验证 HELP（氢致局域塑性增强）或 HEDE（氢致弱键合）机制")

doc.add_page_break()

# ═══════════════════════════════════════════════════════
#  第七章 注意事项清单
# ═══════════════════════════════════════════════════════
add_heading_custom("七、实验前中后注意事项清单", level=1)
add_para("以下清单综合参考论文的实验方法和 DIC 技术需求，按时间线排列，建议打印出来逐项打勾 ☑。", size=11)

# ── 7.1 ──
add_heading_custom("7.1  实验前准备清单（提前 1 天）", level=2)
checklist_before = [
    "确认材料成分（含碳量、Si、Mn 等），与参考论文 45 钢对比组织差异",
    "准备足够试样（按实验矩阵 ≥ 20 根）",
    "检查试样尺寸（标距长度 25-50mm，宽度 6-10mm，厚度 1-3mm）",
    "砂纸备齐：600#、1000#、2000#（如需打磨）",
    "检查 DIC 相机、镜头、三脚架、光源",
    "检查恒流源/恒电位仪（参考试验使用 5 mA/cm²）",
    "检查拉伸机校准状态（力传感器和位移传感器）",
    "确认拉伸速度换算正确（参考论文：1mm/min 对应标距 50mm = 3.3×10⁻⁴ /s）",
    "配制电解液：0.5M H₂SO₄ + 1g/L 硫脲（参考论文配方）",
    "⚠ 配制硫酸：一定要酸加入水，不可水加入酸！",
    "准备废液回收容器（酸液不能直接倒下水道）",
    "准备丙酮、无水乙醇、无纺布、棉签",
    "准备白漆、黑漆、清漆喷罐（检查余量）",
    "准备美纹纸胶带和指甲油（绝缘用）",
    "准备油性记号笔（在夹持端写编号）",
    "准备试样存储盒和干燥器",
    "准备 PPE：护目镜、防酸手套、实验服",
    "备份 DIC 和拉伸机的数据存储空间",
    "打印好实验记录表（附录，每根试样一张）",
]
add_checkbox_list(checklist_before)

# ── 7.2 ──
add_heading_custom("7.2  实验日准备清单（实验前 2 h）", level=2)
checklist_day = [
    "穿戴 PPE（护目镜、防酸手套、实验服）",
    "配制新鲜 0.5M H₂SO₄ + 1g/L 硫脲（充分搅拌溶解）",
    "试样清洁：丙酮擦拭标距段",
    "标距段喷涂白色底漆 → 干燥 5 min",
    "标距段喷涂黑色散斑 → 干燥 5 min",
    "检查散斑质量（放大拍摄确认）",
    "喷涂清漆保护层（如需原位充氢）→ 干燥 15-30 min",
    "试样非标距段涂指甲油绝缘",
    "安装试样到拉伸机（注意对中！）",
    "连接充氢电路：试样接阴极（-），铂电极接阳极（+）",
    "倒入电解液，液面控制在标距段范围内（不要淹没夹持端）",
    "设定恒流源参数（电流 I = 5 mA/cm² × 浸入面积）",
    "开始充氢，记录开始时间",
    "打开 DIC 光源和相机，预热 10 min",
    "调整相机对焦和光圈",
    "调整光源角度消除反光",
    "设置 DIC 软件参数（子区、步长、帧率）",
    "设置拉伸机参数（速度、保护限位）",
    "准备空白的实验数据记录表",
]
add_checkbox_list(checklist_day)

# ── 7.3 ──
add_heading_custom("7.3  实验操作清单（进行中）", level=2)

add_heading_custom("充氢阶段", level=3)
checklist_charging = [
    "充氢开始 5 min 内检查电流稳定（漂移 < 5%）",
    "观察试样表面氢气泡（细密均匀 = 好；大气泡多 = 毒化剂不足）",
    "每 30 min 记录一次电流、电压、室温（参考论文发现充氢效应在 12-24h 趋于饱和）",
    "检查电解液液面（蒸发消耗需补充去离子水）",
    "检查电解液是否泄漏到拉伸机或光学设备",
]
add_checkbox_list(checklist_charging)

add_heading_custom("拉伸阶段", level=3)
checklist_tensile = [
    "停止充氢，记录充氢总时间",
    "快速取出试样，去离子水冲洗 → 丙酮脱水 → 吹干（< 2 min）",
    "快速装夹到拉伸机（确认对中），注意：参考论文使用 MTS809 液压伺服试验机，250kN 传感器",
    "开始 DIC 预采集（2-3 张参考图）",
    "同时启动拉伸机和 DIC（同步触发）",
    "监控 DIC 实时相关因子",
    "观察力-位移曲线异常变化",
    "记录关键事件（裂纹萌生声音、载荷突降等）和时间",
    "试样断裂瞬间确认 DIC 采集到最后一帧",
    "立即停止，保存所有数据",
    "记录断裂时间",
]
add_checkbox_list(checklist_tensile)

add_heading_custom("每根试样完成后的即时操作", level=3)
checklist_after_each = [
    "关闭恒流源",
    "从夹具中取出试样两段断口",
    "去离子水冲洗 → 丙酮脱水 → 吹干",
    "断口放入干燥器（贴标签：编号、条件、日期）",
    "测量断口直径（至少测两个互相垂直的方向取平均）",
    "清理夹具上的散斑残渣",
    "数据备份到命名规范的文件夹",
    "填写实验记录本",
]
add_checkbox_list(checklist_after_each)

# ── 7.4 ──
add_heading_custom("7.4  实验后处理清单", level=2)
checklist_final = [
    "所有数据双重备份（电脑 + 移动硬盘/云盘）",
    "DIC 图像序列 → 计算应变场 → 导出全场数据",
    "拉伸机力-位移数据 → 工程应力-应变曲线",
    "计算每根试样的：屈服强度、抗拉强度、延伸率、断面收缩率、断裂应变",
    "计算氢脆敏感性指数 HE = (δ₀ - δ_H)/δ₀",
    "绘制氢脆敏感性随充氢时间变化曲线",
    "标记断口用于 SEM 观察（参考论文发现韧窝→准解理的转变）",
    "如需测氢浓度：取断口附近 5mm 做 TDS",
    "清洗电解池和电极（去离子水冲洗干燥保存）",
    "废液中和处理（查阅实验室规程）",
    "撰写实验小结：有效数据、无效数据、异常现象",
]
add_checkbox_list(checklist_final)

# ── 7.5 ──
add_heading_custom("7.5  常见问题与对策速查", level=2)
add_table(
    ["问题", "可能原因", "应急处理", "预防措施"],
    [
        ["电流不稳定", "电极接触不良\n电解液浓度变化", "检查接线\n补充电解液", "焊接或夹紧电极\n每次配新鲜电解液"],
        ["散斑被电解液腐蚀", "清漆层不够\n或未做保护", "停止实验\n重新做散斑", "增厚清漆层\n或用方案 B（充氢后制斑）"],
        ["DIC 失相关", "变形过大\n散斑脱落", "增大子区\n检查散斑", "预验证变形量\n改善散斑附着力"],
        ["试样断在标距外", "夹持偏心\n过渡圆弧太小", "该组数据可能无效\n需重做", "检查对中\n优化试样几何"],
        ["拉伸曲线异常抖动", "夹具打滑\n或传感器噪声", "检查夹具\n重新装夹", "清理夹具齿面\n使用对中夹头"],
        ["充氢后无氢脆表现", "电流密度太小\n充氢时间不够", "加大电流密度\n延长充氢时间", "参考论文至少 1h，建议 6-12h"],
        ["氢气泡过多", "电流密度过大\n毒化剂不足", "降低电流\n补充硫脲", "预实验确定最佳电流\n参考试验 5 mA/cm²"],
    ]
)

doc.add_page_break()

# ═══════════════════════════════════════════════════════
#  附录
# ═══════════════════════════════════════════════════════
add_heading_custom("附录：实验原始记录表", level=1)
add_para("参考论文实验记录方式：每根试样编号为 H-th-n（t=充氢时间, n=序号），如 H-12h-2。建议打印本页，每根试样一张。", size=11)

add_heading_custom("实验记录表 — 试样编号：__________", level=2)
add_table(
    ["项目", "记录内容"],
    [
        ["材料牌号（参考：45 钢 C 0.44-0.46%）", ""],
        ["试样类型", "□ 光滑  □ U-缺口 R=____mm"],
        ["试样原始尺寸", "宽____mm × 厚____mm（或直径____mm）"],
        ["标距长度 l₀", "____ mm"],
        ["电解液配方", "0.5M H₂SO₄ + ____ g/L 硫脲"],
        ["充氢电流密度", "____ mA/cm²"],
        ["充氢浸入面积", "____ cm²"],
        ["设定电流 I = 密度 × 面积", "____ mA"],
        ["充氢开始时间", "____:____"],
        ["充氢结束时间", "____:____"],
        ["充氢总时长", "____ h"],
        ["拉伸机型号", "□ MTS809 □ 其他________"],
        ["拉伸速率", "____ mm/min（= ____ /s）"],
        ["DIC 帧率", "____ fps"],
        ["DIC 子区 / 步长", "____ / ____"],
        ["DIC 同步方式", "□ 外部触发 □ 软件同步 □ LED 标记"],
        ["拉伸开始时间", "____:____"],
        ["断裂时间", "____:____"],
        ["断裂位置", "□ 标距内（中部/边缘） □ 标距外"],
        ["断口直径（测 2 方向取平均）", "D₁=____mm  D₂=____mm  D_avg=____mm"],
        ["断裂应变 ε_f = ln(A₀/A_f)", "____"],
        ["数据文件路径 (DIC)", ""],
        ["数据文件路径 (拉伸机)", ""],
        ["异常情况记录", ""],
    ]
)

# ── 保存 ──
output_path = r"D:\cursor cc\first-cc\DIC氢脆拉伸实验操作手册.docx"
doc.save(output_path)
print(f"文档已保存至: {output_path}")
