"""Tests for the six-sided dice simulation."""

import unittest

from simulations import simulate_dice_rolls


class DiceSimulationTest(unittest.TestCase):
    def test_dice_counts_add_to_roll_total(self) -> None:
        counts = simulate_dice_rolls(600, seed=42)

        self.assertEqual(sum(counts.values()), 600)
        self.assertEqual(set(counts), set(range(1, 7)))

    def test_dice_counts_are_non_negative(self) -> None:
        counts = simulate_dice_rolls(100, seed=7)

        self.assertTrue(all(count >= 0 for count in counts.values()))

    def test_same_seed_produces_reproducible_results(self) -> None:
        first_result = simulate_dice_rolls(250, seed=123)
        second_result = simulate_dice_rolls(250, seed=123)

        self.assertEqual(first_result, second_result)

    def test_dice_rolls_are_in_valid_range(self) -> None:
        counts = simulate_dice_rolls(1_000, seed=5)

        self.assertEqual(min(counts), 1)
        self.assertEqual(max(counts), 6)


if __name__ == "__main__":
    unittest.main()
