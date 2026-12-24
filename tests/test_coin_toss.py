"""Tests for the initial coin toss simulation."""

import unittest

from main import (
    calculate_experimental_probability,
    simulate_coin_toss,
    validate_trial_count,
)


class CoinTossTest(unittest.TestCase):
    def test_trial_count_must_be_positive(self) -> None:
        with self.assertRaises(ValueError):
            validate_trial_count(0)
        with self.assertRaises(ValueError):
            validate_trial_count(-1)

    def test_trial_count_must_be_an_integer(self) -> None:
        with self.assertRaises(TypeError):
            validate_trial_count(10.5)
        with self.assertRaises(TypeError):
            validate_trial_count(True)

    def test_simulation_counts_add_to_trial_total(self) -> None:
        counts = simulate_coin_toss(250, seed=42)

        self.assertEqual(counts["Heads"] + counts["Tails"], 250)
        self.assertGreaterEqual(counts["Heads"], 0)
        self.assertGreaterEqual(counts["Tails"], 0)

    def test_same_seed_produces_reproducible_results(self) -> None:
        first_result = simulate_coin_toss(100, seed=123)
        second_result = simulate_coin_toss(100, seed=123)

        self.assertEqual(first_result, second_result)

    def test_experimental_probability_is_calculated(self) -> None:
        probability = calculate_experimental_probability(35, 100)

        self.assertAlmostEqual(probability, 0.35)

    def test_outcome_count_must_be_valid(self) -> None:
        with self.assertRaises(ValueError):
            calculate_experimental_probability(101, 100)
        with self.assertRaises(ValueError):
            calculate_experimental_probability(-1, 100)


if __name__ == "__main__":
    unittest.main()
