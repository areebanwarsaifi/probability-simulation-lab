"""Birthday collision simulation and complementary probability."""

from __future__ import annotations

import random

from .probability import validate_trial_count


DAYS_IN_YEAR = 365


def validate_group_size(number_of_people: int) -> None:
    """Validate a birthday group size."""
    if isinstance(number_of_people, bool) or not isinstance(
        number_of_people,
        int,
    ):
        raise TypeError("The number of people must be an integer.")
    if number_of_people < 0:
        raise ValueError("The number of people cannot be negative.")
    if number_of_people > 10_000:
        raise ValueError("The number of people cannot exceed 10,000.")


def birthday_collision_probability(number_of_people: int) -> float:
    """Calculate the probability of at least one matching birthday."""
    validate_group_size(number_of_people)
    if number_of_people > DAYS_IN_YEAR:
        return 1.0

    probability_of_no_match = 1.0
    for i in range(number_of_people):
        probability_of_no_match *= (DAYS_IN_YEAR - i) / DAYS_IN_YEAR

    return 1.0 - probability_of_no_match


def simulate_birthday_collisions(
    number_of_people: int,
    number_of_trials: int,
    seed: int | None = None,
) -> int:
    """Simulate birthday groups and return the collision count."""
    validate_group_size(number_of_people)
    validate_trial_count(number_of_trials)
    random_generator = random.Random(seed)

    if number_of_people == 0:
        return 0
    if number_of_people > DAYS_IN_YEAR:
        return number_of_trials

    collision_count = 0
    for _ in range(number_of_trials):
        birthdays = {
            random_generator.randrange(DAYS_IN_YEAR)
            for _ in range(number_of_people)
        }
        collision_count += len(birthdays) < number_of_people

    return collision_count
