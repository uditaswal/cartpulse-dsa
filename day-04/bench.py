"""Day 4 benchmark: growth policy and the front-of-list trap. Run: python3 day-04/bench.py"""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from cartpulse.arrays import copies_for, drain_deque, drain_list  # noqa: E402


def timed(fn, n: int) -> float:
    best = float("inf")
    for _ in range(3):
        start = time.perf_counter()
        fn(n)
        best = min(best, time.perf_counter() - start)
    return best * 1000


if __name__ == "__main__":
    n = 10_000
    print(f"1) Elements copied while appending {n:,} orders")
    print(f"   grow by one slot : {copies_for(n, lambda c: c + 1):>12,}")
    print(f"   double when full : {copies_for(n, lambda c: c * 2):>12,}")
    for orders in (20_000, 200_000):
        slow, fast = timed(drain_list, orders), timed(drain_deque, orders)
        print(f"2) Drain {orders:,} orders: list.pop(0) {slow:,.1f} ms | deque.popleft() {fast:,.1f} ms | {slow / fast:,.0f}x")
