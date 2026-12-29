import unittest
from fractions import Fraction

from shiftmind_lab.core import (
    FAIR_N, SPECTUNE_N, active_fraction, counts_consistent_with_rounded_pct,
    data_yield, fair_correct, intersection_bounds, pooled, recovered_bounds,
    specialist_top20_correct, specialist_top20_gap_items, spectune_correct,
    toy_loop_active_passes, wilson,
)


class TestCounts(unittest.TestCase):
    def test_spectune_count_unique(self):
        self.assertEqual(spectune_correct(), 479)

    def test_fair_count_unique(self):
        self.assertEqual(fair_correct(), 451)

    def test_errors(self):
        self.assertEqual(SPECTUNE_N - spectune_correct(), 45)
        self.assertEqual(FAIR_N - fair_correct(), 49)

    def test_pooled_matches_overall(self):
        k, n, pct = pooled()
        self.assertEqual((k, n), (930, 1024))
        self.assertEqual(pct, Fraction(93000, 1024))
        # rounds to the reported 90.82, unlike the simple average 90.805
        self.assertAlmostEqual(float(pct), 90.8203125)
        self.assertEqual(
            counts_consistent_with_rounded_pct(Fraction(9082, 100), 1024), [930])

    def test_gap_items_unique(self):
        self.assertEqual(specialist_top20_gap_items(), 21)
        self.assertEqual(specialist_top20_correct(), 458)

    def test_specialist_misses(self):
        self.assertEqual(SPECTUNE_N - specialist_top20_correct(), 66)


class TestBounds(unittest.TestCase):
    def test_intersection_bounds(self):
        self.assertEqual(intersection_bounds(), (413, 458))

    def test_recovered_bounds(self):
        self.assertEqual(recovered_bounds(), (21, 66))

    def test_recovered_share_of_misses_min(self):
        lo, _ = recovered_bounds()
        self.assertEqual(Fraction(lo, 66), Fraction(7, 22))


class TestRatios(unittest.TestCase):
    def test_data_yield(self):
        self.assertAlmostEqual(float(data_yield()) * 100, 5.9429, places=3)

    def test_active_fraction(self):
        self.assertEqual(active_fraction(), Fraction(3, 88))

    def test_toy_loops(self):
        self.assertEqual([toy_loop_active_passes(l) for l in (2, 4, 8)],
                         [12, 24, 48])


class TestWilson(unittest.TestCase):
    def test_spectune_interval(self):
        lo, hi = wilson(479, 524)
        self.assertAlmostEqual(lo * 100, 88.70, places=1)
        self.assertAlmostEqual(hi * 100, 93.52, places=1)

    def test_intervals_overlap(self):
        s = wilson(479, 524)
        f = wilson(451, 500)
        self.assertLess(f[0], s[1])
        self.assertLess(s[0], f[1])


if __name__ == "__main__":
    unittest.main()
