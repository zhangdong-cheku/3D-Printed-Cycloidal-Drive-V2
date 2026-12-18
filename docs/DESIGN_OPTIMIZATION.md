# 设计优化与代码升级报告 / Design & Code Optimization Guide

> 适用项目：**3D 打印机器人摆线轮减速器 V2（225:1 双摆线） (`3D-Printed-Cycloidal-Drive-V2`)** · 开源协议：`Apache-2.0` · 参数化 CAD 兼容 **[AISCAD](https://github.com/zhangdong-cheku/AISCAD)**

---

## 一、参数化 CAD 设计优化（AISCAD / OpenSCAD 原生兼容）

- **新增参数化模型**：[`../cad_parametric/double_cycloidal_tuner_v2.scad`](../cad_parametric/double_cycloidal_tuner_v2.scad)
- **解决的工程痛点**：225:1 双摆线（15:1 × 15:1）参数化错相双摆线轮打印间隙调优模型
- **English Summary**: Parametric 225:1 double-cycloidal dual-disk pair with tunable FDM clearance

> [!TIP]
> 直接在 **[AISCAD](https://github.com/zhangdong-cheku/AISCAD)** 中打开 `.scad` 文件，即可实时拖动右侧参数滑块调节公差与尺寸、执行多零件 `.scadz` 拆解与体素 FEM 校核，并一键导出 `.STL` / `.STEP` / `.3MF` 用于 3D 打印。

---

## 二、机械结构、3D 打印 DFM 与电控设计优化（中文）

1. **双级受力分级选材**：一级（高速低扭矩）使用 PLA 即可保证安静低摩擦；二级（低速大扭矩输出）推荐升级 **PETG-CF / 碳纤尼龙** 以抗冲击载荷并消除长期蠕变。
2. **180° 相位组装与间隙微调**：每级两片摆线轮必须严格错开 180° 安装；如切片偏紧，可使用 [`double_cycloidal_tuner_v2.scad`](../cad_parametric/double_cycloidal_tuner_v2.scad) 调整 `fdm_clearance`（`0.12~0.20 mm`）。
3. **轴承座同轴度保障**：3 枚 `6809ZZ` 主轴承承担整机倾覆力矩，外壳打印务必关闭可变层高并校准打印机的 XY 步进正交性。
4. **多关节统一供电保护**：5 关节联调时在电源总线上串联 `20A` 保险丝与防反接 TVS 二极管，防止高减速比反驱能量灌回电源。

### 推荐 3D 打印与加工工艺参数
- `PLA+（一级）/ PETG-CF（二级）| 层高 0.16 mm | 4 层壁 | 摆线轮 70% 填充 | 虎头 0# 润滑脂`

---

## 三、Mechanical, DFM & Electrical Optimizations (English)

1. **Stage-Matched Filaments**: Print Stage-1 (high speed) in PLA for low noise; print Stage-2 (high torque) in **PETG-CF / PA-CF** for shock resistance and zero creep.
2. **180° Phase Balance & Clearance**: Always pair disks 180° out of phase; tune `fdm_clearance` in [`double_cycloidal_tuner_v2.scad`](../cad_parametric/double_cycloidal_tuner_v2.scad) if mesh binds.
3. **Coaxiality of 6809ZZ Races**: Disable variable layer height when printing housings to preserve concentricity across all 3 `6809ZZ` bearings.
4. **Bus Protection**: Add a `20A` fuse and TVS clamp when networking 5 actuators on one DC bus.

---

## 四、代码架构与安全优化摘要 / Code Optimization Summary

### 中文
- 将 `程序/Pos_Current_Velocity.ino` 中在 `loop()` 内重复执行的三环 PID 配置移至 `setup()` 一次性完成，消除 FOC 主循环抖动。
- 清理 `程序/ble_client.py` 中 12 处裸 `except:` 语句为精准 `except (ValueError, TypeError):`，避免吞掉 `KeyboardInterrupt` / `asyncio.CancelledError` 导致终端无法正常退出。
- 新增独立二进制 BLE 协议编解码库 [`程序/ble_protocol.py`](../程序/ble_protocol.py) 与 3 项单元测试 [`tests/test_ble_protocol.py`](../tests/test_ble_protocol.py)。

### English
- Moved triple-loop PID configuration out of `loop()` into `setup()` in `程序/Pos_Current_Velocity.ino` for cleaner FOC timing.
- Replaced all 12 bare `except:` clauses in `程序/ble_client.py` with explicit `except (ValueError, TypeError):` so `Ctrl+C` / async cancellations work cleanly.
- Added standalone BLE binary protocol codec [`程序/ble_protocol.py`](../程序/ble_protocol.py) and 3 `pytest` unit tests.

### 本地自动化测试命令 / Verification Command
```bash
pytest -v tests/test_ble_protocol.py
```
