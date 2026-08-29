# 滞回环数据处理工具 (Hysteresis Loop Data Processor)

处理 MTS793 拉压疲劳试验机输出的 .dat 文件，提取每个加载循环的：

- **最大/最小应力** (Max/Min Stress, MPa)
- **滞回环耗散能** (Hysteresis Energy Dissipation, MPa)

## 数据格式

MTS793 输出的 .dat 文件为 tab 分隔的 8 列数据：

| 列 | 含义 | 单位 |
|:---:|------|:---:|
| 1 | Axial Force (力) | N |
| 2 | Axial Strain (应变) | mm/mm |
| 3 | Axial Displacement (位移) | mm |
| 4 | Torsional Rotation | deg |
| 5 | Torsional Torque | N·mm |
| 6 | Torsional Strain | deg |
| 7 | Time | Sec |
| 8 | Axial Count (段号) | segments |

## 周期分组规则

| 循环 | 段号组合 |
|:----:|:--------:|
| Cycle 1 | seg 1+2+3（seg 1 首次加载，面积只算 seg 2+3） |
| Cycle 2 | seg 4+5 |
| Cycle 3 | seg 6+7 |
| ... | ... |
| Cycle N | seg (2N) + (2N+1) |

最后无法配对的单独段 = 试件断裂，面积记为 0。

## 使用方法

### 方式一：命令行（推荐）

```bash
# 处理单个文件
python run_all.py e:/数据文件夹/xxx.dat --diameter 6

# 批量处理整个文件夹
python run_all.py e:/数据文件夹 --diameter 6

# 不同直径试件
python run_all.py e:/数据文件夹 --diameter 8
```

### 方式二：图形界面

双击 `启动工具.bat` 或运行：
```bash
python hysteresis_gui.py
```

## 输出文件

与原始 .dat 文件同目录生成两个文件：

| 文件名 | 内容 |
|--------|------|
| `xxx_stress_range_d6.dat` | 循环号、最大应力(MPa)、最小应力(MPa) |
| `xxx_energy_dissipation_d6.dat` | 循环号、耗散能(MPa) |

### 示例输出

**stress_range_d6.dat:**
```
Cycle	Max_Stress_MPa	Min_Stress_MPa
1	1184.4941	-1188.5999
2	1160.7420	-1178.0660
```

**energy_dissipation_d6.dat:**
```
Cycle	Energy_Dissipation_MPa
1	3.3501
2	3.2992
```

## 耗散能计算

使用 Shoelace 公式在 **应力-应变空间** 计算闭合环面积：

$$\text{Area} = \frac{1}{2} \left| \sum_{i=1}^{n} (\sigma_i + \sigma_{i+1})(\varepsilon_{i+1} - \varepsilon_i) \right|$$

单位 MPa（= N·mm/mm³ = mJ/mm³，即能量密度）。

## 文件说明

| 文件 | 说明 |
|------|------|
| `run_all.py` | 一键处理（推荐入口） |
| `hysteresis_gui.py` | Tkinter 图形界面 |
| `calc_hysteresis_area.py` | 耗散能专用计算 |
| `verify_area.py` | 导出 raw 数据供 Origin 手动积分验证 |
| `启动工具.bat` | 双击启动 GUI |

## 依赖

- Python 3.6+
- 标准库（os, glob, sys, math, tkinter）
