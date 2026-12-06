
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt


# --------------------------------------------------
# PROJECT PATHS
# --------------------------------------------------

ROOT = Path(__file__).resolve().parents[2]

RESULTS = ROOT / "results" / "individual_sets"
OUTPUT_DIR = ROOT / "results" / "comparisons"

FIGURES = OUTPUT_DIR / "figures"
TABLES = OUTPUT_DIR / "tables"

FIGURES.mkdir(parents=True, exist_ok=True)
TABLES.mkdir(parents=True, exist_ok=True)


# --------------------------------------------------
# LOAD SENSITIVITY DATA FOR ALL EIGHT SETS
# --------------------------------------------------

SET_CODES = [
    "DFT", "FIN", "EOE", "TDM",
    "SOS", "FRA", "ECL", "TLA"
]

BASELINE_LABELS = {
    "DFT": ["Standard baseline", "SPG nonfoil baseline"],
    "FIN": ["Standard baseline"],
    "EOE": ["Standard baseline"],
    "TDM": ["Standard baseline"],
    "SOS": ["Standard baseline"],
    "FRA": ["Standard baseline"],
    "ECL": ["Standard baseline"],
    "TLA": ["Standard baseline"],
}

expected_declines = [0.0, 10.0, 20.0, 30.0]

sensitivity_frames = []

for set_code in SET_CODES:

    file_path = (
        RESULTS / set_code / "tables"
        / f"{set_code}_market_value_recovery_and_sensitivity.csv"
    )

    if not file_path.exists():
        raise FileNotFoundError(
            f"Missing sensitivity results for {set_code}: {file_path}"
        )

    data = pd.read_csv(file_path)

    available_labels = data["finish_assumption"].dropna().unique()

    baseline_label = next(
        (
            label for label in BASELINE_LABELS[set_code]
            if label in available_labels
        ),
        None
    )

    if baseline_label is None:
        raise ValueError(
            f"No recognized baseline for {set_code}. "
            f"Available labels: {list(available_labels)}"
        )

    data = data[
        data["finish_assumption"] == baseline_label
    ].copy()

    data = data.sort_values("market_price_decline_percent")

    actual = data["market_price_decline_percent"].tolist()

    if actual != expected_declines:
        raise ValueError(
            f"Unexpected price-decline scenarios for {set_code}: {actual}"
        )

    data["set_code"] = set_code
    sensitivity_frames.append(data)

comparison = pd.concat(
    sensitivity_frames,
    ignore_index=True
)

table_path = TABLES / "market_price_sensitivity_comparison.csv"
comparison.to_csv(table_path, index=False)


# --------------------------------------------------
# PRINT RESULTS
# --------------------------------------------------

print("\nMARKET-PRICE SENSITIVITY COMPARISON")
print("=" * 75)

for set_code in SET_CODES:

    data = comparison[
        comparison["set_code"] == set_code
    ]

    print(f"\n{set_code}")

    for _, row in data.iterrows():
        print(
            f"Price decline: "
            f"{row['market_price_decline_percent']:5.1f}% | "
            f"Mean value: "
            f"${row['mean_pack_market_value_usd']:6.2f} | "
            f"Mean P/L: "
            f"${row['mean_profit_loss_per_pack_usd']:6.2f} | "
            f"Recovery probability: "
            f"{row['probability_pack_value_at_least_cost_percent']:.2f}%"
        )


# --------------------------------------------------
# CREATE THREE-PANEL SENSITIVITY COMPARISON
# --------------------------------------------------

declines = expected_declines

fig, axes = plt.subplots(
    1, 3,
    figsize=(21, 7)
)

for set_code in SET_CODES:

    data = comparison[
        comparison["set_code"] == set_code
    ].sort_values("market_price_decline_percent")

    values = data["mean_pack_market_value_usd"]
    profit = data["mean_profit_loss_per_pack_usd"]
    recovery = data[
        "probability_pack_value_at_least_cost_percent"
    ]

    # Panel 1: Mean pack market value
    ax = axes[0]

    ax.plot(
        declines,
        values,
        marker="o",
        linewidth=2,
        markersize=6,
        label=set_code
    )

    # Panel 2: Mean profit/loss per pack
    ax = axes[1]

    ax.plot(
        declines,
        profit,
        marker="o",
        linewidth=2,
        markersize=6,
        label=set_code
    )

    # Panel 3: Probability of recovering pack cost
    ax = axes[2]

    ax.plot(
        declines,
        recovery,
        marker="o",
        linewidth=2,
        markersize=6,
        label=set_code
    )


# --------------------------------------------------
# PANEL FORMATTING
# --------------------------------------------------

axes[0].set_title("Mean Pack Market Value")
axes[0].set_xlabel("Market Price Decline (%)")
axes[0].set_ylabel("Expected Pack Value ($)")
axes[0].set_xticks(declines)
axes[0].grid(True, alpha=0.3)

axes[1].set_title("Mean Profit/Loss Per Pack")
axes[1].set_xlabel("Market Price Decline (%)")
axes[1].set_ylabel("Mean Profit/Loss ($)")
axes[1].set_xticks(declines)
axes[1].axhline(
    0,
    linestyle="--",
    color="black",
    linewidth=1.2,
    label="Break-even"
)
axes[1].grid(True, alpha=0.3)

axes[2].set_title("Probability of Recovering Pack Cost")
axes[2].set_xlabel("Market Price Decline (%)")
axes[2].set_ylabel("Recovery Probability (%)")
axes[2].set_xticks(declines)
axes[2].set_ylim(0, 100)
axes[2].grid(True, alpha=0.3)


# Shared legend
handles, labels = axes[0].get_legend_handles_labels()

fig.legend(
    handles,
    labels,
    loc="upper center",
    ncol=8,
    bbox_to_anchor=(0.5, 0.98)
)


# --------------------------------------------------
# OVERALL FORMATTING
# --------------------------------------------------

fig.suptitle(
    "Market-Price Sensitivity Across Eight Sets",
    fontsize=17,
    y=1.04
)

fig.text(
    0.5,
    -0.01,
    "Standard baseline finish assumptions; "
    "market prices reduced uniformly across all card values.",
    ha="center",
    fontsize=10
)

plt.tight_layout(rect=[0, 0.04, 1, 0.90])


# --------------------------------------------------
# SAVE FIGURE
# --------------------------------------------------

figure_path = (
    FIGURES / "market_price_sensitivity_comparison.png"
)

plt.savefig(
    figure_path,
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print(f"\nChart saved to: {figure_path}")
print(f"Table saved to: {table_path}")