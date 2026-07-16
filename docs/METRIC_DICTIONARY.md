# Metric dictionary

| Metric | Definition | Grain | Caveat |
|---|---|---|---|
| GMV | Sum of order-item price | Order item | Not accounting revenue |
| Orders | Distinct order IDs | Order | Includes all statuses unless filtered |
| AOV | GMV divided by distinct orders | Period | Sensitive to status filters |
| Active customers | Distinct customer unique IDs | Period | Olist customer ID differs from unique ID |
| Cancellation rate | Cancelled/unavailable orders divided by orders | Order | Operational definition |
| Late-delivery rate | Delivered after estimated date | Delivered order | Null for undelivered orders |
| Average delivery days | Purchase-to-customer-delivery duration | Delivered order | Excludes undelivered orders |
| Average review score | Mean order review score | Order | Association, not causal evidence |
| Freight ratio | Freight value divided by item price | Order item | Undefined when price is zero |
| KPI exception | Absolute robust z-score above 3.5 for MoM movement | Metric-month | Months below 500 orders are excluded |
