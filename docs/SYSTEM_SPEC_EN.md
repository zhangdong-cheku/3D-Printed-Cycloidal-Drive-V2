# 3D-Printed Cycloidal Drive V2 (225:1 Double-Cycloidal) — System Technical Specification (English)

[中文系统说明](./SYSTEM_SPEC_ZH.md) | [Complete Turnkey Solution](./FULL_SOLUTION_EN.md) | [Design Optimization Guide](./DESIGN_OPTIMIZATION.md) | [Back to README](../README_EN.md)

---

## 1. System Scope & Architecture

**3D-Printed Cycloidal Drive V2 (225:1 Double-Cycloidal) (`3D-Printed-Cycloidal-Drive-V2`)** is an open-source robotics module in the **MOOC2.AI · ZhangGong Garage** ecosystem (License: `Apache-2.0`).

```mermaid
flowchart TB
    MECH["Mechanical Layer<br/>SolidWorks / STEP / STL / Parametric .scad"] --> ACT["Actuation & Sensing Layer<br/>Motors / Servos / Encoders / Cameras"]
    ACT --> MCU["Embedded Firmware Layer<br/>ESP32 / ESP32-S3 / Mega2560 + Failsafes"]
    MCU <-->|"Serial / BLE / Wi-Fi UDP"| SDK["Host SDK & Testing Layer<br/>程序/ble_protocol.py + pytest Suite"]
    SDK --> ECO["MOOC2.AI Ecosystem<br/>AISCAD Simulation / Teleop / Full-Body Integration"]
```

## 2. Mechanical Subsystem Specification

- **Structure & Kinematics**: Two-stage double-cycloidal mesh (`15 × 15 = 225:1`) with 12 verified `.STL` parts (4 disks, 2 eccentric shafts, 12 spacers) and `6809ZZ` ×3, `6701` ×4, `MR106` ×20 bearings.
- **Parametric CAD Add-on**: [`cad_parametric/double_cycloidal_tuner_v2.scad`](../cad_parametric/double_cycloidal_tuner_v2.scad) (Parametric 225:1 double-cycloidal dual-disk pair with tunable FDM clearance)
- **Fabrication Profile**: `PLA+（一级）/ PETG-CF（二级）| 层高 0.16 mm | 4 层壁 | 摆线轮 70% 填充 | 虎头 0# 润滑脂`

## 3. Electrical & Power Subsystem

- **Electronics & Power Budget**: 5010-360KV BLDC + 2-FOC ESP32 board (inline current sense) + AS5600 encoder; `12–24V` supply (default `15.6V`, `6.5A` max current); BLE link to Python `ble_client.py` (up to 20 joints).
- **Grounding & Protection**: Always power high-current actuators from a dedicated DC rail sharing a single-point common GND with the microcontroller. Use a current-limited bench PSU during initial bring-up.

## 4. Communication Protocol & Software Stack

- **Protocol Specification**: BLE GATT `4fafc201-1fb5-459e-8fcc-c5c9c331914b`; single packet `0x01` (5 B) & multi-struct `0x03` (`3 + 3N` B, `int16 = val * 10`); live `targets.csv` streaming.
- **Reference Python SDK**: [`程序/ble_protocol.py`](../程序/ble_protocol.py)
- **Automated Test Suite**: [`tests/test_ble_protocol.py`](../tests/test_ble_protocol.py) (`pytest` verified offline)

## 5. Safety Interlocks & Troubleshooting

| Symptom | Likely Cause | Corrective Action |
|---|---|---|
| MCU resets during motion | Power rail brownout or missing common GND | Use dedicated high-current PSU + bulk low-ESR capacitor on power bus |
| Mechanical binding or backlash | Printer tolerance shrinkage or missing grease | Tune clearance in `.scad` per [DESIGN_OPTIMIZATION.md](./DESIGN_OPTIMIZATION.md) and apply NLGI #0 grease |
| Serial / BLE / UDP timeout | Baud/subnet mismatch or missing 2.4GHz Wi-Fi | Verify `115200 bps` / 2.4GHz SSID; firmware & SDK include disconnect failsafes & soft limits |
