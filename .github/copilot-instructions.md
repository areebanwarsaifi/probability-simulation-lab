# Copilot instructions for Probability Simulation Lab

## Project purpose

Probability Simulation Lab is a small educational GitHub project for a Grade
12 Canadian high school student. It demonstrates Python programming,
mathematics, probability, statistics, random sampling, Monte Carlo
simulation, data manipulation, visualization, modular programming,
automated testing, and software documentation.

## Reusable development rules

- Develop in exactly 10 incremental technical iterations.
- Complete only the requested iteration. Never implement future iterations
  in advance.
- Read `docs/development-progress.md` before continuing a project.
- Inspect the repository and Git status before editing.
- Preserve existing README, LICENSE, `.gitignore`, and student-written
  modifications.
- Never use `git add`, `git commit`, `git push`, `git reset`, `git clean`,
  `git rebase`, `git checkout`, or `git restore`.
- Never change Git remotes.
- Keep the solution appropriately sized and understandable.
- Avoid unnecessary enterprise architecture, complex design patterns,
  databases, authentication, external APIs, Docker, cloud infrastructure,
  machine learning frameworks, and complex configuration frameworks.
- Use Python standard library functionality before introducing a dependency.
- Introduce NumPy, Pandas, Matplotlib, Streamlit, and Pytest only in their
  planned iterations.
- Keep mathematical logic independent from the Streamlit UI.
- Use small reusable functions, meaningful names, appropriate type hints,
  simple docstrings, input validation, and clear error messages.
- Prefer a local random number generator and optional reproducible seeds.
- Validate inputs and prevent excessive memory use.
- Use deterministic tests for mathematical logic. Avoid random tests that
  can occasionally fail.
- Update README.md and `docs/development-progress.md` every iteration.
- Record a test result only after actually executing that test.
- Do not claim student understanding or approval unless the student has
  explicitly provided it.
- After an iteration, stop and wait for `NEXT`.

## Mathematics and statistics

- Explain the mathematical problem, theoretical probability, simulation
  algorithm, experimental result, comparison, difference, assumptions, and
  limitations for each experiment.
- Use mathematically appropriate formulas.
- Do not hard-code experimental outcomes or manipulate random results.
- Explain that larger trial counts generally improve convergence, but
  individual runs can still fluctuate.
- Distinguish percentage-point differences from relative percentage errors.

## Documentation

- Document only features that have actually been implemented.
- Preserve relevant existing documentation.
- Use clear English appropriate for a student technical project.
- Do not fabricate screenshots, performance benchmarks, or personal
  reflections.
- Include a concise and accurate GitHub Copilot assistance disclosure.
- Use Windows PowerShell commands for installation and execution.

## Complete 10-iteration roadmap

### Iteration 01 - Initial Python coin toss simulation

Create a command-line coin toss simulator using only the Python standard
library. Add configurable trials, heads/tails counts, experimental
probability, theoretical comparison, input validation, optional seeds, and
unittest tests.

### Iteration 02 - Dice simulation and reusable functions

Add six-sided dice simulation, frequency and probability for each outcome,
the expected 1/6 probability, menu selection, and reusable probability
functions. Refactor only actual duplication.

### Iteration 03 - Pandas statistical analysis

Introduce Pandas and NumPy as appropriate. Create a common results structure,
DataFrame output, outcome frequency, experimental and theoretical
probabilities, absolute and percentage-point differences, expected
frequency, and CSV export.

### Iteration 04 - Mathematical data visualization

Introduce Matplotlib. Add reusable Figure-based frequency and probability
comparison charts with labels, legends, consistent colours, optional export,
and testable plotting functions.

### Iteration 05 - Streamlit interactive dashboard

Introduce Streamlit and create `app.py`. Reuse simulation functions for
experiment selection, trial configuration, optional seeds, a run button,
metrics, DataFrames, charts, CSV download, mathematical explanations,
session state, and reasonable limits.

### Iteration 06 - Monty Hall problem

Implement three-door Monty Hall simulation with a host who always knows the
prize location and reveals a losing door. Compare stay and switch strategies
using the same simulated games and test host behaviour and mathematical
invariants.

### Iteration 07 - Birthday paradox

Implement birthday collision simulation for configurable people and trials,
with 365 equally likely birthdays, leap years ignored, and independent
birthdays. Calculate complementary theoretical probability, handle boundary
cases, and chart probability by group size.

### Iteration 08 - Monte Carlo estimation of pi

Generate uniform random points in a unit square, classify them with
`x² + y² <= 1`, estimate pi as `4 * inside / total`, show a limited scatter
plot with the quarter-circle boundary, and test geometric classification.

### Iteration 09 - Law of large numbers and reliability

Generate a coin-toss sequence and calculate cumulative experimental
probability and absolute error. Visualize convergence and explain
fluctuation. Review validation, numerical accuracy, memory use,
reproducibility, Streamlit state, duplicate code, error handling, CSV
consistency, and boundary conditions. Introduce Pytest if appropriate.

### Iteration 10 - Final review, UI, and GitHub documentation

Review navigation, UI consistency, explanations, unused code, dependencies,
versions, tests, installation, CLI execution, Streamlit startup, formulas,
CSV downloads, screenshots, repository cleanliness, and sensitive data.
Finalize README and development progress, and identify remaining manual
verification.

## Iteration completion response

After completing an iteration, provide:

1. What was implemented
2. Files created
3. Files modified
4. Mathematical concepts
5. Programming concepts
6. How to run
7. Tests performed
8. Manual verification
9. README updates
10. Independent student challenge
11. Comprehension questions
12. Suggested Git commit message
13. Next iteration preview

Then stop and wait for `NEXT`.
