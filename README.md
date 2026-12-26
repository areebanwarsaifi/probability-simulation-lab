# Probability Simulation Lab

## Overview

Probability Simulation Lab is a small educational Python project that uses
random simulation to compare experimental probability with theoretical
probability. It provides a command-line interface and an interactive
Streamlit dashboard.

The project demonstrates Python programming, probability, statistics,
random sampling, Monte Carlo simulation, data manipulation, visualization,
modular programming, automated testing, and documentation.

## Motivation

The application makes probability concepts easier to inspect by generating
random outcomes, calculating frequencies, comparing them with theoretical
values, and displaying the results in tables and charts.

## Features

- Coin toss simulation with optional reproducible seeds
- Six-sided dice simulation with frequency for each face
- Monty Hall stay-versus-switch simulation
- Birthday collision simulation
- Monte Carlo estimation of pi
- Cumulative coin-toss convergence analysis
- Pandas DataFrames and CSV export
- Matplotlib frequency, probability, pi, and convergence charts
- Streamlit dashboard with session-state protection
- Input validation and reasonable dashboard limits
- Automated tests with unittest and Pytest

## Experiments

### Coin toss

A fair coin has:

`P(Heads) = 1/2 = 0.5`

The simulation counts heads and tails and calculates each experimental
probability as outcome frequency divided by total tosses.

### Dice roll

A fair six-sided die has:

`P(Any face) = 1/6 ≈ 0.1667`

The dashboard displays the frequency and probability of each face.

### Monty Hall

The host always knows the prize location, reveals a losing door that was not
selected, and chooses randomly when two valid doors exist. Staying has
theoretical probability `1/3`; switching has `2/3`.

### Birthday paradox

For a group of `n` people:

`P(at least one match) = 1 - product((365-i)/365)`

where `i` ranges from 0 to `n-1`. The implementation assumes 365 equally
likely birthdays, ignores leap years, and treats birthdays as independent.
For groups larger than 365, the probability is 1.

### Monte Carlo estimation of pi

Random points are generated uniformly in a unit square. A point is inside
the quarter circle when:

`x² + y² <= 1`

The estimate uses:

`Estimated pi = 4 × inside points / total points`

All generated points contribute to the estimate. The chart may display a
limited subset to maintain dashboard performance.

### Law of large numbers

For one sequence of coin tosses, the dashboard calculates cumulative heads
probability and absolute error at every trial count. The chart shows that
the running result generally approaches 0.5, while individual fluctuations
can still occur.

## Mathematical Concepts

- Experimental and theoretical probability
- Absolute probability difference
- Percentage-point difference
- Expected frequency
- Complementary probability
- Conditional probability
- Geometric probability
- Monte Carlo sampling
- Cumulative probability
- Convergence and the law of large numbers

## Technologies Used

- Python 3.11 or newer
- Python standard library
- NumPy 2.3.5
- Pandas 2.3.3
- Matplotlib 3.11.2
- Streamlit 1.69.0
- Pytest 9.2.0

## Installation

From the repository root in Windows PowerShell:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Running the Application

Start the Streamlit dashboard:

```powershell
python -m streamlit run app.py
```

The dashboard is available at the local address printed by Streamlit,
normally `http://localhost:8501`.

Run the command-line interface:

```powershell
python main.py --experiment coin --trials 100 --seed 42
python main.py --experiment dice --trials 600 --seed 42
```

Omit `--experiment` to use the interactive menu:

```powershell
python main.py --trials 100
```

Export a CSV:

```powershell
python main.py --experiment dice --trials 600 --seed 42 --csv results.csv
```

Export charts:

```powershell
python main.py --experiment dice --trials 600 --seed 42 `
  --frequency-chart frequency.png `
  --probability-chart probability.svg
```

## Simulation Examples

A seeded 600-roll dice simulation produced these frequencies:

```text
Face 1: 107
Face 2: 105
Face 3: 97
Face 4: 84
Face 5: 100
Face 6: 107
```

The frequencies sum to 600. The theoretical frequency for each face is 100,
but the simulated frequencies fluctuate around that value.

For 23 people, the theoretical birthday-collision probability is
approximately 0.507297, or 50.7297%.

## Visualizations

The application provides:

- Frequency distribution charts
- Experimental-versus-theoretical probability charts
- Monty Hall stay-versus-switch charts
- Birthday collision charts
- Monte Carlo pi scatter charts
- Cumulative probability and absolute-error charts

Charts are created as Matplotlib `Figure` objects, which keeps plotting
separate from simulation logic and allows later Streamlit display.

No screenshots are currently stored in the repository. The student can
capture dashboard screenshots manually after running the application.

## Testing

Run the full suite with unittest:

```powershell
python -m unittest discover -s tests -v
```

Run the same tests with Pytest:

```powershell
python -m pytest -q
```

The tests cover validation, reproducibility, count totals, known
theoretical values, host behavior, boundary cases, DataFrames, CSV export,
chart structure, pi classification, convergence, and Streamlit startup.

## Project Structure

```text
.
|-- app.py
|-- main.py
|-- requirements.txt
|-- simulations/
|   |-- __init__.py
|   |-- probability.py
|   |-- coin_toss.py
|   |-- dice.py
|   |-- analysis.py
|   |-- visualization.py
|   |-- monty_hall.py
|   |-- birthday.py
|   |-- pi_estimation.py
|   `-- convergence.py
|-- tests/
|-- docs/
|   `-- development-progress.md
`-- .github/
    `-- copilot-instructions.md
```

## Observations and Limitations

- Random sequences are generated by local `random.Random` instances.
- A fixed seed produces a reproducible sequence.
- Larger trial counts generally improve convergence, but individual runs can
  still fluctuate.
- The birthday experiment assumes 365 equally likely birthdays and ignores
  leap years.
- The Monty Hall rules require the host to know the prize and reveal a losing
  door.
- The pi chart limits displayed points; the numerical estimate uses every
  generated point.
- The dashboard limits trials to 1,000,000 for responsiveness.
- The Streamlit dashboard requires a local Python environment.

## Future Improvements

Possible later additions include:

- More probability experiments
- Additional statistical confidence measures
- Optional chart image download in the dashboard
- A GitHub Actions test workflow
- Additional accessibility and keyboard checks

## Development Tools and AI Assistance

GitHub Copilot assisted with planning, implementation, testing, and
documentation. The AI-generated implementation was reviewed and tested
within this repository; the student remains responsible for reviewing and
understanding all changes before committing them.

Personal observations and learning reflections can be added by the student
in their own words.
