# Day 3 Practice Problems — Bits, Two's Complement & Bitmasks

> **Getting the answer is the easy part.** Any AI coding agent can write a passing bitwise trick in five seconds. Use these problems to test whether **you** understand two's complement overflow, `XOR + POPCNT` hardware instructions, bitmask state compression, and IEEE-754 precision limits when auditing production & AI code.

## Curated LeetCode Problems for Day 3

| # | Problem | Link | Systems / AI Angle to Focus On |
| --- | --- | --- | --- |
| 191 | **Number of 1 Bits** | https://leetcode.com/problems/number-of-1-bits/ | Hardware `POPCNT` (`n & (n - 1)` Kernighan trick) — the exact core of binary embedding Hamming distance |
| 461 | **Hamming Distance** | https://leetcode.com/problems/hamming-distance/ | `XOR + POPCNT` similarity metric used in 32× compressed 1-bit vector search |
| 136 | **Single Number** | https://leetcode.com/problems/single-number/ | `XOR` cancellation invariant (`a ^ a == 0`) used in RAID parity & error checks |
| 371 | **Sum of Two Integers** | https://leetcode.com/problems/sum-of-two-integers/ | Carry propagation & why Python needs a 32-bit mask (`0xFFFFFFFF`) to simulate signed two's complement |
| 190 | **Reverse Bits** | https://leetcode.com/problems/reverse-bits/ | Bit-level shifting & masking across fixed-width 32-bit registers |
