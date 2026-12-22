#!/usr/bin/env python3
"""Day 1 runnable benchmark: O(n^2) nested loop vs O(n) hash set on CartPulse orders."""
from __future__ import annotations

import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from cartpulse.checkout import has_duplicate_orders_fast, has_duplicate_orders_naive


def run_benchmark() -> None:
    print("CartPulse Checkout Duplicate-Order Benchmark (worst case: no duplicates)")
    print("-" * 74)
    print(f"{'Batch Size (n)':>15} | {'O(n^2) Naive':>14} | {'O(n) HashSet':>14} | {'Speedup':>10}")
    print("-" * 74)
    for n in (500, 2_000, 5_000, 10_000):
        orders = [f"ORD-{i:06d}" for i in range(n)]

        t0 = time.perf_counter()
        assert has_duplicate_orders_naive(orders) is False
        t_naive = (time.perf_counter() - t0) * 1000.0

        t0 = time.perf_counter()
        assert has_duplicate_orders_fast(orders) is False
        t_fast = (time.perf_counter() - t0) * 1000.0

        speedup = t_naive / max(t_fast, 1e-6)
        print(f"{n:>15,} | {t_naive:>11.2f} ms | {t_fast:>11.3f} ms | {speedup:>8.0f}x")
    print("-" * 74)


if __name__ == "__main__":
    run_benchmark()
