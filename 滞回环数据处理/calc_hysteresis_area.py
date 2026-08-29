"""
计算每个完整滞回循环的滞回环面积（应力-应变空间）
输出: *_hysteresis.dat (Cycle, Hysteresis_Area_MPa)
面积单位: MPa = N·mm/mm^3 = mJ/mm^3（应力×应变）
"""

import os
import glob
import sys
import math


def calc_hysteresis_area(points):
    """Shoelace 公式计算闭合曲线面积, points: [(stress, strain), ...]"""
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
            count_val = int(float(parts[7]))
            force = float(parts[0])         # 力 (N)
            strain = float(parts[1])         # 应变 (mm/mm)
        except ValueError:
            continue
        if count_val == 0:
            continue
        stress = force / area_mm2            # 应力 (MPa)
        if count_val not in segments:
            segments[count_val] = {'points': [(stress, strain)]}
        else:
            segments[count_val]['points'].append((stress, strain))

    sorted_counts = sorted(segments.keys())

    # Cycle 1: seg 2+3（seg 1 是首次加载，不是闭合滞回环）
    cycles = []  # [(cycle_num, area)]
    if 1 in segments and 2 in segments and 3 in segments:
        pts = []
        for k in [2, 3]:
            pts.extend(segments[k]['points'])
        cycles.append((1, calc_hysteresis_area(pts)))

    # Cycle 2+: seg (4,5), (6,7), ...
    remaining = [c for c in sorted_counts if c >= 4]
    i, cycle_num = 0, 2
    while i < len(remaining):
        if i + 1 < len(remaining) and remaining[i] + 1 == remaining[i + 1] and remaining[i] % 2 == 0:
            pts = []
            for k in [remaining[i], remaining[i + 1]]:
                pts.extend(segments[k]['points'])
            cycles.append((cycle_num, calc_hysteresis_area(pts)))
            i += 2
        else:
            # 不完整循环（破坏段），面积=0
            cycles.append((cycle_num, 0.0))
            i += 1
        cycle_num += 1

    out = ['Cycle\tEnergy_Dissipation_MPa']
    for c, area in cycles:
        out.append(f'{c}\t{area:.6f}')
    return '\r\n'.join(out)


def main():
    diameter = 6.0  # 默认 6mm
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    if '--diameter' in sys.argv:
        idx = sys.argv.index('--diameter')
        if idx + 1 < len(sys.argv):
            diameter = float(sys.argv[idx + 1])

    if not args:
        print('用法: python calc_hysteresis_area.py <文件或目录路径> [--diameter 直径mm]')
        print('示例: python calc_hysteresis_area.py e:/数据文件夹/xxx.dat')
        print('      python calc_hysteresis_area.py e:/数据文件夹')
        print('      python calc_hysteresis_area.py e:/数据文件夹 --diameter 8')
        return

    path = args[0]
    if os.path.isfile(path):
        dat_files = [path]
    elif os.path.isdir(path):
        dat_files = [f for f in glob.glob(os.path.join(path, '**', '*.dat'), recursive=True)
                     if not f.endswith('_processed.dat') and not f.endswith('_hysteresis.dat')
                     and '_stress_range_' not in f and '_energy_dissipation_' not in f
                     and '_processed_' not in f and '_hysteresis_' not in f]
    else:
        print(f'路径不存在: {path}')
        return

    if not dat_files:
        print('未找到 .dat 文件')
        return

    area = math.pi * (diameter / 2) ** 2
    print(f'直径: {diameter}mm, 截面积: {area:.3f} mm^2')
    print(f'找到 {len(dat_files)} 个文件\n')
    for fp in sorted(dat_files):
        try:
            content = process_file(fp, diameter)
        except Exception as e:
            print(f'  [失败] {os.path.basename(fp)}: {e}')
            continue
        dia_str = f'd{int(diameter)}' if diameter == int(diameter) else f'd{diameter}'
        out_path = os.path.join(os.path.dirname(fp), os.path.basename(fp).replace('.dat', f'_energy_dissipation_{dia_str}.dat'))
        with open(out_path, 'w', encoding='utf-8') as f:
            f.write(content)
        n = len([l for l in content.split('\r\n') if l.strip()]) - 1
        print(f'  [完成] {os.path.basename(fp)} -> {n} cycles')

    print('\n全部完成！')


if __name__ == '__main__':
    main()
