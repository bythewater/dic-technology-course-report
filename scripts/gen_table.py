import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False

fig, ax = plt.subplots(figsize=(16, 5.5))
ax.axis('off')
ax.set_title('表1 氢致脆断主要数值模拟模型对比', fontsize=14, fontweight='bold', pad=15)

col_labels = ['模型名称', '理论基础', '核心优势', '主要局限', '氢脆适配性']
row_labels = ['GTN多孔介质\n损伤模型', '内聚力模型\n(CZM)', '相场断裂\n模型', '连续损伤\n模型(CDM)', '氢陷阱\n耦合模型']

cell_text = [
    ['基于孔洞成核-\n长大-聚合的\n细观损伤力学',
     '物理意义明确\n参数体系成熟\n适用于韧性材料',
     '无法直接耦合\n氢浓度效应\n需修正后使用',
     '修正后适用\n需关联氢浓度\n与孔洞演化'],
    ['基于界面牵引-\n分离法则的\n断裂力学',
     '裂纹路径自然\n可模拟起裂与\n扩展全过程',
     '需预设裂纹\n路径依赖性强\n参数标定复杂',
     '良好\n氢降低界面\n结合能'],
    ['基于变分原理\n的连续介质\n断裂理论',
     '无需追踪裂纹\n复杂路径适应\n多场耦合便利',
     '计算成本高\n网格敏感性\n需裂纹正则化',
     '最优\n天然适应氢-\n应力-损伤耦合'],
    ['基于损伤变量\n演化的连续\n介质力学',
     '大变形适应好\n计算效率较高\n参数相对少',
     '裂纹描述精度\n低于相场模型\n网格依赖性',
     '中等\n需定义氢-\n损伤演化律'],
    ['基于氢陷阱\n热力学与\n动力学理论',
     '准确描述氢\n分布与扩散\n物理图像清晰',
     '多为后处理耦合\n非全耦合\n组织参数需求高',
     '优秀\n直接描述氢-\n缺陷交互作用'],
]

# Create table
table = ax.table(
    cellText=cell_text,
    rowLabels=row_labels,
    colLabels=col_labels,
    cellLoc='center',
    rowLoc='center',
    loc='center',
)

# Style the table
table.auto_set_font_size(False)
table.set_fontsize(8.5)
table.scale(1.0, 1.8)

# Style header row - iterate through all cells and find header by checking y position
for key, cell in table.get_celld().items():
    row, col = key
    if row == 0:
        cell.set_facecolor('#4472C4')
        cell.set_text_props(color='white', fontweight='bold', fontsize=9.5)
    elif col == -1:  # Row labels column
        cell.set_facecolor('#D6E4F0')
        cell.set_text_props(fontweight='bold', fontsize=8.5)
    elif row % 2 == 0:
        cell.set_facecolor('#F8F8F8')
    else:
        cell.set_facecolor('#FFFFFF')

plt.tight_layout()
plt.savefig(r"d:\1yanjiusheng\作业\材料工程\fig_table.png", dpi=200, bbox_inches='tight')
plt.close()
print("Table image saved: fig_table.png")
