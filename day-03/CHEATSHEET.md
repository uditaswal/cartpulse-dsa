# Day 3 Cheat Sheet — Bits, Numeric Representation & Quantization Foundations

## 1. Signed Integers & Two's Complement
- Hardware represents signed integers in **two's complement**: flip all bits and add 1 (`-x == (~x) + 1`).
- **32-bit signed range:** `[-2,147,483,648, +2,147,483,647]`. Adding `1` to `INT32_MAX` silently wraps negative in C/SQL `INT4`/Rust release builds!
- **Rule:** Use 64-bit `BIGINT` (`int64`) for financial totals, counters, and Unix millisecond timestamps (32-bit Unix seconds overflow in Year 2038).

## 2. IEEE-754 Floating-Point & Why Money Never Uses Floats
- Binary64 (`float` in Python/JS): `1` sign bit + `11` exponent bits + `52` mantissa bits.
- `0.1` is an infinite repeating fraction in base-2 (`0.0001100110011...`), so `0.1 + 0.2 == 0.30000000000000004`.
- **Precision gap:** Above $2^{53}$ (`9,007,199,254,740,992`, `Number.MAX_SAFE_INTEGER` in JS), floats cannot even represent consecutive integers — 64-bit Snowflake IDs silently corrupt in JS JSON!
- **Rule:** Store money as integer smallest currency units (`amount_cents: int`) and serialize 64-bit IDs as strings in JSON APIs.

## 3. Bitmasks & Compact Bit-Packing
- 8 boolean SKU flags stored as a Python `dict[str, bool]` take ~`53.4 MB` for 200k SKUs.
- Packed into 1 byte (`bytearray` bitmask), 200k SKUs take **0.21 MB** (**~260× less RAM**) and check multiple flags in ONE CPU bitwise AND: `(mask & REQUIRED) == REQUIRED`.

## 4. AI Era Quantization Math (FP32 → BF16 → INT8 → INT4 → 1-Bit)
| Format | Bits | 70B LLM Weights | 1,536-d Vector | Key Trade-off |
| --- | --- | --- | --- | --- |
| **FP32** | 32 | 280 GB | 6,144 B | Training master weights; 4× too big for inference |
| **FP16 / BF16** | 16 | 140 GB | 3,072 B | BF16 keeps FP32 exponent range (no NaN overflow) |
| **INT8** | 8 | 70 GB | 1,540 B | 4× smaller, >0.999 cosine preservation on embeddings |
| **INT4** | 4 | 35 GB | 772 B | 8× smaller — fits 70B model on 1 high-VRAM GPU |
| **1-Bit Binary** | 1 | — | 192 B | **32× smaller** vector search via `XOR + POPCNT` |

## 5. Bit-Safe Prompt Template for Your AI Agent
```text
Implement CartPulse catalog pricing, feature flags, and vector search:
- Store all money in integer cents (int64 / BIGINT); never use float for currency or tax sums.
- Serialize 64-bit Snowflake/order IDs as strings in JSON so JavaScript IEEE-754 does not truncate > 2^53.
- Pack the 8 SKU boolean feature flags into a 1-byte bitmask (bytearray/uint8) rather than per-SKU dicts.
- Quantize 1,536-dim search embeddings to INT8 (or 1-bit binary first-stage + FP16 rescore) to cut RAM 4x-32x.
```
