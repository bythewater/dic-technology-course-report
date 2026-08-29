"""
验证滞回环面积：提取指定循环的应力-应变数据，供 Origin 手动积分
用法: python verify_area.py <原始.dat文件路径> <循环号> [--diameter 直径mm]

示例: python verify_area.py e:/xxx/0.7%-no1.dat 2 --diameter 6
      导出 Cycle 2 的 (应变, 应力) 数据，Origin 中绘图后手动算面积
"""

import os
import sys
import math


def get_cycle_data(filepath, cycle_num, diameter_mm):
    """提取指定循环的 (stress, strain) 数据点"""
    area_mm2 = math.pi * (diameter_mm / 2) ** 2

    with open(filepath, 'rb') as f:
        raw = f.read()

    text = raw.decode('latin-1')
    lines = text.split('\r\n')

    # 按 seg 分组
    segments = {}
    for line in lines:
        if not line.strip():
            continue
        if (line.startswith('Data Acquisition') or line.startswith('Axial Force')
                or line.startswith('N\t') or line.startswith('MTS793')):
            continue
        parts = line.split('\t')
        if len(parts) < 8:
            continue
        try:
            c = int(float(parts[7]))
            f_val = float(parts[0])
            strain = float(parts[1])
        except ValueError:
            continue
        if c == 0:
            continue
        stress = f_val / area_mm2
        if c not in segments:
            segments[c] = []
        segments[c].append((stress, strain))

    sorted_counts = sorted(segments.keys())
    pts = []

    if cycle_num == 1:
        if 2 in segments and 3 in segments:
            for k in [2, 3]:
                pts.extend(segments[k])
    else:
        # Cycle N: seg (2N, 2N+1)
        a = 2 * cycle_num
        b = 2 * cycle_num + 1
        if a in segments:
            pts.extend(segments[a])
        if b in segments:
            pts.extend(segments[b])

    if not pts:
        print(f'未找到 Cycle {cycle_num} 的数据')
        return None

    return pts


def main():
    diameter = 6.0
    if len(sys.argv) < 3:
        print('用法: python verify_area.py <原始.dat路径> <循环号> [--diameter 直径mm]')
        print('示例: python verify_area.py e:/xxx/0.7%-no1.dat 2 --diameter 6')
        return

    filepath = sys.argv[1]
    cycle_num = int(sys.argv[2])
    if '--diameter' in sys.argv:
        idx = sys.argv.index('--diameter')
        if idx + 1 < len(sys.argv):
            diameter = float(sys.argv[idx + 1])

    if not os.path.exists(filepath):
        print(f'文件不存在: {filepath}')
        return

    pts = get_cycle_data(filepath, cycle_num, diameter)
    if not pts:
        return

    print(f'Cycle {cycle_num}: {len(pts)} 个数据点')
    print(f'直径: {diameter}mm')

    # 写为文本文件
    base = os.path.splitext(filepath)[0]
    dia_str = f'd{int(diameter)}' if diameter == int(diameter) else f'd{diameter}'
    out_path = f'{base}_cycle{cycle_num}_raw_{dia_str}.txt'
    with open(out_path, 'w', encoding='utf-8') as f:
        f.write('Strain\tStress_MPa\n')
        for stress, strain in pts:
            f.write(f'{strain:.6f}\t{stress:.6f}\n')

    print(f'已导出: {out_path}')
    print()
    print('=== Origin 中验证面积的方法 ===')
    print('1. 文件 → 导入 → 单个ASCII → 选上面导出的文件')
    print('2. 选中 A(应变), B(应力) 两列 → 绘图 → 折线图')
    print('3. 菜单: 分析 → 数学 → 积分 → 打开对话框')
    print('4. 区域类型 = 闭合曲线')
    print('5. 确定 → Origin 显示面积 (MPa)')
    print('6. 将结果与程序计算的面积对比')


if __name__ == '__main__':
    main()
