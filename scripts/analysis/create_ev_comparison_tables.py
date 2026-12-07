
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]

OUTPUT_DIR = ROOT / "results" / "comparisons" / "tables"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Expected values from the analytical and Monte Carlo models.
data = {
    "Set": ["DFT", "FIN", "EOE", "TDM", "SOS", "FRA", "ECL", "TLA"],
    "Pack Price ($)": [4.99, 9.34, 7.60, 6.58, 4.87, 5.02, 4.84, 4.87],
    "Analytical EV ($)": [5.3067, 8.9484, 8.1066, 6.4899, 5.2388, 6.3651, 5.5149, 6.1028],
    "Monte Carlo Mean ($)": [5.322728, 8.931042, 8.097940, 6.478708, 5.225627, 6.363569, 5.514344, 6.126718],
}

df = pd.DataFrame(data)

# Table 1: Analytical EV compared with pack price.
table_1 = df[
    ["Set", "Analytical EV ($)", "Pack Price ($)"]
].copy()

table_1["Expected Profit/Loss ($)"] = (
    table_1["Analytical EV ($)"] - table_1["Pack Price ($)"]
).round(2)

for column in ["Analytical EV ($)", "Pack Price ($)"]:
    table_1[column] = table_1[column].round(2)

table_1.to_csv(
    OUTPUT_DIR / "table_1_analytical_ev_vs_cost.csv",
    index=False
)

# Table 2: Analytical EV compared with Monte Carlo mean.
table_2 = df[
    ["Set", "Analytical EV ($)", "Monte Carlo Mean ($)"]
].copy()

table_2["Difference ($)"] = (
    table_2["Monte Carlo Mean ($)"] - table_2["Analytical EV ($)"]
).round(4)

for column in ["Analytical EV ($)", "Monte Carlo Mean ($)"]:
    table_2[column] = table_2[column].round(4)

table_2.to_csv(
    OUTPUT_DIR / "table_2_analytical_vs_monte_carlo.csv",
    index=False
)

print("\nTABLE 1: ANALYTICAL EV VS. PACK COST")
print(table_1.to_string(index=False))

print("\nTABLE 2: ANALYTICAL VS. MONTE CARLO EV")
print(table_2.to_string(index=False))

print("\nSaved both tables to:", OUTPUT_DIR)
