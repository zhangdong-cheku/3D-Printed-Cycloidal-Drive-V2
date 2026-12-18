# 3D 打印机器人摆线轮减速器 V2（225:1 双摆线） — 系统技术规格说明书（中文）

[English System Specification](./SYSTEM_SPEC_EN.md) | [完整项目全套方案](./FULL_SOLUTION_ZH.md) | [设计优化指南](./DESIGN_OPTIMIZATION.md) | [返回主页](../README.md)

---

## 1. 系统定位与总体架构

**3D 打印机器人摆线轮减速器 V2（225:1 双摆线） (`3D-Printed-Cycloidal-Drive-V2`)** 是 **MOOC2.AI · 墨刻具身工场 · 张工的车库** 开源具身机器人硬件与软件生态的核心组成模块（开源协议：`Apache-2.0`）。

```mermaid
flowchart TB
    MECH["机械与结构层<br/>SolidWorks / STEP / STL / 参数化 .scad"] --> ACT["执行与传感层<br/>电机 / 舵机 / 编码器 / 视觉模组"]
    ACT --> MCU["嵌入式控制层<br/>ESP32 / ESP32-S3 / Mega2560 闭环与安全保护"]
    MCU <-->|"串口 / BLE / Wi-Fi UDP"| SDK["上位机与 SDK 层<br/>程序/ble_protocol.py + pytest 测试套件"]
    SDK --> ECO["MOOC2.AI 具身生态<br/>AISCAD 仿真 / 遥操作 / 整机集成"]
```

## 2. 机械子系统规范

- **结构与运动学参数**：两级双摆线共轭传动（`15 × 15 = 225:1`），全部 12 件 `.STL` 已通过二进制网格完整性校验；含 4 片摆线轮、2 根偏心轴、12 件轴承隔圈，搭配 `6809ZZ` ×3、`6701` ×4、`MR106` ×20。
- **参数化设计优化件**：[`cad_parametric/double_cycloidal_tuner_v2.scad`](../cad_parametric/double_cycloidal_tuner_v2.scad)（225:1 双摆线（15:1 × 15:1）参数化错相双摆线轮打印间隙调优模型）
- **制造与切片工艺**：PLA+（一级）/ PETG-CF（二级）| 层高 0.16 mm | 4 层壁 | 摆线轮 70% 填充 | 虎头 0# 润滑脂

## 3. 电气与供电系统规范

- **核心电控与配电**：5010-360KV 无刷电机 + 2-FOC（ESP32，含相电流采样）+ AS5600 磁编码器；供电 `12~24V`（默认 `15.6V`，单轴最大相电流 `6.5A`），通过 BLE 无线连接 PC `ble_client.py`（最多同步 20 关节）。
- **共地与保护规范**：所有执行器动力电源（5V/12V/15V/24V）均须独立供电并与主控逻辑地单点共地；调试阶段优先使用带过流限流保护的直流稳压电源。

## 4. 通信协议与软件栈规范

- **通信协议**：BLE GATT Service `4fafc201-1fb5-459e-8fcc-c5c9c331914b`；单机包 `0x01`（5 字节）、多机结构体包 `0x03`（`3 + 3N` 字节，`int16 = val * 10`）；支持 `targets.csv` 热加载自动下发。
- **核心 Python SDK**：[`程序/ble_protocol.py`](../程序/ble_protocol.py)
- **自动化验证套件**：[`tests/test_ble_protocol.py`](../tests/test_ble_protocol.py)（通过 `pytest` 离线验证核心算法、协议编解码与安全限幅逻辑）

## 5. 安全联锁与故障排查

| 故障现象 | 常见原因 | 排查与解决措施 |
|---|---|---|
| 上电无响应或频繁复位 | 动力电源压降过大或未共地 | 检查独立供电电流裕量并在电源入口并联大容量低 ESR 滤波电容 |
| 机构卡滞、异响或背隙偏大 | 3D 打印孔径收缩、未涂润滑脂或偏心组装 | 按 [设计优化指南](./DESIGN_OPTIMIZATION.md) 调整 `.scad` 间隙并涂抹虎头 0# 润滑脂 |
| 无线/串口断连或误动作 | 波特率不匹配、Wi-Fi 非 2.4GHz 或未设安全限位 | 核对 115200 bps / 2.4GHz 网络；固件与 SDK 均已内置断连保护与软限位 |
