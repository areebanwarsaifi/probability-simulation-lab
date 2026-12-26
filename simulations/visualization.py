"""Reusable Matplotlib chart creation for simulation results."""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd
from matplotlib.figure import Figure


SUPPORTED_CHART_SUFFIXES = {".png", ".jpg", ".jpeg", ".svg", ".pdf"}


def create_frequency_chart(
    results: pd.DataFrame,
    title: str = "Outcome frequencies",
) -> Figure:
    """Create a bar chart for outcome frequencies."""
    required_columns = {"Outcome", "Frequency"}
    if not required_columns.issubset(results.columns):
        raise ValueError(
            "The results DataFrame must contain Outcome and Frequency."
        )

    figure = Figure(figsize=(8, 5))
    axis = figure.subplots()
    outcomes = results["Outcome"].astype(str)
    frequencies = results["Frequency"]

    axis.bar(outcomes, frequencies, color="#4C78A8")
    axis.set_title(title)
    axis.set_xlabel("Outcome")
    axis.set_ylabel("Frequency")
    axis.tick_params(axis="x", rotation=0)
    figure.tight_layout()

    return figure


def create_probability_comparison_chart(
    results: pd.DataFrame,
    title: str = "Experimental and theoretical probabilities",
) -> Figure:
    """Create a grouped bar chart comparing two probabilities."""
    required_columns = {
        "Outcome",
        "Experimental Probability",
        "Theoretical Probability",
    }
    if not required_columns.issubset(results.columns):
        raise ValueError(
            "The results DataFrame must contain outcome and probability columns."
        )

    figure = Figure(figsize=(8, 5))
    axis = figure.subplots()
    outcomes = results["Outcome"].astype(str)
    positions = range(len(outcomes))
    bar_width = 0.35

    axis.bar(
        [position - bar_width / 2 for position in positions],
        results["Experimental Probability"],
        width=bar_width,
        color="#4C78A8",
        label="Experimental",
    )
    axis.bar(
        [position + bar_width / 2 for position in positions],
        results["Theoretical Probability"],
        width=bar_width,
        color="#F2CF5B",
        label="Theoretical",
    )
    axis.set_title(title)
    axis.set_xlabel("Outcome")
    axis.set_ylabel("Probability")
    axis.set_xticks(list(positions), outcomes)
    axis.set_ylim(0, 1)
    axis.legend()
    figure.tight_layout()

    return figure


def export_chart(figure: Figure, output_path: str | Path) -> Path:
    """Export a Matplotlib Figure to a supported image or document file."""
    path = Path(output_path)
    if path.suffix.lower() not in SUPPORTED_CHART_SUFFIXES:
        raise ValueError(
            "The chart path must end with .png, .jpg, .jpeg, .svg, or .pdf."
        )

    figure.savefig(path, bbox_inches="tight")
    return path


def create_pi_chart(
    inside_points: list[tuple[float, float]],
    outside_points: list[tuple[float, float]],
    max_points: int = 1_000,
) -> Figure:
    """Create a quarter-circle scatter chart with a limited plotted subset."""
    if max_points < 1:
        raise ValueError("The maximum plotted point count must be at least 1.")

    def limited_points(
        points: list[tuple[float, float]],
    ) -> list[tuple[float, float]]:
        if len(points) <= max_points:
            return points
        indices = np.linspace(0, len(points) - 1, max_points, dtype=int)
        return [points[index] for index in indices]

    inside = limited_points(inside_points)
    outside = limited_points(outside_points)
    figure = Figure(figsize=(7, 7))
    axis = figure.subplots()

    if inside:
        axis.scatter(
            [point[0] for point in inside],
            [point[1] for point in inside],
            color="#4C78A8",
            s=12,
            label="Inside",
        )
    if outside:
        axis.scatter(
            [point[0] for point in outside],
            [point[1] for point in outside],
            color="#F58518",
            s=12,
            label="Outside",
        )

    x_values = np.linspace(0, 1, 200)
    axis.plot(
        x_values,
        np.sqrt(1 - x_values * x_values),
        color="black",
        linewidth=2,
        label="Quarter-circle boundary",
    )
    axis.set_title("Monte Carlo estimation of pi")
    axis.set_xlabel("x")
    axis.set_ylabel("y")
    axis.set_xlim(0, 1)
    axis.set_ylim(0, 1)
    axis.set_aspect("equal")
    axis.legend()
    figure.tight_layout()

    return figure


def create_convergence_chart(
    convergence: pd.DataFrame,
) -> Figure:
    """Create cumulative probability and absolute-error charts."""
    required_columns = {
        "Trial",
        "Cumulative Experimental Probability",
        "Theoretical Probability",
        "Absolute Error",
    }
    if not required_columns.issubset(convergence.columns):
        raise ValueError(
            "The convergence DataFrame does not contain required columns."
        )

    figure = Figure(figsize=(9, 7))
    probability_axis, error_axis = figure.subplots(2, 1, sharex=True)

    probability_axis.plot(
        convergence["Trial"],
        convergence["Cumulative Experimental Probability"],
        color="#4C78A8",
        label="Experimental",
    )
    probability_axis.plot(
        convergence["Trial"],
        convergence["Theoretical Probability"],
        color="#F2CF5B",
        linestyle="--",
        label="Theoretical",
    )
    probability_axis.set_title("Cumulative coin toss probability")
    probability_axis.set_ylabel("Probability")
    probability_axis.set_ylim(0, 1)
    probability_axis.legend()

    error_axis.plot(
        convergence["Trial"],
        convergence["Absolute Error"],
        color="#F58518",
    )
    error_axis.set_title("Absolute error over time")
    error_axis.set_xlabel("Number of trials")
    error_axis.set_ylabel("Absolute error")
    error_axis.set_ylim(bottom=0)
    figure.tight_layout()

    return figure
