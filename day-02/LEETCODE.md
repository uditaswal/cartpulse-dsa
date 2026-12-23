# Day 2 Curated Practice Problems (LeetCode)

> **Important mindset:** Getting a passing answer is the easy part — any AI agent can hand you working code and explain it in 5 seconds.
> Use these problems to think about **memory layout, in-place contiguous scans, and avoiding unnecessary allocations** (not just passing Big-O).

## Recommended Problems for Day 2 (Memory Layout, Matrices & Locality)

| # | Problem | Link | What to Focus On |
| --- | --- | --- | --- |
| 238 | **Product of Array Except Self** | https://leetcode.com/problems/product-of-array-except-self/ | Linear contiguous passes with `O(1)` extra space (no extra prefix/suffix arrays) |
| 48 | **Rotate Image** | https://leetcode.com/problems/rotate-image/ | In-place 2D matrix transpose + row reverse without allocating a second matrix |
| 73 | **Set Matrix Zeroes** | https://leetcode.com/problems/set-matrix-zeroes/ | Using first row/col as `O(1)` in-place markers vs allocating extra sets |
| 283 | **Move Zeroes** | https://leetcode.com/problems/move-zeroes/ | Single sequential in-place write pointer preserving cache locality |
