"""
滞回环数据处理工具 - 图形界面版
双击运行，设置直径，选文件/文件夹，一键处理输出应力(MPa)
"""

import os
import glob
import math
import tkinter as tk
from tkinter import filedialog, messagebox
import threading


# ===== 核心计算 =====

def calc_hysteresis_area(points):
    n = len(points)
    if n < 3:
        return 0.0
    area = 0.0
    for i in range(n):
        s1, e1 = points[i]
        s2, e2 = points[(i + 1) % n]
        area += (s1 + s2) * (e2 - e1)
    return abs(area) / 2.0


def process_single_file(filepath, diameter_mm):
    """处理一个文件，生成 _processed_d?.dat 和 _hysteresis_d?.dat"""
    area_mm2 = math.pi * (diameter_mm / 2) ** 2
    dia_str = f'd{int(diameter_mm)}' if diameter_mm == int(diameter_mm) else f'd{diameter_mm}'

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
    cycles_h = []  # (cycle_num, area_MPa)

    if 1 in segments and 2 in segments and 3 in segments:
        segs123 = [segments[k] for k in [1, 2, 3]]
        max_f = max(s['max_f'] for s in segs123)
        min_f = min(s['min_f'] for s in segs123)
        cycles_p.append((1, max_f / area_mm2, min_f / area_mm2))
        # Cycle 1 真正的滞回环是 seg 2+3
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

    base = os.path.splitext(filepath)[0]

    out1 = ['Cycle\tMax_Stress_MPa\tMin_Stress_MPa']
    for cn, mx, mn in cycles_p:
        out1.append(f'{cn}\t{mx:.4f}\t{mn:.4f}')
    with open(f'{base}_stress_range_{dia_str}.dat', 'w', encoding='utf-8') as f:
        f.write('\r\n'.join(out1))

    out2 = ['Cycle\tEnergy_Dissipation_MPa']
    for cn, area in cycles_h:
        out2.append(f'{cn}\t{area:.4f}')
    with open(f'{base}_energy_dissipation_{dia_str}.dat', 'w', encoding='utf-8') as f:
        f.write('\r\n'.join(out2))

    return len(cycles_p), dia_str


# ===== GUI =====

class App:
    def __init__(self):
        self.win = tk.Tk()
        self.win.title('滞回环数据处理工具')
        self.win.geometry('600x450')
        self.win.resizable(False, False)

        # 直径输入
        tk.Label(self.win, text='试件直径 (mm):', anchor='w').pack(fill='x', padx=15, pady=(15, 2))
        dia_frame = tk.Frame(self.win)
        dia_frame.pack(fill='x', padx=15)
        self.dia_var = tk.StringVar(value='6')
        tk.Spinbox(dia_frame, from_=1, to=50, increment=0.5,
                   textvariable=self.dia_var, width=8, font=('', 11)).pack(side='left')
        tk.Label(dia_frame, text='mm').pack(side='left', padx=5)

        # 路径选择
        tk.Label(self.win, text='选择要处理的文件或文件夹:', anchor='w').pack(fill='x', padx=15, pady=(10, 2))
        path_frame = tk.Frame(self.win)
        path_frame.pack(fill='x', padx=15)

        self.path_var = tk.StringVar()
        entry = tk.Entry(path_frame, textvariable=self.path_var)
        entry.pack(side='left', fill='x', expand=True, ipady=2)

        tk.Button(path_frame, text='选文件', command=self.choose_file, width=8).pack(side='left', padx=(5, 0))
        tk.Button(path_frame, text='选文件夹', command=self.choose_dir, width=8).pack(side='left', padx=(5, 0))

        # 处理按钮
        self.run_btn = tk.Button(self.win, text='开始处理', command=self.run, bg='#4CAF50', fg='white',
                                  font=('', 12, 'bold'), height=1)
        self.run_btn.pack(pady=(10, 5), ipadx=20)

        # 输出区域
        tk.Label(self.win, text='处理结果:', anchor='w').pack(fill='x', padx=15, pady=(5, 2))
        text_frame = tk.Frame(self.win)
        text_frame.pack(fill='both', expand=True, padx=15, pady=(0, 15))

        scrollbar = tk.Scrollbar(text_frame)
        scrollbar.pack(side='right', fill='y')

        self.log = tk.Text(text_frame, height=14, wrap='word', state='disabled',
                            yscrollcommand=scrollbar.set)
        self.log.pack(fill='both', expand=True)
        scrollbar.config(command=self.log.yview)

    def log_msg(self, msg):
        self.log.config(state='normal')
        self.log.insert('end', msg + '\n')
        self.log.see('end')
        self.log.config(state='disabled')
        self.win.update()

    def choose_file(self):
        path = filedialog.askopenfilename(filetypes=[('DAT files', '*.dat'), ('All files', '*.*')])
        if path:
            self.path_var.set(path)

    def choose_dir(self):
        path = filedialog.askdirectory()
        if path:
            self.path_var.set(path)

    def run(self):
        path = self.path_var.get().strip()
        if not path:
            messagebox.showwarning('提示', '请先选择文件或文件夹')
            return
        if not os.path.exists(path):
            messagebox.showerror('错误', '路径不存在')
            return

        try:
            diameter = float(self.dia_var.get())
            if diameter <= 0:
                raise ValueError
        except ValueError:
            messagebox.showerror('错误', '请输入有效的直径')
            return

        area = math.pi * (diameter / 2) ** 2
        self.run_btn.config(state='disabled', text='处理中...')
        self.log.config(state='normal')
        self.log.delete('1.0', 'end')
        self.log.config(state='disabled')

        self.log_msg(f'直径: {diameter}mm, 截面积: {area:.3f} mm^2')
        self.log_msg(f'换算: 1N = {1/area:.6f} MPa\n')

        t = threading.Thread(target=self.process, args=(path, diameter))
        t.start()

    def process(self, path, diameter):
        try:
            if os.path.isfile(path):
                files = [path]
            else:
                files = [f for f in glob.glob(os.path.join(path, '**', '*.dat'), recursive=True)
                         if not f.endswith('_processed.dat') and not f.endswith('_hysteresis.dat')
                         and '_stress_range_' not in f and '_energy_dissipation_' not in f
                         and '_processed_' not in f and '_hysteresis_' not in f]

            if not files:
                self.log_msg('未找到 .dat 文件')
                self.finish()
                return

            self.log_msg(f'找到 {len(files)} 个文件，开始处理...\n')
            ok = fail = 0
            for fp in sorted(files):
                try:
                    n, dia_str = process_single_file(fp, diameter)
                    self.log_msg(f'  [完成] {os.path.basename(fp)} -> {n} cycles (d={diameter}mm)')
                    ok += 1
                except Exception as e:
                    self.log_msg(f'  [失败] {os.path.basename(fp)}: {e}')
                    fail += 1

            self.log_msg(f'\n全部完成！成功 {ok} 个，失败 {fail} 个')
        except Exception as e:
            self.log_msg(f'错误: {e}')
        finally:
            self.finish()

    def finish(self):
        self.run_btn.config(state='normal', text='开始处理')


if __name__ == '__main__':
    App().win.mainloop()
