# Day 2 Cheat Sheet — Memory Hierarchy, CPU Caches & Why Big-O Lies

## 1. Latency Ladder (Why Hardware Dominates Big-O Constants)

| Memory Level | Typical Latency | Relative Cost | Analogy |
| --- | ---: | ---: | --- |
| **CPU Register** | ~0.3 ns | 1× | Thought in your head |
| **L1 Cache** (32–64 KB/core) | ~1 ns | 3× | Paper in your hand |
| **L2 Cache** (256 KB–1 MB) | ~4 ns | 13× | Notebook on your desk |
| **L3 Cache** (16–64 MB shared) | ~15 ns | 50× | Bookshelf across the room |
| **Main RAM (DRAM)** | ~100 ns | **330×** | Walking to the library |
| **NVMe SSD** | ~100,000 ns (100 µs) | **330,000×** | Driving across town |

## 2. The 64-Byte Cache Line Rule
- CPUs **never** fetch 1 single byte from RAM — they fetch a contiguous **64-byte cache line** (8 contiguous 64-bit ints at once!).
- **Spatial locality:** Reading `a[0], a[1], a[2]...` in order gets 7 "free" L1 cache hits per RAM fetch + triggers the **hardware prefetcher**.
- **Pointer chasing:** Linked lists, trees of heap objects, and `list[dict]` scatter pointers across RAM — every step risks a **100 ns cache miss**.

## 3. Array of Structs (AoS) vs Struct of Arrays (SoA)
- **AoS (`list[dict]`):** Great when you touch *all* fields of 1 item; terrible when scanning 1 field (`price_cents`) across 500k items.
- **SoA (contiguous `array('q')` / NumPy / Arrow / Parquet):** Packs one column contiguously → **5–15× faster scans & 10–25× smaller RAM**.

## 4. Old Engineering → AI Era Connection
- **LLM inference (decode phase) is memory-bandwidth bound, NOT compute (FLOPs) bound:** Generating each new token reads billions of model weights from **GPU HBM** into tiny on-chip **SRAM**.
- **FlashAttention** tiles Q, K, V blocks to stay inside fast GPU SRAM instead of round-tripping the huge `L × L` attention matrix to HBM.
- **Contiguous tensors** (`torch.Tensor.contiguous()`) exist for the exact same reason as row-major arrays.

## 5. Cache-Aware Prompt Template for Your AI Agent
```text
Implement batch price aggregation for 500,000 CartPulse SKUs.
Constraints:
- Store numeric columns in contiguous typed buffers (array('q') or NumPy/Float32Array), NOT list[dict].
- Traverse 2D matrices in row-major order to preserve CPU cache-line locality.
- Measure both runtime (ms) and memory footprint (MB) in a benchmark.
```
