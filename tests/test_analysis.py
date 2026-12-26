"""Tests for structured probability analysis and CSV export."""

import tempfile
import unittest
from pathlib import Path

import pandas as pd

from simulations import (
    build_birthday_dataframe,
    build_monty_hall_dataframe,
    build_results_dataframe,
    export_results_csv,
)


class AnalysisTest(unittest.TestCase):
    def test_known_coin_counts_create_expected_columns(self) -> None:
        results = build_results_dataframe(
            {"Heads": 3, "Tails": 1},
            0.5,
        )

        self.assertEqual(
            list(results.columns),
            [
                "Outcome",
                "Frequency",
                "Experimental Probability",
                "Theoretical Probability",
                "Absolute Probability Difference",
                "Percentage-point Difference",
                "Expected Frequency",
            ],
        )
        self.assertEqual(results["Frequency"].tolist(), [3, 1])
        self.assertEqual(
            results["Experimental Probability"].tolist(),
            [0.75, 0.25],
        )
        self.assertEqual(
            results["Absolute Probability Difference"].tolist(),
            [0.25, 0.25],
        )
        self.assertEqual(
            results["Percentage-point Difference"].tolist(),
            [25.0, 25.0],
        )
        self.assertEqual(
            results["Expected Frequency"].tolist(),
            [2.0, 2.0],
        )

    def test_dice_counts_use_theoretical_probability(self) -> None:
        results = build_results_dataframe(
            {1: 2, 2: 1, 3: 1, 4: 0, 5: 1, 6: 1},
            1 / 6,
        )

        self.assertEqual(results["Outcome"].tolist(), [1, 2, 3, 4, 5, 6])
        self.assertTrue(
            (results["Theoretical Probability"] == 1 / 6).all()
        )
        self.assertEqual(results["Expected Frequency"].sum(), 6.0)

    def test_csv_export_round_trip(self) -> None:
        results = build_results_dataframe({"Heads": 1, "Tails": 1}, 0.5)

        with tempfile.TemporaryDirectory() as directory:
            output_path = Path(directory) / "results.csv"
            returned_path = export_results_csv(results, output_path)
            loaded = pd.read_csv(output_path)

            self.assertEqual(returned_path, output_path)
            self.assertEqual(loaded["Outcome"].tolist(), ["Heads", "Tails"])
            self.assertEqual(loaded["Frequency"].tolist(), [1, 1])

    def test_invalid_counts_raise_clear_errors(self) -> None:
        with self.assertRaises(ValueError):
            build_results_dataframe({}, 0.5)
        with self.assertRaises(ValueError):
            build_results_dataframe({"Heads": 0, "Tails": 0}, 0.5)

    def test_monty_hall_dataframe_uses_theoretical_probabilities(self) -> None:
        results = build_monty_hall_dataframe(30, 70, 100)

        self.assertEqual(results["Outcome"].tolist(), ["Stay", "Switch"])
        self.assertEqual(
            results["Theoretical Probability"].tolist(),
            [1 / 3, 2 / 3],
        )
        self.assertEqual(results["Frequency"].tolist(), [30, 70])

    def test_birthday_dataframe_contains_complementary_probabilities(self) -> None:
        results = build_birthday_dataframe(40, 100, 0.5)

        self.assertEqual(
            results["Outcome"].tolist(),
            ["Collision", "No collision"],
        )
        self.assertEqual(
            results["Theoretical Probability"].tolist(),
            [0.5, 0.5],
        )
        self.assertEqual(results["Frequency"].tolist(), [40, 60])


if __name__ == "__main__":
    unittest.main()
