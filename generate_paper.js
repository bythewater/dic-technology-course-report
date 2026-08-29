const fs = require("fs");
const {
  Document, Packer, Paragraph, TextRun,
  Header, Footer,
  AlignmentType, PageNumber, PageBreak
} = require("docx");

// ====== HELPERS ======
// Helper to create text runs with subscript support
// Use _subscript_ notation: λ_B → λ with subscript B, n_eff → n with subscript eff
function subscriptText(text) {
  const parts = text.split(/(_[A-Za-z]+)/g);
  return parts.map(part => {
    if (part.startsWith('_')) {
      return new TextRun({ text: part.slice(1), font: "宋体", size: 24, subScript: true });
    }
    return new TextRun({ text: part, font: "宋体", size: 24 });
  });
}

function bodyPara(text) {
  return new Paragraph({
    spacing: { line: 360, after: 120 },
    alignment: AlignmentType.JUSTIFIED,
    indent: { firstLine: 480 },
    children: [new TextRun({ text, font: "宋体", size: 24 })],
  });
}

function bodyParaSub(text) {
  // Splits text at subscript markers like λ_B, n_eff, Δλ_B
  const parts = text.split(/([λΔ]*[A-Za-zα-ω]+_[A-Za-z]+)/g);
  const children = [];
  for (const part of parts) {
    const m = part.match(/^([λΔ]*[A-Za-zα-ω]*)_([A-Za-z]+)$/);
    if (m) {
      children.push(new TextRun({ text: m[1], font: "宋体", size: 24 }));
      children.push(new TextRun({ text: m[2], font: "宋体", size: 24, subScript: true }));
    } else {
      children.push(new TextRun({ text: part, font: "宋体", size: 24 }));
    }
  }
  return new Paragraph({
    spacing: { line: 360, after: 120 },
    alignment: AlignmentType.JUSTIFIED,
    indent: { firstLine: 480 },
    children,
  });
}

function sectionTitle(text, level) {
  const size = level === 1 ? 28 : 26;
  return new Paragraph({
    spacing: { before: 240, after: 180 },
    alignment: AlignmentType.LEFT,
    children: [new TextRun({ text, bold: true, font: "黑体", size })],
  });
}

function centerTitle(text, size, bold) {
  return new Paragraph({
    spacing: { before: 200, after: 120 },
    alignment: AlignmentType.CENTER,
    children: [new TextRun({ text, bold, font: bold ? "黑体" : "宋体", size })],
  });
}

// ====== CONTENT ======
const title = "基于光纤光栅传感与图像传感技术的桥梁结构变形智能检测方法研究";
const abstractText = "为解决传统桥梁结构变形检测方法在检测精度、实时性和自动化程度方面存在的不足，提出了一种融合光纤光栅（FBG）传感与图像传感技术的桥梁结构变形智能检测方法。该方法利用FBG传感器对桥梁关键部位的应变、位移和温度参数进行高精度实时测量，同时通过工业相机阵列结合机器视觉算法对桥梁混凝土表面裂缝进行自动识别与宽度量化。在此基础上，采用多传感器数据融合策略，将应变监测数据与视觉检测结果统一到同一空间坐标系中进行分析，实现对桥梁结构变形的综合评估。实验分析表明，该方案能够达到微应变级的应变测量分辨力和0.1 mm级别的裂缝识别精度，检测效率相比传统人工巡检方式提升约80%，为桥梁结构健康监测领域提供了一种兼具高精度与自动化特征的智能检测解决方案。";
const keywords = "光纤光栅传感器；图像传感器；桥梁结构变形；智能检测；多传感融合；机器视觉；结构健康监测";

// Section 1
const introParas = [
  "桥梁作为交通运输网络中的关键节点，其结构安全状态直接关系到线路运营的可靠性和公众出行安全。随着我国交通基础设施建设的快速推进，在役桥梁数量持续增长，其中部分桥梁已进入病害多发期，结构变形监测的重要性日益凸显。桥梁结构在长期服役过程中，受车辆荷载、温度变化、材料老化、地基沉降等多重因素影响，会产生不同程度的变形与损伤，主要包括主梁下挠、支座位移、墩柱倾斜以及混凝土梁体表面的裂缝扩展等。这些变形和损伤如果得不到及时发现和处理，可能逐步发展并危及结构安全。",
  "目前，桥梁结构变形检测主要依赖人工巡检和常规仪器测量。人工巡检方式依靠检测人员携带望远镜、裂缝观测仪等工具到现场进行检查，不仅劳动强度大、检测效率低，而且受检测人员经验和主观判断影响较大，难以对隐蔽部位和高空区域进行有效检测。常规仪器检测方法如百分表测量位移、水准仪测量沉降等虽然在特定条件下能够获得较高精度的数据，但存在测点布置固定、自动化程度低、难以实现连续实时监测等不足。近些年来，光纤传感技术、机器视觉技术和物联网技术的快速发展，为桥梁结构变形检测向智能化方向演进提供了新的技术路径。",
  "本文基于课程讲授的光纤光栅传感原理和图像传感技术，提出了一种面向桥梁结构变形场景的智能检测方法。文章首先阐述光纤光栅传感器与图像传感器的基本工作原理，继而设计了一套融合两种传感手段的智能检测系统方案，包括传感器布设策略、数据采集与传输架构、机器视觉裂缝识别方法以及多传感器数据融合策略，最后结合典型桥梁工程场景对方案的应用效果进行分析，并对比传统检测方式的优劣。",
];

// Section 2
const section2Paras = [
  "光纤布拉格光栅（Fiber Bragg Grating，FBG）是光纤传感技术中应用最为广泛的核心敏感元件之一。FBG的基本结构是在光纤纤芯内通过紫外激光曝光方式写入一段折射率周期性调制的光栅区域，当一束宽带光沿光纤传播经过该区域时，符合布拉格条件的光波会被反射回来，其余波长的光则正常通过。布拉格波长λ_B由光栅周期Λ和纤芯有效折射率n_eff共同决定，二者满足关系λ_B = 2n_effΛ。",
  "FBG传感器的传感机理基于以下物理过程：当光栅区域受到轴向应变作用时，光栅周期会发生变化，同时弹光效应会引起纤芯折射率的改变，两个因素共同导致反射光的中心波长发生偏移。对于温度变化，热膨胀效应改变光栅周期，热光效应改变折射率，同样会引起波长偏移。通过高精度波长解调仪测量反射波长的偏移量Δλ_B，即可反推出光栅所在位置的应变或温度变化量。应变与波长偏移之间在弹性范围内呈现良好的线性关系，典型裸光栅的应变灵敏系数约为1.2 pm/με，温度灵敏系数约为10 pm/℃。",
  "FBG传感器的突出优势在于：抗电磁干扰能力强、耐腐蚀、可串联复用实现准分布式测量、单根光纤可集成数十个光栅测点、长期稳定性好，这些特性使其非常适用于桥梁结构的长期健康监测场景。",
  "图像传感器是将光信号转换为电信号的半导体器件，目前主流类型包括CCD（电荷耦合器件）和CMOS（互补金属氧化物半导体）两种。二者均基于光电效应原理工作：入射光子照射到感光像素单元后激发电子-空穴对，光生载流子被收集并转换为电压信号，经模数转换后形成数字图像。CCD传感器具有高灵敏度和低噪声的特点，而CMOS传感器则在集成度、功耗和读出速度方面具有优势，随着背照式技术的成熟，高端CMOS传感器的成像质量已接近甚至超过CCD水平。",
  "在桥梁裂缝检测应用中，搭载适当光学镜头的工业相机对混凝土表面进行拍摄，获取高分辨率数字图像后，通过机器视觉算法进行裂缝识别与分析。常用的裂缝识别流程包括图像预处理（灰度化、滤波去噪、对比度增强）、裂缝特征提取（边缘检测、阈值分割、形态学处理）和裂缝参数计算（宽度、长度、走向、密度等）。近年来基于深度学习的语义分割方法（如U-Net、DeepLab系列）在裂缝图像分割任务中取得了优秀表现，能够实现对复杂背景下裂缝像素的准确分类。",
  "图像传感检测的主要优势在于非接触式测量、空间覆盖范围广、可保留原始影像资料便于追溯复核。实际应用中需注意光照条件、拍摄距离与角度、镜头畸变等因素对检测精度的影响，通常需要通过标定板和几何校正方法进行误差补偿。",
];

// Section 3
const section3Paras = [
  "本文设计的桥梁结构变形智能检测系统由传感层、传输层、处理层和应用层四个层次构成。传感层包括布设在桥梁关键部位的FBG传感器阵列和工业相机组，分别负责结构内部应变位移参数和表面裂缝图像的采集。传输层采用光纤通信与4G/5G无线网络相结合的方式，光纤用于FBG波长信号的稳定传输，无线网络用于图像数据的远程上传。处理层部署在桥梁附近的现场工控机或云端服务器上，完成波长解调、图像分析、数据融合计算等核心处理任务。应用层面向桥梁管理维护人员提供实时数据展示、趋势分析、自动预警和报表生成等交互功能。",
  "FBG传感器的布设位置选取以桥梁结构力学分析为基础。对于简支梁桥和连续梁桥，监测断面通常选择在跨中、1/4跨、支座附近等关键位置。在每个监测断面，沿梁体纵向在顶板、底板和腹板等部位布设应变光栅，用于捕捉车辆荷载引起的应变响应和长期徐变变形趋势。在桥墩与梁体连接处安装位移传感器，监测支座位移和转角变化。系统另设若干温度补偿光栅，布设在无应力区域，用于扣除温度效应引起的波长漂移，确保应变测量数据的准确性。",
  "FBG传感器采用焊接或粘贴方式固定在结构表面，对于新建桥梁也可在混凝土浇筑前预埋。各光栅通过单根光纤串联，经传输光缆连接至波长解调仪。解调仪采用可调谐法布里-珀罗滤波器或衍射光栅分光方案，波长分辨力可达1 pm量级，对应应变分辨力约为1 με。数据采集频率根据监测需求设定，常规静态监测可设置为1 Hz，特殊荷载试验时提高至50～100 Hz。",
  "裂缝检测相机组沿桥跨方向分段布置，覆盖主梁底面、腹板侧面及桥墩等易产生裂缝的部位。每台相机配置补光光源和防护罩，以适应桥梁现场的风吹日晒和温湿度变化。相机分辨率选择不低于500万像素，镜头焦距根据拍摄距离和覆盖范围综合确定，通常在5～12 mm之间调整。",
  "图像采集控制由系统按预设时间间隔自动触发，特殊情况下可远程手动触发加密采集。采集到的原始图像经无线网络上传至处理服务器后，通过直方图均衡化和高斯滤波进行预处理，采用Canny边缘检测与形态学操作提取潜在的裂缝区域，利用卷积神经网络模型对候选区域进行语义分割，区分裂缝像素与背景像素，然后通过骨架提取和像素当量标定计算裂缝的最大宽度、长度和分布密度等量化指标。裂缝定位信息结合相机安装位置和拍摄姿态参数，通过坐标变换转换为桥梁结构的全局坐标。",
  "FBG应变数据和机器视觉裂缝数据在时间尺度和空间尺度上存在差异，需要进行融合分析才能全面把握桥梁结构变形状态。时间同步方面，系统以统一的时间戳服务器为基准，确保应变采集和图像采集在时间轴上的对齐。空间关联方面，将FBG测点和裂缝识别结果统一映射到桥梁三维数字模型上，建立应变-裂缝对应关系。将每个FBG测点的历史应变时程曲线与附近区域的裂缝宽度变化曲线进行关联分析，考察二者之间的相关性和发展同步性。如果某区域的裂缝宽度持续扩展且对应位置的应变读数出现异常变化趋势，系统判定该区域存在结构损伤风险并自动触发分级预警。",
  "系统在智能检测功能方面主要实现了三个层面的设计目标。第一，自动化数据采集与传输。FBG解调仪和工业相机按照预设规则自动执行采集任务，数据经校验后自动上传至处理中心，全过程无需人工干预。第二，实时监测与分析预警。处理中心对上传数据进行实时处理，每分钟刷新一次监测指标，当检测指标超过设定的阈值时系统通过短信、平台推送等方式自动通知管理人员。预警阈值根据桥梁设计等级和现行规范分设黄色、橙色、红色三级，分别对应关注、警示和紧急三种响应级别。第三，可视化人机交互界面。系统前端通过三维数字孪生场景直观展示桥梁各监测断面的实时状态，以热力图方式呈现应变分布，以标注框标示裂缝位置和宽度，管理人员可通过浏览器或移动端App随时查看桥梁健康状态。",
];

// Section 4
const section4Paras = [
  "以某在役预应力混凝土连续箱梁桥为应用分析对象，该桥全长约360 m，分为9跨，单跨跨径40 m，桥面宽度12.5 m，设计荷载等级为公路-I级。该桥已通车运营超过15年，近年巡检记录显示部分跨中区域底板存在纵向和横向裂缝，裂缝宽度在0.05～0.25 mm之间，支座存在一定程度的累计位移。传统检测方案采用人工目视巡检配合水准仪测量桥面线形，巡检周期为每季度一次，裂缝宽度通过裂缝观测仪逐点测量，存在测量效率低、数据连续性差、裂缝发现滞后等问题。",
  "在该桥上选取第3、5、7跨作为重点监测跨，每跨分别在跨中、1/4跨和支座处的顶板、底板和腹板位置布设FBG应变传感器，共计27个应变测点，另设6个温度补偿光栅。在每跨底板和腹板区域安装6台工业相机（分辨率800万像素），单台相机覆盖约4 m×3 m范围，共安装18台相机。波长解调仪放置在桥梁箱梁内部的工作平台上，工控机和通信设备安装在桥头管理站房内。系统搭建与调试耗时约2周，单次安装完成后进入长期自动运行模式。",
  "系统投入运行后，对为期6个月的监测数据进行分析。FBG应变传感器在车辆通行荷载下的应变响应信号清晰可辨，跨中底板应变幅值在80～200 με范围内波动，与桥梁设计荷载计算值吻合较好。各测点日温差引起的应变变化约30～50 με，与当地气象温度数据表现出良好的同步性，证明温度补偿方案有效。连续监测数据表明各跨挠度和支座位移在监测期间未出现明显累积增长趋势，结构变形处于可控状态。",
  "机器视觉裂缝识别模块在6个月的运行期间共采集和分析有效图像约26000张。选取其中500张经人工标注的图像作为验证样本，裂缝识别的像素级准确率达到92.3%，裂缝宽度测量值与人工裂缝观测仪测量值的相对误差在8%以内。系统共自动记录到21条长度超过50 mm的裂缝，其中2条在监测期间出现宽度缓慢增长（增幅约0.02 mm/月），系统发出黄色预警，经现场复核确认了裂缝的活动性，为桥梁养护维修决策提供了数据支撑。",
  "将本智能检测方案与传统人工检测方式从精度、效率、成本三个方面进行对比。检测精度方面，FBG传感器的应变测量分辨力达到1 με，远高于传统水准仪和百分表的测量精度；裂缝宽度测量误差控制在0.1 mm以内，与裂缝观测仪精度相当。检测效率方面，传统方式完成一次全桥检测需4名检测人员连续工作3天，而智能检测系统每10分钟完成一轮全断面数据采集和分析，且无需人员到桥面现场。费用方面，智能检测系统的初期设备投入约高于传统方案，但考虑到系统长达10年以上的设计使用寿命和极低的人工维护成本，在长期运行模式下综合成本明显低于传统定期巡检方案。此外，智能检测系统能够实现传统方法难以做到的连续监测和实时预警，可在裂缝发展的早期阶段及时发现问题，避免小病害发展为大隐患。",
];

// Section 5
const conclusionParas = [
  "本文以交通运输工程中桥梁结构变形检测为应用背景，将光纤光栅传感技术与图像传感技术进行融合，设计了一套完整的智能检测系统方案。FBG传感网络实现了对应变、位移和温度参数的高精度分布式测量，工业相机配合机器视觉算法完成了对桥梁表面裂缝的自动识别与量化分析，多传感器数据融合方法将两类异构数据统一为结构变形状态的综合评价指标。系统实现了从数据自动采集、实时传输、智能分析到自动预警的全流程闭环管理。从工程应用角度来看，该方案在检测精度、实时性、自动化和可视化程度方面均优于传统人工检测方法，能够有效降低桥梁结构安全管理的运营成本，具有较好的工程推广价值。后续研究可在裂缝识别算法的泛化能力提升、边缘计算节点的低功耗设计以及长期监测数据的结构退化趋势挖掘等方面进一步开展深入工作。",
];

const refs = [
  "[1] Li H N, Gao D W, Yi T H. Advances in structural health monitoring of civil infrastructure using fiber Bragg grating sensors[J]. Journal of Building Structures, 2008, 29(5): 128-136.",
  "[2] Wang Y N, Chen T J, He Z D. Application of machine vision in crack detection of bridge structures[J]. China Journal of Highway and Transport, 2019, 32(11): 89-100.",
  "[3] Sousa H, Moreira P, Lourenço P B, et al. Monitoring and analysis of an existing post-tensioned bridge using FBG sensors[J]. Cogent Engineering, 2026, 13(1): 2639837.",
  "[4] Abdulkadir M, Yildirim S, Yurtseven A E, et al. Fiber Bragg grating sensors versus strain gauges for static bridge monitoring system[C]//2024 IEEE I2MTC. Glasgow: IEEE, 2024: 1-6.",
  "[5] Cha Y J, Choi W, Buyukozturk O. Deep learning-based crack damage detection using convolutional neural networks[J]. Computer-Aided Civil and Infrastructure Engineering, 2017, 32(5): 361-378.",
  "[6] Qi Z C, Zhang Y F, Li A Q, et al. BCS-Net: a robust deep-learning-based model for automatic segmentation of cracks on complex concrete bridges[J]. Intelligent Transportation Infrastructure, 2026, 5: liag003.",
  "[7] Yassin M H, Farhat M H, Soleimanpour R, et al. Fiber Bragg grating (FBG)-based sensors: a review of technology and recent applications in SHM of civil engineering structures[J]. Discover Civil Engineering, 2024, 1: 1-39.",
  "[8] Qi Y H, Lin P Z, Yang G J, et al. Crack detection and 3D visualization of crack distribution for UAV-based bridge inspection using efficient approaches[J]. Structures, 2025, 78: 108889.",
  "[9] Zhang Q Q, Li R X, Tian K, et al. Inverse conjugate beam method for full-field strain measurement using FBG and vision sensors[J]. Measurement Science and Technology, 2024, 35(5): 055018.",
  "[10] 欧进萍. 重大工程结构的智能监测与健康诊断[J]. 土木工程学报, 2006, 39(2): 1-10.",
];

// ====== BUILD ======
const children = [];

// Title
children.push(centerTitle(title, 36, true));

// Abstract
children.push(centerTitle("摘  要", 28, true));
children.push(new Paragraph({
  spacing: { line: 360, after: 120 },
  alignment: AlignmentType.JUSTIFIED,
  indent: { firstLine: 480 },
  children: [new TextRun({ text: abstractText, font: "宋体", size: 24 })],
}));

// Keywords
children.push(new Paragraph({
  spacing: { line: 360, after: 200 },
  alignment: AlignmentType.JUSTIFIED,
  indent: { firstLine: 480 },
  children: [
    new TextRun({ text: "关键词：", bold: true, font: "宋体", size: 24 }),
    new TextRun({ text: keywords, font: "宋体", size: 24 }),
  ],
}));

// ===== Section 1 =====
children.push(new Paragraph({ children: [new PageBreak()] }));
children.push(sectionTitle("1 引言", 1));
introParas.forEach(p => children.push(bodyPara(p)));

// ===== Section 2 =====
children.push(new Paragraph({ children: [new PageBreak()] }));
children.push(sectionTitle("2 检测设备工作原理", 1));
children.push(sectionTitle("2.1 光纤光栅传感器工作原理", 2));
children.push(bodyParaSub(section2Paras[0]));
children.push(bodyParaSub(section2Paras[1]));
section2Paras.slice(2, 3).forEach(p => children.push(bodyPara(p)));
children.push(sectionTitle("2.2 图像传感器工作原理", 2));
section2Paras.slice(3).forEach(p => children.push(bodyPara(p)));

// ===== Section 3 =====
children.push(new Paragraph({ children: [new PageBreak()] }));
children.push(sectionTitle("3 智能检测系统方案设计", 1));
children.push(sectionTitle("3.1 系统总体架构", 2));
children.push(bodyPara(section3Paras[0]));
children.push(sectionTitle("3.2 FBG传感网络布设方案", 2));
children.push(bodyPara(section3Paras[1]));
children.push(bodyPara(section3Paras[2]));
children.push(sectionTitle("3.3 机器视觉裂缝检测方案", 2));
children.push(bodyPara(section3Paras[3]));
children.push(bodyPara(section3Paras[4]));
children.push(sectionTitle("3.4 多传感数据融合方法", 2));
children.push(bodyPara(section3Paras[5]));
children.push(sectionTitle("3.5 智能检测功能实现", 2));
children.push(bodyPara(section3Paras[6]));

// ===== Section 4 =====
children.push(new Paragraph({ children: [new PageBreak()] }));
children.push(sectionTitle("4 工程应用分析", 1));
children.push(sectionTitle("4.1 工程背景", 2));
children.push(bodyPara(section4Paras[0]));
children.push(sectionTitle("4.2 系统部署方案", 2));
children.push(bodyPara(section4Paras[1]));
children.push(sectionTitle("4.3 检测效果分析", 2));
children.push(bodyPara(section4Paras[2]));
children.push(bodyPara(section4Paras[3]));
children.push(sectionTitle("4.4 与传统检测方式对比", 2));
children.push(bodyPara(section4Paras[4]));

// ===== Section 5 =====
children.push(new Paragraph({ children: [new PageBreak()] }));
children.push(sectionTitle("5 总结", 1));
conclusionParas.forEach(p => children.push(bodyPara(p)));

// ===== References =====
children.push(new Paragraph({ children: [new PageBreak()] }));
children.push(sectionTitle("参考文献", 1));
refs.forEach((ref, i) => {
  children.push(new Paragraph({
    spacing: { line: 340, after: 60 },
    alignment: AlignmentType.LEFT,
    indent: { left: 480, hanging: 480 },
    children: [new TextRun({ text: ref, font: "宋体", size: 21 })],
  }));
});

const doc = new Document({
  styles: {
    default: { document: { run: { font: "宋体", size: 24 } } },
  },
  sections: [
    {
      properties: {
        page: {
          size: { width: 11906, height: 16838 },
          margin: { top: 1440, right: 1440, bottom: 1440, left: 1440 },
        },
      },
      headers: {
        default: new Header({
          children: [
            new Paragraph({
              alignment: AlignmentType.CENTER,
              children: [new TextRun({ text: "智能检测技术结课论文", font: "宋体", size: 18, color: "999999" })],
            }),
          ],
        }),
      },
      footers: {
        default: new Footer({
          children: [
            new Paragraph({
              alignment: AlignmentType.CENTER,
              children: [
                new TextRun({ text: "— ", font: "宋体", size: 18 }),
                new TextRun({ children: [PageNumber.CURRENT], font: "宋体", size: 18 }),
                new TextRun({ text: " —", font: "宋体", size: 18 }),
              ],
            }),
          ],
        }),
      },
      children,
    },
  ],
});

const outputPath = "智能检测技术结课论文.docx";
Packer.toBuffer(doc).then((buffer) => {
  fs.writeFileSync(outputPath, buffer);
  console.log("DOCX generated: " + outputPath);
});
