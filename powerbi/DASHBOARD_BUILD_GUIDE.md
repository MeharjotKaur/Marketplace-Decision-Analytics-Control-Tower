# Power BI dashboard specification

## Page 1: Executive Overview

- KPI cards: GMV, orders, average order value, customers, cancellation rate, late-delivery rate
- monthly GMV trend
- leading product categories by GMV
- monthly late-delivery trend
- partial months suppressed using a minimum 500-order filter

## Page 2: Seller Decision Analytics

- KPI cards: eligible sellers, intervention sellers, top performers
- bubble chart: seller GMV versus late-delivery rate, sized by order volume and coloured by tier
- intervention queue: seller, orders, GMV, late rate, review score, composite score
- eligibility filter: minimum 20 orders

## Core DAX measures

```DAX
Total GMV = SUM(fact_order_items[gross_merchandise_value])

Total Orders = DISTINCTCOUNT(fact_orders[order_id])

Total Customers = DISTINCTCOUNT(fact_orders[customer_unique_id])

Average Order Value = DIVIDE([Total GMV], [Total Orders])

Late Delivery Rate = AVERAGE(fact_orders[is_late])

Cancellation Rate = AVERAGE(fact_orders[is_cancelled])

Eligible Sellers =
CALCULATE(
    DISTINCTCOUNT(seller_management_scorecard[seller_id]),
    seller_management_scorecard[eligible_for_ranking] = TRUE()
)

Intervention Sellers =
CALCULATE(
    DISTINCTCOUNT(seller_management_scorecard[seller_id]),
    seller_management_scorecard[performance_tier] = "Intervention"
)

Top Performers =
CALCULATE(
    DISTINCTCOUNT(seller_management_scorecard[seller_id]),
    seller_management_scorecard[performance_tier] = "Top performer"
)
```

