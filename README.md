# Marketplace Decision Analytics & Operations Control Tower

An end-to-end decision-support system that transforms nine relational marketplace datasets into controlled management metrics, statistical exception alerts, seller portfolio segments, and a prioritised intervention queue.

> Built with public historical Olist marketplace data. This portfolio project is not affiliated with Olist, American Express, or ZS Associates.

## Executive summary

Marketplace leaders need to understand not only what happened, but where operational attention should be directed. This project combines data engineering, dimensional modelling, statistical monitoring, portfolio scoring, and Power BI reporting to answer four questions:

1. How are GMV, orders, customers, cancellations, and delivery performance changing?
2. Which categories and operational segments drive performance?
3. Which KPI movements are unusual enough to investigate?
4. Which sufficiently established sellers should be prioritised for intervention?

## Dashboard

### Executive overview

![Executive overview](assets/executive_overview.png)

### Seller decision analytics

![Seller decision analytics](assets/seller_decision_analytics.png)

The interactive Power BI file and static two-page export are available in [`dashboard/`](dashboard/).

## Verified results

| Metric | Result |
|---|---:|
| Orders analysed | 99,441 |
| Item GMV | R$13.59M |
| Unique customers | 96,096 |
| Cancellation/unavailable rate | 1.24% |
| Late-delivery rate | 7.87% |
| Review score, non-late delivered orders | 4.29/5 |
| Review score, late delivered orders | 2.57/5 |
| Eligible sellers scored | 818 |
| Sellers prioritised for intervention | 230 |
| Top performers | 19 |

The review-score difference is a descriptive association, not a causal estimate.

## Solution architecture

```mermaid
flowchart LR
    A["9 raw CSV tables"] --> B["Python ETL and validation"]
    B --> C["Fact and dimension tables"]
    C --> D["SQL KPI views"]
    D --> E["Exception monitoring"]
    D --> F["Seller scorecard"]
    E --> G["Power BI"]
    F --> G
```

### Technology

- **Python:** pandas, NumPy, modular ETL and validation
- **SQL:** analytical views, CTEs, controlled metric definitions
- **Databases:** SQLite for reproducibility; MySQL loading and views for BI integration
- **Power BI:** DAX measures, monthly performance reporting, interactive seller prioritisation
- **Engineering:** automated tests, reproducible sample data, configuration-driven ingestion

## Data model

The pipeline preserves grain instead of collapsing all data into one flat table:

- `fact_orders`: one row per order for delivery, cancellation, customer, payment, and review metrics
- `fact_order_items`: one row per order item for GMV, category, seller, and freight analysis
- `dim_customers`, `dim_sellers`, `dim_products`, `dim_date`
- `vw_executive_monthly_kpis`: controlled monthly management scorecard
- `vw_delivery_root_cause`: delivery analysis by month, geography, and product category

Separating order and item grains prevents order counts and customer metrics from being duplicated by multi-item orders.

## Analytical components

### 1. Data-quality controls

Thirteen automated checks cover:

- primary-key completeness and uniqueness
- order and seller referential integrity
- non-negative price and freight values
- impossible purchase/delivery chronology

### 2. KPI exception monitoring

Month-over-month movements are evaluated using robust z-scores based on median absolute deviation. Months below 500 orders are suppressed to avoid treating partial launch/closure periods as operational anomalies.

### 3. Seller portfolio prioritisation

Only sellers with at least 20 orders are eligible for ranking. The transparent composite score weights:

- order volume: 20%
- GMV contribution: 20%
- review performance: 30%
- delivery reliability: 30%

The score supports prioritisation; it is not presented as a causal or universally optimal definition of seller quality.

## Management recommendations

1. Investigate the February-March 2018 delivery deterioration by seller, geography, category, and freight burden.
2. Prioritise high-risk sellers with sufficient transaction history rather than reacting to unstable small-sample rates.
3. Protect delivery performance in the largest-GMV categories, including health and beauty, watches and gifts, and bed/bath/table.
4. Treat exception flags as investigation triggers and retain human review before intervention.

## Repository structure

```text
assets/                     Dashboard images
dashboard/                  PBIX and PDF deliverables
data/sample/                Reproducible synthetic fixture data
docs/                       Requirements, findings, metrics, interview guide
powerbi/                    Dashboard build specification
scripts/                    Pipeline entry points
sql/                        SQLite and MySQL analytical views
src/marketplace_mis/        Reusable transformation and analytics modules
tests/                      Pipeline tests
```

The full raw dataset is not committed. Download the **Brazilian E-Commerce Public Dataset by Olist** from Kaggle and place its nine CSV files in `data/raw/`.

## Reproduce locally

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt

python scripts/generate_sample_data.py
python scripts/run_pipeline.py --input data/sample --database artifacts/marketplace_mis.db
python scripts/run_sql_views.py --database artifacts/marketplace_mis.db
python scripts/run_anomaly_detection.py --database artifacts/marketplace_mis.db
python scripts/export_powerbi.py --database artifacts/marketplace_mis.db
```

For MySQL, copy `.env.example`, set `DATABASE_URL`, then run:

```bash
python scripts/load_mysql.py --sqlite artifacts/marketplace_mis.db
```

## Limitations

- GMV is item price, not accounting-recognised revenue.
- Historical marketplace behaviour should not be treated as a current forecast.
- Review-score differences are observational and do not establish causality.
- Seller-score weights are transparent management assumptions and should be sensitivity-tested before operational deployment.
- Anomaly detection identifies unusual movements; it does not diagnose their cause.

## Further work

A defensible next stage would add pre-shipment late-delivery risk modelling with time-based validation, probability calibration, lift analysis, and capacity-constrained intervention scenarios. These components are intentionally not claimed in the current version.

