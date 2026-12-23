# Audit This Buggy AI PR #2 — 500,000 Dict Objects Blowing Up Container RAM

## Scenario
An AI agent loaded 500,000 product prices into a FastAPI worker using a list of Python dicts so checkout could sum prices in memory. The container has a `256 MB` RAM limit and starts OOM-killing under traffic.

```python
prices_cache = [
    {"sku_id": i, "price_cents": price, "currency": "INR"}
    for i, price in enumerate(raw_prices)
]
```

## Your Audit Questions
1. Roughly how much RAM does 500,000 `dict` objects consume vs a contiguous `array('q')` of 500,000 64-bit integers?
2. Why is summing `rec["price_cents"]` across `list[dict]` also much slower than summing a packed `array('q')`?
3. How do you redesign this in Python (Struct of Arrays / columnar layout)?

---

<details>
<summary>Reveal Answer & Fix</summary>

1. Each small Python `dict` costs ~184–232 bytes (+ pointer + boxed `int` objects) → **~100+ MB** just for 500k records, whereas `array('q')` uses `500,000 × 8 bytes ≈ 3.8 MB` (**~25× smaller!**).
2. Every iteration chases a heap pointer to a `dict`, hashes `"price_cents"`, looks up the bucket, and unboxes a Python `int` — zero cache-line packing.
3. **Fix (columnar / contiguous buffer):** Store `price_cents = array('q', raw_prices)` (3.8 MB contiguous RAM) and index by integer `sku_id`.
</details>
