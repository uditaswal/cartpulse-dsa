# Audit This Buggy AI PR #2 — Blowing Up RAM with Per-SKU Dicts & Raw FP32 Embeddings

## Scenario
An AI agent added SKU feature filtering and semantic product search for CartPulse's 200,000-SKU catalog. It works on 100 test items, then OOM-kills your 2 GB search pod in staging.

```python
# AI stored 8 boolean flags as a dict per SKU AND 1,536-dim embeddings as Python list[float]:
CATALOG = [
    {
        "sku_id": i,
        "flags": {"in_stock": True, "prime": True, "on_sale": False, "fragile": False,
                  "hazmat": False, "age_18": False, "digital": False, "gift_wrap": True},
        "embedding": [0.0123] * 1536,  # 1,536 Python float objects (~56 KB per SKU!)
    }
    for i in range(200_000)
]
```

## Your Audit Questions
1. Roughly how much RAM do 200,000 Python `dict[str, bool]` flag objects + `list[float]` embeddings consume compared to packed bitmasks + INT8/binary quantized vectors?
2. How much memory does switching the 8 flags to a 1-byte `bytearray` bitmask save?
3. How can you cut the 1,536-dim embedding footprint by **4× (INT8)** or **32× (1-bit binary)** while keeping top-k search quality high?

---

<details>
<summary>Reveal Answer & Fix</summary>

1. In CPython, each `float` object is 24 bytes plus an 8-byte list pointer (~32 B/dim = ~49 KB/vector → **~9.8 GB** for 200k SKUs!), plus ~70+ MB for 200k flag dicts.
2. Packing 8 flags into 1 byte (`bytearray(200_000)`) drops flag memory from ~53.4 MB to **0.21 MB (~260× less RAM)** and filters with `(mask & REQUIRED) == REQUIRED`.
3. **Fix:** Store embeddings in contiguous `INT8` bytes (`1,536 B` + 4 B scale = ~308 MB for 200k SKUs, >0.999 cosine) or 1-bit packed binary (`192 B` = **38.4 MB** total — **32× smaller than raw FP32**) for ultra-fast `XOR + POPCNT` candidate retrieval, then rescore the top 50 candidates with higher precision.
</details>
