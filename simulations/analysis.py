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
