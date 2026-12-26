"""Reusable probability simulation functions."""

from .coin_toss import simulate_coin_toss
from .dice import simulate_dice_rolls
from .monty_hall import simulate_monty_hall
from .analysis import (
    build_birthday_dataframe,
    build_monty_hall_dataframe,
    build_results_dataframe,
    export_results_csv,
)
from .birthday import (
    birthday_collision_probability,
    simulate_birthday_collisions,
)
from .pi_estimation import estimate_pi, simulate_pi_points
from .convergence import calculate_coin_toss_convergence
from .visualization import (
    create_frequency_chart,
    create_probability_comparison_chart,
    create_pi_chart,
    create_convergence_chart,
    export_chart,
)
from .probability import (
    calculate_experimental_probability,
    calculate_probability_difference,
    validate_trial_count,
)

__all__ = [
    "calculate_experimental_probability",
    "calculate_probability_difference",
    "build_results_dataframe",
    "build_monty_hall_dataframe",
    "build_birthday_dataframe",
    "birthday_collision_probability",
    "simulate_birthday_collisions",
    "estimate_pi",
    "simulate_pi_points",
    "calculate_coin_toss_convergence",
    "export_results_csv",
    "create_frequency_chart",
    "create_probability_comparison_chart",
    "export_chart",
    "create_pi_chart",
    "create_convergence_chart",
    "simulate_coin_toss",
    "simulate_dice_rolls",
    "simulate_monty_hall",
    "validate_trial_count",
]
