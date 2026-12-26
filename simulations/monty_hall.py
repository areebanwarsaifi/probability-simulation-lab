"""Monty Hall simulation with stay and switch strategies."""

from __future__ import annotations

import random

from .probability import validate_trial_count


THEORETICAL_STAY_PROBABILITY = 1 / 3
THEORETICAL_SWITCH_PROBABILITY = 2 / 3


def simulate_monty_hall_game(
    random_generator: random.Random,
) -> tuple[int, int, int, int, bool, bool]:
    """Simulate one game and return its doors and strategy outcomes."""
    prize_door = random_generator.randint(1, 3)
    initial_door = random_generator.randint(1, 3)

    valid_host_doors = [
        door
        for door in (1, 2, 3)
        if door != initial_door and door != prize_door
    ]
    revealed_door = random_generator.choice(valid_host_doors)
    remaining_door = next(
        door
        for door in (1, 2, 3)
        if door != initial_door and door != revealed_door
    )

    stay_won = initial_door == prize_door
    switch_won = remaining_door == prize_door
    return (
        prize_door,
        initial_door,
        revealed_door,
        remaining_door,
        stay_won,
        switch_won,
    )


def simulate_monty_hall(
    number_of_games: int,
    seed: int | None = None,
) -> dict[str, int]:
    """Simulate games and return stay and switch win counts."""
    validate_trial_count(number_of_games)
    random_generator = random.Random(seed)
    stay_wins = 0
    switch_wins = 0

    for _ in range(number_of_games):
        *_, stay_won, switch_won = simulate_monty_hall_game(
            random_generator
        )
        stay_wins += int(stay_won)
        switch_wins += int(switch_won)

    return {"Stay wins": stay_wins, "Switch wins": switch_wins}
