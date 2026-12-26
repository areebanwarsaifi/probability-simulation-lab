"""Command-line probability simulation menu."""

from __future__ import annotations

import argparse
from collections.abc import Sequence

from simulations import (
    build_results_dataframe,
    calculate_experimental_probability,
    create_frequency_chart,
    create_probability_comparison_chart,
    export_results_csv,
    export_chart,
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
    parser.add_argument(
        "--csv",
        default=None,
        help="optional path for exporting results as a CSV file",
    )
    parser.add_argument(
        "--frequency-chart",
        default=None,
        help="optional path for exporting a frequency chart",
    )
    parser.add_argument(
        "--probability-chart",
        default=None,
        help="optional path for exporting a probability comparison chart",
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
    print(f"Coin toss simulation ({total_trials:,} trials)")
    print(
        build_results_dataframe(
            counts,
            THEORETICAL_HEADS_PROBABILITY,
        ).to_string(index=False)
    )


def print_dice_results(
    counts: dict[int, int],
    total_trials: int,
) -> None:
    """Print dice frequencies and probability comparison."""
    print(f"Six-sided dice simulation ({total_trials:,} rolls)")
    print(
        build_results_dataframe(
            counts,
            THEORETICAL_DICE_PROBABILITY,
        ).to_string(index=False)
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
            results = build_results_dataframe(
                counts,
                THEORETICAL_HEADS_PROBABILITY,
            )
        else:
            counts = simulate_dice_rolls(arguments.trials, arguments.seed)
            print_dice_results(counts, arguments.trials)
            results = build_results_dataframe(
                counts,
                THEORETICAL_DICE_PROBABILITY,
            )

        if arguments.csv:
            export_results_csv(results, arguments.csv)
            print(f"Results exported to: {arguments.csv}")
        if arguments.frequency_chart:
            frequency_chart = create_frequency_chart(results)
            export_chart(frequency_chart, arguments.frequency_chart)
            print(
                "Frequency chart exported to: "
                f"{arguments.frequency_chart}"
            )
        if arguments.probability_chart:
            probability_chart = create_probability_comparison_chart(results)
            export_chart(probability_chart, arguments.probability_chart)
            print(
                "Probability chart exported to: "
                f"{arguments.probability_chart}"
            )
    except (TypeError, ValueError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
