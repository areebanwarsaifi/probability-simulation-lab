"""Interactive Streamlit dashboard for probability simulations."""

from __future__ import annotations

import math

import streamlit as st

from simulations import (
    build_results_dataframe,
    build_birthday_dataframe,
    create_pi_chart,
    build_monty_hall_dataframe,
    calculate_coin_toss_convergence,
    create_frequency_chart,
    create_probability_comparison_chart,
    create_convergence_chart,
    estimate_pi,
    simulate_coin_toss,
    birthday_collision_probability,
    simulate_birthday_collisions,
    simulate_pi_points,
    simulate_dice_rolls,
    simulate_monty_hall,
)
from simulations.coin_toss import THEORETICAL_HEADS_PROBABILITY
from simulations.dice import THEORETICAL_DICE_PROBABILITY
from simulations.monty_hall import THEORETICAL_STAY_PROBABILITY


MAX_DASHBOARD_TRIALS = 1_000_000


def get_experiment_details(
    experiment: str,
    group_size: int = 23,
) -> tuple[float, str]:
    """Return the theoretical probability and explanation for an experiment."""
    if experiment == "Coin toss":
        return THEORETICAL_HEADS_PROBABILITY, (
            "A fair coin has a theoretical heads probability of 1/2."
        )
    if experiment == "Dice roll":
        return THEORETICAL_DICE_PROBABILITY, (
            "A fair six-sided die has a theoretical probability of 1/6 for "
            "each face."
        )
    if experiment == "Monty Hall":
        return THEORETICAL_STAY_PROBABILITY, (
            "Under these rules, staying wins with probability 1/3 while "
            "switching wins with probability 2/3."
        )
    if experiment == "Monte Carlo pi":
        return math.pi / 4, (
            "The quarter-circle area is pi/4 of the unit-square area."
        )
    theoretical = birthday_collision_probability(group_size)
    return theoretical, (
        "The probability of at least one matching birthday is calculated "
        "from the complementary probability that all birthdays are distinct."
    )


def run_simulation(
    experiment: str,
    trials: int,
    seed: int | None,
    group_size: int = 23,
) -> tuple[
    dict[str, int] | dict[int, int],
    float,
    list[tuple[float, float]],
    list[tuple[float, float]],
]:
    """Run the selected experiment and return counts and theoretical value."""
    theoretical_probability, _ = get_experiment_details(
        experiment,
        group_size,
    )
    if experiment == "Coin toss":
        return simulate_coin_toss(trials, seed), theoretical_probability, [], []
    if experiment == "Dice roll":
        return simulate_dice_rolls(trials, seed), theoretical_probability, [], []
    if experiment == "Monty Hall":
        return simulate_monty_hall(trials, seed), theoretical_probability, [], []
    if experiment == "Monte Carlo pi":
        inside, outside = simulate_pi_points(trials, seed)
        return (
            {"Inside": len(inside), "Outside": len(outside)},
            theoretical_probability,
            inside,
            outside,
        )
    collision_count = simulate_birthday_collisions(
        group_size,
        trials,
        seed,
    )
    return {"Collision": collision_count}, theoretical_probability, [], []


def main() -> None:
    """Render the interactive probability dashboard."""
    st.set_page_config(page_title="Probability Simulation Lab", layout="wide")
    st.title("Probability Simulation Lab")
    st.write(
        "Compare experimental probability with theoretical probability "
        "using a random simulation."
    )

    with st.sidebar:
        st.header("Simulation settings")
        experiment = st.radio(
            "Experiment",
            (
                "Coin toss",
                "Dice roll",
                "Monty Hall",
                "Birthday paradox",
                "Monte Carlo pi",
            ),
        )
        trials = st.number_input(
            "Number of trials",
            min_value=1,
            max_value=MAX_DASHBOARD_TRIALS,
            value=100,
            step=100,
        )
        group_size = 23
        if experiment == "Birthday paradox":
            group_size = int(
                st.number_input(
                    "Number of people",
                    min_value=0,
                    max_value=10_000,
                    value=23,
                    step=1,
                )
            )
        use_seed = st.checkbox("Use a reproducible seed")
        seed = None
        if use_seed:
            seed = int(
                st.number_input(
                    "Random seed",
                    min_value=0,
                    max_value=2_147_483_647,
                    value=42,
                    step=1,
                )
            )
        run_clicked = st.button("Run Simulation", type="primary")

    current_settings = (experiment, int(trials), seed, group_size)
    if run_clicked:
        counts, theoretical_probability, inside_points, outside_points = (
            run_simulation(
                experiment,
                int(trials),
                seed,
                group_size,
            )
        )
        if experiment == "Monty Hall":
            results = build_monty_hall_dataframe(
                counts["Stay wins"],
                counts["Switch wins"],
                int(trials),
            )
        elif experiment == "Birthday paradox":
            collision_count = counts["Collision"]
            results = build_birthday_dataframe(
                collision_count,
                int(trials),
                theoretical_probability,
            )
        else:
            results = build_results_dataframe(
                counts,
                theoretical_probability,
            )

        st.session_state["simulation"] = {
            "settings": current_settings,
            "results": results,
            "inside_points": inside_points,
            "outside_points": outside_points,
        }
        if experiment == "Coin toss":
            st.session_state["simulation"]["convergence"] = (
                calculate_coin_toss_convergence(int(trials), seed)
            )

    stored = st.session_state.get("simulation")
    if stored is None or stored["settings"] != current_settings:
        st.info("Choose settings and run a simulation to see results.")
        return

    results = stored["results"]
    theoretical_probability, explanation = get_experiment_details(
        experiment,
        group_size,
    )

    st.subheader("Statistical summary")
    first_experimental = float(results["Experimental Probability"].iloc[0])
    st.metric(
        "First outcome experimental probability",
        f"{first_experimental:.4f}",
    )
    st.metric(
        "Theoretical probability",
        f"{theoretical_probability:.4f}",
    )
    if "Absolute Probability Difference" in results:
        st.metric(
            "Maximum absolute difference",
            f"{results['Absolute Probability Difference'].max():.4f}",
        )
    if experiment == "Monte Carlo pi":
        pi_result = estimate_pi(
            len(stored["inside_points"]),
            int(trials),
        )
        st.metric("Estimated pi", f"{pi_result['estimated_pi']:.6f}")
        st.metric("Actual pi", f"{pi_result['actual_pi']:.6f}")
        st.metric(
            "Absolute estimation error",
            f"{pi_result['absolute_error']:.6f}",
        )

    st.subheader("Results table")
    st.dataframe(results, width="stretch", hide_index=True)

    st.subheader("Charts")
    frequency_chart = create_frequency_chart(results)
    probability_chart = create_probability_comparison_chart(results)
    st.pyplot(frequency_chart, clear_figure=True)
    st.pyplot(probability_chart, clear_figure=True)
    if experiment == "Monte Carlo pi":
        pi_chart = create_pi_chart(
            stored["inside_points"],
            stored["outside_points"],
        )
        st.pyplot(pi_chart, clear_figure=True)
    if experiment == "Coin toss":
        convergence_chart = create_convergence_chart(
            stored["convergence"]
        )
        st.pyplot(convergence_chart, clear_figure=True)

    csv_data = results.to_csv(index=False).encode("utf-8")
    st.download_button(
        "Download CSV",
        data=csv_data,
        file_name="simulation-results.csv",
        mime="text/csv",
    )

    st.subheader("Mathematical explanation")
    st.write(explanation)
    st.write(
        "Experimental probability is the outcome frequency divided by "
        "the total number of trials."
    )
    st.write(
        "A larger number of trials generally improves convergence, but "
        "individual simulation runs can still fluctuate."
    )


if __name__ == "__main__":
    main()
