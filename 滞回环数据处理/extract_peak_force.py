"""
提取每个完整滞回循环的最大力/最小力
输出: *_processed.dat (Cycle, Max_Force_N, Min_Force_N)
"""

import os
import glob
import sys


def process_file(filepath):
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
            force = float(parts[0])
        except ValueError:
            continue
        if count_val == 0:
            continue
        if count_val not in segments:
            segments[count_val] = {'max_f': force, 'min_f': force}
        else:
            segments[count_val]['max_f'] = max(segments[count_val]['max_f'], force)
            segments[count_val]['min_f'] = min(segments[count_val]['min_f'], force)

    sorted_counts = sorted(segments.keys())

    # Cycle 1: seg 1+2+3
    cycles = []
    if 1 in segments and 2 in segments and 3 in segments:
        c1 = [segments[k] for k in [1, 2, 3]]
        cycles.append((1, max(s['max_f'] for s in c1), min(s['min_f'] for s in c1)))

    # Cycle 2+: seg (4,5), (6,7), ...
    remaining = [c for c in sorted_counts if c >= 4]
    i, cycle_num = 0, 2
    while i < len(remaining):
        if i + 1 < len(remaining) and remaining[i] + 1 == remaining[i + 1] and remaining[i] % 2 == 0:
            segs = [segments[remaining[i]], segments[remaining[i + 1]]]
            cycles.append((cycle_num, max(s['max_f'] for s in segs), min(s['min_f'] for s in segs)))
            i += 2
        else:
            cycles.append((cycle_num, segments[remaining[i]]['max_f'], segments[remaining[i]]['min_f']))
            i += 1
        cycle_num += 1

    out = ['Cycle\tMax_Force_N\tMin_Force_N']
    for c, mx, mn in cycles:
        out.append(f'{c}\t{mx:.6f}\t{mn:.6f}')
    return '\r\n'.join(out)


def main():
    if len(sys.argv) < 2:
        print('用法: python extract_peak_force.py <文件或目录路径>')
        print('示例: python extract_peak_force.py e:/直径6拉压疲劳/nocharge/0.7%-no1.dat')
        print('      python extract_peak_force.py e:/直径6拉压疲劳/nocharge')
        return

    path = sys.argv[1]
    if os.path.isfile(path):
        dat_files = [path]
    elif os.path.isdir(path):
        dat_files = [f for f in glob.glob(os.path.join(path, '**', '*.dat'), recursive=True)
                     if not f.endswith('_processed.dat') and not f.endswith('_hysteresis.dat')]
    else:
        print(f'路径不存在: {path}')
        return

    if not dat_files:
        print('未找到 .dat 文件')
        return

    print(f'找到 {len(dat_files)} 个文件\n')
    for fp in sorted(dat_files):
        try:
            content = process_file(fp)
        except Exception as e:
            print(f'  [失败] {os.path.basename(fp)}: {e}')
            continue
        out_path = os.path.join(os.path.dirname(fp), os.path.basename(fp).replace('.dat', '_processed.dat'))
        with open(out_path, 'w', encoding='utf-8') as f:
            f.write(content)
        n = len([l for l in content.split('\r\n') if l.strip()]) - 1
        print(f'  [完成] {os.path.basename(fp)} -> {n} cycles')

    print('\n全部完成！')


if __name__ == '__main__':
    main()
