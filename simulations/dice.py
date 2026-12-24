"""Six-sided dice simulation."""

from __future__ import annotations

import random

from .probability import validate_trial_count


THEORETICAL_DICE_PROBABILITY = 1 / 6


def simulate_dice_rolls(
    number_of_rolls: int,
    seed: int | None = None,
) -> dict[int, int]:
    """Simulate dice rolls and return the frequency of each face."""
    validate_trial_count(number_of_rolls)

    random_generator = random.Random(seed)
    counts = {face: 0 for face in range(1, 7)}

    for _ in range(number_of_rolls):
        face = random_generator.randint(1, 6)
        counts[face] += 1

    return counts
