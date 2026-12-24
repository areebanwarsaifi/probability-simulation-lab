"""Coin toss simulation."""

from __future__ import annotations

import random

from .probability import validate_trial_count


THEORETICAL_HEADS_PROBABILITY = 0.5


def simulate_coin_toss(
    number_of_tosses: int,
    seed: int | None = None,
) -> dict[str, int]:
    """Simulate coin tosses and return the counts of heads and tails."""
    validate_trial_count(number_of_tosses)

    random_generator = random.Random(seed)
    counts = {"Heads": 0, "Tails": 0}

    for _ in range(number_of_tosses):
        outcome = random_generator.choice(("Heads", "Tails"))
        counts[outcome] += 1

    return counts
