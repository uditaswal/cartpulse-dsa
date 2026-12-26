# PR audit 2 — "Batch the recommendations"

```python
def batches(items: list, size: int = 100):
    while items:
        yield items[:size]
        items = items[size:]
```

Find the trap.

<details><summary>Answer</summary>

`items[size:]` copies the whole remainder on every batch: O(n² / size). Walk an index instead:
`for start in range(0, len(items), size): yield items[start:start + size]`.
</details>
