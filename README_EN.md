<div align="center">

# 3D-Printed Cycloidal Drive V2

**225:1 3D-Printed Double-Cycloidal Robotic Joint Actuator (V2)**  
Dual-Stage Conjugate Cycloidal Reduction · 12 Verified Printable STLs · ESP32 SimpleFOC Triple-Loop Firmware · Python Multi-Joint BLE Host

[![License: Apache 2.0](https://img.shields.io/badge/License-Apache%202.0-f59f00.svg)](./LICENSE)
[![Ratio](https://img.shields.io/badge/Gear%20Ratio-225%3A1%20Double--Cycloidal-2563eb.svg)](#v1-vs-v2-upgrades)
[![Control](https://img.shields.io/badge/Control-ESP32%20SimpleFOC%20%2B%20BLE%20Python-0f766e.svg)](./程序/README.md)
[![Ecosystem](https://img.shields.io/badge/MOOC2.AI-ZhangGong%20Garage-7c3aed.svg)](https://mooc2.ai)

[简体中文](./README.md) | **English**

</div>

---

<p align="center">
  <img src="./pictures/摆线减速器.jpg" alt="225:1 Double-Cycloidal Actuator V2" width="640"/>
</p>

## Overview

**3D-Printed-Cycloidal-Drive-V2** is the second-generation open-source 3D-printed robotic joint actuator by **MOOC2.AI · ZhangGong Garage** under the **[Apache-2.0 License](./LICENSE)**.

Building on [`3D-Printed-Cycloidal-Drive-V1`](https://github.com/zhangdong-cheku/3D-Printed-Cycloidal-Drive-V1), V2 transitions to a **two-stage double-cycloidal conjugate gear train (225:1 ratio)** driven by a **5010-360KV BLDC motor**, **ESP32 2-FOC current-sensing board**, and **AS5600 magnetic encoder**, complete with **12 verified printable STL files**, **triple-loop FOC firmware**, and a **Python Bleak multi-motor BLE controller** supporting up to 20 synchronized joints.

<p align="center">
  <img src="./pictures/7.gif" alt="Double-Cycloidal Actuator V2 Motion Demo" width="640"/>
</p>

---

## V1 vs. V2 Upgrades

| Aspect | V1 (`3D-Printed-Cycloidal-Drive-V1`) | V2 (This Repo) |
|---|---|---|
| **Gear Train** | Planetary + single cycloidal stage | **Two-stage double-cycloidal conjugate mesh** |
| **Gear Ratio** | `70.115 : 1` | **`225 : 1`** (`GEAR_RATIO = 225.0f`) |
| **3D Print Assets** | `.SLDPRT` files | **12 verified ready-to-slice `.STL` files** |
| **Closed-Loop Control** | Mega2560 + Bidirectional ESC | **ESP32 2-FOC + AS5600 Position/Velocity/Current FOC** |
| **Multi-Joint Host** | Serial single-axis | **Python Bleak BLE multi-joint host & CSV trajectory player** |

---

<!-- AISCAD_SECTION_START -->
## ⚡ AISCAD High-Precision Parametric CAD (`.scadz`) & Multi-Body Simulation (v1.5.0 · AISCAD v0.3.0+)

> **Required CAD & Simulation Tool**: All parametric CAD assets and multi-body mechanism assemblies in this repository have been refactored to **v1.5.0 high-precision native `.scadz` packages** powered by **[AISCAD (v0.3.0+)](https://github.com/zhangdong-cheku/AISCAD)**. Quantitatively verified at **Modeling Fidelity `99.0%` & Simulation Maturity `97.7%` (Overall `98.3%` ≥ 90%)**.

<p align="center">
  <img src="./aiscad/cycloidal_drive_v2_aiscad_sim.gif" alt="3D-Printed-Cycloidal-Drive-V2 AISCAD v0.3.0 High-Precision Physics Simulation GIF" width="700"/>
</p>

| Evaluation Metric | v1.5.0 (AISCAD v0.3.0) Verified Score | Architecture & Physics Details |
|---|---|---|
| **Modeling Fidelity** | **`99.0%`** (`23` parts / `19,962` triangles) | 23-part double-cycloidal joint (**v0.3.0 multi-tier concave-prism Ø70mm 16-pin stepped flanged housing**, 5010 + ESP32 2-FOC base, **nominal `pin_r=1.80mm` 720-pt dual 180°-opposed 15-lobe cycloidal disks**, dual eccentrics, 6×MR106 pins) + **MuJoCo 4.1.0 dual-disk real contact meshing** |
| **Simulation Maturity** | **`97.7%`** (`MuJoCo 4.1.0`, `19/24` active nodes) | Overall Maturity **`98.3%`** (zero solver stall, 28-frame live-recorded HQ GIF `436.4 KB`) |

| `.scadz` Archive | Type | How to Open & Simulate |
|---|---|---|
| **[`aiscad/Cycloidal_Drive_V2_AISCAD_Sim.scadz`](./aiscad/Cycloidal_Drive_V2_AISCAD_Sim.scadz)** | **⚡ v1.5.0 High-Fidelity Multi-Body Simulation Assembly** (`AISCAD v0.3.0+`) | Open in **[AISCAD v0.3.0+](https://github.com/zhangdong-cheku/AISCAD)** and click **"▶ Start Physics Simulation"** to reproduce the live dynamics above (see [`aiscad/README.md`](./aiscad/README.md)) |
| [`aiscad/double_cycloidal_tuner_v2.scadz`](./aiscad/double_cycloidal_tuner_v2.scadz) | Parametric Part/Kit `.scadz` (with `preview.stl`) | Open in AISCAD Customizer & export printable STL |
| [`cad_parametric/double_cycloidal_tuner_v2.scadz`](./cad_parametric/double_cycloidal_tuner_v2.scadz) | Parametric Part/Kit `.scadz` (with `preview.stl`) | Open in AISCAD Customizer & export printable STL |

---
<!-- AISCAD_SECTION_END -->

## Repository Structure

```text
3D-Printed-Cycloidal-Drive-V2/
├── STL/                               # 12 verified printable STL parts
│   ├── 0.24.轴承隔圈，需要两组12个.STL # ×12 bearing spacers
│   ├── 0.25.偏心轴。需要两个.STL      # ×2  eccentric shafts
│   ├── 0.26.摆线轮，需要4片.STL       # ×4  cycloidal disks (2 pairs)
│   └── ... (housings, stage coupler, output plates, motor shaft & mount)
├── 程序/
│   ├── Pos_Current_Velocity.ino       # ESP32 SimpleFOC triple-loop firmware
│   ├── FOC.h / FOC_*.cpp / Ble_Handler.* / AS5600.* / InlineCurrent.* / pid.*
│   ├── ble_client.py                  # Python Bleak interactive multi-joint BLE host
│   ├── ble_input_output.py            # BLE packet test utility
│   ├── targets.csv / targets.xlsx     # Batch target trajectory table
│   ├── requirements.txt               # bleak>=0.22.0
│   └── README.md                      # Detailed flashing & CLI guide
├── BOM.xlsx                           # Full BOM with sourcing references
├── 程序使用指南.docx                   # Original illustrated Word setup manual
├── pictures/                          # Hardware photo & GIF demo
├── QQ群/                              # Community QR code
├── CHANGELOG.md
├── CONTRIBUTING.md
└── LICENSE                            # Apache-2.0 License
```

---

## Bill of Materials (Summary)

| Category | Component | Specification | Qty / Joint | Notes |
|---|---|---|---:|---|
| Motor | Brushless Outrunner | 5010-360KV BLDC | 1 | Standard 5010 mount |
| Driver | 2-FOC Board | ESP32 w/ integrated driver & current sense | 1 | 12–24V (default 15.6V) |
| Encoder | Magnetic Encoder | AS5600 + radial magnet | 1 | I2C position feedback |
| Bearings | Main Output | `6809ZZ` (45 × 58 × 7 mm) | 3 | Listed as 60809-zz in Excel |
| Bearings | Cycloidal Eccentric | `6701` (12 × 18 × 4 mm) | 4 | 1 per cycloidal disk |
| Bearings | Output Pins | `MR106` (6 × 10 × 3 mm) | 20 | Output pin rollers |
| Fasteners | M3 Hardware & Standoffs | M3×50 (×4), M3×25 (×6), M3×16 (×4), M3 nuts/inserts, M4×12 standoffs (×2) | Set | See `BOM.xlsx` |
| Lubricant | Grease | NLGI #0 low-viscosity grease | As needed | Coat gear mesh on assembly |

---

## Quick Start

1. **Print Parts**: Slice all 12 files in [`STL/`](./STL/) (print `×4` cycloidal disks, `×2` eccentric shafts, `×12` bearing spacers).
2. **Flash Firmware**: Open [`程序/Pos_Current_Velocity.ino`](./程序/Pos_Current_Velocity.ino) in Arduino IDE (tested with `1.8.19`, ESP32 board `2.0.4`, SimpleFOC `2.2.1`), configure `Motor_PP`, `setPowerSupplyVoltage(15.6)`, and unique `my_device_id`, then upload.
3. **Run Python BLE Host**:
   ```bash
   cd 程序
   pip install -r requirements.txt
   python ble_client.py
   ```
   Supports single-motor commands (`1`), synchronized 5-joint arm control (`2`), online/offline monitoring (`3`), batch transmission (`4`), and live `targets.csv` streaming (`5`/`6`). See [`程序/README.md`](./程序/README.md) for details.

---

## Complete Engineering Suite & Turnkey Solution

This repository ships with **optimized firmware/code, AISCAD-compatible parametric CAD, bilingual system specs, a turnkey reproduction guide, machine-readable BOM, and automated `pytest` tests**:

| Deliverable | Path | Highlights |
|---|---|---|
| **English System Spec** | [`docs/SYSTEM_SPEC_EN.md`](./docs/SYSTEM_SPEC_EN.md) | Architecture, mechanical/electrical budgets, protocol & troubleshooting |
| **中文系统技术说明** | [`docs/SYSTEM_SPEC_ZH.md`](./docs/SYSTEM_SPEC_ZH.md) | Full Chinese technical specification |
| **Turnkey Full Solution** | [`docs/FULL_SOLUTION_EN.md`](./docs/FULL_SOLUTION_EN.md) / [中文](./docs/FULL_SOLUTION_ZH.md) | Sourcing, slicing profile, assembly, staged power-up & acceptance checks |
| **Design & Code Optimization** | [`docs/DESIGN_OPTIMIZATION.md`](./docs/DESIGN_OPTIMIZATION.md) | Tolerances, DFM, power/EMI design & firmware/SDK upgrades |
| **Parametric CAD (`.scad`)** | [`cad_parametric/double_cycloidal_tuner_v2.scad`](./cad_parametric/double_cycloidal_tuner_v2.scad) | Opens directly in [AISCAD](https://github.com/zhangdong-cheku/AISCAD) for tuning & simulation |
| **Machine-Readable BOM** | [`bom/BOM.csv`](./bom/BOM.csv) | Clean UTF-8 CSV ready for spreadsheets & sourcing |
| **Python SDK & Unit Tests** | [`程序/ble_protocol.py`](./程序/ble_protocol.py) · [`tests/test_ble_protocol.py`](./tests/test_ble_protocol.py) | Run `pytest -v tests/test_ble_protocol.py` |

---

## MOOC2.AI Open-Source Robotics Ecosystem

| Category | Repository | Description |
|---|---|---|
| CAD & Simulation | [AISCAD](https://github.com/zhangdong-cheku/AISCAD) | Parametric 3D CAD, `.scadz` disassembly, MuJoCo/Rapier physics, voxel FEM & offline AI studio |
| Arms & Actuators | **[3D-Printed-Cycloidal-Drive-V2](https://github.com/zhangdong-cheku/3D-Printed-Cycloidal-Drive-V2)** | **This repo**: 225:1 double-cycloidal actuator with SimpleFOC & Python BLE host |
| Arms & Actuators | [3D-Printed-Cycloidal-Drive-V1](https://github.com/zhangdong-cheku/3D-Printed-Cycloidal-Drive-V1) | 70.115:1 planetary-cycloidal reducer with repeatability dataset |
| Arms & Actuators | [6-DOF_Articulated_Robot_ArmV1](https://github.com/zhangdong-cheku/6-DOF_Articulated_Robot_ArmV1) | 6-DOF articulated robotic arm powered by these cycloidal joints |
| Arms & Actuators | [MOOC2_ROBOT](https://github.com/zhangdong-cheku/MOOC2_ROBOT) | MOOC2-ROBOT desktop embodied robotic arm |
| End-Effectors | [Multi-Finger-Dexterous-Manipulator](https://github.com/zhangdong-cheku/Multi-Finger-Dexterous-Manipulator) | 10-servo 5-finger dexterous hand |
| End-Effectors | [Rotary_Gripper_EE](https://github.com/zhangdong-cheku/Rotary_Gripper_EE) | Rotary wrist gripper end-effector |
| Perception & Teleop | [Embodied_Perception_Head](https://github.com/zhangdong-cheku/Embodied_Perception_Head) | Bionic animatronic head |
| Perception & Teleop | [Embodied_Learning_Operator](https://github.com/zhangdong-cheku/Embodied_Learning_Operator) | 4-channel AS5600 teleoperation leader arm |
| Perception & Teleop | [Hand-Vision-Perception-System](https://github.com/zhangdong-cheku/Hand-Vision-Perception-System) | Visual hand pose perception system |
| Perception & Teleop | [Robotic-Arm-Teleoperation-System](https://github.com/zhangdong-cheku/Robotic-Arm-Teleoperation-System) | Remote robotic arm teleoperation architecture |
| Mobile Platforms | [VLS-AGV](https://github.com/zhangdong-cheku/VLS-AGV) | Vertical Linear Stage AGV |
| Mobile Platforms | [Dual-Arm_Wheeled_Robot](https://github.com/zhangdong-cheku/Dual-Arm_Wheeled_Robot) | Dual-arm wheeled humanoid robot roadmap |

---

## Acknowledgments & Community

Thanks to **Guowen Yue (岳国文)** and **Yuxin Tian (田宇鑫)** for design optimization and testing, **Prof. Dong Zhang (张冬)** for technical guidance, and all team contributors.

<p align="center">
  <img src="./QQ群/QQ群.png" alt="Community QQ Group QR Code" width="320"/>
</p>

## License

Licensed under the **[Apache License 2.0](./LICENSE)**. See [CONTRIBUTING.md](./CONTRIBUTING.md) and [CHANGELOG.md](./CHANGELOG.md).
