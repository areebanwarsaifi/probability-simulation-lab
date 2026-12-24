"""Command-line probability simulation menu."""

from __future__ import annotations

import argparse
from collections.abc import Sequence

from simulations import (
    calculate_experimental_probability,
    calculate_probability_difference,
    simulate_coin_toss,
    simulate_dice_rolls,
    validate_trial_count,
)
from simulations.coin_toss import THEORETICAL_HEADS_PROBABILITY
from simulations.dice import THEORETICAL_DICE_PROBABILITY


def build_argument_parser() -> argparse.ArgumentParser:
    """Create the command-line argument parser."""
    parser = argparse.ArgumentParser(
        description="Compare simulated probability experiment results."
    )
    parser.add_argument(
        "--experiment",
        choices=("coin", "dice"),
        default=None,
        help="experiment to run; omit to select from a menu",
    )
    parser.add_argument(
        "--trials",
        required=True,
        type=int,
        help="number of coin tosses to simulate",
    )
    parser.add_argument(
        "--seed",
        type=int,
        default=None,
        help="optional integer seed for reproducible results",
    )
    return parser


def select_experiment() -> str:
    """Ask the user to choose between the two experiments."""
    print("Select an experiment:")
    print("1. Coin toss")
    print("2. Dice roll")

    while True:
        choice = input("Enter 1 or 2: ").strip()
        if choice == "1":
            return "coin"
        if choice == "2":
            return "dice"
        print("Please enter 1 or 2.")


def print_coin_toss_results(
    counts: dict[str, int],
    total_trials: int,
) -> None:
    """Print coin toss counts and probability comparison."""
    heads_probability = calculate_experimental_probability(
        counts["Heads"],
        total_trials,
    )
    tails_probability = calculate_experimental_probability(
        counts["Tails"],
        total_trials,
    )
    difference = calculate_probability_difference(
        heads_probability,
        THEORETICAL_HEADS_PROBABILITY,
    )

    print(f"Coin toss simulation ({total_trials:,} trials)")
    print(f"Heads: {counts['Heads']:,}")
    print(f"Tails: {counts['Tails']:,}")
    print(f"Experimental heads probability: {heads_probability:.4f}")
    print(f"Experimental tails probability: {tails_probability:.4f}")
    print(
        "Theoretical heads probability: "
        f"{THEORETICAL_HEADS_PROBABILITY:.4f}"
    )
    print(f"Absolute probability difference: {difference:.4f}")
    print(f"Percentage-point difference: {difference * 100:.2f}")


def print_dice_results(
    counts: dict[int, int],
    total_trials: int,
) -> None:
    """Print dice frequencies and probability comparison."""
    print(f"Six-sided dice simulation ({total_trials:,} rolls)")
    print("Face | Frequency | Experimental | Theoretical | Difference")
    print("-----|-----------|--------------|-------------|-----------")

    for face in range(1, 7):
        experimental = calculate_experimental_probability(
            counts[face],
            total_trials,
        )
        difference = calculate_probability_difference(
            experimental,
            THEORETICAL_DICE_PROBABILITY,
        )
        print(
            f"{face:>4} | {counts[face]:>9,} | "
            f"{experimental:>12.4f} | "
            f"{THEORETICAL_DICE_PROBABILITY:>11.4f} | "
            f"{difference:>9.4f}"
        )


def main(argv: Sequence[str] | None = None) -> None:
    """Run the selected command-line probability simulation."""
    parser = build_argument_parser()
    arguments = parser.parse_args(argv)

    experiment = arguments.experiment or select_experiment()

    try:
        if experiment == "coin":
            counts = simulate_coin_toss(arguments.trials, arguments.seed)
            print_coin_toss_results(counts, arguments.trials)
        else:
            counts = simulate_dice_rolls(arguments.trials, arguments.seed)
            print_dice_results(counts, arguments.trials)
    except (TypeError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
