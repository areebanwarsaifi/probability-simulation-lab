# Development progress

- Project: Probability Simulation Lab
- Current iteration: 02
- Last completed iteration: 02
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
- Six-sided dice simulation
- Reusable probability validation and calculation functions
- Coin toss and dice menu selection
- Dice frequency and probability comparison

## Files introduced or changed

- `.gitignore`: Python, virtual environment, editor, and operating-system
  exclusions
- `README.md`: Initial project overview, experiment description, run
  instructions, test command, project structure, and future roadmap
- `main.py`: Coin toss simulation, validation, probability calculation, and
  command-line interface
- `tests/test_coin_toss.py`: Deterministic tests for validation, count totals,
  reproducibility, and probability calculation
- `simulations/probability.py`: Shared trial validation, experimental
  probability, and probability-difference calculations
- `simulations/coin_toss.py`: Coin toss simulation and theoretical probability
- `simulations/dice.py`: Six-sided dice simulation and theoretical probability
- `simulations/__init__.py`: Reusable simulation package exports
- `tests/test_dice.py`: Deterministic dice count, range, and reproducibility
  tests
- `main.py`: Added experiment selection and dice result output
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
- `python3 -m unittest discover -s tests -v`
  - Result: Passed, 10 tests in 0.001 seconds
- `python3 main.py --experiment dice --trials 600 --seed 42`
  - Result: Passed; printed frequencies for faces 1 through 6
- `python3 main.py --experiment coin --trials 100 --seed 42`
  - Result: Passed; retained the Iteration 01 coin toss output
- `printf '2\n' | python3 main.py --trials 60 --seed 42`
  - Result: Passed; selected dice through the interactive menu
- `python3 -m py_compile main.py simulations/*.py tests/*.py`
  - Result: Passed; all Python modules compiled successfully

## Known limitations

- Only command-line coin toss and dice experiments are implemented.
- No third-party packages are used in this iteration.
- The simulation does not save results to a file.
- The CLI supports a maximum of 10,000,000 trials.

## Outstanding issues

- None identified yet.

## Pending student review

- Review the code and test output.
- Confirm that the CLI commands work in Windows PowerShell.

## Remaining development roadmap

- Iteration 03: Pandas statistical analysis
- Iteration 04: Matplotlib visualization
- Iteration 05: Streamlit dashboard
- Iteration 06: Monty Hall problem
- Iteration 07: Birthday paradox
- Iteration 08: Monte Carlo estimation of pi
- Iteration 09: Law of large numbers and reliability
- Iteration 10: Final review, UI, and GitHub documentation
