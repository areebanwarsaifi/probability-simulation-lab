"""Command-line coin toss probability simulation."""

from __future__ import annotations

import argparse
import random
from collections.abc import Sequence


MAX_TRIALS = 10_000_000
THEORETICAL_HEADS_PROBABILITY = 0.5


def validate_trial_count(trials: int) -> None:
    """Validate a requested number of coin tosses."""
    if isinstance(trials, bool) or not isinstance(trials, int):
        raise TypeError("The trial count must be an integer.")
    if trials < 1:
        raise ValueError("The trial count must be at least 1.")
    if trials > MAX_TRIALS:
        raise ValueError(
            f"The trial count must be no more than {MAX_TRIALS:,}."
        )


def simulate_coin_toss(
    number_of_tosses: int,
    seed: int | None = None,
) -> dict[str, int]:
    """Simulate coin tosses and return the counts of heads and tails."""
    validate_trial_count(number_of_tosses)

    random_generator = random.Random(seed)
    counts = {"Heads": 0, "Tails": 0}

    for _ in range(number_of_tosses):
        outcome = random_generator.choice(("Heads", "Tails"))
        counts[outcome] += 1

    return counts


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


def build_argument_parser() -> argparse.ArgumentParser:
    """Create the command-line argument parser."""
    parser = argparse.ArgumentParser(
        description="Compare simulated coin toss probabilities."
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


def main(argv: Sequence[str] | None = None) -> None:
    """Run the command-line coin toss simulation."""
    parser = build_argument_parser()
    arguments = parser.parse_args(argv)

    try:
        counts = simulate_coin_toss(arguments.trials, arguments.seed)
    except (TypeError, ValueError) as error:
        parser.error(str(error))

    total_trials = counts["Heads"] + counts["Tails"]
    heads_probability = calculate_experimental_probability(
        counts["Heads"],
        total_trials,
    )
    tails_probability = calculate_experimental_probability(
        counts["Tails"],
        total_trials,
    )
    difference = abs(heads_probability - THEORETICAL_HEADS_PROBABILITY)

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


if __name__ == "__main__":
    main()
