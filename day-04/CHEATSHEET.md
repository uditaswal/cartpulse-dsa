# Day 4 — Static arrays, dynamic arrays and amortized resizing

| Operation | Cost | Why |
|---|---|---|
| Read `a[i]` | O(1) | address = start + i × slot size |
| Append with spare room | O(1) | write the next slot |
| Append when full | O(n) once | copy into a bigger block |
| Append, amortized (doubling) | O(1) | total copies stay under 2n |
| Insert or delete at the front or middle | O(n) | later elements shift |
| Slice `a[i:j]` in Python | O(j − i) | makes a copy |

**Rules of thumb**
- Queue from the front: use `collections.deque`, not `list.pop(0)`.
- Know the final size? Allocate it once.
- A slice inside a loop can turn O(n) into O(n²).

**Tell your agent:** "Orders are consumed from the front. Use an O(1) queue. State the cost of every operation inside the loop."
