import sys
from pathlib import Path
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from marketplace_mis.anomaly import robust_kpi_exceptions
from marketplace_mis.quality import run_quality_checks
from marketplace_mis.transform import build_warehouse


def minimal_tables():
    return {
        "customers": pd.DataFrame({"customer_id": ["c1"], "customer_unique_id": ["u1"], "customer_state": ["SP"]}),
        "sellers": pd.DataFrame({"seller_id": ["s1"], "seller_state": ["SP"]}),
        "products": pd.DataFrame({"product_id": ["p1"], "product_category_name": ["cat"]}),
        "category_translation": pd.DataFrame({"product_category_name": ["cat"], "product_category_name_english": ["category"]}),
        "orders": pd.DataFrame({
            "order_id": ["o1"], "customer_id": ["c1"], "order_status": ["delivered"],
            "order_purchase_timestamp": ["2017-01-01"], "order_approved_at": ["2017-01-01"],
            "order_delivered_carrier_date": ["2017-01-02"], "order_delivered_customer_date": ["2017-01-05"],
            "order_estimated_delivery_date": ["2017-01-06"],
        }),
        "order_items": pd.DataFrame({"order_id": ["o1"], "order_item_id": [1], "product_id": ["p1"], "seller_id": ["s1"], "price": [100.0], "freight_value": [10.0]}),
        "order_payments": pd.DataFrame({"order_id": ["o1"], "payment_value": [110.0], "payment_installments": [1]}),
        "order_reviews": pd.DataFrame({"order_id": ["o1"], "review_score": [5]}),
        "geolocation": pd.DataFrame(),
    }


def test_quality_and_warehouse():
    tables = minimal_tables()
    quality = run_quality_checks(tables)
    assert (quality["status"] == "PASS").all()
    warehouse = build_warehouse(tables)
    assert warehouse["fact_order_items"].loc[0, "total_item_value"] == 110.0
    assert warehouse["fact_orders"].loc[0, "is_late"] == 0


def test_anomaly_output_schema():
    monthly = pd.DataFrame({
        "purchase_month": [f"2024-{m:02d}" for m in range(1, 7)],
        "gmv": [100, 102, 101, 103, 300, 105], "orders": [10, 10, 11, 10, 30, 10],
        "average_order_value": [10, 10.2, 9.2, 10.3, 10, 10.5],
        "late_delivery_rate": [.1, .11, .1, .12, .5, .1],
        "cancellation_rate": [.02, .02, .03, .02, .15, .02],
    })
    result = robust_kpi_exceptions(monthly)
    assert list(result.columns) == ["month", "metric", "metric_value", "month_over_month_change", "robust_z_score", "severity"]

