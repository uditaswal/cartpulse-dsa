# Day 1 Cheat Sheet — Time & Space Complexity

## 1. The 5 Production Complexity Classes

| Class | Name | At `n = 100,000` | CartPulse Example |
| --- | --- | ---: | --- |
| `O(1)` | Constant | 1 step | Look up a product by ID in a `dict` |
| `O(log n)` | Logarithmic | ~17 steps | Binary search a sorted price list |
| `O(n)` | Linear | 100,000 steps | Sum every item in a shopping cart |
| `O(n log n)` | Linearithmic | ~1.7M steps | Sort search results by rating |
| `O(n^2)` | Quadratic | **10 BILLION steps** | Compare every order against every order |

## 2. Worst vs Average vs Amortized
- **Worst case (`O`):** What happens when an attacker or edge case hits your worst path.
- **Amortized `O(1)`:** Appending to a dynamic array (`list.append`) occasionally triggers an `O(n)` resize/copy, but doubling capacity spreads that cost across the next `n` appends.
- **Auxiliary Space:** Extra memory *your algorithm* allocates (including recursion call-stack frames!), separate from the input itself.

## 3. Old Engineering → AI Era Connection
- **Transformer Self-Attention is `O(L^2)`** in prompt length `L` (every token attends to every earlier token → `L × L` attention matrix).
- **KV Cache is a Space-for-Time trade-off:** Store past Key/Value vectors in `O(L)` GPU memory so generating the next token avoids recomputing the entire prompt.
- **FlashAttention & Sliding-Window Attention** exist specifically to beat the `O(L^2)` memory/compute cliff.

## 4. Complexity-Bounded Prompt Template for Your AI Agent
```text
Implement duplicate-order detection for CartPulse checkout.
Constraints:
- Expected batch size: up to 500,000 order IDs.
- Must run in O(n) time and O(n) auxiliary space using a set/hash lookup.
- Do NOT use nested loops, `in list`, or recursive functions.
- Include a benchmark test for n = 50,000.
```

## 5. Three Silent PR Red Flags to Catch in AI-Generated Code
1. **Hidden linear scan inside a loop:** `if x in seen_list:` (Python) or `arr.includes(x)` (JS) inside a `for` loop → silent `O(n^2)`.
2. **Accidental full-array/string copies:** `acc = acc + [item]` or `[...acc, item]` inside a loop/reducer → silent `O(n^2)` time + GC churn.
3. **Unbounded recursion or unbounded caches:** Missing depth limits or in-memory dicts with no eviction policy.
