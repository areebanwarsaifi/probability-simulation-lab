"""Cumulative probability analysis for coin toss convergence."""

from __future__ import annotations

import random

import pandas as pd

from .probability import validate_trial_count


THEORETICAL_COIN_PROBABILITY = 0.5


def calculate_coin_toss_convergence(
    number_of_tosses: int,
    seed: int | None = None,
) -> pd.DataFrame:
    """Calculate cumulative heads probability and absolute error."""
    validate_trial_count(number_of_tosses)
    random_generator = random.Random(seed)
    heads_count = 0
    trial_numbers = []
    cumulative_probabilities = []
    absolute_errors = []

    for trial_number in range(1, number_of_tosses + 1):
        if random_generator.choice(("Heads", "Tails")) == "Heads":
            heads_count += 1
        cumulative_probability = heads_count / trial_number
        trial_numbers.append(trial_number)
        cumulative_probabilities.append(cumulative_probability)
        absolute_errors.append(
            abs(cumulative_probability - THEORETICAL_COIN_PROBABILITY)
        )

    return pd.DataFrame(
        {
            "Trial": trial_numbers,
            "Cumulative Experimental Probability": cumulative_probabilities,
            "Theoretical Probability": [
                THEORETICAL_COIN_PROBABILITY
            ] * number_of_tosses,
            "Absolute Error": absolute_errors,
        }
    )
