import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from cartpulse.arrays import DynamicArray, copies_for, drain_deque, drain_list  # noqa: E402


class Day04(unittest.TestCase):
    def test_append_and_index(self):
        a = DynamicArray()
        for i in range(100):
            a.append(i)
        self.assertEqual((a[0], a[99], a.size, a.capacity), (0, 99, 100, 128))
        with self.assertRaises(IndexError):
            a[100]

    def test_doubling_copies_stay_linear(self):
        for n in (10, 1_000, 10_000):
            self.assertLess(copies_for(n, lambda c: c * 2), 2 * n)

    def test_one_slot_growth_is_quadratic(self):
        self.assertEqual(copies_for(1_000, lambda c: c + 1), 999 * 1_000 // 2)

    def test_both_queues_agree(self):
        self.assertEqual(drain_list(1_000), drain_deque(1_000))


if __name__ == "__main__":
    unittest.main()
