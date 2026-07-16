import pandas as pd


def build_seller_scorecard(items: pd.DataFrame, minimum_orders: int = 20) -> pd.DataFrame:
    """Create a transparent, volume-adjusted seller management scorecard."""
    scorecard = (
        items.groupby(["seller_id", "seller_state"], as_index=False)
        .agg(
            orders=("order_id", "nunique"),
            gmv=("price", "sum"),
            late_delivery_rate=("is_late", "mean"),
            average_review_score=("review_score", "mean"),
            average_delivery_days=("delivery_days", "mean"),
        )
    )
    scorecard["eligible_for_ranking"] = scorecard["orders"] >= minimum_orders
    eligible = scorecard["eligible_for_ranking"]
    ranked = scorecard.loc[eligible].copy()
    ranked["volume_percentile"] = ranked["orders"].rank(pct=True)
    ranked["gmv_percentile"] = ranked["gmv"].rank(pct=True)
    ranked["review_percentile"] = ranked["average_review_score"].rank(pct=True)
    ranked["delivery_percentile"] = 1 - ranked["late_delivery_rate"].rank(pct=True)
    ranked["seller_score"] = 100 * (
        0.20 * ranked["volume_percentile"]
        + 0.20 * ranked["gmv_percentile"]
        + 0.30 * ranked["review_percentile"]
        + 0.30 * ranked["delivery_percentile"]
    )
    ranked["seller_score"] = ranked["seller_score"].round(1)
    ranked["performance_tier"] = pd.cut(
        ranked["seller_score"], bins=[-1, 40, 60, 80, 101],
        labels=["Intervention", "Monitor", "Strong", "Top performer"]
    ).astype("string")
    output = scorecard.merge(
        ranked[["seller_id", "volume_percentile", "gmv_percentile", "review_percentile",
                "delivery_percentile", "seller_score", "performance_tier"]],
        on="seller_id", how="left", validate="one_to_one"
    )
    output.loc[~output["eligible_for_ranking"], "performance_tier"] = "Insufficient volume"
    return output.sort_values(["eligible_for_ranking", "seller_score", "orders"], ascending=False)


def build_customer_summary(orders: pd.DataFrame) -> pd.DataFrame:
    ordered = orders.sort_values("order_purchase_timestamp").copy()
    summary = (
        ordered.groupby("customer_unique_id", as_index=False)
        .agg(
            first_purchase=("order_purchase_timestamp", "min"),
            last_purchase=("order_purchase_timestamp", "max"),
            orders=("order_id", "nunique"),
            total_payment_value=("payment_value", "sum"),
            average_review_score=("review_score", "mean"),
        )
    )
    summary["is_repeat_customer"] = (summary["orders"] > 1).astype(int)
    summary["cohort_month"] = pd.to_datetime(summary["first_purchase"]).dt.to_period("M").astype(str)
    return summary

