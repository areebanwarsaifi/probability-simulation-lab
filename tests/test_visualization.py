"""Tests for reusable Matplotlib chart functions."""

import tempfile
import unittest
from pathlib import Path

from simulations import (
    build_results_dataframe,
    create_frequency_chart,
    create_convergence_chart,
    create_pi_chart,
    create_probability_comparison_chart,
    export_chart,
)


class VisualizationTest(unittest.TestCase):
    def setUp(self) -> None:
        self.results = build_results_dataframe(
            {"Heads": 3, "Tails": 1},
            0.5,
        )

    def test_frequency_chart_has_labels_and_frequencies(self) -> None:
        figure = create_frequency_chart(self.results)
        axis = figure.axes[0]

        self.assertEqual(axis.get_xlabel(), "Outcome")
        self.assertEqual(axis.get_ylabel(), "Frequency")
        self.assertEqual(
            [patch.get_height() for patch in axis.patches],
            [3.0, 1.0],
        )

    def test_probability_chart_has_legend_and_probability_axis(self) -> None:
        figure = create_probability_comparison_chart(self.results)
        axis = figure.axes[0]

        self.assertEqual(axis.get_xlabel(), "Outcome")
        self.assertEqual(axis.get_ylabel(), "Probability")
        self.assertEqual(axis.get_ylim(), (0.0, 1.0))
        self.assertEqual(
            [text.get_text() for text in axis.get_legend().get_texts()],
            ["Experimental", "Theoretical"],
        )

    def test_chart_export_creates_file(self) -> None:
        figure = create_frequency_chart(self.results)

        with tempfile.TemporaryDirectory() as directory:
            output_path = Path(directory) / "frequency.png"
            returned_path = export_chart(figure, output_path)

            self.assertEqual(returned_path, output_path)
            self.assertTrue(output_path.is_file())
            self.assertGreater(output_path.stat().st_size, 0)

    def test_invalid_chart_extension_raises_clear_error(self) -> None:
        figure = create_frequency_chart(self.results)

        with self.assertRaises(ValueError):
            export_chart(figure, "frequency.txt")

    def test_pi_chart_limits_plotted_points(self) -> None:
        inside = [(0.1, 0.1)] * 20
        outside = [(0.9, 0.9)] * 20
        figure = create_pi_chart(inside, outside, max_points=5)

        self.assertEqual(len(figure.axes[0].collections), 2)
        self.assertEqual(len(figure.axes[0].lines), 1)

    def test_convergence_chart_has_two_axes(self) -> None:
        from simulations import calculate_coin_toss_convergence

        convergence = calculate_coin_toss_convergence(100, seed=42)
        figure = create_convergence_chart(convergence)

        self.assertEqual(len(figure.axes), 2)
        self.assertEqual(figure.axes[0].get_ylabel(), "Probability")
        self.assertEqual(figure.axes[1].get_ylabel(), "Absolute error")


if __name__ == "__main__":
    unittest.main()
