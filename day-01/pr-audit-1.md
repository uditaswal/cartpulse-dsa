# Audit This Buggy AI PR #1 — Promo-Code Deduplication

## Scenario
You asked an AI coding agent to prevent a customer from applying the same coupon twice during bulk checkout import. The agent opened this PR, and all 15 unit tests passed in `0.4 ms`.

```python
def unique_coupons(coupons: list[str]) -> list[str]:
    result: list[str] = []
    for code in coupons:
        normalized = code.strip().upper()
        if normalized not in result:
            result.append(normalized)
    return result
```

## Your Audit Questions
1. What is the **actual** Time Complexity of `unique_coupons` when `len(coupons) = 100,000`?
2. Why did unit tests on 20 coupons hide the bug?
3. Write the exact **2-line complexity constraint** you would give the agent to fix it while preserving order.

---

<details>
<summary>Reveal Answer & Fix</summary>

1. **`O(n^2)` time:** `normalized not in result` performs a linear scan over the `list` on every iteration (`1 + 2 + ... + n ≈ n^2 / 2`). At `n = 100,000`, that is ~5 billion string comparisons.
2. At `n = 20`, `n^2 / 2 = 200` comparisons — under 0.1 ms, completely invisible in unit tests.
3. **Fix (`O(n)` time, `O(n)` space, order-preserving):**
```python
def unique_coupons(coupons: list[str]) -> list[str]:
    seen: set[str] = set()
    result: list[str] = []
    for code in coupons:
        normalized = code.strip().upper()
        if normalized not in seen:
            seen.add(normalized)
            result.append(normalized)
    return result
```
</details>
