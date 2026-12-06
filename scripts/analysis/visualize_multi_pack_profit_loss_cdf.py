
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np


# --------------------------------------------------
# Project paths and settings
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parents[2]

SETS = [
    "DFT", "FIN", "EOE", "TDM",
    "SOS", "FRA", "ECL", "TLA"
]

PACK_COUNTS = [10, 20, 36, 100]

INPUT_FOLDER = PROJECT_ROOT / "results" / "individual_sets"

OUTPUT_FOLDER = (
    PROJECT_ROOT
    / "results"
    / "comparisons"
    / "figures"
)

OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)

OUTPUT_PATH = (
    OUTPUT_FOLDER
    / "multi_pack_profit_loss_cdfs_all_sets.png"
)

SUMMARY_PATH = (
    PROJECT_ROOT
    / "results"
    / "comparisons"
    / "multi_pack_profit_loss_cdf_summary.csv"
)


# --------------------------------------------------
# Load and validate session-level data
# --------------------------------------------------

all_data = []

for set_code in SETS:

    file_path = (
        INPUT_FOLDER
        / set_code
        / "tables"
        / f"{set_code}_multi_pack_session_profit_loss.csv"
    )

    if not file_path.exists():
        raise FileNotFoundError(
            f"Missing session data for {set_code}: {file_path}"
        )

    df = pd.read_csv(file_path)

    required_columns = {
        "set_code",
        "finish_assumption",
        "market_price_decline_percent",
        "packs_opened",
        "session_number",
        "net_profit_loss_usd"
    }

    missing = required_columns - set(df.columns)

    if missing:
        raise ValueError(
            f"{set_code} is missing columns: {sorted(missing)}"
        )

    # Keep only the standard baseline and no price decline.
    df = df[
        (df["finish_assumption"] == "Standard baseline")
        & (df["market_price_decline_percent"] == 0)
    ].copy()

    for pack_count in PACK_COUNTS:

        subset = df[df["packs_opened"] == pack_count]

        if len(subset) != 50_000:
            raise ValueError(
                f"{set_code}, {pack_count} packs: "
                f"expected 50,000 sessions, found {len(subset):,}"
            )

    all_data.append(df)

data = pd.concat(all_data, ignore_index=True)

print("Loaded and validated CDF data.")
print(f"Sets: {data['set_code'].nunique()}")
print(f"Total session outcomes: {len(data):,}")


# --------------------------------------------------
# Calculate CDF summary statistics
# --------------------------------------------------

summary_rows = []

for set_code in SETS:

    for pack_count in PACK_COUNTS:

        subset = data[
            (data["set_code"] == set_code)
            & (data["packs_opened"] == pack_count)
        ]

        pnl = subset["net_profit_loss_usd"].to_numpy()

        summary_rows.append({
            "set_code": set_code,
            "packs_opened": pack_count,
            "simulated_sessions": len(pnl),
            "mean_profit_loss_usd": np.mean(pnl),
            "median_profit_loss_usd": np.median(pnl),
            "probability_profit_usd_nonnegative_percent": (
                np.mean(pnl >= 0) * 100
            ),
            "profit_loss_5th_percentile_usd": np.percentile(pnl, 5),
            "profit_loss_95th_percentile_usd": np.percentile(pnl, 95)
        })

summary_df = pd.DataFrame(summary_rows)
summary_df.to_csv(SUMMARY_PATH, index=False)


# --------------------------------------------------
# Plot empirical cumulative distribution functions
# --------------------------------------------------

fig, axes = plt.subplots(
    2,
    4,
    figsize=(20, 10),
    sharey=True
)

axes = axes.flatten()

for ax, set_code in zip(axes, SETS):

    for pack_count in PACK_COUNTS:

        subset = data[
            (data["set_code"] == set_code)
            & (data["packs_opened"] == pack_count)
        ]

        pnl = np.sort(
            subset["net_profit_loss_usd"].to_numpy()
        )

        cumulative_probability = (
            np.arange(1, len(pnl) + 1) / len(pnl)
        )

        ax.step(
            pnl,
            cumulative_probability,
            where="post",
            linewidth=1.5,
            label=f"{pack_count} packs"
        )

    ax.axvline(
        0,
        color="black",
        linestyle="--",
        linewidth=1,
        alpha=0.7
    )

    ax.axhline(
        0.5,
        color="gray",
        linestyle=":",
        linewidth=0.8,
        alpha=0.5
    )

    ax.set_title(set_code, fontsize=13, fontweight="bold")
    ax.set_xlabel("Total Net Profit / Loss ($)")
    ax.set_xlim(left=None, right=None)
    ax.set_ylim(0, 1)

    ax.grid(
        True,
        alpha=0.25
    )

axes[0].set_ylabel("Cumulative Probability")
axes[4].set_ylabel("Cumulative Probability")

handles, labels = axes[0].get_legend_handles_labels()

fig.legend(
    handles,
    labels,
    loc="upper center",
    ncol=4,
    frameon=False,
    bbox_to_anchor=(0.5, 1.02)
)

fig.suptitle(
    "Cumulative Distribution of Multi-Pack Net Profit/Loss",
    fontsize=17,
    fontweight="bold",
    y=1.07
)

fig.tight_layout()

fig.savefig(
    OUTPUT_PATH,
    dpi=300,
    bbox_inches="tight"
)

plt.close(fig)


# --------------------------------------------------
# Completion
# --------------------------------------------------

print("\nCDF visualization complete!")
print(f"Figure saved to: {OUTPUT_PATH}")
print(f"Summary saved to: {SUMMARY_PATH}")

print("\nCDF summary:")
print(
    summary_df[
        [
            "set_code",
            "packs_opened",
            "mean_profit_loss_usd",
            "median_profit_loss_usd",
            "probability_profit_usd_nonnegative_percent"
        ]
    ].round(3).to_string(index=False)
)
