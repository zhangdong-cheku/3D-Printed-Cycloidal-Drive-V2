import math
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "程序"))
from ble_protocol import (
    DATA_TYPE_ANGLE,
    DATA_TYPE_CURRENT,
    DATA_TYPE_VELOCITY,
    decode_multi_slice_packet,
    decode_multi_struct_packet,
    decode_single_packet,
    encode_multi_slice_packet,
    encode_multi_struct_packet,
    encode_single_packet,
    load_targets_config,
    motor_rad_to_output_deg,
    output_deg_to_motor_rad,
)


def test_gear_ratio_conversion():
    mrad = output_deg_to_motor_rad(10.0)
    assert math.isclose(motor_rad_to_output_deg(mrad), 10.0, rel_tol=1e-6)


def test_single_packet_big_endian_hex_vectors():
    # Ble_Handler.cpp L161: AA(0) 55(1) 01(2) DT(3) ID(4) VH(5) VL(6)
    # 45.6 * 10 = 456 = 0x01C8 (big-endian: 01 C8)
    pkt = encode_single_packet(3, 45.6, DATA_TYPE_ANGLE, with_header=True)
    assert pkt == bytes.fromhex("AA 55 01 01 03 01 C8")
    assert decode_single_packet(pkt) == (3, DATA_TYPE_ANGLE, 45.6)

    # Headerless 6-byte format (Ble_Handler.cpp L151, L166): 01(0) ID(1) DT(2) VH(3) VL(4) 00(5)
    # -12.5 * 10 = -125 = 0xFF83
    pkt_no_hdr = encode_single_packet(2, -12.5, DATA_TYPE_VELOCITY, with_header=False)
    assert pkt_no_hdr == bytes.fromhex("01 02 02 FF 83 00")
    assert decode_single_packet(pkt_no_hdr) == (2, DATA_TYPE_VELOCITY, -12.5)


def test_multi_slice_and_current_1000_scale():
    # Ble_Handler.cpp L236, L245: AA 55 02 DT START_ID COUNT (VH VL)*N, current scale = 1000.0
    # 1.250 A -> 1250 = 0x04E2, -0.500 A -> -500 = 0xFE0C
    pkt = encode_multi_slice_packet(1, [1.25, -0.5], DATA_TYPE_CURRENT)
    assert pkt == bytes.fromhex("AA 55 02 03 01 02 04 E2 FE 0C")
    dtype, start_id, vals = decode_multi_slice_packet(pkt)
    assert (dtype, start_id, vals) == (DATA_TYPE_CURRENT, 1, [1.25, -0.5])


def test_multi_struct_big_endian_hex_vectors():
    # Ble_Handler.cpp L342, L381: AA 55 03 DT COUNT (ID VH VL)*COUNT
    targets = {1: 12.5, 5: -30.0}  # 125=0x007D, -300=0xFED4
    pkt = encode_multi_struct_packet(targets, DATA_TYPE_VELOCITY)
    assert pkt == bytes.fromhex("AA 55 03 02 02 01 00 7D 05 FE D4")
    dtype, decoded = decode_multi_struct_packet(pkt)
    assert dtype == DATA_TYPE_VELOCITY
    assert decoded == targets


def test_load_targets_config(tmp_path):
    csv_p = tmp_path / "targets.csv"
    csv_p.write_text("data_type,current\ngroup_size,4\npacket_mode,struct\n1,0.85\n2,-0.45\n", encoding="utf-8")
    cfg = load_targets_config(csv_p)
    assert cfg.data_type == DATA_TYPE_CURRENT
    assert cfg.group_size == 4
    assert cfg.use_struct is True
    assert cfg.id_values == {1: 0.85, 2: -0.45}
