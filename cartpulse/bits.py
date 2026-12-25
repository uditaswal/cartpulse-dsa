"""Day 3: Bits, two's complement, IEEE-754 floats, bitmask packing, and AI quantization."""
from __future__ import annotations

import math
import struct

# 8 CartPulse SKU feature flags packed into ONE single byte (8 bits)
FLAG_IN_STOCK = 1 << 0        # 0000_0001
FLAG_PRIME = 1 << 1           # 0000_0010
FLAG_ON_SALE = 1 << 2         # 0000_0100
FLAG_FRAGILE = 1 << 3         # 0000_1000
FLAG_HAZMAT = 1 << 4          # 0001_0000
FLAG_AGE_18 = 1 << 5          # 0010_0000
FLAG_DIGITAL = 1 << 6         # 0100_0000
FLAG_GIFT_WRAP = 1 << 7       # 1000_0000

FLAG_NAMES = (
    ("in_stock", FLAG_IN_STOCK),
    ("prime", FLAG_PRIME),
    ("on_sale", FLAG_ON_SALE),
    ("fragile", FLAG_FRAGILE),
    ("hazmat", FLAG_HAZMAT),
    ("age_18", FLAG_AGE_18),
    ("digital", FLAG_DIGITAL),
    ("gift_wrap", FLAG_GIFT_WRAP),
)


def to_int32(value: int) -> int:
    """Wrap any Python arbitrary-precision int into signed 32-bit two's complement [-2^31, 2^31-1]."""
    masked = value & 0xFFFFFFFF
    return masked - 0x100000000 if masked & 0x80000000 else masked


def float64_bits(value: float) -> tuple[int, int, int]:
    """Return (sign_bit, exponent_11b, mantissa_52b) of an IEEE-754 binary64 float."""
    bits = struct.unpack(">Q", struct.pack(">d", value))[0]
    sign = (bits >> 63) & 1
    exponent = (bits >> 52) & 0x7FF
    mantissa = bits & ((1 << 52) - 1)
    return sign, exponent, mantissa


def count_matching_dicts(records: list[dict[str, bool]]) -> int:
    """Count SKUs that are in_stock AND prime AND on_sale using Python dicts."""
    count = 0
    for rec in records:
        if rec["in_stock"] and rec["prime"] and rec["on_sale"]:
            count += 1
    return count


def count_matching_bitmasks(masks: bytearray, required: int = FLAG_IN_STOCK | FLAG_PRIME | FLAG_ON_SALE) -> int:
    """Count SKUs matching all required bit flags in one bitwise AND per SKU."""
    count = 0
    for m in masks:
        if (m & required) == required:
            count += 1
    return count


def llm_weights_gb(params_billions: float, bits_per_weight: int) -> float:
    """Exact raw model weight footprint in decimal GB (params * bits / 8)."""
    return round((params_billions * 1e9 * (bits_per_weight / 8.0)) / 1e9, 1)


def quantize_int8_symmetric(vec: list[float]) -> tuple[bytes, float]:
    """Symmetric per-vector INT8 quantization: maps [-max_abs, +max_abs] into signed [-127, +127]."""
    max_abs = max((abs(x) for x in vec), default=0.0)
    scale = max_abs / 127.0 if max_abs > 0.0 else 1.0
    q = [max(-127, min(127, int(round(x / scale)))) for x in vec]
    return struct.pack(f"{len(q)}b", *q), scale


def dequantize_int8_symmetric(raw: bytes, scale: float) -> list[float]:
    q = struct.unpack(f"{len(raw)}b", raw)
    return [v * scale for v in q]


def quantize_binary_pack(vec: list[float]) -> int:
    """1-bit binary quantization: positive -> 1, non-positive -> 0, packed into an integer bitvector."""
    packed = 0
    for i, x in enumerate(vec):
        if x > 0.0:
            packed |= 1 << i
    return packed


def hamming_distance(a: int, b: int) -> int:
    """XOR + hardware POPCNT (int.bit_count) distance between two binary-quantized embeddings."""
    return (a ^ b).bit_count()


def cosine_similarity(a: list[float], b: list[float]) -> float:
    dot = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(y * y for y in b))
    return dot / (na * nb) if na > 0 and nb > 0 else 0.0
