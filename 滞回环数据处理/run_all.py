"""
一键处理：同时生成 _stress_range.dat 和 _energy_dissipation.dat

用法:
  python run_all.py <文件或目录路径> [--diameter 直径mm]

示例:
  python run_all.py e:/数据文件夹
  python run_all.py e:/数据文件夹/xxx.dat
  python run_all.py e:/数据文件夹 --diameter 8    ← 直径8mm试件
"""

import os
import glob
import sys
import math


def calc_hysteresis_area(points):
    """Shoelace 公式计算应力-应变滞回环面积 (MPa = mJ/mm^3)"""
    n = len(points)
    if n < 3:
        return 0.0
    area = 0.0
    for i in range(n):
        s1, e1 = points[i]
        s2, e2 = points[(i + 1) % n]
        area += (s1 + s2) * (e2 - e1)
    return abs(area) / 2.0


def process_file(filepath, diameter_mm):
    """解析 MTS .dat 文件，输出应力和滞回环面积"""
    area_mm2 = math.pi * (diameter_mm / 2) ** 2

    with open(filepath, 'rb') as f:
        raw = f.read()

    text = raw.decode('latin-1')
    lines = text.split('\r\n')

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
            f_val = float(parts[0])       # 力 (N)
            strain = float(parts[1])       # 应变 (mm/mm)
        except ValueError:
            continue
        if c == 0:
            continue
        stress = f_val / area_mm2          # 应力 (MPa)
        if c not in segments:
            segments[c] = {'max_f': f_val, 'min_f': f_val, 'points': [(stress, strain)]}
        else:
            s = segments[c]
            if f_val > s['max_f']: s['max_f'] = f_val
            if f_val < s['min_f']: s['min_f'] = f_val
            s['points'].append((stress, strain))

    sorted_counts = sorted(segments.keys())

    cycles_p = []  # (cycle_num, max_stress, min_stress)
    cycles_h = []  # (cycle_num, hysteresis_area_MPa)


    if 1 in segments and 2 in segments and 3 in segments:
        segs123 = [segments[k] for k in [1, 2, 3]]
        max_f = max(s['max_f'] for s in segs123)
        min_f = min(s['min_f'] for s in segs123)
        cycles_p.append((1, max_f / area_mm2, min_f / area_mm2))
        # Cycle 1 真正的滞回环是 seg 2+3（seg 1 是首次加载，不是闭合滞回环）
        pts_h = []
        for k in [2, 3]:
            pts_h.extend(segments[k]['points'])
        cycles_h.append((1, calc_hysteresis_area(pts_h)))

    remaining = [c for c in sorted_counts if c >= 4]
    i, cn = 0, 2
    while i < len(remaining):
        if i + 1 < len(remaining) and remaining[i] + 1 == remaining[i + 1] and remaining[i] % 2 == 0:
            segs = [segments[remaining[i]], segments[remaining[i + 1]]]
            pts = []
            for s in segs:
                pts.extend(s['points'])
            max_f = max(s['max_f'] for s in segs)
            min_f = min(s['min_f'] for s in segs)
            cycles_p.append((cn, max_f / area_mm2, min_f / area_mm2))
            cycles_h.append((cn, calc_hysteresis_area(pts)))
            i += 2
        else:
            s = segments[remaining[i]]
            cycles_p.append((cn, s['max_f'] / area_mm2, s['min_f'] / area_mm2))
            cycles_h.append((cn, 0.0))
            i += 1
        cn += 1

    base, _ = os.path.splitext(filepath)
    dia_str = f'd{int(diameter_mm)}' if diameter_mm == int(diameter_mm) else f'd{diameter_mm}'

    # 输出 _stress_range.dat（最大最小应力）
    out1 = ['Cycle\tMax_Stress_MPa\tMin_Stress_MPa']
    for cn, mx, mn in cycles_p:
        out1.append(f'{cn}\t{mx:.4f}\t{mn:.4f}')
    with open(f'{base}_stress_range_{dia_str}.dat', 'w', encoding='utf-8') as f:
        f.write('\r\n'.join(out1))

    # 输出 _energy_dissipation.dat（滞回环耗散能，应力-应变空间 → MPa）
    out2 = ['Cycle\tEnergy_Dissipation_MPa']
    for cn, area in cycles_h:
        out2.append(f'{cn}\t{area:.4f}')
    with open(f'{base}_energy_dissipation_{dia_str}.dat', 'w', encoding='utf-8') as f:
        f.write('\r\n'.join(out2))

    return len(cycles_p), dia_str


def main():
    # 解析参数
    diameter = 6.0  # 默认直径 6mm
    args = sys.argv[1:]
    if not args:
        print('用法: python run_all.py <文件或目录路径> [--diameter 直径mm]')
        print('示例:')
        print('  python run_all.py e:/数据文件夹')
        print('  python run_all.py e:/数据文件夹/xxx.dat')
        print('  python run_all.py e:/数据文件夹 --diameter 8')
        return

    path = args[0]
    if '--diameter' in args:
        idx = args.index('--diameter')
        if idx + 1 < len(args):
            diameter = float(args[idx + 1])

    if os.path.isfile(path):
        files = [path]
    elif os.path.isdir(path):
        files = [f for f in glob.glob(os.path.join(path, '**', '*.dat'), recursive=True)
                 if not f.endswith('_processed.dat') and not f.endswith('_hysteresis.dat')
                 and '_stress_range_' not in f and '_energy_dissipation_' not in f
                 and '_processed_' not in f and '_hysteresis_' not in f]
    else:
        print(f'路径不存在: {path}')
        return

    if not files:
        print('未找到 .dat 文件')
        return

    area = math.pi * (diameter / 2) ** 2
    print(f'直径: {diameter}mm, 截面积: {area:.3f} mm^2')
    print(f'力 -> 应力换算系数: 1N = {1/area:.6f}MPa')
    print(f'找到 {len(files)} 个文件\n')

    for fp in sorted(files):
        try:
            n, dia_str = process_file(fp, diameter)
            print(f'  [完成] {os.path.basename(fp)} -> {n} cycles (d={dia_str}mm)')
        except Exception as e:
            print(f'  [失败] {os.path.basename(fp)}: {e}')

    print('\n全部完成！')


if __name__ == '__main__':
    main()
