# Probability Simulation Lab

Probability Simulation Lab is a small educational Python project that
compares experimental probability with theoretical probability.

## Current features

The application currently provides two command-line experiments:

- Choose the number of coin tosses.
- Generate heads and tails with a local random number generator.
- Count heads and tails.
- Calculate experimental probabilities.
- Compare the results with the theoretical probability of 0.5.
- Roll a six-sided die and count each face from 1 to 6.
- Compare each face's experimental probability with the theoretical 1/6.
- Select coin toss or dice roll from a menu or command-line option.
- Optionally use a random seed for reproducible results.
- Create a structured Pandas DataFrame for each experiment.
- Export the comparison table to a CSV file.

## Coin toss experiment

For a fair coin, the theoretical probability of heads is:

`P(Heads) = 1 / 2 = 0.5`

The simulation performs the requested number of independent tosses. It
counts the outcomes and calculates:

`Experimental probability = Number of heads / Total tosses`

The difference between the experimental and theoretical probabilities is
shown as a decimal and as a percentage-point difference.

## Dice roll experiment

For a fair six-sided die, the theoretical probability of any face is:

`P(Any face) = 1 / 6 ≈ 0.1667`

The simulation performs the requested number of independent rolls, counts
each face, and calculates:

`Experimental probability = Frequency of a face / Total rolls`

The output compares every face with the theoretical probability.

## Requirements

- Python 3.11 or newer
- NumPy 2.3.5
- Pandas 2.3.3

## Install dependencies

Create and activate a virtual environment in Windows PowerShell:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Run the simulation

From the repository root in Windows PowerShell:

```powershell
python main.py --experiment coin --trials 100
```

Run a dice simulation:

```powershell
python main.py --experiment dice --trials 600
```

For reproducible results, provide a seed:

```powershell
python main.py --experiment coin --trials 100 --seed 42
```

Omit `--experiment` to display an interactive menu:

```powershell
python main.py --trials 100
```

Export a DataFrame to CSV:

```powershell
python main.py --experiment dice --trials 600 --seed 42 --csv dice-results.csv
```

The CSV contains outcome, frequency, experimental probability, theoretical
probability, absolute probability difference, percentage-point difference,
and expected frequency.

The trial count must be an integer from 1 to 10,000,000.

## Run the tests

```powershell
python -m unittest discover -s tests -v
```

## Statistical DataFrame

The analysis module converts outcome counts into a Pandas DataFrame. For a
known coin-toss example with 3 heads and 1 tail, the DataFrame contains:

```text
Outcome  Frequency  Experimental Probability  Theoretical Probability
Heads            3                      0.75                      0.5
Tails            1                      0.25                      0.5
```

The DataFrame also includes absolute probability difference,
percentage-point difference, and expected frequency. NumPy arrays are used
to calculate these columns.

## Project structure

```text
.
|-- main.py
|-- simulations/
|   |-- __init__.py
|   |-- probability.py
|   |-- coin_toss.py
|   |-- dice.py
|   `-- analysis.py
|-- tests/
|   |-- test_coin_toss.py
|   |-- test_dice.py
|   `-- test_analysis.py
|-- requirements.txt
|-- .github/
|   `-- copilot-instructions.md
`-- docs/
    `-- development-progress.md
```

## Planned future experiments

Later iterations will add Matplotlib charts, a Streamlit dashboard, Monty
Hall, birthday collisions, Monte Carlo estimation of pi, and convergence
analysis.

## Development tools and AI assistance

GitHub Copilot assisted with planning, implementation, testing, and
documentation. The student remains responsible for reviewing and
understanding all changes before committing them.
