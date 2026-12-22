# Day 1 Curated Practice Problems (LeetCode)

> **Important mindset:** Getting a passing answer is the easy part — any AI agent can hand you working code and explain it in 5 seconds.
> Don't memorize solutions. Use these problems to test whether **you** can:
> 1. State the naive brute-force complexity (`O(n^2)`),
> 2. Identify the space-for-time trade-off (`O(n)` time / `O(n)` space), and
> 3. Spot hidden linear scans or memory traps if an agent writes the solution for you.

## Recommended Problems for Day 1 (Time & Space Complexity)

| # | Problem | Link | What to Focus On |
| --- | --- | --- | --- |
| 217 | **Contains Duplicate** | https://leetcode.com/problems/contains-duplicate/ | Exact CartPulse duplicate-order trade-off: nested loop `O(n^2)` vs sorting `O(n log n)` vs hash set `O(n)` |
| 1 | **Two Sum** | https://leetcode.com/problems/two-sum/ | Turning a pair-comparison `O(n^2)` scan into a single `O(n)` hash-map pass |
| 242 | **Valid Anagram** | https://leetcode.com/problems/valid-anagram/ | Comparing `O(n log n)` sort vs `O(n)` frequency table (`O(1)` fixed alphabet space) |
| 49 | **Group Anagrams** | https://leetcode.com/problems/group-anagrams/ | Hidden cost of sorting every string `O(n · k log k)` vs counting signature `O(n · k)` |
