# MTG-Pack-Profitability Analysis
This project was developed as my final project for MATH-421- Mathematical Modeling at RIT.

The goal of this project is to investigate the financial value of opening Magic: The Gathering booster packs by comparing the expected market value of the cards pulled against the cost of purchasing a pack. Using probability distributions, expected value calculations, and Monte Carlo simulations, the project examines how profitable opening booster packs may be across different sets.

## Research Objectives

- Calculate the expected market value of a booster pack based on its possible card contents.
- Analyze booster pack composition and the probability of receiving individual cards.
- Compare expected card value against the retail cost of a booster pack.
- Use Monte Carlo simulations to model the variability of pack-opening outcomes.
- Evaluate the probability of recovering the cost of a pack or multiple packs.
- Investigate how changes in card market prices affect expected profitability.
- Compare results across different Magic: The Gathering sets from the past 2 years, including collaboration sets (universe beyond) and in-universe sets.

## Sets Analyzed 

| Set                        | Set Code | Booster Type | Pack Price |
|----------------------------|----------|--------------|------------| 
| Aetherdrift                | DFT      | Play Booster | $4.99      |
| Final Fantasy              | FIN      | Play Booster | $9.34      |
| Edge of Eternities         | EOE      | Play Booster | $7.60      |
| Tarkir: Dragonstorm        | TDM      | Play Booster | $6.58      |
| Secrets of Strixhaven      | SOS      | Play Booster | $4.78      |
| Reality Fracture           | FRA      | Play Booster | $5.02      |
| Lorwyn Eclipsed            | ECL      | Play Booster | $4.84      |
| Avatar: The Last Airbender | TLA      | Play Booster | $4.87      |

## Methodology

This project evaluates the expected financial value of opening Magic: The Gathering Play Booster packs across eight sets. the analysis combines booster composition probabilities, card market prices, analytical expected-value calculations, and Monte Carlo simulations.

### 1. Booster Composition and Probability Modeling

Each Play Booster is modeled as a collection of 14 cards distributed across designated booster slots. Card probabilities are determine using the relevant booster composition data, including possible card variants and slot-specific distributions.

Probability distributions are checked to ensure that:
- Booster variant probabilities sum to 1.
- Card probabilities within each variant-slot group sum to 1.
- Expected card quantities across all slots total 14 cards per pack.

### 2. Card Market Prices
Card prices are collected from TCGplayer price data and incorporated into the expected-value calculations. The analysis uses the project's recorded market-price assumptions to estimate the monetary value of cards obtained from each booster slot.

### 3. Analytical Expected Value

The analytical expected value estimates the average monetary value of a booster pack based on the probability of obtaining each card and its associated market price.

For a card slot with possible outcomes (i), the expected value is:

$$
E[X] = \sum_{i=1}^{n} P(X=x_i)x_i
$$

Expected values are calculated at both the individual-card and booster-slot levels, then combined to estimate the expected market value of a complete pack.

Expected profit or loss is calculated as:

$$
\text{Expected Profit/Loss}
=
\text{Expected Pack Value} - \text{Pack Price}
$$

### 4. Monte Carlo Simulation

Monte Carlo simulations model repeated booster pack openings by randomly sampling card outcomes according to their modeled probabilities.

Each set is simulated using 200,000 booster packs. The resulting pack values are used to estimate:
- Mean and median pack value. 
- Distribution of pack values. 
- Probability of recovering the pack's purchase cost. 
- Profit or loss per pack. 
- Outcomes across multiple pack openings.

The simulated results provide an empirical comparison against the analytical expected values.

### 5. Market-Price Sensitivity Analysis

Because individual card prices fluctuate, the project evaluates how changes in market prices affect booster profitability.

Market-price decline scenarios of 0%, 10%, 20%, and 30% are applied to examine how sensitive expected pack value and profitability are to declining card prices.

### 6. Cross-Set Comparison

Because individual card prices fluctuate, the project evaluates how changes in market prices affect booster profitability.

Market-price decline scenarios of 0%, 10%, 20%, and 30% are applied to examine how sensitive expected pack value and profitability are to declining card prices.

## Results and Key Findings

The analytical expected-value calculations and Monte Carlo simulations were completed for all eight Play Booster sets. Each set was simulated using 200,000 booster packs.

### 1. Expected Pack Value

| Set                              | Pack Price | Analytical Expected Value | Simulated Mean Value | Expected Profit/Loss |
|----------------------------------|------------|---------------------------|----------------------|----------------------|
| Aetherdrift (DFT)                | $4.99      | $5.3067                   | $5.3227              | +$0.3167             |
| Final Fantasy (FIN)              | $9.34      | $8.9484                   | $8.9310              | -$0.3916             |
| Edge of Eternities (EOE)         | $7.60      | $8.1066                   | $8.0979              | +$0.5066             |
| Tarkir: Dragonstorm (TDM)        | $6.58      | $6.4899                   | $6.4787              | -$0.0901             |
| Secrets of Strixhaven (SOS)      | $4.87      | $5.2388                   | $5.2256              | -$0.3688             |
| Reality Fracture (FRA)           | $5.02      | $6.3651                   | $6.3636              | +$1.3451             |
| Lorwyn Eclipsed (ECL)            | $4.84      | $5.5149                   | $5.5143              | +$0.6749             |
| Avatar: The Last Airbender (TLA) | $4.87      | $6.1028                   | $6.1267              | +$1.2328             |

### 2. Key Findings

Under the market-price and pack-cost assumptions used in this analysis:
- Six of eight sets have positive analytical expected profit per pack.
- Reality Fracture has the highest expected profit per pack, at approximately $1.35.
- Avatar: The Last Airbender has the second-highest expected profit per pack, at approximately $1.23.
- Final Fantasy has the largest negative expected profit per pack, at approximately $0.39.
- Tarkir: Dragonstorm is closest to its break-even, with an expected loss of approximately $0.09 per pack.

### 3. Analytical and Simulation Comparison

The analytical expected values and Monte Carlo simulated mean values are close across all eight sets.

This agreement provides a consistency check between the probability-based expected-value calculations and the empirical simulation results.

Small differences are expected because Monte Carlo simulations use randomly sampled outcomes. The simulated mean is an estimate of the analytical expected value rather than an exact replacement for it.

### 4. Interpretation

These results suggest that the modeled financial value of opening Play Booster packs varies considerably across sets. Differences in card prices, booster composition, and pack purchase costs contribute to these variations.

A positive expected profit does not guarantee that an individual pack will be profitable. Expected value describes the long-run average across repeated openings, while individual pack outcomes can vary substantially.

The results should therefore be interpreted as estimates under the project's recorded market-price assumptions, rather than guarantees of future financial returns.

## Project Structure

The repository is organized into directories for data collection, data processing, statistical analysis, validation, and generated results.
<pre>
MTG-Pack-Profitability/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── scripts/
│   ├── data_collection/
│   │   ├── download_card_prices.py
│   │   ├── download_external_booster_cards.py
│   │   └── download_mtgjson.py
│   │
│   ├── data_processing/
│   │   ├── extract_booster_probabilities.py
│   │   ├── extract_tcgplayer_prices.py
│   │   ├── inspect_card_prices.py
│   │   ├── match_dft_prices.py
│   │   └── match_set_prices.py
│   │
│   ├── analysis/
│   │   ├── analyze_market_value_sensitivity.py
│   │   ├── analyze_pack_results.py
│   │   ├── calculate_expected_value.py
│   │   ├── compare_sets.py
│   │   ├── consolidate_research_results.py
│   │   ├── simulate_pack_profitability.py
│   │   ├── visualize_market_price_sensitivity.py
│   │   ├── visualize_multi_pack_recovery.py
│   │   ├── visualize_pack_value_distributions.py
│   │   └── visualize_pack_value_percentiles.py
│   │
│   └── validation/
│       └── validate_project.py
│
├── results/
│   │
│   ├── individual_sets/
│   │   ├── DFT/
│   │   ├── FIN/
│   │   ├── EOE/
│   │   ├── TDM/
│   │   ├── SOS/
│   │   ├── FRA/
│   │   ├── ECL/
│   │   └── TLA/
│   │
│   │   Each set directory contains:
│   │   ├── figures/
│   │   ├── reports/
│   │   ├── tables/
│   │   └── archive/ (where applicable)
│   │
│   ├── comparisons/
│   │   ├── figures/
│   │   ├── tables/
│   │   ├── multi_pack_comparison.csv
│   │   ├── set_comparison.csv
│   │   └── set_comparison_report.txt
│   │
│   └── project_validation_report.txt
│
├── README.md
└── requirements.txt
</pre>


## Installation and Dependencies
### Requirements
- Python 3
- pandas
- numpy
- matplotlib
- ijson

Install dependencies:
pip install -r requirements.txt

### Set up
1. Close the repository: 
```bash
git clone <repository-url>
cd MTG-Pack-Profitability
```
2. Create and activate a virtual environment (recommended):
```bash
python3 -m venv .venv
source .venv/bin/activate
```
3. Install the required dependencies:
```bash
python3 -m pip install -r requirements.txt
```

## Visualizations

The project includes several visualizations to examine booster pack value, market-price sensitivity, and profitability across repeated pack openings.


### 1. Market-Price Sensitivity Analysis

![Market-Price Sensitivity Analysis](results/comparisons/figures/market_price_sensitivity.png)

This visualization examines how uniform declines in card market prices affect expected pack value, mean profit or loss, and the probability of recovering the original pack cost.

### 2. Monte Carlo Pack Value Percentiles

![Monte Carlo Pack Value Percentiles](results/comparisons/figures/pack_value_percentiles.png)

This figure compares simulated pack values at selected percentiles, including the 10th, 25th, 50th, 75th, 90th, 95th, and 99th percentiles.

### 3. Multi-Pack Profitability Comparison

![Multi-Pack Profitability Comparison](results/comparisons/figures/multi_pack_recovery_probability.png)

This visualization examines how opening multiple booster packs affects the probability of recovering total purchase costs and the expected mean profit or loss.

### 4. Monte Carlo Pack Value Distributions

![Monte Carlo Pack Value Distributions](results/comparisons/figures/pack_value_distributions.png)

These histograms illustrate the distribution of simulated booster pack values, highlighting the variability of individual pack outcomes.

**Figure Scope:** These visualizations represent the Aetherdrift (DFT) and Final Fantasy (FIN) analyses.

### Data Sources

[MTGJSON](https://mtgjson.com/) – Card information, UUIDs, and booster pack configurations.

[TCGplayer](https://www.tcgplayer.com/) – Market price data used for card valuations.

[Scryfall API](https://api.scryfall.com/cards/search?format=csv&order=set&q=s:SETCODE) – Additional card and price data reference.

[Wizards of the Coast: Reality Fracture – Collecting](https://magic.wizards.com/en/news/feature/collecting-reality-fracture) – Booster pack composition and product information.

### Limitations

- Market prices fluctuate and may change after the data collection date.
- Market value does not guarantee that a card can be sold for that amount.
- The analysis does not deduct seller fees, shipping, or other resale expenses.
- Simulated outcomes depend on the accuracy of the booster probability configurations.
- The analysis currently covers selected sets rather than every Magic: The Gathering expansion.
- Multi-pack simulations model probabilistic outcomes and do not guarantee actual pack-opening results.

### Author
Developed by Chloe Chiang as a mathematical modeling and data analysis project for MATH 421 at Rochester Institute of Technology.
