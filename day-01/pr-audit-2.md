# Audit This Buggy AI PR #2 — Recursive Order Summary & Immutable List Copy

## Scenario
An AI agent refactored a CartPulse batch-export helper to look "functional and clean":

```python
def collect_high_value(orders: list[dict], threshold: float, idx: int = 0, acc: list[str] = []) -> list[str]:
    if idx >= len(orders):
        return acc
    item = orders[idx]
    next_acc = acc + [item["id"]] if item["total"] >= threshold else acc
    return collect_high_value(orders, threshold, idx + 1, next_acc)
```

## Your Audit Questions
Find **all 3 production bugs** hidden in those 6 lines (hint: time complexity, stack space, and a classic Python footgun).

---

<details>
<summary>Reveal Answer & Fix</summary>

1. **`O(n^2)` time + memory churn:** `acc + [item["id"]]` allocates a brand-new list copying every previous element on every matching order.
2. **`O(n)` call-stack space → `RecursionError`:** Python's default recursion limit is ~1,000 frames; a batch of 1,500 orders crashes production immediately.
3. **Mutable default argument (`acc: list[str] = []`):** Shared across calls if mutated, a classic Python bug.

**Fix (`O(n)` time, `O(k)` output space, `O(1)` stack space):**
```python
def collect_high_value(orders: list[dict], threshold: float) -> list[str]:
    return [o["id"] for o in orders if o["total"] >= threshold]
```
</details>
