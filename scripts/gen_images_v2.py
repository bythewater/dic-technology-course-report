"""Regenerate figures — no suptitles, maximum font size, clean layouts."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, Circle, Rectangle
import numpy as np
import os

out = r"D:\cursor cc\first-cc\images"
os.makedirs(out, exist_ok=True)

plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False

# Maximum font sizes (no suptitles to save space)
LABEL = 26
TICK = 22
ANNOT = 20
LEGEND = 20

# ============================================================
# Figure 1-1: CNT和石墨烯分子结构 — fix text overlap with graphics
# ============================================================
fig, axes = plt.subplots(1, 3, figsize=(24, 10))
# NO suptitle

# (a) Graphene — text label placed well above hex grid
ax0 = axes[0]
ax0.set_xlim(0, 10)
ax0.set_ylim(-0.5, 9)
ax0.set_aspect('equal')
ax0.axis('off')
ax0.text(5, 8.5, '石墨烯(Graphene)六边形晶格结构', ha='center', fontsize=LABEL, fontweight='bold', color='#333')

hex_w = 1.6
hex_h = hex_w * 0.866 * 2
# Limit hex grid to rows 0-3 (4 rows instead of 5) to leave room for labels
for row in range(4):
    ox = (hex_w * 0.5) if row % 2 else 0
    for col in range(6):
        cx = ox + col * hex_w
        cy = row * hex_h * 0.75 + 0.8  # shift up slightly
        ang = np.linspace(0, 2*np.pi, 7)
        hx = cx + 1.0 * np.cos(ang)
        hy = cy + 1.0 * np.sin(ang)
        ax0.plot(hx, hy, color='#4A90D9', lw=3.5)
        for a in ang[:6]:
            ax0.plot(cx + 1.0 * np.cos(a), cy + 1.0 * np.sin(a),
                    'o', color='#2C5F8A', markersize=10, markeredgecolor='none')

# Moved "碳原子" annotation to clear position
ax0.annotate('碳原子', xy=(1.5, 7.0), fontsize=ANNOT, color='#2C5F8A',
            bbox=dict(boxstyle='round,pad=0.3', facecolor='wheat', alpha=0.6, edgecolor='none'))

# (b) CNT rolling — taller to avoid overlap
ax1 = axes[1]
ax1.set_xlim(0, 12)
ax1.set_ylim(-0.5, 10)
ax1.set_aspect('equal')
ax1.axis('off')
ax1.text(6, 9.5, '单壁碳纳米管(SWCNT)形成示意', ha='center', fontsize=LABEL, fontweight='bold', color='#333')

# Graphene sheet — lowered to leave room
for row in range(3):
    ox = 0.3 if row % 2 else -0.3
    for col in range(3):
        cx = 1 + ox + col * 1.2
        cy = 4.5 + row * 1.0  # lowered
        ang = np.linspace(0, 2*np.pi, 7)
        ax1.plot(cx + 0.5 * np.cos(ang), cy + 0.5 * np.sin(ang), color='#E74C3C', lw=3)
        for a in ang[:6]:
            ax1.plot(cx + 0.5 * np.cos(a), cy + 0.5 * np.sin(a), 'o', color='#C0392B', markersize=8, markeredgecolor='none')

ax1.annotate('卷曲', xy=(5.5, 5.0), fontsize=LABEL, fontweight='bold', color='#E74C3C',
            ha='center', va='center',
            arrowprops=dict(arrowstyle='->', color='#E74C3C', lw=5, connectionstyle='arc3,rad=0.4'))

tube_cx, tube_cy = 8.5, 5.0
ellipse_h = 1.8
for i in range(2):
    cy_i = tube_cy + (i * 4.2 - 2.1)
    ell = mpatches.Ellipse((tube_cx, cy_i), 1.2, ellipse_h, facecolor='#3498DB',
                           edgecolor='#2980B9', linewidth=3.5, alpha=0.7)
    ax1.add_patch(ell)
for xo in [-0.6, 0.6]:
    ax1.plot([tube_cx + xo, tube_cx + xo], [tube_cy - 2.1, tube_cy + 2.1],
            color='#2980B9', lw=3.5, alpha=0.7)
for j in range(1, 7):
    yj = tube_cy - 2.1 + j * 0.6
    ax1.plot([tube_cx - 0.55, tube_cx + 0.55], [yj, yj], color='#2471A3', lw=1.5, alpha=0.5)

ax1.text(8.5, 7.8, 'SWCNT', fontsize=TICK, ha='center', fontweight='bold', color='#2980B9')

# (c) MWCNT
ax2 = axes[2]
ax2.set_xlim(0, 10)
ax2.set_ylim(-0.5, 10)
ax2.set_aspect('equal')
ax2.axis('off')
ax2.text(5, 9.3, '多壁碳纳米管(MWCNT)同心结构', ha='center', fontsize=LABEL, fontweight='bold', color='#333')

for ri, (r, color, label) in enumerate([
    (2.5, '#E74C3C', '外层'),
    (1.8, '#F39C12', '中层'),
    (1.1, '#3498DB', '内层'),
]):
    ell = mpatches.Ellipse((5, 5), r*1.5, r, facecolor='none',
                           edgecolor=color, linewidth=5, alpha=0.85)
    ax2.add_patch(ell)
    ax2.text(5 + r*0.75 + 0.3, 5 + r*0.5, label, fontsize=ANNOT, color=color, fontweight='bold')

ax2.text(5, 0.3, 'MWCNT横截面', fontsize=LABEL, ha='center', fontweight='bold', color='#333')
ax2.annotate('壁间距\n~0.34 nm', xy=(5, 3.6), xytext=(7.8, 2.2),
            fontsize=ANNOT, color='#555', ha='center',
            arrowprops=dict(arrowstyle='->', color='#555', lw=3))

plt.tight_layout(pad=3.0)
fig.savefig(os.path.join(out, '图1-1_CNT与石墨烯分子结构示意图.png'), dpi=200, bbox_inches='tight',
            facecolor='white')
plt.close()
print('Fig 1-1 done')

# NOTE: 图1-2 REMOVED

# ============================================================
# Figure 2-2: 四探针法 — probe labels moved to top area
# ============================================================
fig, ax = plt.subplots(1, 1, figsize=(14, 9))
ax.set_xlim(0, 10)
ax.set_ylim(-0.5, 9)
ax.axis('off')
# NO suptitle

# Sample block
sample = Rectangle((1.2, 2.4), 7.6, 2.6, facecolor='#D5D8DC', edgecolor='#333', linewidth=4)
ax.add_patch(sample)
ax.text(5, 3.7, 'CNT/GNP改性沥青复合材料试样', ha='center', va='center',
        fontsize=LABEL, fontweight='bold', color='#2C3E50')

# Four probes — I+/V+ labels at top, probe names also at top in the connection area
probes = [
    (2.5, 'I+', '#E74C3C', '探针1(电流)'),
    (3.8, 'V+', '#27AE60', '探针2(电压)'),
    (6.2, 'V−', '#27AE60', '探针3(电压)'),
    (7.5, 'I−', '#E74C3C', '探针4(电流)'),
]
for i, (px, label, color, name) in enumerate(probes):
    ax.plot([px, px], [5.2, 6.5], color=color, lw=5)
    ax.plot(px, 5.2, 'v', color=color, markersize=24, markeredgecolor='#333', markeredgewidth=2)
    # I+/V+ label above probe line
    ax.text(px, 6.8, label, ha='center', fontsize=LABEL+4, fontweight='bold', color=color)
    # Probe name also at TOP, in the connection box area
    ax.text(px, 5.1 - 0.3, name, ha='center', fontsize=TICK, color=color, fontweight='bold',
            bbox=dict(boxstyle='round,pad=0.1', facecolor='white', edgecolor=color, linewidth=1.5, alpha=0.85))

# Upper connection box (background)
conn_box = FancyBboxPatch((0.5, 6.5), 9.0, 2.0, boxstyle="round,pad=0.1",
                           facecolor='#F5F5F5', edgecolor='#999', linewidth=2, alpha=0.3)
ax.add_patch(conn_box)

# Current source — centered above I+ and I-
ax.plot([2.5, 1.0], [6.5, 8.0], color='#E74C3C', lw=3, linestyle='--')
ax.plot([7.5, 9.0], [6.5, 8.0], color='#E74C3C', lw=3, linestyle='--')
ax.text(1.0, 8.3, '恒流源', ha='center', fontsize=LABEL, fontweight='bold', color='#E74C3C')

# Voltmeter — centered above V+ and V-
ax.plot([3.8, 5.0], [6.5, 8.0], color='#27AE60', lw=3, linestyle='--')
ax.plot([6.2, 5.0], [6.5, 8.0], color='#27AE60', lw=3, linestyle='--')
ax.text(5.0, 8.3, '高阻抗电压表', ha='center', fontsize=LABEL, fontweight='bold', color='#27AE60')

# Current arrow inside sample
ax.annotate('电流方向 →', xy=(8.0, 4.5), xytext=(2.0, 4.5),
           fontsize=LABEL, color='#E74C3C', ha='center', va='center',
           arrowprops=dict(arrowstyle='->', color='#E74C3C', lw=3, alpha=0.5))

# Formula box
form_box = FancyBboxPatch((1.2, 0.2), 7.6, 1.8, boxstyle="round,pad=0.12",
                           facecolor='#F9EBEA', edgecolor='#E74C3C', linewidth=3, alpha=0.5)
ax.add_patch(form_box)
ax.text(5, 1.7, r'$\mathbf{\rho = \dfrac{V}{I} \cdot 2\pi s}$', ha='center', fontsize=30, color='#C0392B')
ax.text(5, 0.5, '(s为探针间距，V为内侧电压，I为外侧电流)', ha='center', fontsize=TICK, color='#555')

plt.tight_layout(pad=2.5)
fig.savefig(os.path.join(out, '图2-2_四探针法测试原理图.png'), dpi=200, bbox_inches='tight',
            facecolor='white')
plt.close()
print('Fig 2-2 done')

# ============================================================
# Figure 3-1: 逾渗曲线 — fresh generation, no suptitle, large fonts
# ============================================================
fig, ax = plt.subplots(1, 1, figsize=(14, 8))
# NO suptitle

phi = np.array([0.2, 0.4, 0.6, 0.8, 1.0, 1.2, 1.5, 2.0, 3.0, 5.0])
sigma = np.array([1e-10, 1e-10, 2e-10, 1e-9, 5e-9, 0.001, 0.05, 0.5, 2.0, 5.0])

ax.semilogy(phi, sigma, 'o-', color='#E74C3C', lw=4, markersize=14, markerfacecolor='#E74C3C',
            markeredgecolor='#C0392B', markeredgewidth=2, label='CNT/GNP改性沥青')
# Reference: traditional carbon black
phi_cb = np.array([1.0, 2.0, 4.0, 6.0, 8.0, 10.0])
sigma_cb = np.array([1e-10, 1e-9, 1e-7, 0.001, 0.1, 1.0])
ax.semilogy(phi_cb, sigma_cb, 's--', color='#7F8C8D', lw=3, markersize=12,
            markerfacecolor='#BDC3C7', markeredgecolor='#7F8C8D', markeredgewidth=2, label='传统炭黑改性沥青')

# Percolation threshold zone
ax.axvspan(0.8, 1.2, alpha=0.2, color='#F39C12')
ax.annotate('逾渗阈值\nφc≈0.8~1.2%', xy=(1.0, 1e-7), fontsize=ANNOT, color='#D35400',
            fontweight='bold', ha='center',
            bbox=dict(boxstyle='round,pad=0.3', facecolor='#FEF9E7', edgecolor='#F39C12', linewidth=2))

# Region labels
ax.text(0.5, 1e-6, '绝缘区', ha='center', fontsize=TICK, fontweight='bold', color='#7F8C8D')
ax.text(1.75, 0.03, '逾渗转变区', ha='center', fontsize=TICK, fontweight='bold', color='#D35400')
ax.text(3.5, 3.0, '导电区', ha='center', fontsize=TICK, fontweight='bold', color='#1E8449')

ax.set_xlabel('纳米填料质量分数 φ (wt%)', fontsize=LABEL, fontweight='bold')
ax.set_ylabel('直流电导率 σ (S/m)', fontsize=LABEL, fontweight='bold')
ax.tick_params(labelsize=TICK)
ax.legend(fontsize=LEGEND, loc='upper left', framealpha=0.9)
ax.grid(True, alpha=0.3, linestyle='--')
ax.set_xlim(0, 5.5)
ax.set_ylim(1e-11, 10)

plt.tight_layout(pad=2.0)
fig.savefig(os.path.join(out, '图3-1_逾渗曲线示意图.png'), dpi=200, bbox_inches='tight',
            facecolor='white')
plt.close()
print('Fig 3-1 done')

# ============================================================
# Figure 3-3: 雷达图 — fresh generation, no suptitle, large fonts
# ============================================================
categories = ['导电性能', '压阻灵敏度', '力学强度', '抗疲劳性', '环境稳定性', '经济性']
N = len(categories)
angles = np.linspace(0, 2*np.pi, N, endpoint=False).tolist()
angles += angles[:1]  # close

values_cnt = [90, 95, 75, 80, 85, 40]
values_asphalt = [5, 0, 60, 55, 70, 95]
values_carbon = [65, 40, 40, 45, 60, 60]

values_cnt += values_cnt[:1]
values_asphalt += values_asphalt[:1]
values_carbon += values_carbon[:1]

fig, ax = plt.subplots(1, 1, figsize=(12, 10), subplot_kw=dict(projection='polar'))
# NO suptitle

ax.plot(angles, values_cnt, 'o-', color='#E74C3C', lw=4, markersize=14, label='CNT/GNP改性自感知沥青')
ax.fill(angles, values_cnt, alpha=0.1, color='#E74C3C')
ax.plot(angles, values_asphalt, 's--', color='#7F8C8D', lw=3, markersize=12, label='传统沥青')
ax.fill(angles, values_asphalt, alpha=0.05, color='#7F8C8D')
ax.plot(angles, values_carbon, '^-.', color='#2980B9', lw=3, markersize=12, label='炭黑改性沥青')
ax.fill(angles, values_carbon, alpha=0.05, color='#2980B9')

ax.set_xticks(angles[:-1])
ax.set_xticklabels(categories, fontsize=LABEL, fontweight='bold')
ax.set_ylim(0, 100)
ax.set_yticks([20, 40, 60, 80, 100])
ax.set_yticklabels(['20', '40', '60', '80', '100'], fontsize=TICK)
ax.tick_params(labelsize=TICK)
ax.legend(fontsize=LEGEND, loc='upper right', bbox_to_anchor=(1.35, 1.1), framealpha=0.9)
ax.grid(True, alpha=0.5, linestyle='--')

plt.tight_layout(pad=2.0)
fig.savefig(os.path.join(out, '图3-3_材料性能对比雷达图.png'), dpi=200, bbox_inches='tight',
            facecolor='white')
plt.close()
print('Fig 3-3 done')

# ============================================================
# Figure 4-1: Smart pavement — completely re-laid out with no overlaps
# ============================================================
fig, ax = plt.subplots(1, 1, figsize=(20, 12))
ax.set_xlim(0, 16)
ax.set_ylim(0, 12)
ax.axis('off')
# NO suptitle

# ZONE 1: Road cross-section at bottom (y=0 to y=5.2)
road_bottom = 0.5
layers = [
    (1, road_bottom+3.2, 12, 1.8, '自感知沥青上面层 (CNT/GNP改性)', '#CB4335'),
    (1, road_bottom+2.0, 12, 1.2, '自感知沥青中面层 (CNT/GNP改性)', '#E67E22'),
    (1, road_bottom+1.0, 12, 1.0, '普通沥青下面层', '#BDC3C7'),
    (1, road_bottom+0.0, 12, 1.0, '基层 / 底基层 / 路基', '#95A5A6'),
]
for x, y, w, h, label, color in layers:
    rect = Rectangle((x, y), w, h, facecolor=color, edgecolor='#333', linewidth=3, alpha=0.85)
    ax.add_patch(rect)
    ax.text(x + w/2, y + h/2, label, ha='center', va='center',
            fontsize=TICK, fontweight='bold', color='white')

# ZONE 2: Truck above road (y=5.5 to y=8)
truck_cx, truck_cy = 7, 6.8
truck = Rectangle((truck_cx, truck_cy), 5.5, 2.5, facecolor='#34495E', edgecolor='#1C2833', linewidth=4)
ax.add_patch(truck)
ax.text(truck_cx+2.75, truck_cy+1.25, '交通荷载', fontsize=LABEL, ha='center', color='white', fontweight='bold')
for wx in [truck_cx+1.3, truck_cx+4.2]:
    wheel = Circle((wx, truck_cy-0.2), 0.8, facecolor='#1C2833', edgecolor='#111', linewidth=3.5)
    ax.add_patch(wheel)

# ZONE 3: Sensor electrodes on road surface (y=5.2)
electrode_x = [2.0, 3.5, 5.0, 6.5, 8.0, 9.5, 11.0, 12.5]
for ex in electrode_x:
    ax.plot(ex, road_bottom+5.0, 'D', color='#F1C40F', markersize=14, markeredgecolor='#333', markeredgewidth=2)
ax.annotate('电极阵列', xy=(7.5, road_bottom+5.5), fontsize=TICK, color='#F39C12', fontweight='bold', ha='center')

# ZONE 4: LEFT — Data center box (independent, no overlap)
dc_x, dc_y, dc_w, dc_h = 0.3, 8.0, 5.0, 3.5
dc_box = FancyBboxPatch((dc_x, dc_y), dc_w, dc_h, boxstyle="round,pad=0.2",
                         facecolor='#1E8449', edgecolor='#145A32', linewidth=4)
ax.add_patch(dc_box)
ax.text(dc_x+dc_w/2, dc_y+dc_h-0.4, '智能监测数据中心', ha='center', fontsize=LABEL, fontweight='bold', color='white')
items = '• 应变场实时分析\n• 微损伤自动预警\n• 模量衰减追踪\n• 养护决策优化'
ax.text(dc_x+dc_w/2, dc_y+dc_h/2-0.3, items, ha='center', va='center', fontsize=TICK, color='white', linespacing=2.0)

# ZONE 5: RIGHT — Resistance gauge and 5G (independent, no overlap)
gauge_x, gauge_y, gauge_w, gauge_h = 12.5, 7.5, 2.8, 3.2
gauge_box = FancyBboxPatch((gauge_x, gauge_y), gauge_w, gauge_h, boxstyle="round,pad=0.12",
                            facecolor='white', edgecolor='#333', linewidth=3.5)
ax.add_patch(gauge_box)
ax.text(gauge_x+gauge_w/2, gauge_y+gauge_h-0.5, '电阻响应监测', ha='center', fontsize=TICK, fontweight='bold', color='#333')
ax.text(gauge_x+gauge_w/2, gauge_y+gauge_h-1.2, 'ΔR/R₀', ha='center', fontsize=LABEL, fontweight='bold', color='#E74C3C')
tx = np.linspace(0, 5, 50)
# Mini plot contained in box
ax.plot(gauge_x+0.4+tx*0.48, gauge_y+1.5+0.3*np.sin(tx*1.2)+0.08*tx, 'r-', lw=3)
ax.text(gauge_x+gauge_w/2, gauge_y+0.6, '损伤↑', fontsize=TICK, color='red', ha='center')

# 5G/6G label — above gauge
ax.annotate('5G/6G无线传输', xy=(gauge_x+gauge_w/2, 11.2), fontsize=LABEL, color='#2980B9',
            fontweight='bold', ha='center',
            bbox=dict(boxstyle='round,pad=0.5', facecolor='#D6EAF8', edgecolor='#2980B9', linewidth=2.5))

# Connection arrow from road surface to data center (curved, well clear of everything)
ax.annotate('', xy=(dc_x+dc_w, dc_y+dc_h/2), xytext=(5.5, road_bottom+5.2),
           arrowprops=dict(arrowstyle='->', color='#27AE60', lw=5, connectionstyle='arc3,rad=-0.5'))

# Stress/strain waves — above road, below truck, with clear space
for amp, y0, color, label in [(0.3, road_bottom+5.8, '#E74C3C', '应力波'),
                                (0.2, road_bottom+5.6, '#3498DB', '应变响应')]:
    x_wave = np.linspace(2, 12, 200)
    w = np.exp(-0.3 * (x_wave-7)**2/15)
    ax.plot(x_wave, y0+amp*np.sin(x_wave*3)*w, lw=3, color=color, alpha=0.7)
    ax.text(14.0, y0, label, fontsize=TICK, color=color, fontweight='bold')

# Legend — bottom right
legend_items = [
    mpatches.Patch(facecolor='#F1C40F', edgecolor='#333', label='电极传感器'),
    mpatches.Patch(facecolor='#CB4335', edgecolor='#333', alpha=0.8, label='自感知层位'),
]
ax.legend(handles=legend_items, loc='lower right', fontsize=LEGEND, framealpha=0.9)

plt.tight_layout(pad=2.5)
fig.savefig(os.path.join(out, '图4-1_自感知沥青路面智能监测系统概念图.png'), dpi=200, bbox_inches='tight',
            facecolor='white')
plt.close()
print('Fig 4-1 done')

print('\n=== Generated: 1-1, 2-2, 3-1, 3-3, 4-1 ===')
print('  Removed: 1-2, 2-1, 3-2')
