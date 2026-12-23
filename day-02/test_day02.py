import unittest
from array import array
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from cartpulse.catalog_matrix import (
    sum_col_major,
    sum_contiguous_array,
    sum_dict_records,
    sum_row_major,
)


class TestDay02MemoryLocality(unittest.TestCase):
    def test_row_and_col_major_match(self):
        grid = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
        self.assertEqual(sum_row_major(grid), 45)
        self.assertEqual(sum_col_major(grid), 45)

    def test_dict_and_contiguous_array_match(self):
        recs = [{"sku_id": i, "price_cents": i * 10} for i in range(100)]
        packed = array("q", (i * 10 for i in range(100)))
        self.assertEqual(sum_dict_records(recs), sum_contiguous_array(packed))


if __name__ == "__main__":
    unittest.main()
