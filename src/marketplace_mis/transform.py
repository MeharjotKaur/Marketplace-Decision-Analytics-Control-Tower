import pandas as pd

from .config import TIMESTAMP_COLUMNS


def build_warehouse(t: dict[str, pd.DataFrame]) -> dict[str, pd.DataFrame]:
    orders = t["orders"].copy()
    for column in TIMESTAMP_COLUMNS:
        orders[column] = pd.to_datetime(orders[column], errors="coerce")

    orders["purchase_date"] = orders["order_purchase_timestamp"].dt.date.astype("string")
    orders["purchase_month"] = orders["order_purchase_timestamp"].dt.to_period("M").astype("string")
    orders["delivery_days"] = (
        orders["order_delivered_customer_date"] - orders["order_purchase_timestamp"]
    ).dt.total_seconds().div(86400)
    orders["delivery_delay_days"] = (
        orders["order_delivered_customer_date"] - orders["order_estimated_delivery_date"]
    ).dt.total_seconds().div(86400)
    orders["is_delivered"] = orders["order_status"].eq("delivered").astype(int)
    orders["is_cancelled"] = orders["order_status"].isin(["canceled", "unavailable"]).astype(int)
    orders["is_late"] = (orders["delivery_delay_days"] > 0).fillna(False).astype(int)

    reviews = (
        t["order_reviews"].groupby("order_id", as_index=False)
        .agg(review_score=("review_score", "mean"))
    )
    payments = (
        t["order_payments"].groupby("order_id", as_index=False)
        .agg(payment_value=("payment_value", "sum"), payment_installments=("payment_installments", "max"))
    )
    fact_orders = (
        orders.merge(t["customers"], on="customer_id", how="left", validate="many_to_one")
        .merge(reviews, on="order_id", how="left", validate="one_to_one")
        .merge(payments, on="order_id", how="left", validate="one_to_one")
    )

    products = t["products"].merge(
        t["category_translation"], on="product_category_name", how="left", validate="many_to_one"
    )
    products["product_category_name_english"] = products["product_category_name_english"].fillna("unknown")

    fact_items = (
        t["order_items"]
        .merge(
            fact_orders[["order_id", "customer_unique_id", "customer_state", "purchase_date", "purchase_month",
                         "order_status", "is_cancelled", "is_late", "delivery_days", "delivery_delay_days", "review_score"]],
            on="order_id", how="left", validate="many_to_one"
        )
        .merge(products[["product_id", "product_category_name_english"]], on="product_id", how="left", validate="many_to_one")
        .merge(t["sellers"][["seller_id", "seller_state"]], on="seller_id", how="left", validate="many_to_one")
    )
    fact_items["gross_merchandise_value"] = fact_items["price"]
    fact_items["total_item_value"] = fact_items["price"] + fact_items["freight_value"]
    fact_items["freight_ratio"] = fact_items["freight_value"].div(fact_items["price"].replace(0, pd.NA))

    dates = pd.DataFrame({"date": pd.date_range(
        orders["order_purchase_timestamp"].min().normalize(),
        orders["order_purchase_timestamp"].max().normalize(), freq="D"
    )})
    dates["date_key"] = dates["date"].dt.strftime("%Y%m%d").astype(int)
    dates["year"] = dates["date"].dt.year
    dates["quarter"] = "Q" + dates["date"].dt.quarter.astype(str)
    dates["month"] = dates["date"].dt.month
    dates["month_name"] = dates["date"].dt.month_name()
    dates["year_month"] = dates["date"].dt.to_period("M").astype(str)

    return {
        "fact_orders": fact_orders,
        "fact_order_items": fact_items,
        "dim_customers": t["customers"],
        "dim_sellers": t["sellers"],
        "dim_products": products,
        "dim_date": dates,
    }

