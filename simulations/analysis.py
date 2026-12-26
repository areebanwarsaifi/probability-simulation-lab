"""Structured statistical analysis for simulation results."""

from __future__ import annotations

from collections.abc import Hashable
from pathlib import Path

import numpy as np
import pandas as pd

from .probability import calculate_experimental_probability


def build_results_dataframe(
    counts: dict[Hashable, int],
    theoretical_probability: float,
) -> pd.DataFrame:
    """Create a comparison DataFrame from outcome frequencies."""
    if not counts:
        raise ValueError("The counts dictionary cannot be empty.")
    if not 0 <= theoretical_probability <= 1:
        raise ValueError("The theoretical probability must be between 0 and 1.")
    if any(
        isinstance(frequency, bool) or not isinstance(frequency, int)
        for frequency in counts.values()
    ):
        raise TypeError("Outcome frequencies must be integers.")

    outcomes = list(counts)
    frequencies = np.array([counts[outcome] for outcome in outcomes], dtype=int)
    total_trials = int(frequencies.sum())
    if total_trials < 1:
        raise ValueError("The total trial count must be at least 1.")
    if np.any(frequencies < 0):
        raise ValueError("Outcome frequencies cannot be negative.")

    experimental_probabilities = np.array(
        [
            calculate_experimental_probability(
                int(frequency),
                total_trials,
            )
            for frequency in frequencies
        ],
        dtype=float,
    )
    theoretical_probabilities = np.full(
        len(outcomes),
        theoretical_probability,
        dtype=float,
    )
    probability_differences = np.abs(
        experimental_probabilities - theoretical_probabilities
    )

    return pd.DataFrame(
        {
            "Outcome": outcomes,
            "Frequency": frequencies,
            "Experimental Probability": experimental_probabilities,
            "Theoretical Probability": theoretical_probabilities,
            "Absolute Probability Difference": probability_differences,
            "Percentage-point Difference": probability_differences * 100,
            "Expected Frequency": (
                theoretical_probabilities * total_trials
            ),
        }
    )


def export_results_csv(
    results: pd.DataFrame,
    output_path: str | Path,
) -> Path:
    """Export simulation results to a CSV file."""
    path = Path(output_path)
    if path.suffix.lower() != ".csv":
        raise ValueError("The output path must end with .csv.")

    results.to_csv(path, index=False)
    return path


def build_monty_hall_dataframe(
    stay_wins: int,
    switch_wins: int,
    total_games: int,
) -> pd.DataFrame:
    """Create a stay-versus-switch comparison DataFrame."""
    if any(
        isinstance(value, bool) or not isinstance(value, int)
        for value in (stay_wins, switch_wins, total_games)
    ):
        raise TypeError("Monty Hall counts and totals must be integers.")
    if total_games < 1:
        raise ValueError("The total game count must be at least 1.")
    if stay_wins < 0 or switch_wins < 0:
        raise ValueError("Win counts cannot be negative.")
    if stay_wins + switch_wins != total_games:
        raise ValueError("Stay and switch wins must add to total games.")

    theoretical_probabilities = np.array([1 / 3, 2 / 3], dtype=float)
    experimental_probabilities = np.array(
        [stay_wins / total_games, switch_wins / total_games],
        dtype=float,
    )
    differences = np.abs(
        experimental_probabilities - theoretical_probabilities
    )

    return pd.DataFrame(
        {
            "Outcome": ["Stay", "Switch"],
            "Frequency": [stay_wins, switch_wins],
            "Experimental Probability": experimental_probabilities,
            "Theoretical Probability": theoretical_probabilities,
            "Absolute Probability Difference": differences,
            "Percentage-point Difference": differences * 100,
            "Expected Frequency": theoretical_probabilities * total_games,
        }
    )


def build_birthday_dataframe(
    collision_count: int,
    total_trials: int,
    theoretical_collision_probability: float,
) -> pd.DataFrame:
    """Create a birthday collision-versus-no-collision DataFrame."""
    if any(
        isinstance(value, bool) or not isinstance(value, int)
        for value in (collision_count, total_trials)
    ):
        raise TypeError("Birthday counts and totals must be integers.")
    if total_trials < 1:
        raise ValueError("The total trial count must be at least 1.")
    if collision_count < 0 or collision_count > total_trials:
        raise ValueError("The collision count must be within the total.")
    if not 0 <= theoretical_collision_probability <= 1:
        raise ValueError("The theoretical probability must be between 0 and 1.")

    no_collision_count = total_trials - collision_count
    theoretical_probabilities = np.array(
        [
            theoretical_collision_probability,
            1 - theoretical_collision_probability,
        ],
        dtype=float,
    )
    experimental_probabilities = np.array(
        [collision_count / total_trials, no_collision_count / total_trials],
        dtype=float,
    )
    differences = np.abs(
        experimental_probabilities - theoretical_probabilities
    )

    return pd.DataFrame(
        {
            "Outcome": ["Collision", "No collision"],
            "Frequency": [collision_count, no_collision_count],
            "Experimental Probability": experimental_probabilities,
            "Theoretical Probability": theoretical_probabilities,
            "Absolute Probability Difference": differences,
            "Percentage-point Difference": differences * 100,
            "Expected Frequency": theoretical_probabilities * total_trials,
        }
    )
