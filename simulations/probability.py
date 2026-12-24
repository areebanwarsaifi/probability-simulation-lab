"""Reusable probability calculations and validation."""

from __future__ import annotations


MAX_TRIALS = 10_000_000


def validate_trial_count(trials: int) -> None:
    """Validate a requested number of simulation trials."""
    if isinstance(trials, bool) or not isinstance(trials, int):
        raise TypeError("The trial count must be an integer.")
    if trials < 1:
        raise ValueError("The trial count must be at least 1.")
    if trials > MAX_TRIALS:
        raise ValueError(
            f"The trial count must be no more than {MAX_TRIALS:,}."
        )


def calculate_experimental_probability(
    outcome_count: int,
    total_trials: int,
) -> float:
    """Calculate an outcome probability from a count and total trials."""
    validate_trial_count(total_trials)
    if isinstance(outcome_count, bool) or not isinstance(outcome_count, int):
        raise TypeError("The outcome count must be an integer.")
    if outcome_count < 0 or outcome_count > total_trials:
        raise ValueError(
            "The outcome count must be between 0 and the total trials."
        )

    return outcome_count / total_trials


def calculate_probability_difference(
    experimental_probability: float,
    theoretical_probability: float,
) -> float:
    """Calculate the absolute difference between two probabilities."""
    if (
        isinstance(experimental_probability, bool)
        or not isinstance(experimental_probability, (int, float))
    ):
        raise TypeError("The experimental probability must be numeric.")
    if (
        isinstance(theoretical_probability, bool)
        or not isinstance(theoretical_probability, (int, float))
    ):
        raise TypeError("The theoretical probability must be numeric.")
    if not 0 <= experimental_probability <= 1:
        raise ValueError("The experimental probability must be between 0 and 1.")
    if not 0 <= theoretical_probability <= 1:
        raise ValueError("The theoretical probability must be between 0 and 1.")

    return abs(experimental_probability - theoretical_probability)
