"""Reusable probability simulation functions."""

from .coin_toss import simulate_coin_toss
from .dice import simulate_dice_rolls
from .probability import (
    calculate_experimental_probability,
    calculate_probability_difference,
    validate_trial_count,
)

__all__ = [
    "calculate_experimental_probability",
    "calculate_probability_difference",
    "simulate_coin_toss",
    "simulate_dice_rolls",
    "validate_trial_count",
]
