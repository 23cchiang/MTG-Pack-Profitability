
from pathlib import Path

import pandas as pd


# --------------------------------------------------
# PROJECT PATHS
# --------------------------------------------------

ROOT = Path(__file__).resolve().parents[2]

INPUT = (
    ROOT / "results" / "comparisons" / "tables"
    / "market_price_sensitivity_comparison.csv"
)

OUTPUT_DIR = ROOT / "results" / "comparisons" / "tables"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


# --------------------------------------------------
# LOAD DATA
# --------------------------------------------------

df = pd.read_csv(INPUT)

SET_CODES = [
    "DFT", "FIN", "EOE", "TDM",
    "SOS", "FRA", "ECL", "TLA"
]

DECLINES = [0.0, 10.0, 20.0, 30.0]

# Verify all eight sets and four scenarios are present.
expected_rows = len(SET_CODES) * len(DECLINES)

if len(df) != expected_rows:
    raise ValueError(
        f"Expected {expected_rows} rows, found {len(df)}."
    )

if set(df["set_code"]) != set(SET_CODES):
    raise ValueError("The sensitivity data does not contain all eight sets.")

# Select only the required columns.
summary = df[
    [
        "set_code",
        "market_price_decline_percent",
        "mean_pack_market_value_usd",
        "mean_profit_loss_per_pack_usd",
        "probability_pack_value_at_least_cost_percent",
    ]
].copy()

summary = summary.rename(columns={
    "set_code": "Set",
    "market_price_decline_percent": "Price Decline (%)",
    "mean_pack_market_value_usd": "Mean Pack Value ($)",
    "mean_profit_loss_per_pack_usd": "Mean Profit/Loss ($)",
    "probability_pack_value_at_least_cost_percent":
        "Recovery Probability (%)"
})

summary = summary.sort_values(
    ["Set", "Price Decline (%)"]
).reset_index(drop=True)


# --------------------------------------------------
# ROUND FOR PRESENTATION
# --------------------------------------------------

summary["Mean Pack Value ($)"] = (
    summary["Mean Pack Value ($)"].round(2)
)

summary["Mean Profit/Loss ($)"] = (
    summary["Mean Profit/Loss ($)"].round(2)
)

summary["Recovery Probability (%)"] = (
    summary["Recovery Probability (%)"].round(2)
)


# --------------------------------------------------
# SAVE PAPER-READY TABLE
# --------------------------------------------------

output_path = (
    OUTPUT_DIR / "table_5_market_price_sensitivity.csv"
)

summary.to_csv(output_path, index=False)


# --------------------------------------------------
# VALIDATE AND DISPLAY
# --------------------------------------------------

print("\nTABLE 5: MARKET-PRICE SENSITIVITY")
print("=" * 85)

print(summary.to_string(index=False))

print("\nValidation:")
print(f"Sets: {summary['Set'].nunique()}")
print(f"Scenarios: {summary['Price Decline (%)'].nunique()}")
print(f"Rows: {len(summary)}")

print(f"\nSaved to: {output_path}")
