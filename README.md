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


### 6. Cross-Set Comparison and Visualization

The project includes scripts for consolidating results, comparing booster sets, and generating visualizations.

**Generate multi-pack profit/loss CDFs:**

```bash
python3 scripts/analysis/visualize_multi_pack_profit_loss_cdf.py
```

This script reads the saved multi-pack session results for all eight sets and generates cumulative distribution plots of net profit or loss.

**Generate analytical expected-value convergence comparisons:**

```bash
python3 scripts/analysis/visualize_expected_value_convergence.py
```

This script compares analytical expected values with Monte Carlo sample means and generates running-mean convergence plots using 200,000 simulated packs per set.

The resulting figures and summary tables are saved under:

```text
results/comparisons/
├── analytical_vs_monte_carlo_ev.csv
├── multi_pack_profit_loss_cdf_summary.csv
└── figures/
    ├── analytical_vs_monte_carlo_ev.png
    ├── monte_carlo_running_mean_convergence.png
    └── multi_pack_profit_loss_cdfs_all_sets.png
```

The multi-pack CDF analysis uses 50,000 simulated sessions for each of four pack quantities: 10, 20, 36, and 100 packs.

## Results and Key Findings

The analytical expected-value calculations and Monte Carlo simulations were completed for all eight Play Booster sets. Each set was simulated using 200,000 booster packs.

### 1. Expected Pack Value

| Set                              | Pack Price | Analytical Expected Value | Simulated Mean Value | Expected Profit/Loss |
|----------------------------------|------------|---------------------------|----------------------|----------------------|
| Aetherdrift (DFT)                | $4.99      | $5.3067                   | $5.3227              | +$0.3167             |
| Final Fantasy (FIN)              | $9.34      | $8.9484                   | $8.9310              | -$0.3916             |
| Edge of Eternities (EOE)         | $7.60      | $8.1066                   | $8.0979              | +$0.5066             |
| Tarkir: Dragonstorm (TDM)        | $6.58      | $6.4899                   | $6.4787              | -$0.0901             |
| Secrets of Strixhaven (SOS)      | $4.87      | $5.2388                   | $5.2256              | +$0.3688             |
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


### 3. Analytical and Monte Carlo Convergence

The analytical expected-value calculations were compared against the Monte Carlo sample means for all eight Play Booster sets. Each set was simulated using 200,000 individual booster pack openings, resulting in 1,600,000 simulated pack outcomes across the project.

| Set | Analytical EV | Monte Carlo Mean | Absolute Difference |
|-----|--------------:|-----------------:|--------------------:|
| DFT | $5.3067 | $5.3227 | $0.0160 |
| FIN | $8.9484 | $8.9310 | $0.0174 |
| EOE | $8.1066 | $8.0979 | $0.0087 |
| TDM | $6.4899 | $6.4787 | $0.0112 |
| SOS | $5.2388 | $5.2256 | $0.0132 |
| FRA | $6.3651 | $6.3636 | $0.0015 |
| ECL | $5.5149 | $5.5143 | $0.0006 |
| TLA | $6.1028 | $6.1267 | $0.0239 |

The absolute differences between analytical and simulated expected values were small across all eight sets. The largest difference was approximately $0.024 per pack for TLA, while the smallest was approximately $0.001 per pack for ECL.

The close agreement provides evidence that the Monte Carlo simulation is consistent with the analytical probability model. Small differences are expected because Monte Carlo sample means are subject to random sampling variation.

The running sample mean was also examined as the number of simulated packs increased. Across all eight sets, the running means stabilized near their corresponding analytical expected values.

![Analytical Expected Value vs. Monte Carlo Sample Mean](results/comparisons/figures/analytical_vs_monte_carlo_ev.png)

![Monte Carlo Running Mean Convergence](results/comparisons/figures/monte_carlo_running_mean_convergence.png)


### 4. Multi-Pack Net Profit/Loss Distributions

In addition to evaluating individual booster packs, the project examines the financial outcomes of opening multiple packs within a single purchasing session.

For each set, 50,000 simulated opening sessions were generated for each of four purchasing quantities: 10, 20, 36, and 100 packs. Each session's net profit or loss was calculated as:

$$
P_{s,n} = \sum_{r=1}^{n} V_{s,r} - nC_s
$$

where:
- $P_{s,n}$ represents the net profit or loss for set $s$ when opening $n$ packs.
- $V_{s,r}$ represents the market value of the cards obtained from pack $r$.
- $C_s$ represents the assumed purchase price of one pack.
- $n$ represents the number of packs opened.

The empirical cumulative distribution function (CDF) was used to examine the distribution of net financial outcomes:

$$
F_{s,n}(x) = P(P_{s,n} \leq x)
$$

The analysis compares the probability of experiencing a net loss or achieving a nonnegative financial outcome across different purchasing quantities.

![Multi-Pack Net Profit/Loss CDFs](results/comparisons/figures/multi_pack_profit_loss_cdfs_all_sets.png)

The simulations show differences in financial recovery probabilities across sets and purchasing quantities. FRA and TLA generally exhibit high probabilities of recovering total purchase costs, while FIN and TDM show weaker recovery outcomes.

Increasing the number of packs does not guarantee a higher probability of recovering the total purchase cost. The distribution of outcomes depends on each set's expected value relative to its purchase price, as well as the variability of individual pack values.

The results represent estimated market-value recovery rather than realized cash profit. Selling fees, shipping, taxes, and other transaction costs are not included.

### 5. Interpretation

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
│   │   ├── visualize_expected_value_convergence.py
│   │   ├── visualize_market_price_sensitivity.py
│   │   ├── visualize_multi_pack_profit_loss_cdf.py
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
│   │   ├── analytical_vs_monte_carlo_ev.csv
│   │   ├── multi_pack_comparison.csv
│   │   ├── multi_pack_profit_loss_cdf_summary.csv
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

## Scripts and Reproducibility

The analysis pipeline is organized into three primary stages: data collection, data processing, and statistical analysis. Each stage produces the inputs required by the subsequent stage.

All commands should be executed from the root directory of the repository.

### 1. Data Collection
The data collection scripts retrieve card information, booster composition data, and market prices.

**Download MTGJSON card and booster data:**
```bash
python3 scripts/data_collection/download_mtgjson.py DFT --booster play
```
Replace DFT with the desired set code.

**Download external booster card metadata:**
```bash
python3 scripts/data_collection/download_external_booster_cards.py DFT
```
This script is used when additional external booster card metadata is needed.

**Download card market prices:**
```bash
python3 scripts/data_collection/download_card_prices.py
```
This retrieves the MTGJSON card price database used in the project.

### 2. Data Processing
The data processing scripts extract booster probabilities and prepare card price infomation for analysis.

**Extract booster probabilities:**
```bash
python3 scripts/data_processing/extract_booster_probabilities.py DFT play
```
**Extract TCGplayer prices:**
```bash
python3 scripts/data_processing/extract_tcgplayer_prices.py DFT
```
**Match set cards with their market prices:**
```bash
python3 scripts/data_processing/match_set_prices.py DFT
```
Replace the set code as needed when processing additional sets.

### 3. Analytical Expected Value
The analytical expected-value script calculates the theoretical monetary value of a booster pack using card probabilities and market prices.

```bash
python3 scripts/analysis/calculate_expected_value.py DFT play
```
The --pack-price argument specifies the purchase cost used to calculate expected profit or loss.

### 4. Monte Carlo Simulation

Monte Carlo simulations estimate the distribution of possible booster pack values by repeatedly sampling card outcomes according to the modeled probabilities.

```bash
python3 scripts/analysis/simulate_pack_profitability.py DFT play --pack-price 4.99 --n-packs 200000
```
The --n-packs argument controls the number of simulated booster openings. The project uses 200,000 simulated packs per set.

### 5. Simulation Analysis and Market-Price Sensitivity

After simulation, the analysis scripts summarize pack outcomes and evaluate how market-price changes affect profitability.

**Analyze simulation results:**
```bash
python3 scripts/analysis/analyze_pack_results.py DFT play --pack-price 4.99
```
**Analyze market-price sensitivity:**
```bash
python3 scripts/analysis/analyze_market_value_sensitivity.py DFT play --pack-price 4.99
```

### 6. Cross-Set Comparison and Visualization

The project includes additional scripts for consolidating research results, comparing booster sets, and generating visualizations.

These scripts produce comparative tables, reports, and figures used to evaluate differences in expected value, pack profitability, and simulated outcomes across sets.

### 7. Project Validation

The validation script checks the integrity and consistency of the project outputs.

Run the validation script from the repository root:

```bash
python3 scripts/validation/validate_project.py
```
The completed eight-set project validation produced 151 passing checks, zero warnings, and zero failures.

### Reproducibility Notes

- The examples above use Aetherdrift (DFT) and its $4.99 pack-price assumption.
- Replace the set code and pack price when running scripts for other sets.
- The project analyzes eight Play Booster sets.
- Each set's results depend on its booster composition data and recorded market prices. 
- Reproducing historical results requires using the corresponding input data and assumptions. 
- Running the data collection scripts again may retrieve updated market data, which can change the resulting expected values and simulations.


## Visualizations

The project includes visualizations examining expected value, pack-level variability, market-price sensitivity, multi-pack financial outcomes, and Monte Carlo convergence.

### 1. Market-Price Sensitivity Analysis

![Market-Price Sensitivity Analysis](results/comparisons/figures/market_price_sensitivity.png)

Examines how uniform declines in card market prices affect expected pack value, mean profit or loss, and the probability of recovering the original pack cost.

### 2. Monte Carlo Pack Value Percentiles

![Monte Carlo Pack Value Percentiles](results/comparisons/figures/pack_value_percentiles.png)

Compares simulated pack values at selected percentiles, illustrating differences in typical outcomes and the upper tail of the value distributions.

### 3. Multi-Pack Recovery Probability

![Multi-Pack Recovery Probability](results/comparisons/figures/multi_pack_recovery_probability.png)

Examines how opening multiple booster packs affects the probability of recovering total purchase costs.

### 4. Monte Carlo Pack Value Distributions

![Monte Carlo Pack Value Distributions](results/comparisons/figures/pack_value_distributions.png)

Illustrates the distribution of simulated booster pack values and the variability of individual pack outcomes.

### 5. Analytical Expected Value vs. Monte Carlo Sample Mean

![Analytical vs Monte Carlo EV](results/comparisons/figures/analytical_vs_monte_carlo_ev.png)

Compares analytical expected values with Monte Carlo sample means across all eight sets. The reference line represents perfect agreement between the two estimates.

### 6. Monte Carlo Running Mean Convergence

![Monte Carlo Running Mean Convergence](results/comparisons/figures/monte_carlo_running_mean_convergence.png)

Shows how the cumulative sample mean evolves across 200,000 simulated pack openings for each set. Horizontal reference lines indicate analytical expected values. The displayed range begins at simulation 1,000, while all observations are included in the cumulative calculations.

### 7. Multi-Pack Net Profit/Loss CDFs

![Multi-Pack Net Profit/Loss CDFs](results/comparisons/figures/multi_pack_profit_loss_cdfs_all_sets.png)

Compares cumulative distributions of net profit or loss for sessions opening 10, 20, 36, and 100 packs across all eight sets.

**Figure Scope:** The cross-set expected-value, convergence, and multi-pack CDF visualizations cover all eight analyzed Play Booster sets. Other figures may represent specific sets or subsets of the project.

## Data Sources

This project uses publicly available Magic: The Gathering card, booster composition, and market-price data.

### 1. MTGJSON

[MTGJSON](https://mtgjson.com/) is the primary data source for card metadata and booster composition information.

The project uses MTGJSON data to obtain:
- Card names and identifiers.
- Set information and card metadata.
- Booster configurations and card slot distributions.
- Booster variant weights and card sheet probabilities.
- External card identifiers referenced by booster configurations.

The project retrieves set data through the MTGJSON API and uses its compressed card price database.

### 2. TCGplayer Market Prices

Card market prices are obtained from the MTGJSON card price database, using records provided by TCGplayer.

The price extraction process filters for:
- TCGplayer price records.
- United States dollar (USD) currency.
- Paper game availability.
- Retail listings.

The latest available price for each card and finish is retained for the analysis.

### 3. Pack Purchase Prices

Each booster set is assigned a pack purchase price used to calculate expected profit or loss.

These prices are treated as project assumptions and are separate from the card market prices used to estimate pack value.

### Data Availability

- [MTGJSON API Documentation](https://mtgjson.com/api/v5/)
- [MTGJSON Website](https://mtgjson.com/)
- [TCGplayer](https://www.tcgplayer.com/)

## Limitations and Assumptions

Although this project uses analytical probability models and Monte Carlo simulations to evaluate booster pack profitability, several assumptions and limitations should be considered when interpreting the results.

### 1. Market Price Volatility

Individual Magic: The Gathering card prices fluctuate over time due to supply, demand, tournament performance, collector interest, and market availability.

The analysis uses recorded market prices as inputs. These prices represent a snapshot of the market rather than guaranteed future selling prices.

### 2. Pack Purchase Price Assumptions

Each set is assigned a fixed pack purchase price for the expected-value and profitability calculations.

Actual purchase prices may vary depending on the retailer, location, promotions, availability, and purchasing method.

### 3. Booster Composition

The probability model relies on the booster configurations and card distributions represented in the source data.

The accuracy of the expected-value calculations depends on these configurations accurately representing the booster products being studied.

### 4. Monte Carlo Simulation

Monte Carlo simulations use random sampling to approximate the distribution of possible booster pack outcomes.

Although 200,000 packs are simulated for each set, simulation results remain estimates and may differ slightly from analytical expected values.

### 5. Individual Pack Variability

Expected value represents a long-run average and does not guarantee that an individual booster pack will recover its purchase cost.

A small number of high-value cards can substantially influence the mean pack value, even when most packs have considerably lower values.

### 6. Market-Price Sensitivity

The sensitivity analysis applies uniform market-price declines of 0%, 10%, 20%, and 30%.

Actual card prices do not necessarily decline uniformly. Individual cards may experience different price movements depending on demand and availability.

### 7. Transaction and Selling Costs

The profitability calculations compare estimated card market value with booster purchase cost.

Additional expenses, such as marketplace fees, shipping, taxes, and the time required to sell individual cards, are not necessarily reflected in the modeled profit or loss.

Consequently, estimated pack profitability should not be interpreted as guaranteed realized profit.

## Future Research

Several extensions could expand the scope and analytical depth of this project.

### 1. Expanded Set Comparisons

Future work could incorporate additional Magic: The Gathering sets to evaluate how booster profitability changes across different releases, themes, and product types.

### 2. Historical Market Price Analysis

Rather than relying on a single market-price snapshot, future analysis could incorporate historical card prices to examine how expected pack value changes over time.

This would allow comparisons between initial release prices, post-release price movements, and longer-term market trends.

### 3. Alternative Booster Products

The current project focuses on Play Boosters. Future research could compare Play Boosters with Collector Boosters and other sealed products to investigate differences in expected value, variability, and profitability.

### 4. Advanced Risk Analysis

Additional statistical measures could be incorporated to evaluate the uncertainty associated with opening booster packs.

Potential extensions include:
- Standard deviation and variance of pack values.
- Probability of experiencing a financial loss.
- Value-at-Risk (VaR) estimates.
- Confidence intervals for simulated expected values.
- Probability of recovering costs across different purchasing quantities.

### 5. Realized Profitability

Future versions of the project could incorporate marketplace fees, shipping expenses, taxes, and selling constraints to estimate realized profit rather than relying exclusively on card market value.

### 6. Automated Market Monitoring

An automated data collection pipeline could periodically retrieve updated card prices and recalculate expected values.

This would allow the project to monitor changes in booster profitability as the secondary market evolves.

## Author
Developed by Chloe Chiang as a mathematical modeling and data analysis project for MATH 421 at Rochester Institute of Technology.
