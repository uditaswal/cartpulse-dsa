#!/usr/bin/env python3
"""Day 2 runnable benchmark: CPU cache locality & contiguous memory layout in CartPulse."""
from __future__ import annotations

from array import array
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from cartpulse.catalog_matrix import (
    sum_col_major,
    sum_contiguous_array,
    sum_dict_records,
    sum_row_major,
)


def main() -> None:
    print("CartPulse Day 2 Benchmark — Same Big-O, Very Different Real Speed")
    print("=" * 76)

    # 1. Row-major vs Column-major on a 2,000 x 2,000 price matrix (4,000,000 cells, both O(R*C))
    size = 2000
    grid = [[(r + c) & 255 for c in range(size)] for r in range(size)]

    t0 = time.perf_counter()
    s_row = sum_row_major(grid)
    ms_row = (time.perf_counter() - t0) * 1000.0

    t0 = time.perf_counter()
    s_col = sum_col_major(grid)
    ms_col = (time.perf_counter() - t0) * 1000.0
    assert s_row == s_col

    print(f"1) 2,000 x 2,000 Matrix (4M cells, BOTH O(n)):")
    print(f"   Row-major (cache-friendly) : {ms_row:8.1f} ms")
    print(f"   Col-major (strided hops)   : {ms_col:8.1f} ms  ({ms_col / max(ms_row, 1e-6):.1f}x slower!)")
    print("-" * 76)

    # 2. List of scattered dicts vs contiguous packed array('q') on 500,000 SKUs (both O(n))
    n = 500_000
    records = [{"sku_id": i, "price_cents": (i * 17) % 10_000} for i in range(n)]
    packed = array("q", ((i * 17) % 10_000 for i in range(n)))

    t0 = time.perf_counter()
    s_dict = sum_dict_records(records)
    ms_dict = (time.perf_counter() - t0) * 1000.0

    t0 = time.perf_counter()
    s_arr = sum_contiguous_array(packed)
    ms_arr = (time.perf_counter() - t0) * 1000.0
    assert s_dict == s_arr

    dict_mb = (sys.getsizeof(records) + n * sys.getsizeof(records[0])) / (1024 * 1024)
    arr_mb = packed.buffer_info()[1] * packed.itemsize / (1024 * 1024)
    print(f"2) 500,000 CartPulse SKUs (BOTH O(n)):")
    print(f"   Scattered list[dict]       : {ms_dict:8.1f} ms  (~{dict_mb:5.1f} MB RAM)")
    print(f"   Contiguous array('q')      : {ms_arr:8.1f} ms  (~{arr_mb:5.1f} MB RAM, {ms_dict / max(ms_arr, 1e-6):.1f}x faster!)")
    print("=" * 76)


if __name__ == "__main__":
    main()
