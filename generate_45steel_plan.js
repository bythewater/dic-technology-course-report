const fs = require("fs");
const {
  Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell,
  AlignmentType, LevelFormat, BorderStyle, WidthType, ShadingType, HeadingLevel,
} = require("docx");

// ===== 字体工具 =====
const FONT_EA = "宋体";
const FONT_LA = "Times New Roman";
const runFont = { ascii: FONT_LA, hAnsi: FONT_LA, eastAsia: FONT_EA };

function P(text, opts = {}) {
  return new Paragraph({
    spacing: { after: 60, line: 360 },
    ...opts.para,
    children: [new TextRun({ text, font: runFont, size: 24, ...opts.run })],
  });
}

// 支持混合文本（用于公式中的上下标），texts: [{t, sup, sub, bold}]
function Px(texts, opts = {}) {
  const children = texts.map((x) => {
    if (typeof x === "string") x = { t: x };
    return new TextRun({
      text: x.t,
      font: runFont,
      size: x.size || 24,
      bold: !!x.bold,
      super: !!x.sup,
      sub: !!x.sub,
    });
  });
  return new Paragraph({
    spacing: { after: 60, line: 360 },
    ...opts.para,
    children,
  });
}

function H1(text) {
  return new Paragraph({
    heading: HeadingLevel.HEADING_1,
    spacing: { before: 240, after: 120 },
    children: [new TextRun({ text, font: runFont, size: 30, bold: true })],
  });
}

function bullet(text) {
  return new Paragraph({
    numbering: { reference: "bullets", level: 0 },
    spacing: { after: 40, line: 340 },
    children: [new TextRun({ text, font: runFont, size: 24 })],
  });
}

function numbered(text) {
  return new Paragraph({
    numbering: { reference: "numbers", level: 0 },
    spacing: { after: 40, line: 340 },
    children: [new TextRun({ text, font: runFont, size: 24 })],
  });
}

// ===== 表格工具 =====
const border = { style: BorderStyle.SINGLE, size: 4, color: "888888" };
const borders = { top: border, bottom: border, left: border, right: border };

function cell(text, width, opts = {}) {
  const runs = (Array.isArray(text) ? text : [text]).map((x) => {
    if (typeof x === "string") x = { t: x };
    return new TextRun({
      text: x.t, font: runFont, size: x.size || 22, bold: !!x.bold, super: !!x.sup, sub: !!x.sub,
    });
  });
  return new TableCell({
    borders,
    width: { size: width, type: WidthType.DXA },
    shading: opts.fill ? { fill: opts.fill, type: ShadingType.CLEAR } : undefined,
    margins: { top: 60, bottom: 60, left: 100, right: 100 },
    children: [new Paragraph({ children: runs, spacing: { after: 0, line: 300 } })],
  });
}

function makeTable(headers, rows, colWidths, headerFill = "D9E2F3") {
  const headerRow = new TableRow({
    tableHeader: true,
    children: headers.map((h, i) => cell([{ t: h, bold: true }], colWidths[i], { fill: headerFill })),
  });
  const bodyRows = rows.map((r) => new TableRow({
    children: r.map((c, i) => cell(c, colWidths[i])),
  }));
  return new Table({
    width: { size: colWidths.reduce((a, b) => a + b, 0), type: WidthType.DXA },
    columnWidths: colWidths,
    rows: [headerRow, ...bodyRows],
  });
}

const CONTENT_W = 9026; // A4, 1" margins

// ===== 文档 =====
const doc = new Document({
  styles: {
    default: { document: { run: { font: runFont, size: 24 } } },
  },
  numbering: {
    config: [
      { reference: "bullets", levels: [{ level: 0, format: LevelFormat.BULLET, text: "•", alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 720, hanging: 360 } } } }] },
      { reference: "numbers", levels: [{ level: 0, format: LevelFormat.DECIMAL, text: "%1.", alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 720, hanging: 360 } } } }] },
    ],
  },
  sections: [{
    properties: {
      page: {
        size: { width: 11906, height: 16838 }, // A4
        margin: { top: 1440, right: 1440, bottom: 1440, left: 1440 },
      },
    },
    children: [
      // ===== 标题 =====
      new Paragraph({
        alignment: AlignmentType.CENTER,
        spacing: { after: 60 },
        children: [new TextRun({ text: "45号钢氢脆拉伸试验方案（充氢与散斑制备部分）", font: runFont, size: 36, bold: true })],
      }),
      new Paragraph({
        alignment: AlignmentType.CENTER,
        spacing: { after: 240 },
        children: [new TextRun({ text: "（本方案仅覆盖到拉伸试验开始之前）", font: runFont, size: 24 })],
      }),

      // ===== 一、实验目的 =====
      H1("一、实验目的"),
      P("通过电化学充氢使 45 号钢薄板试样的工作段获得一定氢含量，并完成 DIC 散斑制备，为后续拉伸试验中观测氢致变形局部化、力学性能退化及断裂模式转变做准备。"),
      P("主要控制指标：工作段氢含量、充氢参数可重复性、散斑质量（保证 DIC 计算精度）。"),

      // ===== 二、试样规格 =====
      H1("二、试样规格"),
      P("材料：45 号钢（中碳钢）。"),
      P("试样：板状狗骨形（哑铃形）拉伸试样，参照 GB/T 228.1。"),
      makeTable(
        ["部位", "尺寸"],
        [
          ["总长", "170 mm"],
          ["夹持段", "宽 35 mm × 长 35 mm（两端各一）"],
          ["平行段（工作段）", "宽 15 mm × 长 80 mm"],
          ["厚度", "3 mm"],
          ["圆角过渡", "R10"],
        ],
        [3600, 5426]
      ),
      P("充氢范围：仅工作段（80 mm × 15 mm × 3 mm 平行段）浸入电解液，夹持段与圆角过渡区用硅胶密封保护。", { para: { before: 120 } }),

      // ===== 三、所需材料与设备 =====
      H1("三、所需材料与设备清单"),
      P("1. 试样与电解液材料", { run: { bold: true } }),
      makeTable(
        ["类别", "材料", "规格", "数量"],
        [
          ["试样", "45号钢板状拉伸试样", "170 mm，厚 3 mm", "≥ 6 根（含备用）"],
          ["电解液", "30% NaOH 溶液（烧碱液）", "分析纯或工业级", "约 150 mL"],
          ["电解液", "硫脲（毒化剂）", "分析纯", "约 5 g"],
          ["溶剂", "去离子水（蒸馏水）", "电阻率 ≥ 18 MΩ·cm", "足量"],
          ["清洗", "无水乙醇", "分析纯", "500 mL"],
          ["清洗", "丙酮", "分析纯", "500 mL"],
        ],
        [1300, 2600, 3000, 2126]
      ),
      P("2. 防水与散斑材料", { run: { bold: true }, para: { before: 120 } }),
      makeTable(
        ["类别", "材料", "规格", "数量"],
        [
          ["防水", "硅橡胶密封胶（中性玻璃胶）", "耐碱、可撕除", "1 管"],
          ["散斑", "白色油性自喷漆（哑光）", "快干型", "1 罐"],
          ["散斑", "黑色油性自喷漆（哑光）", "快干型", "1 罐"],
        ],
        [1300, 2600, 3000, 2126]
      ),
      P("3. 实验设备", { run: { bold: true }, para: { before: 120 } }),
      makeTable(
        ["设备", "规格", "数量", "用途"],
        [
          ["恒流直流电源", "0–5 A / 0–30 V，精度 0.1 mA", "1 台", "充氢供电"],
          ["铂丝电极（阳极）", "φ0.5–1 mm，长 ≥ 10 cm", "1 根", "阳极"],
          ["电解槽", "亚克力/玻璃，容积 ≥ 300 mL", "1 个", "盛电解液"],
          ["导线（含鳄鱼夹）", "铜芯绝缘", "若干", "连接电源"],
          ["非金属支架", "PTFE/亚克力", "1 个", "固定试样"],
          ["电子天平", "精度 0.01 g", "1 台", "称量试剂"],
          ["吹风机 / 小风扇", "冷风档", "1 个", "散斑快干"],
        ],
        [2400, 2900, 800, 2926]
      ),
      P("4. 安全防护", { run: { bold: true }, para: { before: 120 } }),
      makeTable(
        ["防护用品", "规格/说明"],
        [
          ["丁腈/氯丁橡胶手套", "操作电解液时佩戴"],
          ["护目镜", "防液体飞溅"],
          ["实验服", "长袖防酸防碱"],
          ["碳酸氢钠（NaHCO₃）", "碱液泄漏中和备用"],
        ],
        [3600, 5426]
      ),

      // ===== 四、电解液配制 =====
      H1("四、电解液配制（1 mol/L NaOH + 3 g/L 硫脲，1 L）"),
      P("采用市售 30% 氢氧化钠溶液（烧碱液）稀释配制，30% 溶液浓度约 10 mol/L。", { run: { bold: true } }),
      P("1. 计算：", { run: { bold: true } }),
      bullet("目标：1 mol/L NaOH 溶液 1000 mL；"),
      bullet("30% NaOH 溶液浓度约 10 mol/L，配 1 L 目标液需取约 100 mL；"),
      bullet("硫脲用量：3 g/L，配 1 L 需 3 g；"),
      bullet("溶剂：去离子水，定容至 1000 mL。"),
      P("2. 步骤：", { run: { bold: true }, para: { before: 120 } }),
      numbered("量取约 100 mL 的 30% NaOH 溶液，倒入 1000 mL 烧杯；"),
      numbered("加入约 800 mL 去离子水，搅拌均匀；"),
      numbered("称取 3 g 硫脲加入，搅拌至完全溶解；"),
      numbered("转移至 1000 mL 容量瓶，用去离子水定容至刻度，摇匀；"),
      numbered("贴标签：1 mol/L NaOH + 3 g/L 硫脲，配制日期，警示标识。"),
      P("3. 注意事项：", { run: { bold: true }, para: { before: 120 } }),
      bullet("若 30% NaOH 溶液略带浑浊（含碳酸盐杂质），静置沉淀后取上层清液使用；"),
      bullet("NaOH 溶液久置会吸收空气中 CO₂ 生成 Na₂CO₃，浓度缓慢下降，建议使用刚开封溶液并密封保存，用前摇匀；"),
      bullet("若买到的是其他浓度（如 25%、40%），按体积换算后取相应体积稀释（1 L 目标液需纯 NaOH 40 g，即 30% 液约 100 mL）。"),
      P("说明：硫脲为毒化剂，抑制氢原子复合为氢分子逸出，保证更多氢进入钢内，是充氢效果的关键。", { para: { before: 60 } }),

      // ===== 五、防水处理 =====
      H1("五、防水处理（硅胶密封，实验前一天完成）"),
      numbered("用丙酮 + 无水乙醇清洗试样表面，去除油污，吹干；"),
      numbered("在两端夹持段及圆角过渡区（R10 处）均匀涂覆硅橡胶密封胶，仅露出 80 mm 平行段工作区；"),
      numbered("硅胶需完全覆盖夹持段，并高出预设液面 2 cm 以上，防止液面处渗水；"),
      numbered("静置过夜（≥ 12 h），使硅胶完全固化。"),
      P("注意：硅胶必须在充氢前一天涂好并固化，未固化的硅胶浸入碱液会渗漏。", { para: { before: 60 } }),

      // ===== 六、电化学充氢 =====
      H1("六、电化学充氢"),
      P("1. 充氢参数（核心参数，固定不变）：", { run: { bold: true } }),
      makeTable(
        ["参数", "设定值", "说明"],
        [
          ["电解液", "1 mol/L NaOH + 3 g/L 硫脲", "碱性电解液，不腐蚀表面"],
          ["电流密度", "10 mA/cm²", "恒电流充电"],
          ["充氢时间", "1 h", "从通电开始计时"],
          ["阳极", "铂丝", "惰性电极"],
          ["阴极", "试样工作段", "仅 80 mm 平行段浸入"],
          ["浸入面积", "约 29 cm²", "按工作段实际表面积计算"],
          ["设定电流", "I = 10 × 29 = 290 mA ≈ 0.29 A", "电流密度 × 浸入面积"],
          ["温度", "室温（20–25 ℃）", "必要时水浴控温"],
        ],
        [1600, 3600, 3826]
      ),
      P("2. 工作段浸入面积计算（厚 3 mm）：", { run: { bold: true }, para: { before: 120 } }),
      P("面积 ≈ 2×(15×80) + 2×(3×80) = 2400 + 480 = 2880 mm² ≈ 29 cm²（不计两端面）"),
      P("设定电流 I = 10 mA/cm² × 29 cm² = 290 mA ≈ 0.29 A", { para: { before: 60 } }),
      P("3. 操作步骤：", { run: { bold: true }, para: { before: 120 } }),
      numbered("将试样工作段完全浸入电解液，液面高于工作段顶部 2 cm；"),
      numbered("负极（—）鳄鱼夹夹住试样夹持段（液面以上），正极（+）连接铂丝；"),
      numbered("确认正负极正确（试样为阴极），接通电源；"),
      numbered("按计算值设定恒定电流（约 0.29 A），开始充氢并计时；"),
      numbered("充氢 1 h 后，先关闭电源，再取出试样。"),
      P("注意：电流值为按 3 mm 厚度计算的理论值，实际以恒流电源设定为准，浸入深度须每次都一致。", { para: { before: 60 } }),

      // ===== 七、充氢后处理与散斑 =====
      H1("七、充氢后处理与散斑制备"),
      numbered("取出试样，用去离子水冲洗表面残留碱液，再用无水乙醇冲洗脱水，冷风吹干；"),
      numbered("撕除夹持段硅胶，用乙醇擦净残余；"),
      numbered("在工作段喷涂白色哑光底漆（薄层一次成型），冷风吹 5–10 min 至表干；"),
      numbered("喷涂黑色哑光散斑（一次成型，颗粒大小约占 3–5 像素），冷风吹 10–15 min 至表干；"),
      numbered("装夹于试验机，调整 DIC 相机对焦与光照，开始拉伸试验。"),
      P("时间窗口控制：从充氢结束到拉伸开始应控制在 30–40 min 内，防止可扩散氢逸出影响结果。", { para: { before: 60 }, run: { bold: true } }),

      // ===== 八、时间安排 =====
      H1("八、时间安排总表"),
      makeTable(
        ["阶段", "内容", "所需时间"],
        [
          ["前一天", "清洗试样、涂硅胶、过夜固化", "30 min + 过夜"],
          ["第 0 步", "配制电解液（1 L）", "30 min"],
          ["第 1 步", "电化学充氢（10 mA/cm²）", "60 min"],
          ["第 2 步", "取出清洗、撕硅胶", "5 min"],
          ["第 3 步", "喷白色底漆 + 晾干", "5–10 min"],
          ["第 4 步", "喷黑色散斑 + 晾干", "10–15 min"],
          ["第 5 步", "装夹、对光、待拉伸", "5 min"],
          ["合计", "充氢结束 → 拉伸开始", "约 30–40 min"],
        ],
        [1500, 5000, 2526]
      ),

      // ===== 九、安全注意事项 =====
      H1("九、安全与注意事项"),
      bullet("NaOH 与硫脲均有腐蚀性/毒性，全程佩戴手套、护目镜，在通风处操作；"),
      bullet("NaOH 为强碱腐蚀性液体，全程佩戴手套护目镜，防止飞溅与接触皮肤；"),
      bullet("电源正负极接线前必须确认（试样为阴极），通电期间不得触摸电极与电解液；"),
      bullet("废电解液为碱性含硫脲废液，需收集后中和处理，不得直接排入下水道；"),
      bullet("充氢后试样尽快完成散斑与拉伸，控制时间窗口 30–40 min；"),
      bullet("散斑用哑光漆，避免反光干扰 DIC 计算；散斑尽量一次成型，减少补喷。"),
      bullet("若充氢后试样表面出现明显气泡、鼓泡或损伤，该试样废弃并降低电流密度重新验证。"),
    ],
  }],
});

const out = "d:/cursor cc/first-cc/45号钢氢脆拉伸试验方案_液碱版.docx";
Packer.toBuffer(doc).then((buf) => {
  fs.writeFileSync(out, buf);
  console.log("已生成: " + out);
});
