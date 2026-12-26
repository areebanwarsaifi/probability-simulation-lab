# Development progress

- Project: Probability Simulation Lab
- Current iteration: 10
- Last completed iteration: 10
- Next planned iteration: None

## Completed features

- Iteration 01: Command-line coin toss simulation and validation
- Iteration 02: Six-sided dice simulation and reusable functions
- Iteration 03: Pandas DataFrames, NumPy calculations, and CSV export
- Iteration 04: Matplotlib frequency and probability charts
- Iteration 05: Streamlit dashboard with session-state protection
- Iteration 06: Monty Hall stay-versus-switch simulation
- Iteration 07: Birthday collision simulation and complementary probability
- Iteration 08: Monte Carlo pi estimation and limited scatter plotting
- Iteration 09: Cumulative coin-toss convergence and reliability review
- Iteration 10: Final documentation, dependency, UI, and repository review

## Files introduced or changed

- `main.py`: Command-line experiment menu and exports
- `app.py`: Streamlit dashboard for all completed experiments
- `simulations/`: Reusable probability, analysis, visualization, Monty Hall,
  birthday, pi, and convergence modules
- `tests/`: Deterministic unittest/Pytest-compatible test suite
- `requirements.txt`: Pinned NumPy, Pandas, Matplotlib, Streamlit, and Pytest
- `README.md`: Final project overview, installation, usage, formulas,
  examples, testing, limitations, and AI assistance disclosure
- `.github/copilot-instructions.md`: Reusable development rules and roadmap
- `.gitignore`: Python and virtual-environment exclusions

## Tests performed

- `./.venv/bin/python -m pytest -q`
  - Result: Passed, 39 tests in 2.98 seconds
- `./.venv/bin/python -m unittest discover -s tests -v`
  - Result: Passed, 39 tests
- `./.venv/bin/python -m py_compile app.py main.py simulations/*.py tests/*.py`
  - Result: Passed
- `./.venv/bin/python -m pip check`
  - Result: No broken requirements found
- Streamlit startup:
  - Result: `http://localhost:8501` returned HTTP 200
- Command-line and export checks:
  - Result: Coin, dice, CSV, PNG, and SVG checks passed
- `git diff --check`
  - Result: Passed

## Known limitations

- The dashboard limits trials to 1,000,000.
- The birthday experiment assumes 365 equally likely birthdays and ignores
  leap years.
- The pi chart displays a limited subset; the estimate uses all points.
- No screenshots are stored in the repository.
- The Streamlit dashboard requires a local Python environment.

## Outstanding issues

- None identified during the final automated review.

## Pending manual verification

- Confirm Windows PowerShell activation and commands.
- Capture optional dashboard screenshots.
- Review the final README and commit changes manually.

## Remaining development roadmap

- All 10 planned technical development iterations are complete.
