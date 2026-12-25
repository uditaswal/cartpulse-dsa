import math
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from cartpulse.bits import (
    FLAG_IN_STOCK,
    FLAG_NAMES,
    FLAG_ON_SALE,
    FLAG_PRIME,
    cosine_similarity,
    count_matching_bitmasks,
    count_matching_dicts,
    dequantize_int8_symmetric,
    float64_bits,
    hamming_distance,
    llm_weights_gb,
    quantize_binary_pack,
    quantize_int8_symmetric,
    to_int32,
)


class TestDay03BitsAndQuantization(unittest.TestCase):
    def test_twos_complement_32bit_overflow(self):
        self.assertEqual(to_int32(2_147_483_647), 2_147_483_647)
        self.assertEqual(to_int32(2_147_483_647 + 1), -2_147_483_648)
        self.assertEqual(to_int32(-1), -1)

    def test_ieee754_float64_bits_and_penny_drift(self):
        sign, exp, mant = float64_bits(-0.5)
        self.assertEqual(sign, 1)
        self.assertEqual(exp, 1022)  # bias 1023 - 1 = 1022
        self.assertEqual(mant, 0)
        self.assertNotEqual(0.1 + 0.2, 0.3)

    def test_bitmask_matches_dict_filter_exactly(self):
        masks = bytearray(i & 0xFF for i in range(1024))
        recs = [{name: bool(i & bit) for name, bit in FLAG_NAMES} for i in range(1024)]
        self.assertEqual(
            count_matching_dicts(recs),
            count_matching_bitmasks(masks, FLAG_IN_STOCK | FLAG_PRIME | FLAG_ON_SALE),
        )
        self.assertEqual(count_matching_bitmasks(masks), 128)

    def test_llm_weight_math_and_embedding_quantization(self):
        self.assertEqual(llm_weights_gb(70, 32), 280.0)
        self.assertEqual(llm_weights_gb(70, 16), 140.0)
        self.assertEqual(llm_weights_gb(70, 8), 70.0)
        self.assertEqual(llm_weights_gb(70, 4), 35.0)

        v1 = [math.sin(i * 0.13) for i in range(1536)]
        v2 = [math.sin(i * 0.13 + 0.1) for i in range(1536)]
        q1, s1 = quantize_int8_symmetric(v1)
        q2, s2 = quantize_int8_symmetric(v2)
        self.assertEqual(len(q1), 1536)
        self.assertGreater(
            cosine_similarity(dequantize_int8_symmetric(q1, s1), dequantize_int8_symmetric(q2, s2)),
            0.99,
        )
        self.assertLess(hamming_distance(quantize_binary_pack(v1), quantize_binary_pack(v2)), 100)


if __name__ == "__main__":
    unittest.main()
