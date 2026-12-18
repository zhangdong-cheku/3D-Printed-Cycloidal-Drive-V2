"""Binary BLE packet encoder/decoder matching Pos_Current_Velocity.ino & Ble_Handler.h."""

from __future__ import annotations

import math
import struct
from typing import Dict, List, Tuple

SERVICE_UUID = "4fafc201-1fb5-459e-8fcc-c5c9c331914b"
CHARACTERISTIC_UUID_RX = "beb5483e-36e1-4688-b7f5-ea07361b26a8"
CHARACTERISTIC_UUID_TX = "6d68efe5-04b6-4a85-abc4-c2670b7bf7fd"

PACKET_TYPE_SINGLE = 0x01
PACKET_TYPE_MULTI = 0x02
PACKET_TYPE_MULTI_STRUCT = 0x03

DATA_TYPE_ANGLE = 0x01
DATA_TYPE_VELOCITY = 0x02
DATA_TYPE_CURRENT = 0x03

ANGLE_SCALE = 10.0
GEAR_RATIO_V2 = 225.0


def output_deg_to_motor_rad(output_deg: float, gear_ratio: float = GEAR_RATIO_V2) -> float:
    return math.radians(output_deg) * gear_ratio


def motor_rad_to_output_deg(motor_rad: float, gear_ratio: float = GEAR_RATIO_V2) -> float:
    return math.degrees(motor_rad / gear_ratio)


def encode_single_packet(device_id: int, value: float, data_type: int = DATA_TYPE_ANGLE) -> bytes:
    """Encode single-motor command: [0x01, device_id, data_type, int16(val*10)]."""
    if not (0 <= device_id <= 255):
        raise ValueError("device_id must be 0..255")
    scaled = max(-32768, min(32767, int(round(value * ANGLE_SCALE))))
    return struct.pack("<BBBh", PACKET_TYPE_SINGLE, device_id, data_type, scaled)


def decode_single_packet(payload: bytes) -> Tuple[int, int, float]:
    if len(payload) != 5 or payload[0] != PACKET_TYPE_SINGLE:
        raise ValueError("Invalid single-motor BLE packet")
    _, dev_id, dtype, scaled = struct.unpack("<BBBh", payload)
    return dev_id, dtype, scaled / ANGLE_SCALE


def encode_multi_struct_packet(id_values: Dict[int, float], data_type: int = DATA_TYPE_ANGLE) -> bytes:
    """Encode multi-motor struct packet: [0x03, data_type, count, (id, int16)...]."""
    if not id_values or len(id_values) > 20:
        raise ValueError("id_values must contain 1..20 entries")
    buf = bytearray([PACKET_TYPE_MULTI_STRUCT, data_type, len(id_values)])
    for dev_id in sorted(id_values):
        scaled = max(-32768, min(32767, int(round(id_values[dev_id] * ANGLE_SCALE))))
        buf.extend(struct.pack("<Bh", dev_id, scaled))
    return bytes(buf)


def decode_multi_struct_packet(payload: bytes) -> Tuple[int, Dict[int, float]]:
    if len(payload) < 3 or payload[0] != PACKET_TYPE_MULTI_STRUCT:
        raise ValueError("Invalid multi-struct BLE packet")
    dtype = payload[1]
    count = payload[2]
    if len(payload) != 3 + count * 3:
        raise ValueError("Packet length mismatch")
    out: Dict[int, float] = {}
    offset = 3
    for _ in range(count):
        dev_id, scaled = struct.unpack_from("<Bh", payload, offset)
        out[dev_id] = scaled / ANGLE_SCALE
        offset += 3
    return dtype, out
