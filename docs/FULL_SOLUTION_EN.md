# 3D-Printed Cycloidal Drive V2 (225:1 Double-Cycloidal) — Complete End-to-End Turnkey Project Solution

[中文全套方案](./FULL_SOLUTION_ZH.md) | [English System Spec](./SYSTEM_SPEC_EN.md) | [Design Optimization Guide](./DESIGN_OPTIMIZATION.md) | [Machine-Readable BOM.csv](../bom/BOM.csv)

---

## Phase 1: BOM Sourcing & Budget

- **Estimated Hardware Budget**: 单关节约 ¥220 ~ ¥260（不含重复使用的工具与整管润滑脂）
- **Machine-Readable BOM**: [`../bom/BOM.csv`](../bom/BOM.csv)

| Category | Component | Specification | Qty | Ref Unit Price (CNY) | Notes |
|---|---|---|---:|---:|---|
| 动力 | 5010 无刷电机 | 360KV | 1 | ¥68 | 标准安装孔 |
| 电控 | 2-FOC ESP32 主控板 | 集成驱动与电流采样 | 1 | ¥69 | 12-24V 供电 |
| 传感 | AS5600 磁编码器 | I2C 12-bit | 1 | ¥5.5 | 配径向磁铁 |
| 轴承 | 6809ZZ 轴承 | 45x58x7 mm | 3 | ¥3.11 | 原表笔误 60809-zz |
| 轴承 | 6701 轴承 | 12x18x4 mm | 4 | ¥1.84 | 摆线轮偏心支撑 |
| 轴承 | MR106 轴承 | 6x10x3 mm | 20 | ¥0.80 | 输出销轴滚子 |
| 紧固件 | M3 内六角螺钉与螺母 | M3x50/25/16 + 热熔螺母 + M4x12铜柱 | 1套 | ¥33 | 详见 BOM.xlsx |
| 润滑 | 虎头 0# 润滑脂 | 低黏度 | 1支 | ¥48 | 齿面减摩 |

---

## Phase 2: 3D Printing, Fabrication & Parametric Tuning

1. Fabricate baseline mechanical parts from the repository's `.SLDPRT` / `.STEP` / `.STL` / `.3MF` files.
2. Open [`../cad_parametric/double_cycloidal_tuner_v2.scad`](../cad_parametric/double_cycloidal_tuner_v2.scad) in **[AISCAD](https://github.com/zhangdong-cheku/AISCAD)** or OpenSCAD to customize clearances/dimensions for your printer and export `.STL`.
3. **Recommended Print Profile**: `PLA+（一级）/ PETG-CF（二级）| 层高 0.16 mm | 4 层壁 | 摆线轮 70% 填充 | 虎头 0# 润滑脂`

---

## Phase 3: Mechanical Assembly & Lubrication

1. Press-fit brass heat-set inserts vertically at `240–260 °C` and allow full cooling before assembly.
2. Center every servo to `90°` under power **before** fastening horns; lubricate all cycloidal/gear meshes with NLGI #0 grease prior to closing housings.
3. Hand-verify full smooth range of motion with zero binding before energizing motors.

---

## Phase 4: Electrical Wiring & Staged Power-Up

- **Electrical Architecture**: 5010-360KV BLDC + 2-FOC ESP32 board (inline current sense) + AS5600 encoder; `12–24V` supply (default `15.6V`, `6.5A` max current); BLE link to Python `ble_client.py` (up to 20 joints).
- **Safe Bring-Up Sequence**:
  1. Continuity-check main power rails for shorts with power off.
  2. Power MCU over USB alone; flash firmware and verify sensor/serial telemetry.
  3. Enable a current-limited DC bench supply on the actuator bus and test each axis at low speed.

---

## Phase 5: Firmware Flashing, SDK & Automated Tests

1. Flash firmware per the main [README_EN.md](../README_EN.md), substituting your local Wi-Fi SSID/password or joint IDs.
2. Run offline automated verification tests:
   ```bash
   python -m pytest -v tests/test_ble_protocol.py
   ```
3. Reference SDK module: [`../程序/ble_protocol.py`](../程序/ble_protocol.py)

---

## Phase 6: Commissioning & Acceptance Checklist

- [ ] 12 件 STL 打印后盘动输入轴 15 圈，输出轴平稳旋转 `24°`（验证 225:1 传动比）且无卡滞。
- [ ] 烧录 `Pos_Current_Velocity.ino`，运行 `python ble_client.py` 选项 `3` 识别设备在线，选项 `1` 精准闭环定位。
- [ ] 运行 `pytest tests/test_ble_protocol.py` 全部通过（3/3）。
