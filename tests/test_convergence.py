"""Tests for cumulative coin toss convergence."""

import unittest

from simulations import calculate_coin_toss_convergence


class ConvergenceTest(unittest.TestCase):
    def test_convergence_columns_and_trial_count(self) -> None:
        convergence = calculate_coin_toss_convergence(100, seed=42)

        self.assertEqual(
            convergence["Trial"].tolist(),
            list(range(1, 101)),
        )
        self.assertEqual(len(convergence), 100)
        self.assertEqual(
            convergence["Theoretical Probability"].tolist(),
            [0.5] * 100,
        )

    def test_cumulative_probability_and_error_are_consistent(self) -> None:
        convergence = calculate_coin_toss_convergence(50, seed=7)

        for _, row in convergence.iterrows():
            probability = row["Cumulative Experimental Probability"]
            self.assertGreaterEqual(probability, 0)
            self.assertLessEqual(probability, 1)
            self.assertAlmostEqual(
                row["Absolute Error"],
                abs(probability - 0.5),
            )

    def test_same_seed_is_reproducible(self) -> None:
        first = calculate_coin_toss_convergence(250, seed=123)
        second = calculate_coin_toss_convergence(250, seed=123)

        self.assertTrue(first.equals(second))


if __name__ == "__main__":
    unittest.main()
