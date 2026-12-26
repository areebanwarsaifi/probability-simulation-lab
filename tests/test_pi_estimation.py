"""Tests for Monte Carlo pi estimation."""

import unittest

from simulations import estimate_pi, simulate_pi_points
from simulations.pi_estimation import classify_point


class PiEstimationTest(unittest.TestCase):
    def test_quarter_circle_classification(self) -> None:
        self.assertTrue(classify_point(0, 0))
        self.assertTrue(classify_point(1, 0))
        self.assertTrue(classify_point(0, 1))
        self.assertFalse(classify_point(1, 1))

    def test_estimation_boundaries(self) -> None:
        self.assertEqual(estimate_pi(0, 10)["estimated_pi"], 0.0)
        self.assertEqual(estimate_pi(10, 10)["estimated_pi"], 4.0)

    def test_simulation_is_reproducible(self) -> None:
        first = simulate_pi_points(500, seed=42)
        second = simulate_pi_points(500, seed=42)

        self.assertEqual(first, second)

    def test_inside_and_outside_counts_add_to_total(self) -> None:
        inside, outside = simulate_pi_points(1_000, seed=7)

        self.assertEqual(len(inside) + len(outside), 1_000)
        self.assertTrue(all(x * x + y * y <= 1 for x, y in inside))
        self.assertTrue(all(x * x + y * y > 1 for x, y in outside))


if __name__ == "__main__":
    unittest.main()
