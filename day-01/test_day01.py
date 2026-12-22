import unittest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from cartpulse.checkout import (
    find_duplicate_orders,
    has_duplicate_orders_fast,
    has_duplicate_orders_naive,
)


class TestDay01Checkout(unittest.TestCase):
    def test_matches_naive_on_edge_cases(self):
        cases = [[], ["A"], ["A", "B", "C"], ["A", "B", "A"], ["X", "X"]]
        for case in cases:
            self.assertEqual(has_duplicate_orders_naive(case), has_duplicate_orders_fast(case))

    def test_find_duplicate_orders_preserves_first_duplicate_order(self):
        self.assertEqual(find_duplicate_orders(["O1", "O2", "O1", "O3", "O2", "O1"]), ["O1", "O2"])


if __name__ == "__main__":
    unittest.main()
