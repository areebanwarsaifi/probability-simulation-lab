"""Tests for birthday collision probability and simulation."""

import unittest

from simulations import (
    birthday_collision_probability,
    simulate_birthday_collisions,
)


class BirthdayTest(unittest.TestCase):
    def test_known_theoretical_probabilities(self) -> None:
        self.assertEqual(birthday_collision_probability(0), 0.0)
        self.assertEqual(birthday_collision_probability(1), 0.0)
        self.assertAlmostEqual(
            birthday_collision_probability(23),
            0.5072972343239857,
        )

    def test_boundary_cases(self) -> None:
        self.assertEqual(birthday_collision_probability(365), 1.0)
        self.assertEqual(birthday_collision_probability(366), 1.0)
        self.assertEqual(
            simulate_birthday_collisions(366, 10, seed=42),
            10,
        )
        self.assertEqual(
            simulate_birthday_collisions(0, 10, seed=42),
            0,
        )

    def test_simulation_is_reproducible(self) -> None:
        first = simulate_birthday_collisions(23, 500, seed=7)
        second = simulate_birthday_collisions(23, 500, seed=7)

        self.assertEqual(first, second)

    def test_collision_count_is_within_trial_total(self) -> None:
        count = simulate_birthday_collisions(23, 1_000, seed=99)

        self.assertGreaterEqual(count, 0)
        self.assertLessEqual(count, 1_000)


if __name__ == "__main__":
    unittest.main()
