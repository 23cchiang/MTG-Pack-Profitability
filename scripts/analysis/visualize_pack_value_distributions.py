
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt


# --------------------------------------------------
# PROJECT PATHS
# --------------------------------------------------

ROOT = Path(__file__).resolve().parents[2]

RESULTS = ROOT / "results" / "individual_sets"
FIGURES = ROOT / "results" / "comparisons" / "figures"
TABLES = ROOT / "results" / "comparisons" / "tables"

FIGURES.mkdir(parents=True, exist_ok=True)
TABLES.mkdir(parents=True, exist_ok=True)


# --------------------------------------------------
# SET CONFIGURATION
# --------------------------------------------------

SET_CODES = [
    "DFT", "FIN", "EOE", "TDM",
    "SOS", "FRA", "ECL", "TLA"
]

PACK_PRICES = {
    "DFT": 4.99,
    "FIN": 9.34,
    "EOE": 7.60,
    "TDM": 6.58,
    "SOS": 4.87,
    "FRA": 5.02,
    "ECL": 4.84,
    "TLA": 4.87,
}

# Prefer the standard baseline column when available.
VALUE_COLUMN_CANDIDATES = [
    "pack_value_baseline_usd",
    "pack_value_spg_nonfoil_usd",
]


# --------------------------------------------------
# LOAD SIMULATION DATA
# --------------------------------------------------

datasets = {}
summary_rows = []

for set_code in SET_CODES:

    file_path = (
        RESULTS / set_code / "tables"
        / f"{set_code}_monte_carlo_pack_values.csv"
    )

    if not file_path.exists():
        raise FileNotFoundError(
            f"Missing Monte Carlo data for {set_code}: {file_path}"
        )

    data = pd.read_csv(file_path)

    value_column = next(
        (
            column for column in VALUE_COLUMN_CANDIDATES
            if column in data.columns
        ),
        None
    )

    if value_column is None:
        raise ValueError(
            f"No recognized baseline value column for {set_code}. "
            f"Available columns: {list(data.columns)}"
        )

    values = data[value_column].dropna()

    if values.empty:
        raise ValueError(
            f"No simulated pack values found for {set_code}."
        )

    datasets[set_code] = values

    summary_rows.append({
        "set_code": set_code,
        "simulated_packs": len(values),
        "mean_pack_value_usd": values.mean(),
        "median_pack_value_usd": values.median(),
        "minimum_pack_value_usd": values.min(),
        "maximum_pack_value_usd": values.max(),
        "90th_percentile_usd": values.quantile(0.90),
        "99th_percentile_usd": values.quantile(0.99),
        "pack_price_usd": PACK_PRICES[set_code],
        "probability_recovering_pack_cost_percent": (
            (values >= PACK_PRICES[set_code]).mean() * 100
        )
    })


# --------------------------------------------------
# SAVE SUMMARY TABLE
# --------------------------------------------------

summary = pd.DataFrame(summary_rows)

summary_path = TABLES / "individual_pack_distribution_summary.csv"
summary.to_csv(summary_path, index=False)


# --------------------------------------------------
# PRINT SUMMARY STATISTICS
# --------------------------------------------------

print("\nPACK VALUE DISTRIBUTION SUMMARY")
print("=" * 65)

for _, row in summary.iterrows():

    print(f"\n{row['set_code']}")
    print(f"Simulated packs: {row['simulated_packs']:,}")
    print(f"Mean value:      ${row['mean_pack_value_usd']:.2f}")
    print(f"Median value:    ${row['median_pack_value_usd']:.2f}")
    print(f"Minimum value:   ${row['minimum_pack_value_usd']:.2f}")
    print(f"Maximum value:   ${row['maximum_pack_value_usd']:.2f}")
    print(f"90th percentile: ${row['90th_percentile_usd']:.2f}")
    print(f"99th percentile: ${row['99th_percentile_usd']:.2f}")
    print(
        f"Recovery probability: "
        f"{row['probability_recovering_pack_cost_percent']:.2f}%"
    )


# --------------------------------------------------
# CREATE 2x4 HISTOGRAM GRID
# --------------------------------------------------

fig, axes = plt.subplots(
    2, 4,
    figsize=(20, 11)
)

axes = axes.flatten()

for index, set_code in enumerate(SET_CODES):

    ax = axes[index]
    values = datasets[set_code]

    pack_price = PACK_PRICES[set_code]
    mean_value = values.mean()
    median_value = values.median()

    # Display values up to the 99th percentile.
    # All observations remain included in summary statistics.
    upper_limit = values.quantile(0.99)
    visible_values = values[values <= upper_limit]

    ax.hist(
        visible_values,
        bins=60,
        edgecolor="black",
        alpha=0.75
    )

    ax.axvline(
        pack_price,
        linestyle="--",
        linewidth=1.8,
        label=f"Pack cost (${pack_price:.2f})"
    )

    ax.axvline(
        mean_value,
        linestyle="-",
        linewidth=1.8,
        label=f"Mean (${mean_value:.2f})"
    )

    ax.axvline(
        median_value,
        linestyle=":",
        linewidth=1.8,
        label=f"Median (${median_value:.2f})"
    )

    ax.set_title(set_code)
    ax.set_xlabel("Simulated Pack Value ($)")
    ax.set_ylabel("Number of Packs")
    ax.legend(fontsize=8)
    ax.grid(axis="y", alpha=0.25)


# --------------------------------------------------
# OVERALL FORMATTING
# --------------------------------------------------

fig.suptitle(
    "Monte Carlo Pack Value Distributions Across Eight Sets",
    fontsize=17
)

fig.text(
    0.5,
    0.015,
    "Histograms display values up to each set's 99th percentile. "
    "All simulated packs are included in summary statistics.",
    ha="center",
    fontsize=10
)

plt.tight_layout(rect=[0, 0.045, 1, 0.94])


# --------------------------------------------------
# SAVE FIGURE
# --------------------------------------------------

output_path = FIGURES / "pack_value_distributions.png"

plt.savefig(
    output_path,
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print(f"\nChart saved to: {output_path}")
print(f"Summary table saved to: {summary_path}")
