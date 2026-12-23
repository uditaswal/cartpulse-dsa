"""Day 2: Memory Hierarchy, CPU Cache Lines & Contiguous vs Pointer-Chasing Layouts in CartPulse.

Demonstrates why two O(n) algorithms with identical Big-O can differ dramatically in wall-clock
speed depending on spatial locality (row-major vs column-major) and contiguous typed buffers vs
scattered Python object dicts.
"""
from __future__ import annotations

from array import array
from dataclasses import dataclass


@dataclass(slots=True)
class PriceRow:
    sku_id: int
    price_cents: int
    discount_bps: int


def sum_row_major(grid: list[list[int]]) -> int:
    """Contiguous row-by-row traversal (cache-friendly spatial locality): O(R * C)."""
    total = 0
    for row in grid:
        for val in row:
            total += val
    return total


def sum_col_major(grid: list[list[int]]) -> int:
    """Strided column-by-column traversal (cache-unfriendly pointer hops): O(R * C)."""
    rows = len(grid)
    if rows == 0:
        return 0
    cols = len(grid[0])
    total = 0
    for c in range(cols):
        for r in range(rows):
            total += grid[r][c]
    return total


def sum_dict_records(records: list[dict[str, int]]) -> int:
    """Scattered heap dict objects (pointer chasing + hash lookup per item): O(n)."""
    total = 0
    for rec in records:
        total += rec["price_cents"]
    return total


def sum_contiguous_array(prices: array) -> int:
    """Packed contiguous 64-bit integer buffer (array('q')): O(n) with tight spatial locality."""
    return sum(prices)
