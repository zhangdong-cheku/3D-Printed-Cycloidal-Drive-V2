# ESP32 SimpleFOC 固件与 Python BLE 上位机指南 / Firmware & BLE Host Guide

本目录包含 **225:1 双摆线关节执行器（V2）** 的下位机 ESP32 FOC 闭环固件（位置-速度-电流三环）与 Python BLE 多机上位机控制工具（整理自 [`../程序使用指南.docx`](../程序使用指南.docx)）。

## 1. 开发环境要求 / Prerequisites

- **Arduino IDE**：`1.8.19`（或 Arduino IDE 2.x）
- **ESP32 开发板支持包**：`2.0.4`（CH340 串口驱动可从 [沁恒官网](https://www.wch.cn/downloads/CH341SER_ZIP.html) 下载）
- **SimpleFOC 库**：`2.2.1`
- **Python 上位机**：Python `3.9+`，安装依赖：
  ```bash
  pip install -r requirements.txt
  ```

## 2. 下位机烧录配置 (`Pos_Current_Velocity.ino`)

烧录前按需核对以下参数：
- `Pos_Current_Velocity.ino`：`Motor_PP = 7`（5010 电机极对数）、`setPowerSupplyVoltage(15.6)`（供电电压 12–24V，默认 15.6V）
- `FOC.h`：`#define GEAR_RATIO 225.0f`（双摆线减速比 225:1）
- `Ble_Handler.cpp` / `Ble_Handler.h`：为每个关节分配唯一 `my_device_id`（支持多达 20 个 BLE 关节同步组网）

## 3. Python BLE 上位机运行 (`ble_client.py`)

```bash
cd 程序
python ble_client.py
```

终端交互菜单说明：
| 选项 | 功能说明 |
|---:|---|
| `0` | 退出程序 |
| `1` | 控制指定设备 ID 的单个关节电机 |
| `2` | 连续控制 5 个相邻 ID 的关节（输入起始 ID，适配五轴机械臂联调） |
| `3` | 扫描并检测各 BLE 设备在线/离线状态 |
| `4` | 自动分批下发多组轨迹控制数据 |
| `5` / `6` | 自动读取并监听 [`targets.csv`](./targets.csv) 中的设备 ID 与目标值实时下发 |

> BLE Service UUID：`4fafc201-1fb5-459e-8fcc-c5c9c331914b`；RX：`beb5483e-36e1-4688-b7f5-ea07361b26a8`；TX：`6d68efe5-04b6-4a85-abc4-c2670b7bf7fd`。

## 硬件驱动板说明（勘误）

- 本仓库 V2 固件（`Pos_Current_Velocity.ino`）运行于 **ESP32 双路 FOC 驱动板（DengFOC V3P / ESP32 2-FOC）**，使用 ESP32 片上 BLE 与双核硬件 PWM；根目录旧版 `程序使用指南.docx` 中提及的“Mega 驱动板”系沿用 V1 文档的笔误，请以 **ESP32 2-FOC 驱动板** 为准。
