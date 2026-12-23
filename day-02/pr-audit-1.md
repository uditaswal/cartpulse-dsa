# Audit This Buggy AI PR #1 — Column-Major Matrix Scan on CartPulse Analytics

## Scenario
An AI agent wrote a daily warehouse-by-SKU inventory report over a `2,000 × 2,000` matrix. Big-O is `O(R × C)`, tests pass, and the code looks clean — yet it runs **2–4× slower** than expected under load.

```python
def total_stock(warehouse_sku_grid: list[list[int]]) -> int:
    rows, cols = len(warehouse_sku_grid), len(warehouse_sku_grid[0])
    total = 0
    for c in range(cols):          # outer loop = column
        for r in range(rows):      # inner loop = row (jumps across lists every step!)
            total += warehouse_sku_grid[r][c]
    return total
```

## Your Audit Questions
1. Both loops visit the exact same `4,000,000` cells (`O(R × C)`). Why is this order significantly slower?
2. What hardware mechanism stops helping when you jump across rows on every iteration?
3. Fix it in 2 lines.

---

<details>
<summary>Reveal Answer & Fix</summary>

1. Rows are stored contiguously in memory. Jumping `grid[0][c]`, `grid[1][c]`, `grid[2][c]` chases a different list pointer on every inner step, destroying **spatial locality** and thrashing L1/L2 cache lines.
2. The **CPU hardware prefetcher** predicts sequential memory strides; strided pointer-chasing across 2,000 separate row objects defeats prefetching.
3. **Fix (row-major traversal):**
```python
def total_stock(warehouse_sku_grid: list[list[int]]) -> int:
    return sum(val for row in warehouse_sku_grid for val in row)
```
</details>
