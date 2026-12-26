"""Tests for the Monty Hall simulation."""

import random
import unittest

from simulations import simulate_monty_hall
from simulations.monty_hall import simulate_monty_hall_game


class MontyHallTest(unittest.TestCase):
    def test_host_always_reveals_a_losing_unselected_door(self) -> None:
        random_generator = random.Random(42)

        for _ in range(1_000):
            (
                prize,
                initial,
                revealed,
                remaining,
                stay_won,
                switch_won,
            ) = simulate_monty_hall_game(random_generator)

            self.assertNotEqual(revealed, initial)
            self.assertNotEqual(revealed, prize)
            self.assertNotIn(revealed, (initial, prize))
            self.assertNotEqual(remaining, initial)
            self.assertNotEqual(remaining, revealed)
            self.assertEqual(stay_won, initial == prize)
            self.assertEqual(switch_won, remaining == prize)

    def test_strategy_outcomes_are_mutually_exclusive(self) -> None:
        random_generator = random.Random(123)

        for _ in range(1_000):
            *_, stay_won, switch_won = simulate_monty_hall_game(
                random_generator
            )
            self.assertNotEqual(stay_won, switch_won)

    def test_simulation_totals_match_number_of_games(self) -> None:
        counts = simulate_monty_hall(500, seed=7)

        self.assertEqual(
            counts["Stay wins"] + counts["Switch wins"],
            500,
        )

    def test_same_seed_is_reproducible(self) -> None:
        first = simulate_monty_hall(250, seed=99)
        second = simulate_monty_hall(250, seed=99)

        self.assertEqual(first, second)


if __name__ == "__main__":
    unittest.main()
