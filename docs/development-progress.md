# Development progress

- Project: Probability Simulation Lab
- Current iteration: 01
- Last completed iteration: 01
- Next planned iteration: 02 - Dice simulation and reusable functions

## Completed features

- Initial command-line coin toss simulation
- Configurable trial count
- Heads and tails counting
- Experimental probability calculation
- Theoretical probability comparison
- Optional reproducible random seed
- Basic input validation
- Standard-library unittest tests

## Files introduced or changed

- `.gitignore`: Python, virtual environment, editor, and operating-system
  exclusions
- `README.md`: Initial project overview, experiment description, run
  instructions, test command, project structure, and future roadmap
- `main.py`: Coin toss simulation, validation, probability calculation, and
  command-line interface
- `tests/test_coin_toss.py`: Deterministic tests for validation, count totals,
  reproducibility, and probability calculation
- `.github/copilot-instructions.md`: Reusable project rules and complete
  ten-iteration roadmap
- `docs/development-progress.md`: This development record

## Tests performed

- `python3 -m unittest discover -s tests -v`
  - Result: Passed, 6 tests in 0.001 seconds
- `python3 main.py --trials 100 --seed 42`
  - Result: Passed; printed 100 trials with 56 heads and 44 tails
- `python3 main.py --trials 0`
  - Result: Passed expected validation check; exited with code 2 and
    displayed "The trial count must be at least 1."

## Known limitations

- Only a command-line coin toss experiment is implemented.
- No third-party packages are used in this iteration.
- The simulation does not save results to a file.
- The CLI supports a maximum of 10,000,000 trials.

## Outstanding issues

- None identified yet.

## Pending student review

- Review the code and test output.
- Confirm that the CLI commands work in Windows PowerShell.

## Remaining development roadmap

- Iteration 02: Dice simulation and reusable functions
- Iteration 03: Pandas statistical analysis
- Iteration 04: Matplotlib visualization
- Iteration 05: Streamlit dashboard
- Iteration 06: Monty Hall problem
- Iteration 07: Birthday paradox
- Iteration 08: Monte Carlo estimation of pi
- Iteration 09: Law of large numbers and reliability
- Iteration 10: Final review, UI, and GitHub documentation
