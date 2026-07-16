# Interview defence guide

## Thirty-second explanation

I built a management information system over a nine-table public marketplace dataset. A Python pipeline validates and transforms the operational files into fact and dimension tables, SQL views calculate controlled executive and operational metrics, and a Power BI dashboard supports drill-down from a KPI exception to seller, category and geography root causes. I also added robust month-over-month anomaly flags so management can focus on unusual movements rather than manually scan every metric.

## Key design choices

- **Why a star schema?** It separates reusable descriptive dimensions from transactional facts and reduces ambiguity in Power BI relationships.
- **Why two facts?** Order-level KPIs and item-level revenue/category analysis have different grains. Combining them carelessly would duplicate order metrics.
- **Why GMV rather than revenue?** Item prices represent marketplace transaction value; they are not sufficient to infer accounting revenue.
- **Why median absolute deviation?** It is less sensitive to extreme movements than mean/standard-deviation z-scores.
- **Why not call alerts causal?** An alert identifies an unusual movement. Root-cause dimensions help investigation but observational data does not prove causality.

## Likely technical questions

1. How did you prevent double-counting when joining payments and order items?
2. Which primary and foreign keys did you validate?
3. What happens when delivery dates are missing?
4. How would you make the pipeline incremental in production?
5. How would you implement row-level security in Power BI?
6. How would metric definitions be governed across teams?

