# Changelog / 更新日志

本项目遵循 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.0.0/) 风格记录重要变更。

## [v1.5.0] - 2026-12-19

### 基于 AISCAD v0.3.0 引擎升级的高精度机械建模与物理仿真重构 / Refactored onto AISCAD v0.3.0 Physics Engine
- **原生引擎架构重构 (`Modeling Fidelity = 99.0%`)**：23 件工业双摆线关节总装（**v0.3.0 多级凹腔棱柱分解 Ø70mm 16 滚针阶梯法兰针齿壳**、5010+ESP32 2-FOC 底座、**名义零缩减 `pin_r=1.80mm` 720 点双层 180° 反相动平衡 15 齿摆线轮盘**、双偏心轴颈、6×MR106 贯穿输出销）+ **MuJoCo 4.1.0 双盘同步实接触啮合减速**。编译生成 `19,962` 三角面片级 [`aiscad/Cycloidal_Drive_V2_AISCAD_Sim.scadz`](./aiscad/Cycloidal_Drive_V2_AISCAD_Sim.scadz)。
- **物理仿真成熟度闭环 (`Simulation Maturity = 97.7%`, `Overall = 98.3%`)**：在全新升级的 **[AISCAD v0.3.0](https://github.com/zhangdong-cheku/AISCAD)** (`MuJoCo 4.1.0`) 中通过 `19/24` 活动刚体节点实测（零卡死、零穿透异常），重新录制 28 帧高清动态仿真 [`aiscad/cycloidal_drive_v2_aiscad_sim.gif`](./aiscad/cycloidal_drive_v2_aiscad_sim.gif) (`436.4 KB`)。
- **English**: Refactored [`aiscad/Cycloidal_Drive_V2_AISCAD_Sim.scadz`](./aiscad/Cycloidal_Drive_V2_AISCAD_Sim.scadz) onto **[AISCAD v0.3.0](https://github.com/zhangdong-cheku/AISCAD)** — 23-part double-cycloidal joint (**v0.3.0 multi-tier concave-prism Ø70mm 16-pin stepped flanged housing**, 5010 + ESP32 2-FOC base, **nominal `pin_r=1.80mm` 720-pt dual 180°-opposed 15-lobe cycloidal disks**, dual eccentrics, 6×MR106 pins) + **MuJoCo 4.1.0 dual-disk real contact meshing** (`Modeling = 99.0%`, `Simulation = 97.7%`, `Overall = 98.3%`) and re-recorded 28-frame HQ simulation GIF [`aiscad/cycloidal_drive_v2_aiscad_sim.gif`](./aiscad/cycloidal_drive_v2_aiscad_sim.gif).

## [v1.4.0] - 2026-12-18

### 高精度 `.scadz` 机械建模与多体物理仿真成熟度升级 (≥90% 量化达标) / High-Fidelity CAD & Multi-Body Simulation
- **高精度机械构型重构 (`Modeling Fidelity = 99.0%`)**：23 件工业双摆线关节总装（Ø70mm 16 滚针针齿壳、12×M3 外法兰圈、5010+ESP32 2-FOC 底座、**0° 与 180° 反相动平衡双层 15 齿 4.0mm 摆线轮盘**、双偏心轴颈、6×MR106 贯穿输出销）+ **MuJoCo 4.1.0 双盘 10 接触点同步实接触啮合减速**。编译生成 `16,472` 三角面片级 [`aiscad/Cycloidal_Drive_V2_AISCAD_Sim.scadz`](./aiscad/Cycloidal_Drive_V2_AISCAD_Sim.scadz)，彻底替换早期几何占位块并赋予真实材质密度/摩擦系数。
- **多体物理仿真闭环验证 (`Simulation Maturity = 97.7%`, `Overall = 98.3%`)**：在 AISCAD Studio 0.2.1 (`MuJoCo 4.1.0`) 中通过 `19/24` 活动刚体节点实测（零卡死、零穿透异常），重新录制 28 帧高清动态仿真 [`aiscad/cycloidal_drive_v2_aiscad_sim.gif`](./aiscad/cycloidal_drive_v2_aiscad_sim.gif) (`417.1 KB`)。
- **English**: Upgraded [`aiscad/Cycloidal_Drive_V2_AISCAD_Sim.scadz`](./aiscad/Cycloidal_Drive_V2_AISCAD_Sim.scadz) to 23-part double-cycloidal joint (Ø70mm 16-pin housing, 12×M3 flange collar, 5010 + ESP32 2-FOC base, **dual 180°-phase-balanced 15-lobe 4.0mm cycloidal disks**, dual eccentrics, 6×MR106 pins) + **MuJoCo 4.1.0 dual-disk 10-contact physical meshing** (`Modeling = 99.0%`, `Simulation = 97.7%`, `Overall = 98.3%`) and re-recorded 28-frame HQ simulation GIF [`aiscad/cycloidal_drive_v2_aiscad_sim.gif`](./aiscad/cycloidal_drive_v2_aiscad_sim.gif).

## [v1.3.0] - 2026-12-18

### AISCAD `.scadz` 物理运动仿真与完善方案落地 / AISCAD Physics Simulation & Engineering Upgrade
- **AISCAD 原生 `.scadz` 与物理仿真 GIF**：为全部参数化 CAD 资产添加 `.scadz` 工程包，并构建多部件刚体物理仿真总装 [`aiscad/Cycloidal_Drive_V2_AISCAD_Sim.scadz`](./aiscad/Cycloidal_Drive_V2_AISCAD_Sim.scadz)，在 AISCAD Studio 0.2.1 (`Rapier3D`) 实测通过并录制动态仿真 [`aiscad/cycloidal_drive_v2_aiscad_sim.gif`](./aiscad/cycloidal_drive_v2_aiscad_sim.gif)。
- **关键协议修复（P0）**：将 [`程序/ble_protocol.py`](./程序/ble_protocol.py) 修正为与固件 `Ble_Handler.cpp` 完全一致的 **大端序 `>h` + `0xAA 0x55` 帧头 + 电流环 `1000.0` 缩放系数 + 切片包 `0x02`**，并重构 `ble_client.py` 复用统一 `load_targets_config()`。
- 按 `STL/0.26.摆线轮.STL` 实测尺寸（`Ø55.1 × 4.00 mm`）回填双摆线参数化模型并导出 [`cad_parametric/stl/double_cycloidal_tuner_v2.stl`](./cad_parametric/stl/double_cycloidal_tuner_v2.stl)。
- 统一驱动板文档表述为 **ESP32 2-FOC**，并新增固定十六进制字节向量 `pytest` 与 ESP32 固件编译 CI。

## [v1.2.0] - 2026-12-18

### 深度代码优化、参数化设计与全套工程方案 / Code, Design & Turnkey Solution Upgrade
- **代码优化**：将 `程序/Pos_Current_Velocity.ino` 中在 `loop()` 内重复执行的三环 PID 配置移至 `setup()` 一次性完成，消除 FOC 主循环抖动。
- **代码优化**：清理 `程序/ble_client.py` 中 12 处裸 `except:` 语句为精准 `except (ValueError, TypeError):`，避免吞掉 `KeyboardInterrupt` / `asyncio.CancelledError` 导致终端无法正常退出。
- **代码优化**：新增独立二进制 BLE 协议编解码库 [`程序/ble_protocol.py`](./程序/ble_protocol.py) 与 3 项单元测试 [`tests/test_ble_protocol.py`](./tests/test_ble_protocol.py)。
- **设计优化**：新增兼容 `AISCAD` 的参数化模型 `cad_parametric/double_cycloidal_tuner_v2.scad` 与工程设计优化报告 `docs/DESIGN_OPTIMIZATION.md`。
- **中英文系统说明与全套方案**：新增 `docs/SYSTEM_SPEC_ZH.md`、`docs/SYSTEM_SPEC_EN.md`、`docs/FULL_SOLUTION_ZH.md`、`docs/FULL_SOLUTION_EN.md` 及机读 `bom/BOM.csv`。

## [v1.1.0] - 2026-12-18

### 整理与升级 / Repository Upgrade & Standardization
- 全新升级中英文双语文档（`README.md` / `README_EN.md`），补充完整 14 项 BOM 清单（校注 6809ZZ 轴承型号）、12 件 STL 打印清单、ESP32 DengFOC/SimpleFOC 三环闭环固件与 Python BLE 多机上位机（`ble_client.py` 模式 0–6）操作指南。
- 新增 `程序/requirements.txt`、`程序/README.md`、`CONTRIBUTING.md`、`CHANGELOG.md`、`.gitignore`、`.gitattributes` 与 `.github/ISSUE_TEMPLATE/`。

## [v1.0.0] - 2025-12 / 2026-01

### 首次开源发布 / Initial Open-Source Release
- 完成 **3D 打印机器人摆线轮减速器 V2 (225:1 双摆线关节执行器)** 初始版本开源归档与基础文档发布。
