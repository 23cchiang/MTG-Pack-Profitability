
from pathlib import Path

import pandas as pd


# --------------------------------------------------
# PROJECT PATHS
# --------------------------------------------------

ROOT = Path(__file__).resolve().parents[2]

RESULTS = ROOT / "results" / "individual_sets"
OUTPUT = ROOT / "results" / "comparisons" / "tables"

OUTPUT.mkdir(parents=True, exist_ok=True)


# --------------------------------------------------
# CONFIGURATION
# --------------------------------------------------

SET_CODES = [
    "DFT", "FIN", "EOE", "TDM",
    "SOS", "FRA", "ECL", "TLA"
]

PACK_COUNTS = [10, 20, 36, 100]
EXPECTED_SESSIONS = 50_000

OUTPUT_ROWS = []


# --------------------------------------------------
# LOAD AND SUMMARIZE SESSION RESULTS
# --------------------------------------------------

for set_code in SET_CODES:

    file_path = (
        RESULTS / set_code / "tables"
        / f"{set_code}_multi_pack_session_profit_loss.csv"
    )

    if not file_path.exists():
        raise FileNotFoundError(
            f"Missing session results for {set_code}: {file_path}"
        )

    df = pd.read_csv(file_path)

    # Select standard baseline and current market prices.
    df = df[
        (df["finish_assumption"] == "Standard baseline")
        & (df["market_price_decline_percent"] == 0)
    ].copy()

    for number_of_packs in PACK_COUNTS:

        group = df[
            df["packs_opened"] == number_of_packs
        ]

        if len(group) != EXPECTED_SESSIONS:
            raise ValueError(
                f"{set_code}, {number_of_packs} packs: "
                f"Expected {EXPECTED_SESSIONS} sessions, "
                f"found {len(group)}."
            )

        pnl = group["net_profit_loss_usd"]

        OUTPUT_ROWS.append({
            "set_code": set_code,
            "packs_opened": number_of_packs,
            "simulated_sessions": len(group),
            "mean_profit_loss_usd": pnl.mean(),
            "median_profit_loss_usd": pnl.median(),
            "profit_loss_5th_percentile_usd": pnl.quantile(0.05),
            "profit_loss_95th_percentile_usd": pnl.quantile(0.95),
            "probability_break_even_or_profit_percent": (
                (pnl >= 0).mean() * 100
            )
        })


# --------------------------------------------------
# SAVE SUMMARY
# --------------------------------------------------

summary = pd.DataFrame(OUTPUT_ROWS)

summary = summary.sort_values(
    ["set_code", "packs_opened"]
).reset_index(drop=True)

output_path = OUTPUT / "multi_pack_profit_loss_summary_all_sets.csv"

summary.to_csv(output_path, index=False)


# --------------------------------------------------
# VALIDATION AND OUTPUT
# --------------------------------------------------

expected_rows = len(SET_CODES) * len(PACK_COUNTS)

if len(summary) != expected_rows:
    raise ValueError(
        f"Expected {expected_rows} rows, found {len(summary)}."
    )

print("\nMULTI-PACK PROFIT/LOSS SUMMARY")
print("=" * 80)

print(summary.to_string(index=False))

print(f"\nTotal rows: {len(summary)}")
print(f"Total simulated sessions: {summary['simulated_sessions'].sum():,}")
print(f"\nSaved to: {output_path}")
