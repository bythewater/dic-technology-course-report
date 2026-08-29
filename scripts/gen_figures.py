import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Arc
import numpy as np

# Set Chinese font
plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False

# ============================================================
# Figure 1: 氢致脆断四大机理示意图
# ============================================================
fig, axes = plt.subplots(2, 2, figsize=(12, 9))
fig.suptitle('图1 氢致脆断四大经典机理示意图', fontsize=16, fontweight='bold', y=0.98)

# 1. Hydrogen Pressure Theory
ax = axes[0, 0]
ax.set_xlim(0, 10)
ax.set_ylim(0, 10)
ax.axis('off')
ax.set_title('(a) 氢压理论 (Hydrogen Pressure Theory)', fontsize=12, fontweight='bold')

# Draw material matrix
rect = FancyBboxPatch((1, 3), 8, 5, boxstyle="round,pad=0.3", facecolor='lightblue', edgecolor='gray', alpha=0.5)
ax.add_patch(rect)
# Draw internal voids with H2 pressure
for pos, size in [((3, 5), 0.8), ((7, 4), 0.6), ((5, 6.5), 0.7)]:
    circle = plt.Circle(pos, size, facecolor='white', edgecolor='red', linewidth=2)
    ax.add_patch(circle)
    ax.text(pos[0], pos[1], 'H2↑', ha='center', va='center', fontsize=10, color='red', fontweight='bold')
# Cracks
ax.annotate('', xy=(8, 7), xytext=(4.5, 8),
            arrowprops=dict(arrowstyle='->', color='red', lw=3))
ax.text(9.5, 8.5, '裂纹扩展', fontsize=10, color='red', fontweight='bold')
ax.text(5, 0.5, '材料内部氢分子聚集产生高压 → 裂纹萌生扩展', ha='center', fontsize=10)

# 2. HEDE Theory
ax = axes[0, 1]
ax.set_xlim(0, 10)
ax.set_ylim(0, 10)
ax.axis('off')
ax.set_title('(b) 氢降低键合力理论 (HEDE)', fontsize=12, fontweight='bold')

# Draw crystal lattice
for x in range(2, 9):
    for y in range(3, 8):
        ax.plot(x, y, 'ko', markersize=6)
# Draw bonds
for x in range(2, 8):
    for y in range(3, 8):
        ax.plot([x, x+1], [y, y], 'gray', lw=1.5)
        if x < 8:
            ax.plot([x, x+1], [y, y+1], 'gray', lw=0.8, alpha=0.3)
# H atoms weakening bonds
for pos in [(4, 5), (6, 4), (5, 6)]:
    ax.plot(pos[0], pos[1], 'o', color='red', markersize=12, alpha=0.7)
    ax.text(pos[0], pos[1], 'H', ha='center', va='center', fontsize=7, color='white', fontweight='bold')
# Weakened bonds (dashed)
ax.plot([3, 4], [5, 5], 'r--', lw=2)
ax.plot([5, 6], [4, 4], 'r--', lw=2)
ax.text(5, 9, 'H原子削弱金属键 → 降低解理断裂能', ha='center', fontsize=10)

# 3. HELP Theory
ax = axes[1, 0]
ax.set_xlim(0, 10)
ax.set_ylim(0, 10)
ax.axis('off')
ax.set_title('(c) 氢促进位错塑性理论 (HELP)', fontsize=12, fontweight='bold')

# Draw grain with dislocations
grain = FancyBboxPatch((1, 2), 8, 7, boxstyle="round,pad=0.5", facecolor='wheat', edgecolor='brown', alpha=0.4)
ax.add_patch(grain)
# Dislocation lines
for i, y in enumerate([4, 5, 6, 7]):
    x_start = 2 + (i % 2) * 2
    for j in range(3):
        ax.plot([x_start+j*1.5, x_start+j*1.5+1], [y, y+0.5], 'k-', lw=1.5)
        ax.plot([x_start+j*1.5+1, x_start+j*1.5+1], [y+0.5, y], 'k-', lw=1.5)
# H atoms near dislocations
for pos in [(3.2, 4.8), (5.5, 5.5), (7, 4.3)]:
    ax.plot(pos[0], pos[1], 'o', color='red', markersize=10)
    ax.text(pos[0], pos[1], 'H', ha='center', va='center', fontsize=6, color='white', fontweight='bold')
# Arrows showing dislocation movement
ax.annotate('', xy=(8.5, 5.5), xytext=(2.5, 5.5),
            arrowprops=dict(arrowstyle='->', color='blue', lw=2))
ax.text(5.5, 3, 'H促进位错运动 → 局部塑性变形集中', ha='center', fontsize=10)

# 4. Hydrogen Trap Theory
ax = axes[1, 1]
ax.set_xlim(0, 10)
ax.set_ylim(0, 10)
ax.axis('off')
ax.set_title('(d) 氢陷阱理论 (Hydrogen Trap Theory)', fontsize=12, fontweight='bold')

# Material cross-section
rect = FancyBboxPatch((1, 1), 8, 8, boxstyle="round,pad=0.3", facecolor='lightgray', edgecolor='gray', alpha=0.3)
ax.add_patch(rect)
# Grain boundaries
for x in [3.5, 6.5]:
    ax.plot([x, x], [1.5, 8.5], 'brown', lw=2, linestyle='--')
# Precipitates
for pos in [(5, 3.5), (2.5, 6), (8, 5)]:
    rect2 = FancyBboxPatch((pos[0]-0.5, pos[1]-0.3), 1, 0.6, boxstyle="round,pad=0.1",
                           facecolor='orange', edgecolor='darkorange')
    ax.add_patch(rect2)
# Dislocations (inverted T)
for pos in [(2, 7.5), (7.5, 2.5), (4, 4.5)]:
    ax.plot([pos[0], pos[0]], [pos[1]-0.5, pos[1]+0.5], 'k-', lw=1.5)
    ax.plot([pos[0]-0.3, pos[0]+0.3], [pos[1]-0.5, pos[1]-0.5], 'k-', lw=1.5)
# H atoms trapped
trap_positions = [(3.5, 6), (6.5, 2.5), (2, 7.5), (7.5, 2.5), (5, 8), (4, 4.5), (5, 3.2), (8, 5)]
for pos in trap_positions:
    ax.plot(pos[0], pos[1], 'o', color='red', markersize=8)
    ax.text(pos[0], pos[1], 'H', ha='center', va='center', fontsize=5, color='white', fontweight='bold')

ax.text(5, 0.3, '晶界/析出相/位错 → 可逆/不可逆氢陷阱 → 控制氢分布', ha='center', fontsize=10)

plt.tight_layout(rect=[0, 0, 1, 0.94])
plt.savefig(r'd:\1yanjiusheng\作业\材料工程\fig1_mechanism.png', dpi=200, bbox_inches='tight')
plt.close()
print("Figure 1 saved: 氢致脆断机理示意图")

# ============================================================
# Figure 2: 研究框架与技术路线图
# ============================================================
fig, ax = plt.subplots(1, 1, figsize=(14, 8))
ax.set_xlim(0, 14)
ax.set_ylim(0, 10)
ax.axis('off')
ax.set_title('图2 氢致脆断研究框架与技术路线', fontsize=16, fontweight='bold', pad=20)

# Define boxes
boxes = [
    # (x, y, w, h, text, color, text_color)
    (0.5, 8, 3, 1.2, '研究主题\n高强钢与不锈钢氢致脆断', '#4472C4', 'white'),
    (5.5, 8, 3, 1.2, '研究方法\n文献综述 + 归纳分析', '#4472C4', 'white'),
    (10.5, 8, 3, 1.2, '研究目标\n揭示机理·评价模型\n指引方向', '#4472C4', 'white'),

    (0.5, 5, 3, 1.8, '机理与表征\n• 四大氢脆理论\n• 原位TEM表征\n• 氢陷阱分布\n• HELP/HEDE机制', '#5B9BD5', 'white'),
    (5, 5, 3.5, 1.8, '数值模拟方法\n• GTN损伤模型\n• 内聚力模型(CZM)\n• 相场断裂模型\n• 多场耦合方法', '#ED7D31', 'white'),
    (10, 5, 3.5, 1.8, '工程防控\n• 氢脆敏感性评价\n• 焊接工艺优化\n• 焊后热处理\n• 材料选型与设计', '#70AD47', 'white'),

    (0.5, 2, 3, 1.8, '研究现状\n• 国内：试验表征\n  与模型修正为主\n• 国外：机理创新\n  与方法突破为主', '#FFC000', 'black'),
    (5, 2, 3.5, 1.8, '存在问题\n• 跨尺度关联不足\n• 工程适配性差\n• 复杂工况预测难\n• 标定规范缺失', '#FF6B6B', 'white'),
    (10, 2, 3.5, 1.8, '发展趋势\n• 多尺度全耦合\n• AI+数据驱动\n• 标准化工程化\n• 全寿命周期预测', '#9B59B6', 'white'),
]

for x, y, w, h, text, color, text_color in boxes:
    rect = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.2",
                          facecolor=color, edgecolor='gray', alpha=0.9, linewidth=1.5)
    ax.add_patch(rect)
    ax.text(x + w/2, y + h/2, text, ha='center', va='center', fontsize=9,
            color=text_color, fontweight='bold')

# Arrows (top row)
for x1, x2 in [(3.5, 5.5), (8.5, 10.5)]:
    ax.annotate('', xy=(x2, 8.6), xytext=(x1, 8.6),
                arrowprops=dict(arrowstyle='->', color='gray', lw=2))

# Arrows (top to middle)
for col_x in [2, 6.75, 11.75]:
    ax.annotate('', xy=(col_x, 6.8), xytext=(col_x, 8.0),
                arrowprops=dict(arrowstyle='->', color='gray', lw=2))

# Arrows (middle to bottom)
for col_x in [2, 6.75, 11.75]:
    ax.annotate('', xy=(col_x, 3.8), xytext=(col_x, 5.0),
                arrowprops=dict(arrowstyle='->', color='gray', lw=2))

# Horizontal arrows bottom
for x1, x2 in [(3.5, 5), (8.5, 10)]:
    ax.annotate('', xy=(x2, 2.8), xytext=(x1, 2.8),
                arrowprops=dict(arrowstyle='->', color='gray', lw=2))

plt.tight_layout()
plt.savefig(r'd:\1yanjiusheng\作业\材料工程\fig2_framework.png', dpi=200, bbox_inches='tight')
plt.close()
print("Figure 2 saved: 研究框架图")

# ============================================================
# Figure 3: 文献分布统计图
# ============================================================
fig, axes = plt.subplots(1, 3, figsize=(14, 5))
fig.suptitle('图3 氢致脆断研究文献统计分析', fontsize=15, fontweight='bold')

# Sub-figure 1: Literature by year
ax = axes[0]
years = ['2013前', '2013', '2016', '2018', '2019', '2020', '2021', '2022', '2024', '2025']
domestic = [1, 1, 0, 0, 1, 0, 2, 0, 0, 0]
foreign = [1, 0, 1, 1, 1, 3, 2, 2, 1, 2]
x = np.arange(len(years))
width = 0.35
bars1 = ax.bar(x - width/2, domestic, width, label='国内文献', color='#4472C4', edgecolor='white')
bars2 = ax.bar(x + width/2, foreign, width, label='国外文献', color='#ED7D31', edgecolor='white')
# Add value labels
for bar in bars1:
    if bar.get_height() > 0:
        ax.text(bar.get_x() + bar.get_width()/2., bar.get_height(), str(int(bar.get_height())),
                ha='center', va='bottom', fontsize=8)
for bar in bars2:
    if bar.get_height() > 0:
        ax.text(bar.get_x() + bar.get_width()/2., bar.get_height(), str(int(bar.get_height())),
                ha='center', va='bottom', fontsize=8)
ax.set_xticks(x)
ax.set_xticklabels(years, rotation=30, fontsize=8)
ax.set_ylabel('文献数量（篇）', fontsize=10)
ax.set_title('(a) 引用文献年份分布', fontsize=11)
ax.legend(fontsize=8)
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)

# Sub-figure 2: By topic
ax = axes[1]
topics = ['氢脆机理\n与表征', '数值模拟\n方法', '工程防控\n对策', '氢致疲劳\n与长寿命']
counts = [10, 8, 6, 4]
colors = ['#5B9BD5', '#ED7D31', '#70AD47', '#9B59B6']
wedges, texts, autotexts = ax.pie(counts, labels=topics, autopct='%1.1f%%',
                                    colors=colors, startangle=90, textprops={'fontsize': 9})
for at in autotexts:
    at.set_fontsize(8)
ax.set_title('(b) 文献研究方向分布', fontsize=11)

# Sub-figure 3: By material
ax = axes[2]
materials = ['高强钢\n(4135/Q460D)', '不锈钢\n(310S/304)', '镍基合金\n(718/725)', 'CrMo钢\n(焊接)', '双相高强钢', '通用碳钢\n(45号钢)']
mat_counts = [7, 5, 2, 3, 2, 4]
colors_mat = ['#4472C4', '#5B9BD5', '#FFC000', '#ED7D31', '#70AD47', '#9B59B6']
bars = ax.barh(materials, mat_counts, color=colors_mat, edgecolor='white')
for bar in bars:
    w = bar.get_width()
    ax.text(w, bar.get_y() + bar.get_height()/2., str(int(w)),
            ha='left', va='center', fontsize=8, fontweight='bold')
ax.set_xlabel('文献数量（篇）', fontsize=10)
ax.set_title('(c) 材料体系分布', fontsize=11)
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
ax.set_xlim(0, 9)

plt.tight_layout()
plt.savefig(r'd:\1yanjiusheng\作业\材料工程\fig3_stats.png', dpi=200, bbox_inches='tight')
plt.close()
print("Figure 3 saved: 文献统计图")

print("\nAll figures generated successfully!")
