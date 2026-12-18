import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "程序"))
from ble_protocol import (
    DATA_TYPE_ANGLE,
    DATA_TYPE_VELOCITY,
    decode_multi_struct_packet,
    decode_single_packet,
    encode_multi_struct_packet,
    encode_single_packet,
    motor_rad_to_output_deg,
    output_deg_to_motor_rad,
)


def test_gear_ratio_conversion():
    mrad = output_deg_to_motor_rad(10.0)
    assert math.isclose(motor_rad_to_output_deg(mrad), 10.0, rel_tol=1e-6)


def test_single_packet_roundtrip():
    pkt = encode_single_packet(3, 45.6, DATA_TYPE_ANGLE)
    dev_id, dtype, val = decode_single_packet(pkt)
    assert (dev_id, dtype) == (3, DATA_TYPE_ANGLE)
    assert math.isclose(val, 45.6, abs_tol=0.1)


def test_multi_struct_roundtrip():
    targets = {1: 12.5, 2: -30.0, 5: 90.2}
    pkt = encode_multi_struct_packet(targets, DATA_TYPE_VELOCITY)
    dtype, decoded = decode_multi_struct_packet(pkt)
    assert dtype == DATA_TYPE_VELOCITY
    assert decoded == targets
