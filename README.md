<div align="center">

# 3D-Printed Cycloidal Drive V2

**225:1 3D 打印双摆线机器人关节执行器（伯克利关节优化 V2）**  
两级双摆线共轭传动 · 12 件可直接切片 STL · ESP32 SimpleFOC 位置/速度/电流三环闭环 · Python BLE 多关节上位机

[![License: Apache 2.0](https://img.shields.io/badge/License-Apache%202.0-f59f00.svg)](./LICENSE)
[![Ratio](https://img.shields.io/badge/Gear%20Ratio-225%3A1%20Double--Cycloidal-2563eb.svg)](#核心特性与-v1--v2-升级对比)
[![Control](https://img.shields.io/badge/Control-ESP32%20SimpleFOC%20%2B%20BLE%20Python-0f766e.svg)](./程序/README.md)
[![Ecosystem](https://img.shields.io/badge/MOOC2.AI-张工的车库-7c3aed.svg)](https://mooc2.ai)

**简体中文** | [English](./README_EN.md)

</div>

---

<p align="center">
  <img src="./pictures/摆线减速器.jpg" alt="225:1 双摆线关节减速器 V2 实物外观" width="640"/>
</p>

## 项目简介

**3D-Printed-Cycloidal-Drive-V2** 是由 **墨刻具身工场 · 张工的车库 · [MOOC2.AI](https://mooc2.ai)** 开源的第二代 3D 打印机器人关节执行器（基于 **[Apache-2.0](./LICENSE)** 协议开源）。

在初代行星+摆线方案（[`3D-Printed-Cycloidal-Drive-V1`](https://github.com/zhangdong-cheku/3D-Printed-Cycloidal-Drive-V1)）基础上，V2 全面升级为 **两级双摆线共轭减速结构（总减速比 225:1）**，配套 **5010-360KV 无刷电机 + 2-FOC（ESP32）电流环单板 + AS5600 磁编码器**，并提供完整 **SimpleFOC 三环闭环固件** 与支持最多 20 关节无线组网的 **Python Bleak BLE 上位机**，同时作为 [`6-DOF_Articulated_Robot_ArmV1`](https://github.com/zhangdong-cheku/6-DOF_Articulated_Robot_ArmV1) 的核心动力关节模组。

<p align="center">
  <img src="./pictures/7.gif" alt="双摆线关节减速器 V2 动态测试演示" width="640"/>
</p>

---

<!-- AISCAD_SECTION_START -->
## ⚡ AISCAD 参数化 CAD (`.scadz`) 与物理运动仿真 (v1.3.0)

> **专用打开与物理仿真软件**：本仓库所有参数化 CAD 资产及整机多体运动机构均已提供原生 **`.scadz`** 工程包，需使用 **[AISCAD (v0.2.1+)](https://github.com/zhangdong-cheku/AISCAD)** 打开、调参拆解并运行刚体物理仿真（已通过 Manifold 几何编译与 `Rapier3D` `12` 刚体节点动态仿真测试）。

<p align="center">
  <img src="./aiscad/cycloidal_drive_v2_aiscad_sim.gif" alt="3D-Printed-Cycloidal-Drive-V2 AISCAD 物理运动仿真动画" width="680"/>
</p>

| `.scadz` 资产路径 | 类型 | 打开与测试说明 |
|---|---|---|
| **[`aiscad/Cycloidal_Drive_V2_AISCAD_Sim.scadz`](./aiscad/Cycloidal_Drive_V2_AISCAD_Sim.scadz)** | **⚡ 多部件物理运动仿真总装包** (`assembly` + `sim.rigid`) | 用 **[AISCAD](https://github.com/zhangdong-cheku/AISCAD)** 打开后点击右侧 **「▶ 启动物理仿真」** 即可复现上方 GIF 运动（详细说明见 [`aiscad/README.md`](./aiscad/README.md)） |
| [`aiscad/double_cycloidal_tuner_v2.scadz`](./aiscad/double_cycloidal_tuner_v2.scadz) | 参数化零件/套件 `.scadz`（内置 `preview.stl`） | AISCAD 打开调参并一键导出 STL 3D 打印 |
| [`cad_parametric/double_cycloidal_tuner_v2.scadz`](./cad_parametric/double_cycloidal_tuner_v2.scadz) | 参数化零件/套件 `.scadz`（内置 `preview.stl`） | AISCAD 打开调参并一键导出 STL 3D 打印 |

### v1.3.0 工程升级要点
- **关键协议修复（P0）**：将 [`程序/ble_protocol.py`](./程序/ble_protocol.py) 修正为与固件 `Ble_Handler.cpp` 完全一致的 **大端序 `>h` + `0xAA 0x55` 帧头 + 电流环 `1000.0` 缩放系数 + 切片包 `0x02`**，并重构 `ble_client.py` 复用统一 `load_targets_config()`。
- 按 `STL/0.26.摆线轮.STL` 实测尺寸（`Ø55.1 × 4.00 mm`）回填双摆线参数化模型并导出 [`cad_parametric/stl/double_cycloidal_tuner_v2.stl`](./cad_parametric/stl/double_cycloidal_tuner_v2.stl)。
- 统一驱动板文档表述为 **ESP32 2-FOC**，并新增固定十六进制字节向量 `pytest` 与 ESP32 固件编译 CI。

---
<!-- AISCAD_SECTION_END -->

## 核心特性与 V1 → V2 升级对比

| 维度 | V1 (`3D-Printed-Cycloidal-Drive-V1`) | V2（本项目） |
|---|---|---|
| **传动构型** | 一级行星 + 二级摆线 | **两级双摆线共轭传动（多齿同时啮合，误差均化）** |
| **总减速比** | `70.115 : 1` | **`225 : 1`**（`#define GEAR_RATIO 225.0f`） |
| **3D 打印交付** | `.SLDPRT` 零件 | **12 件可直接切片打印的完整 `.STL` 文件** |
| **电控闭环** | Mega2560 + 双向电调位置环 | **ESP32 2-FOC 单板 + AS5600 位置-速度-电流三环 FOC** |
| **多机联控** | 串口单机 | **BLE 无线多关节组网（支持 5 轴机械臂联控 & CSV 轨迹自动下发）** |

---

## 目录结构

```text
3D-Printed-Cycloidal-Drive-V2/
├── STL/                               # 12 件可直接切片打印的 3D 模型（均已通过网格完整性校验）
│   ├── 0.21.二级壳外圈.STL            # ×1  二级外壳外圈
│   ├── 0.22.二级壳中针轮.STL          # ×1  二级中针轮壳
│   ├── 0.23.二级输出轴外.STL          # ×1  二级输出轴外盖
│   ├── 0.24.轴承隔圈，需要两组12个.STL # ×12 销轴轴承隔圈（两组共 12 个）
│   ├── 0.25.二级内圈.STL              # ×1  二级内圈
│   ├── 0.25.偏心轴。需要两个.STL      # ×2  一/二级偏心轴
│   ├── 0.26.摆线轮，需要4片.STL       # ×4  双级双片错相摆线轮（共 4 片）
│   ├── 0.27.一级输出轴接二级..STL     # ×1  级间联接输出轴
│   ├── 0.28.一级针轮壳.STL            # ×1  一级针齿壳
│   ├── 0.29.一级输出轴内.STL          # ×1  一级输出轴内板
│   ├── 0.211电机轴.STL                # ×1  5010 电机转接轴
│   └── 0.212二级电机支架.STL          # ×1  电机固定支架
├── 程序/
│   ├── Pos_Current_Velocity.ino       # ESP32 SimpleFOC 位置-速度-电流三环主程序
│   ├── FOC.h / FOC_*.cpp              # FOC 核心与三环 PID 实现（GEAR_RATIO = 225.0f）
│   ├── Ble_Handler.h / .cpp           # BLE 服务端与多机协议解析
│   ├── AS5600.* / InlineCurrent.* / pid.* / lowpass_filter.*
│   ├── ble_client.py                  # Python Bleak 多关节 BLE 交互上位机（模式 0~6）
│   ├── ble_input_output.py            # BLE 数据收发测试工具
│   ├── targets.csv / targets.xlsx     # 批量多关节目标轨迹表
│   ├── requirements.txt               # Python 依赖（bleak）
│   └── README.md                      # 固件烧录与上位机详细操作指南
├── BOM.xlsx                           # 含采购参考链接的完整物料清单
├── 程序使用指南.docx                   # 带操作截图的原版 Word 使用手册
├── pictures/                          # 实物外观图与运行演示 GIF
├── QQ群/                              # 开源社区交流群二维码
├── CHANGELOG.md
├── CONTRIBUTING.md
└── LICENSE                            # Apache-2.0 开源许可证
```

---

## 硬件物料清单（BOM 摘要）

> 完整含采购参考链接表格见 [`BOM.xlsx`](./BOM.xlsx)。

| 类别 | 名称 | 规格型号 | 单关节用量 | 备注 |
|---|---|---|---:|---|
| 动力电控 | 5010 无刷电机 | 360KV | 1 | 建议选用标准 5010-360KV |
| 动力电控 | FOC 主控板 | 2-FOC 单板（ESP32，集成驱动与相电流采样） | 1 | 12–24V 供电（默认 15.6V） |
| 位置传感 | 磁编码器 | AS5600（配径向磁铁） | 1 | 闭环反馈核心 |
| 精密轴承 | 大口径薄壁轴承 | `6809ZZ`（内 45 × 外 58 × 厚 7 mm） | 3 | 原表笔误写作 60809-zz，实为 6809ZZ |
| 精密轴承 | 薄壁深沟球轴承 | `6701`（内 12 × 外 18 × 厚 4 mm） | 4 | 4 片摆线轮偏心支撑 |
| 精密轴承 | 微型深沟球轴承 | `MR106`（内 6 × 外 10 × 厚 3 mm） | 20 | 输出销轴滚动支撑 |
| 紧固件 | 内六角螺钉 | M3×50（×4）、M3×25（×6）、M3×16（×4） | 14 | 配合 M3 螺母 ×8、M3×4×5 热熔螺母若干 |
| 紧固件 | 六角通孔铜柱 | M4×12 | 2 | 级间定距支撑 |
| 润滑脂 | 虎头润滑脂 | `0#` 低黏度润滑脂 | 适量 | 装配时涂抹齿面降低磨损与异响 |

---

## 快速开始

详细烧录与上位机菜单说明请参阅 **[`程序/README.md`](./程序/README.md)**（图文版见 [`程序使用指南.docx`](./程序使用指南.docx)）：

1. **3D 打印**：切片打印 [`STL/`](./STL/) 下全部 12 个模型（特别注意标有数量的零件：`摆线轮 ×4`、`偏心轴 ×2`、`轴承隔圈 ×12`）。
2. **烧录 ESP32 固件**：
   - 使用 Arduino IDE（推荐 `1.8.19` + ESP32 Board `2.0.4` + SimpleFOC `2.2.1`）打开 [`程序/Pos_Current_Velocity.ino`](./程序/Pos_Current_Velocity.ino)。
   - 根据电机与多机拓扑核对 `Motor_PP = 7`、`setPowerSupplyVoltage(15.6)`、`GEAR_RATIO = 225.0f` 及各关节 `my_device_id`，编译上传。
3. **启动 Python BLE 上位机**：
   ```bash
   cd 程序
   pip install -r requirements.txt
   python ble_client.py
   ```
   支持单机控制（选项 `1`）、连续 5 关节联调（选项 `2`）、离线监测（选项 `3`）以及基于 `targets.csv` 的自动轨迹下发（选项 `5`/`6`）。

---

## 完整项目全套方案与工程文档

本项目已配备 **代码优化、参数化设计优化（兼容 AISCAD）、中英文系统规格说明书、全套复刻方案与自动化单元测试**：

| 交付模块 | 路径 | 说明 |
|---|---|---|
| **中文系统技术说明** | [`docs/SYSTEM_SPEC_ZH.md`](./docs/SYSTEM_SPEC_ZH.md) | 总体架构、机械/电气供电规范、通信协议帧格式与故障排查 |
| **English System Spec** | [`docs/SYSTEM_SPEC_EN.md`](./docs/SYSTEM_SPEC_EN.md) | Full English architecture, power budget, protocol & safety spec |
| **完整项目全套方案** | [`docs/FULL_SOLUTION_ZH.md`](./docs/FULL_SOLUTION_ZH.md) / [English](./docs/FULL_SOLUTION_EN.md) | 采购预算、打印工艺、分步装配、分级上电与整机验收清单 |
| **设计与代码优化报告** | [`docs/DESIGN_OPTIMIZATION.md`](./docs/DESIGN_OPTIMIZATION.md) | 公差补偿、DFM、散热配电与固件/软件优化详解 |
| **参数化 CAD 模型** | [`cad_parametric/double_cycloidal_tuner_v2.scad`](./cad_parametric/double_cycloidal_tuner_v2.scad) | 可在 [AISCAD](https://github.com/zhangdong-cheku/AISCAD) 中直接调参仿真与导出 STL |
| **机读物料清单** | [`bom/BOM.csv`](./bom/BOM.csv) | UTF-8 BOM 格式，Excel 直接打开无乱码 |
| **Python SDK 与单测** | [`程序/ble_protocol.py`](./程序/ble_protocol.py) · [`tests/test_ble_protocol.py`](./tests/test_ble_protocol.py) | 运行 `pytest -v tests/test_ble_protocol.py` 一键验收 |

---

## MOOC2.AI · 墨刻具身工场开源生态

| 类别 | 开源仓库 | 简介 |
|---|---|---|
| 参数化 CAD & 仿真 | [AISCAD](https://github.com/zhangdong-cheku/AISCAD) | 开源参数化 3D CAD、`.scadz` 多零件拆装、MuJoCo/Rapier 物理仿真、FEM 与离线 AI 建模工作台 |
| 机械臂与关节 | **[3D-Printed-Cycloidal-Drive-V2](https://github.com/zhangdong-cheku/3D-Printed-Cycloidal-Drive-V2)** | **本项目**：225:1 双摆线 3D 打印关节执行器（SimpleFOC + BLE 多机上位机） |
| 机械臂与关节 | [3D-Printed-Cycloidal-Drive-V1](https://github.com/zhangdong-cheku/3D-Printed-Cycloidal-Drive-V1) | 70.115:1 初代行星摆线复合减速机与 120 组实测数据集 |
| 机械臂与关节 | [6-DOF_Articulated_Robot_ArmV1](https://github.com/zhangdong-cheku/6-DOF_Articulated_Robot_ArmV1) | 基于本系列关节构建的六自由度关节式机械臂 |
| 机械臂与关节 | [MOOC2_ROBOT](https://github.com/zhangdong-cheku/MOOC2_ROBOT) | 木克兔桌面具身机械臂 |
| 末端执行器 | [Multi-Finger-Dexterous-Manipulator](https://github.com/zhangdong-cheku/Multi-Finger-Dexterous-Manipulator) | 10 舵机五指灵巧操作手 |
| 末端执行器 | [Rotary_Gripper_EE](https://github.com/zhangdong-cheku/Rotary_Gripper_EE) | 旋转手腕开合夹爪末端执行器 |
| 感知与遥操作 | [Embodied_Perception_Head](https://github.com/zhangdong-cheku/Embodied_Perception_Head) | 仿生多舵机具身感知头 |
| 感知与遥操作 | [Embodied_Learning_Operator](https://github.com/zhangdong-cheku/Embodied_Learning_Operator) | 4 路 AS5600 具身学习操控器 |
| 感知与遥操作 | [Hand-Vision-Perception-System](https://github.com/zhangdong-cheku/Hand-Vision-Perception-System) | 手部视觉姿态感知系统 |
| 感知与遥操作 | [Robotic-Arm-Teleoperation-System](https://github.com/zhangdong-cheku/Robotic-Arm-Teleoperation-System) | 机械臂远程遥操作系统 |
| 移动与整机平台 | [VLS-AGV](https://github.com/zhangdong-cheku/VLS-AGV) | 垂直滑台自主机器人小车 |
| 移动与整机平台 | [Dual-Arm_Wheeled_Robot](https://github.com/zhangdong-cheku/Dual-Arm_Wheeled_Robot) | 双臂轮式具身机器人整机路线图 |

---

## 致谢与社区

感谢项目组成员 **岳国文**、**田宇鑫** 在双摆线结构迭代与 BLE 控制测试中的贡献，感谢 **张冬老师** 在项目方案上的精准指导，也感谢项目组其他成员的通力协作。

<p align="center">
  <img src="./QQ群/QQ群.png" alt="开源社区交流 QQ 群二维码" width="320"/>
</p>

## 开源协议

本项目基于 **[Apache License 2.0](./LICENSE)** 开源。详情请参阅 [CONTRIBUTING.md](./CONTRIBUTING.md) 与 [CHANGELOG.md](./CHANGELOG.md)。
