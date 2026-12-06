
from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


# --------------------------------------------------
# Configuration
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[2]

SETS = ["DFT", "FIN", "EOE", "TDM", "SOS", "FRA", "ECL", "TLA"]

ANALYTICAL_EV = {
    "DFT": 5.3067,
    "FIN": 8.9484,
    "EOE": 8.1066,
    "TDM": 6.4899,
    "SOS": 5.2388,
    "FRA": 6.3651,
    "ECL": 5.5149,
    "TLA": 6.1028,
}

VALUE_COLUMNS = {
    "DFT": "pack_value_spg_nonfoil_usd",
    "FIN": "pack_value_baseline_usd",
    "EOE": "pack_value_baseline_usd",
    "TDM": "pack_value_baseline_usd",
    "SOS": "pack_value_baseline_usd",
    "FRA": "pack_value_baseline_usd",
    "ECL": "pack_value_baseline_usd",
    "TLA": "pack_value_baseline_usd",
}

OUTPUT_DIR = PROJECT_ROOT / "results" / "comparisons"
FIGURES_DIR = OUTPUT_DIR / "figures"

FIGURES_DIR.mkdir(parents=True, exist_ok=True)


# --------------------------------------------------
# Load Monte Carlo results
# --------------------------------------------------

simulation_data = {}
comparison_rows = []

for set_code in SETS:

    input_path = (
        PROJECT_ROOT
        / "results"
        / "individual_sets"
        / set_code
        / "tables"
        / f"{set_code}_monte_carlo_pack_values.csv"
    )

    df = pd.read_csv(input_path)

    value_column = VALUE_COLUMNS[set_code]

    if value_column not in df.columns:
        raise ValueError(
            f"{set_code}: Missing expected column {value_column}"
        )

    values = df[value_column].dropna().to_numpy()

    analytical_ev = ANALYTICAL_EV[set_code]
    monte_carlo_mean = np.mean(values)

    difference = monte_carlo_mean - analytical_ev
    absolute_error = abs(difference)
    percent_error = (
        absolute_error / abs(analytical_ev) * 100
    )

    simulation_data[set_code] = values

    comparison_rows.append({
        "set_code": set_code,
        "analytical_expected_value_usd": analytical_ev,
        "monte_carlo_sample_mean_usd": monte_carlo_mean,
        "difference_usd": difference,
        "absolute_error_usd": absolute_error,
        "absolute_percent_error": percent_error,
        "number_of_simulations": len(values),
    })

    print(
        f"{set_code}: "
        f"Analytical EV = ${analytical_ev:.4f}, "
        f"Monte Carlo mean = ${monte_carlo_mean:.4f}, "
        f"Difference = ${difference:.4f}"
    )


# --------------------------------------------------
# Save comparison table
# --------------------------------------------------

comparison_df = pd.DataFrame(comparison_rows)

comparison_path = (
    OUTPUT_DIR / "analytical_vs_monte_carlo_ev.csv"
)

comparison_df.to_csv(comparison_path, index=False)

print(f"\nSaved comparison table: {comparison_path}")


# --------------------------------------------------
# Figure 1: Analytical EV vs Monte Carlo mean
# --------------------------------------------------

fig, ax = plt.subplots(figsize=(9, 7))

analytical_values = comparison_df[
    "analytical_expected_value_usd"
]

monte_carlo_values = comparison_df[
    "monte_carlo_sample_mean_usd"
]

ax.scatter(
    analytical_values,
    monte_carlo_values,
    s=90
)

for _, row in comparison_df.iterrows():
    ax.annotate(
        row["set_code"],
        (
            row["analytical_expected_value_usd"],
            row["monte_carlo_sample_mean_usd"]
        ),
        xytext=(6, 6),
        textcoords="offset points"
    )

minimum = min(
    analytical_values.min(),
    monte_carlo_values.min()
)

maximum = max(
    analytical_values.max(),
    monte_carlo_values.max()
)

ax.plot(
    [minimum, maximum],
    [minimum, maximum],
    linestyle="--",
    label="Perfect agreement (y = x)"
)

ax.set_xlabel("Analytical Expected Value ($)")
ax.set_ylabel("Monte Carlo Sample Mean ($)")
ax.set_title("Analytical Expected Value vs. Monte Carlo Sample Mean")

ax.legend()
ax.grid(True, alpha=0.3)

fig.tight_layout()

figure_one_path = (
    FIGURES_DIR / "analytical_vs_monte_carlo_ev.png"
)

fig.savefig(figure_one_path, dpi=300)
plt.close(fig)

print(f"Saved figure: {figure_one_path}")


# --------------------------------------------------
# Figure 2: Running Monte Carlo sample mean
# --------------------------------------------------

fig, axes = plt.subplots(
    2, 4,
    figsize=(20, 11)
)

axes = axes.flatten()

for ax, set_code in zip(axes, SETS):

    values = simulation_data[set_code]

    analytical_ev = ANALYTICAL_EV[set_code]

    running_mean = np.cumsum(values) / np.arange(
        1, len(values) + 1
    )

    sample_numbers = np.arange(1, len(values) + 1)

    # Hide the first 999 observations visually.
    # Running means still include every simulation.
    display_start = 1000

    ax.plot(
        sample_numbers[display_start - 1:],
        running_mean[display_start - 1:],
        linewidth=1
    )

    ax.set_xlim(display_start, len(values))

    ax.axhline(
        analytical_ev,
        linestyle="--",
        label=f"Analytical EV = ${analytical_ev:.4f}"
    )

    ax.set_title(set_code)
    ax.set_xlabel("Number of Simulated Packs")
    ax.set_ylabel("Running Sample Mean ($)")
    ax.grid(True, alpha=0.3)
    ax.legend(fontsize=8)

fig.suptitle(
    "Convergence of Monte Carlo Sample Means to Analytical EV",
    fontsize=15
)

fig.tight_layout()

figure_two_path = (
    FIGURES_DIR / "monte_carlo_running_mean_convergence.png"
)

fig.savefig(figure_two_path, dpi=300)
plt.close(fig)

print(f"Saved figure: {figure_two_path}")


# --------------------------------------------------
# Final summary
# --------------------------------------------------

print("\nCONVERGENCE ANALYSIS COMPLETE")
print(f"Sets analyzed: {len(SETS)}")
print(
    "Total simulations:",
    sum(len(values) for values in simulation_data.values())
)
print(f"Output directory: {OUTPUT_DIR}")
