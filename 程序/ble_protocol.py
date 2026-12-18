"""Binary BLE packet encoder/decoder & target file loader matching Ble_Handler.cpp (v1.3.0).

Exact byte layouts verified against `Ble_Handler.cpp` lines 147-415:
  - All int16 values are BIG-ENDIAN (`>h`, high byte first)!
  - Optional 2-byte frame header `0xAA 0x55` (recommended default `with_header=True`):
    1) Single-motor (`0x01`):
       - With header (7 B): `[0xAA, 0x55, 0x01, data_type, device_id, VH, VL]` (scale = 10.0)
       - Headerless  (6 B): `[0x01, device_id, data_type, VH, VL, 0x00]`       (scale = 10.0)
    2) Multi-motor slice (`0x02`, requires header, `6 + 2*N` B):
       - `[0xAA, 0x55, 0x02, data_type, start_id, count, (VH, VL)*count]`
       - Scale = 1000.0 for `DATA_TYPE_CURRENT (0x03)`, 10.0 for angle/velocity.
    3) Multi-motor struct (`0x03`, `5 + 3*N` B with header or `3 + 3*N` B headerless):
       - `[0xAA, 0x55, 0x03, data_type, count, (device_id, VH, VL)*count]`
       - Scale = 1000.0 for `DATA_TYPE_CURRENT (0x03)`, 10.0 for angle/velocity.
"""

from __future__ import annotations

import csv
import math
import struct
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, Iterable, List, Mapping, Optional, Sequence, Tuple, Union

SERVICE_UUID = "4fafc201-1fb5-459e-8fcc-c5c9c331914b"
CHARACTERISTIC_UUID_RX = "beb5483e-36e1-4688-b7f5-ea07361b26a8"
CHARACTERISTIC_UUID_TX = "6d68efe5-04b6-4a85-abc4-c2670b7bf7fd"

FRAME_HEADER = b"\xAA\x55"

PACKET_TYPE_SINGLE = 0x01
PACKET_TYPE_MULTI = 0x02
PACKET_TYPE_MULTI_STRUCT = 0x03

DATA_TYPE_ANGLE = 0x01
DATA_TYPE_VELOCITY = 0x02
DATA_TYPE_CURRENT = 0x03

ANGLE_SCALE = 10.0
VELOCITY_SCALE = 10.0
CURRENT_SCALE = 1000.0
GEAR_RATIO_V2 = 225.0


@dataclass
class TargetsFileConfig:
    id_values: Dict[int, float]
    group_size: int = 5
    per_device_hz: Optional[float] = None
    max_rounds: Optional[int] = None
    data_type: int = DATA_TYPE_ANGLE
    data_type_name: str = "angle"
    use_struct: bool = False
    packet_mode_explicit: Optional[str] = None


def scale_for_packet(data_type: int, packet_type: int) -> float:
    """Return exact firmware int16 scale factor per Ble_Handler.cpp."""
    if packet_type in (PACKET_TYPE_MULTI, PACKET_TYPE_MULTI_STRUCT) and data_type == DATA_TYPE_CURRENT:
        return CURRENT_SCALE
    if data_type == DATA_TYPE_VELOCITY:
        return VELOCITY_SCALE
    return ANGLE_SCALE


def _clamp_i16(raw: float) -> int:
    return max(-32768, min(32767, int(round(raw))))


def output_deg_to_motor_rad(output_deg: float, gear_ratio: float = GEAR_RATIO_V2) -> float:
    return math.radians(output_deg) * gear_ratio


def motor_rad_to_output_deg(motor_rad: float, gear_ratio: float = GEAR_RATIO_V2) -> float:
    return math.degrees(motor_rad / gear_ratio)


def has_valid_header(payload: bytes) -> bool:
    return (
        len(payload) >= 3
        and payload[0] == 0xAA
        and payload[1] == 0x55
        and payload[2] in (PACKET_TYPE_SINGLE, PACKET_TYPE_MULTI, PACKET_TYPE_MULTI_STRUCT)
    )


def encode_single_packet(
    device_id: int,
    value: float,
    data_type: int = DATA_TYPE_ANGLE,
    *,
    with_header: bool = True,
) -> bytes:
    """Encode single-motor command matching Ble_Handler.cpp lines 147-196."""
    if not (0 <= device_id <= 255):
        raise ValueError("device_id must be 0..255")
    scaled = _clamp_i16(value * scale_for_packet(data_type, PACKET_TYPE_SINGLE))
    if with_header:
        return FRAME_HEADER + struct.pack(">BBBh", PACKET_TYPE_SINGLE, data_type, device_id, scaled)
    return struct.pack(">BBBhB", PACKET_TYPE_SINGLE, device_id, data_type, scaled, 0x00)


def decode_single_packet(payload: bytes) -> Tuple[int, int, float]:
    hdr = has_valid_header(payload)
    if hdr:
        if len(payload) < 7 or payload[2] != PACKET_TYPE_SINGLE:
            raise ValueError("Invalid headered single-motor BLE packet")
        _, dtype, dev_id, scaled = struct.unpack_from(">BBBh", payload, 2)
    else:
        if len(payload) < 6 or payload[0] != PACKET_TYPE_SINGLE:
            raise ValueError("Invalid headerless single-motor BLE packet (requires >=6 bytes)")
        _, dev_id, dtype, scaled = struct.unpack_from(">BBBh", payload, 0)
    return dev_id, dtype, scaled / scale_for_packet(dtype, PACKET_TYPE_SINGLE)


def encode_multi_slice_packet(
    start_id: int,
    values: Sequence[float],
    data_type: int = DATA_TYPE_ANGLE,
) -> bytes:
    """Encode slice multi-motor packet: AA 55 02 DT START_ID COUNT (VH VL)*COUNT."""
    if not (1 <= start_id <= 20):
        raise ValueError("start_id must be 1..20")
    if not values or len(values) > 20:
        raise ValueError("values must contain 1..20 entries")
    scale = scale_for_packet(data_type, PACKET_TYPE_MULTI)
    buf = bytearray(FRAME_HEADER)
    buf.extend([PACKET_TYPE_MULTI, data_type & 0xFF, start_id & 0xFF, len(values) & 0xFF])
    for v in values:
        buf.extend(struct.pack(">h", _clamp_i16(v * scale)))
    return bytes(buf)


def decode_multi_slice_packet(payload: bytes) -> Tuple[int, int, List[float]]:
    if not has_valid_header(payload) or len(payload) < 6 or payload[2] != PACKET_TYPE_MULTI:
        raise ValueError("Invalid multi-slice BLE packet")
    dtype = payload[3]
    start_id = payload[4]
    count = payload[5]
    if len(payload) != 6 + count * 2:
        raise ValueError("Multi-slice packet length mismatch")
    scale = scale_for_packet(dtype, PACKET_TYPE_MULTI)
    vals = [struct.unpack_from(">h", payload, 6 + i * 2)[0] / scale for i in range(count)]
    return dtype, start_id, vals


def encode_multi_struct_packet(
    id_values: Union[Mapping[int, float], Iterable[Tuple[int, float]]],
    data_type: int = DATA_TYPE_ANGLE,
    *,
    with_header: bool = True,
) -> bytes:
    """Encode struct multi-motor packet: [AA 55] 03 DT COUNT (ID VH VL)*COUNT."""
    if isinstance(id_values, Mapping):
        items = [(k, id_values[k]) for k in sorted(id_values)]
    else:
        items = list(id_values)
    if not items or len(items) > 20:
        raise ValueError("id_values must contain 1..20 entries")
    scale = scale_for_packet(data_type, PACKET_TYPE_MULTI_STRUCT)
    buf = bytearray(FRAME_HEADER if with_header else b"")
    buf.extend([PACKET_TYPE_MULTI_STRUCT, data_type & 0xFF, len(items) & 0xFF])
    for dev_id, val in items:
        buf.extend(struct.pack(">Bh", int(dev_id) & 0xFF, _clamp_i16(val * scale)))
    return bytes(buf)


def decode_multi_struct_packet(payload: bytes) -> Tuple[int, Dict[int, float]]:
    hdr = has_valid_header(payload)
    base = 2 if hdr else 0
    if len(payload) < base + 3 or payload[base] != PACKET_TYPE_MULTI_STRUCT:
        raise ValueError("Invalid multi-struct BLE packet")
    dtype = payload[base + 1]
    count = payload[base + 2]
    items_offset = base + 3
    if len(payload) != items_offset + count * 3:
        raise ValueError("Packet length mismatch")
    scale = scale_for_packet(dtype, PACKET_TYPE_MULTI_STRUCT)
    out: Dict[int, float] = {}
    for i in range(count):
        dev_id, scaled = struct.unpack_from(">Bh", payload, items_offset + i * 3)
        out[dev_id] = scaled / scale
    return dtype, out


def load_targets_config(
    path: str | Path,
    *,
    delimiter: Optional[str] = None,
    default_hz: Optional[float] = None,
    default_rounds: Optional[int] = None,
    default_use_struct: bool = False,
) -> TargetsFileConfig:
    """Unified CSV/TXT target & metadata parser replacing duplicate loaders in ble_client.py."""
    p = Path(path)
    cfg = TargetsFileConfig(
        id_values={},
        per_device_hz=default_hz,
        max_rounds=default_rounds,
        use_struct=default_use_struct,
    )
    rows: List[List[str]] = []
    if p.suffix.lower() == ".csv":
        with p.open("r", encoding="utf-8", newline="") as fh:
            rows = [[c.strip() for c in r] for r in csv.reader(fh) if r and len(r) >= 2]
    else:
        for line in p.read_text(encoding="utf-8").splitlines():
            s = line.strip()
            if not s or s.startswith("#"):
                continue
            if delimiter:
                parts = [tok.strip() for tok in s.split(delimiter)]
            else:
                parts = [tok.strip() for tok in (s.split(",") if "," in s else s.split())]
            if len(parts) >= 2:
                rows.append(parts)

    for parts in rows:
        key, val = parts[0], parts[1]
        if key.isdigit():
            try:
                cfg.id_values[int(key)] = float(val)
            except ValueError:
                continue
        else:
            k = key.lower()
            if k == "group_size":
                try:
                    cfg.group_size = int(val)
                except ValueError:
                    pass
            elif k == "per_device_hz":
                try:
                    cfg.per_device_hz = float(val)
                except ValueError:
                    cfg.per_device_hz = None
            elif k == "max_rounds":
                try:
                    cfg.max_rounds = int(val)
                except ValueError:
                    cfg.max_rounds = None
            elif k == "data_type":
                v_low = val.lower()
                cfg.data_type_name = v_low
                if v_low == "velocity":
                    cfg.data_type = DATA_TYPE_VELOCITY
                elif v_low == "current":
                    cfg.data_type = DATA_TYPE_CURRENT
                else:
                    cfg.data_type = DATA_TYPE_ANGLE
            elif k in ("packet_mode", "packet_type"):
                v_low = val.lower()
                cfg.packet_mode_explicit = v_low
                cfg.use_struct = v_low in ("struct", "multi_struct", "03", "0x03")
    return cfg
