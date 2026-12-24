# Probability Simulation Lab

Probability Simulation Lab is a small educational Python project that
compares experimental probability with theoretical probability.

## Current features

Iteration 01 provides a command-line coin toss simulation:

- Choose the number of coin tosses.
- Generate heads and tails with a local random number generator.
- Count heads and tails.
- Calculate experimental probabilities.
- Compare the results with the theoretical probability of 0.5.
- Optionally use a random seed for reproducible results.

## Coin toss experiment

For a fair coin, the theoretical probability of heads is:

`P(Heads) = 1 / 2 = 0.5`

The simulation performs the requested number of independent tosses. It
counts the outcomes and calculates:

`Experimental probability = Number of heads / Total tosses`

The difference between the experimental and theoretical probabilities is
shown as a decimal and as a percentage-point difference.

## Requirements

- Python 3.10 or newer
- No third-party packages are required for Iteration 01

## Run the simulation

From the repository root in Windows PowerShell:

```powershell
python main.py --trials 100
```

For reproducible results, provide a seed:

```powershell
python main.py --trials 100 --seed 42
```

The trial count must be an integer from 1 to 10,000,000.

## Run the tests

```powershell
python -m unittest discover -s tests -v
```

## Project structure

```text
.
|-- main.py
|-- tests/
|   `-- test_coin_toss.py
|-- .github/
|   `-- copilot-instructions.md
`-- docs/
    `-- development-progress.md
```

## Planned future experiments

Later iterations will add dice rolls, structured statistical analysis,
Matplotlib charts, a Streamlit dashboard, Monty Hall, birthday collisions,
Monte Carlo estimation of pi, and convergence analysis.

## Development tools and AI assistance

GitHub Copilot assisted with planning, implementation, testing, and
documentation. The student remains responsible for reviewing and
understanding all changes before committing them.
