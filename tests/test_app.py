"""Tests for the Streamlit dashboard."""

import unittest
from pathlib import Path

from streamlit.testing.v1 import AppTest


class StreamlitAppTest(unittest.TestCase):
    def test_dashboard_runs_without_exceptions(self) -> None:
        app_path = Path(__file__).resolve().parents[1] / "app.py"
        app = AppTest.from_file(str(app_path))
        app.run(timeout=15)

        self.assertEqual(app.exception, [])
        self.assertTrue(app.title)

    def test_run_button_generates_results(self) -> None:
        app_path = Path(__file__).resolve().parents[1] / "app.py"
        app = AppTest.from_file(str(app_path))
        app.run(timeout=15)
        app.radio[0].set_value("Coin toss").run(timeout=15)
        app.button[0].click().run(timeout=15)

        self.assertEqual(app.exception, [])
        self.assertTrue(app.dataframe)


if __name__ == "__main__":
    unittest.main()
