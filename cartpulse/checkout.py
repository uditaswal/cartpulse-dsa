"""Day 1: Duplicate-order detection in CartPulse checkout.

Compares the naive O(n^2) nested-loop check (which passes small unit tests in
milliseconds but melts production) against the O(n) hash-set check.
"""
from __future__ import annotations

from collections.abc import Sequence


def has_duplicate_orders_naive(order_ids: Sequence[str]) -> bool:
    """O(n^2) time, O(1) auxiliary space. Avoid on large batches."""
    n = len(order_ids)
    for i in range(n):
        for j in range(i + 1, n):
            if order_ids[i] == order_ids[j]:
                return True
    return False


def has_duplicate_orders_fast(order_ids: Sequence[str]) -> bool:
    """O(n) average time, O(n) auxiliary space using a hash set."""
    seen: set[str] = set()
    for oid in order_ids:
        if oid in seen:
            return True
        seen.add(oid)
    return False


def find_duplicate_orders(order_ids: Sequence[str]) -> list[str]:
    """Return every duplicate order ID in order of first duplicate appearance (O(n) time & space)."""
    seen: set[str] = set()
    dups: list[str] = []
    recorded: set[str] = set()
    for oid in order_ids:
        if oid in seen:
            if oid not in recorded:
                dups.append(oid)
                recorded.add(oid)
        else:
            seen.add(oid)
    return dups
