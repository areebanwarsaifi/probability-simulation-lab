"""Monte Carlo estimation of pi using points in a unit square."""

from __future__ import annotations

import math
import random

from .probability import validate_trial_count


def classify_point(x: float, y: float) -> bool:
    """Return whether a point lies inside the quarter circle."""
    if not isinstance(x, (int, float)) or isinstance(x, bool):
        raise TypeError("x must be numeric.")
    if not isinstance(y, (int, float)) or isinstance(y, bool):
        raise TypeError("y must be numeric.")
    if not 0 <= x <= 1 or not 0 <= y <= 1:
        raise ValueError("Point coordinates must be between 0 and 1.")
    return x * x + y * y <= 1


def simulate_pi_points(
    number_of_points: int,
    seed: int | None = None,
) -> tuple[list[tuple[float, float]], list[tuple[float, float]]]:
    """Generate points and separate inside and outside quarter-circle points."""
    validate_trial_count(number_of_points)
    random_generator = random.Random(seed)
    inside_points = []
    outside_points = []

    for _ in range(number_of_points):
        point = (
            random_generator.random(),
            random_generator.random(),
        )
        if classify_point(*point):
            inside_points.append(point)
        else:
            outside_points.append(point)

    return inside_points, outside_points


def estimate_pi(inside_count: int, total_points: int) -> dict[str, float | int]:
    """Estimate pi using all generated points."""
    if (
        isinstance(inside_count, bool)
        or not isinstance(inside_count, int)
        or isinstance(total_points, bool)
        or not isinstance(total_points, int)
    ):
        raise TypeError("Point counts must be integers.")
    if total_points < 1:
        raise ValueError("The total point count must be at least 1.")
    if inside_count < 0 or inside_count > total_points:
        raise ValueError("The inside count must be within the total.")

    estimated_pi = 4 * inside_count / total_points
    return {
        "estimated_pi": estimated_pi,
        "actual_pi": math.pi,
        "absolute_error": abs(estimated_pi - math.pi),
        "inside_count": inside_count,
        "total_points": total_points,
    }
