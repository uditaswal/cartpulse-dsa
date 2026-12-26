# CartPulse — DSA for the AI Era (34-Day Python Companion Repo)

> **Think like an engineer. Let AI agents type the boilerplate.**

This is the official companion repository for the **DSA for the AI Era** YouTube series.
While the videos teach every concept code-agnostically with side-by-side Pseudocode, Python, and JavaScript examples, this repository maintains one clean, runnable **Python** codebase (`cartpulse/`) that grows day by day into a real e-commerce catalog & checkout engine.

## What You Get Every Day

Each day (`day-01/`, `day-02/`, `day-03/`, …) contains:
- **`CHEATSHEET.md`** — 1-page complexity, memory & prompting cheat sheet
- **`bench.py`** — runnable benchmark proving the real-world speed & memory difference (zero third-party dependencies)
- **`pr-audit-1.md` & `pr-audit-2.md`** — 2 realistic "Audit this buggy AI PR" exercises
- **`quiz.py`** — interactive terminal quiz with explanations (`python3 day-03/quiz.py`)
- **`LEETCODE.md`** — curated LeetCode practice problems for that topic

> **How to use the practice problems:** Getting a passing answer is the easy part — any AI agent can write working code and explain it in 5 seconds. Use these problems to test whether **you** can spot the bottleneck, pick the right data structure, and audit the agent's time & space trade-offs.

## Quickstart

```bash
git clone https://github.com/uditaswal/cartpulse-dsa.git
cd cartpulse-dsa

# Day 1 — Time & Space Complexity
python3 day-01/bench.py
python3 -m unittest discover -s day-01 -v

# Day 2 — Memory Hierarchy, CPU Caches & Contiguous Arrays
python3 day-02/bench.py
python3 -m unittest discover -s day-02 -v

# Day 3 — Bits, IEEE-754 Floats, Bitmasks & AI Quantization
python3 day-03/bench.py
python3 day-03/quiz.py
python3 -m unittest discover -s day-03 -v

# Day 4 — Static Arrays, Dynamic Arrays & Amortized Resizing
python3 day-04/bench.py
python3 day-04/quiz.py
python3 -m unittest discover -s day-04 -v
```

## Course Progress

| Day | Topic | Folder |
| --- | --- | --- |
| **Day 1** | Time & Space Complexity Beyond Textbook Big-O | [`day-01/`](day-01/) |
| **Day 2** | Memory Hierarchy, CPU Caches & Why Big-O Lies in Practice | [`day-02/`](day-02/) |
| **Day 3** | Bits, Numeric Representation & Quantization Foundations | [`day-03/`](day-03/) |
| **Day 4** | Static Arrays, Dynamic Arrays & Amortized Resizing | [`day-04/`](day-04/) |
| **Day 5** | Linked Lists & Pointer Costs *(coming next)* | — |
