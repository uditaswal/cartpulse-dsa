# PR audit 1 — "Process the order queue"

```python
def worker(orders: list):
    while orders:
        order = orders.pop(0)
        charge(order)
```

Find the trap. What happens with 200,000 queued orders?

<details><summary>Answer</summary>

`pop(0)` shifts every remaining element, so draining n orders is O(n²). Use `deque` and `popleft()`.
</details>
