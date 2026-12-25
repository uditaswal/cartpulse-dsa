#!/usr/bin/env python3
"""Day 3 runnable $0 benchmark: bitmask packing, IEEE-754 float drift, and AI embedding quantization."""
from __future__ import annotations

import math
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from cartpulse.bits import (
    FLAG_IN_STOCK,
    FLAG_NAMES,
    FLAG_ON_SALE,
    FLAG_PRIME,
    cosine_similarity,
    count_matching_bitmasks,
    count_matching_dicts,
    dequantize_int8_symmetric,
    hamming_distance,
    llm_weights_gb,
    quantize_binary_pack,
    quantize_int8_symmetric,
    to_int32,
)


def main() -> None:
    print("CartPulse Day 3 Benchmark — Bits, Floats & AI Quantization")
    print("=" * 78)

    # 1. Two's complement 32-bit overflow + IEEE-754 float penny drift
    cents = 2_147_483_647
    wrapped = to_int32(cents + 1)
    float_sum = 0.0
    for _ in range(100_000):
        float_sum += 0.10
    int_cents = 10 * 100_000
    print(f"1) 32-bit signed overflow : 2,147,483,647 + 1 -> {wrapped:,} (wraps negative!)")
    print(f"   IEEE-754 float drift   : 0.1 + 0.2 = {0.1 + 0.2:.17f} | 100k x $0.10 = ${float_sum:.12f} vs exact ${int_cents / 100:.2f}")
    print("-" * 78)

    # 2. Bitmask bytearray vs list[dict[str, bool]] across 200,000 SKUs
    n = 200_000
    masks = bytearray(i & 0xFF for i in range(n))
    records = [{name: bool((i & bit)) for name, bit in FLAG_NAMES} for i in range(n)]

    t0 = time.perf_counter()
    c_dict = count_matching_dicts(records)
    ms_dict = (time.perf_counter() - t0) * 1000.0

    t0 = time.perf_counter()
    c_mask = count_matching_bitmasks(masks, FLAG_IN_STOCK | FLAG_PRIME | FLAG_ON_SALE)
    ms_mask = (time.perf_counter() - t0) * 1000.0
    assert c_dict == c_mask == 25_000

    dict_mb = (sys.getsizeof(records) + n * sys.getsizeof(records[0])) / (1024 * 1024)
    mask_mb = sys.getsizeof(masks) / (1024 * 1024)
    print(f"2) 200,000 SKUs x 8 feature flags (matching = {c_mask:,}):")
    print(f"   list[dict[str, bool]]  : {ms_dict:6.1f} ms | ~{dict_mb:5.2f} MB RAM")
    print(f"   Packed 1-byte bitmasks : {ms_mask:6.1f} ms | ~{mask_mb:5.2f} MB RAM ({dict_mb / mask_mb:.0f}x less RAM!)")
    print("-" * 78)

    # 3. AI Era: 70B LLM weight sizing + 1,536-dim embedding quantization
    print("3) 70B-Parameter LLM raw weights:")
    print(f"   FP32: {llm_weights_gb(70, 32):.0f} GB | FP16/BF16: {llm_weights_gb(70, 16):.0f} GB | INT8: {llm_weights_gb(70, 8):.0f} GB | INT4: {llm_weights_gb(70, 4):.0f} GB (8x smaller)")

    dims = 1536
    v1 = [math.sin(i * 0.13) * 0.8 + math.cos(i * 0.07) * 0.2 for i in range(dims)]
    v2 = [math.sin(i * 0.13 + 0.2) * 0.8 + math.cos(i * 0.07) * 0.2 for i in range(dims)]
    q1, s1 = quantize_int8_symmetric(v1)
    q2, s2 = quantize_int8_symmetric(v2)
    cos_fp32 = cosine_similarity(v1, v2)
    cos_int8 = cosine_similarity(dequantize_int8_symmetric(q1, s1), dequantize_int8_symmetric(q2, s2))

    b1, b2 = quantize_binary_pack(v1), quantize_binary_pack(v2)
    hdist = hamming_distance(b1, b2)
    fp32_bytes = dims * 4
    int8_bytes = len(q1) + 4
    bin_bytes = dims // 8
    print(f"   1,536-dim vector size  : FP32={fp32_bytes:,} B | INT8={int8_bytes:,} B ({fp32_bytes/int8_bytes:.2f}x smaller, cos={cos_int8:.5f} vs {cos_fp32:.5f})")
    print(f"                            1-bit Binary={bin_bytes} B ({fp32_bytes/bin_bytes:.0f}x smaller, Hamming={hdist}/{dims} bits)")
    print("=" * 78)


if __name__ == "__main__":
    main()
