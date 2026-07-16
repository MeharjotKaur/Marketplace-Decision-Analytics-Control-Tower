from pathlib import Path
import numpy as np
import pandas as pd


def main() -> None:
    out = Path("data/sample")
    out.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(42)
    n = 240
    order_ids = [f"o{i:04d}" for i in range(n)]
    customer_ids = [f"c{i:04d}" for i in range(n)]
    dates = pd.date_range("2017-01-01", periods=n, freq="3D")
    estimated = dates + pd.to_timedelta(rng.integers(7, 18, n), unit="D")
    late = rng.random(n) < 0.18
    delivered = estimated + pd.to_timedelta(np.where(late, rng.integers(1, 8, n), -rng.integers(0, 5, n)), unit="D")
    status = np.where(rng.random(n) < 0.04, "canceled", "delivered")
    delivered = pd.Series(delivered).where(status == "delivered")

    customers = pd.DataFrame({
        "customer_id": customer_ids,
        "customer_unique_id": [f"u{i // 2:04d}" for i in range(n)],
        "customer_zip_code_prefix": rng.integers(10000, 99999, n),
        "customer_city": rng.choice(["sao_paulo", "rio", "curitiba"], n),
        "customer_state": rng.choice(["SP", "RJ", "PR"], n, p=[0.55, 0.3, 0.15]),
    })
    customers.to_csv(out / "olist_customers_dataset.csv", index=False)

    orders = pd.DataFrame({
        "order_id": order_ids, "customer_id": customer_ids, "order_status": status,
        "order_purchase_timestamp": dates,
        "order_approved_at": dates + pd.Timedelta(hours=2),
        "order_delivered_carrier_date": dates + pd.Timedelta(days=2),
        "order_delivered_customer_date": delivered,
        "order_estimated_delivery_date": estimated,
    })
    orders.to_csv(out / "olist_orders_dataset.csv", index=False)

    sellers = pd.DataFrame({
        "seller_id": [f"s{i:03d}" for i in range(12)],
        "seller_zip_code_prefix": rng.integers(10000, 99999, 12),
        "seller_city": rng.choice(["sao_paulo", "rio", "curitiba"], 12),
        "seller_state": rng.choice(["SP", "RJ", "PR"], 12),
    })
    sellers.to_csv(out / "olist_sellers_dataset.csv", index=False)

    products = pd.DataFrame({
        "product_id": [f"p{i:03d}" for i in range(30)],
        "product_category_name": rng.choice(["beleza_saude", "informatica", "moveis"], 30),
        "product_name_lenght": rng.integers(20, 60, 30),
        "product_description_lenght": rng.integers(100, 1000, 30),
        "product_photos_qty": rng.integers(1, 6, 30),
        "product_weight_g": rng.integers(100, 5000, 30),
        "product_length_cm": rng.integers(10, 80, 30),
        "product_height_cm": rng.integers(5, 50, 30),
        "product_width_cm": rng.integers(10, 60, 30),
    })
    products.to_csv(out / "olist_products_dataset.csv", index=False)
    pd.DataFrame({
        "product_category_name": ["beleza_saude", "informatica", "moveis"],
        "product_category_name_english": ["health_beauty", "computers", "furniture"],
    }).to_csv(out / "product_category_name_translation.csv", index=False)

    items = pd.DataFrame({
        "order_id": order_ids,
        "order_item_id": 1,
        "product_id": rng.choice(products["product_id"], n),
        "seller_id": rng.choice(sellers["seller_id"], n),
        "shipping_limit_date": dates + pd.Timedelta(days=3),
        "price": np.round(rng.lognormal(4.5, 0.6, n), 2),
        "freight_value": np.round(rng.uniform(5, 35, n), 2),
    })
    items.to_csv(out / "olist_order_items_dataset.csv", index=False)

    pd.DataFrame({
        "order_id": order_ids, "payment_sequential": 1,
        "payment_type": rng.choice(["credit_card", "boleto", "voucher"], n),
        "payment_installments": rng.integers(1, 7, n),
        "payment_value": items["price"] + items["freight_value"],
    }).to_csv(out / "olist_order_payments_dataset.csv", index=False)
    pd.DataFrame({
        "review_id": [f"r{i:04d}" for i in range(n)], "order_id": order_ids,
        "review_score": np.clip(np.where(late, rng.integers(1, 4, n), rng.integers(3, 6, n)), 1, 5),
        "review_comment_title": "", "review_comment_message": "",
        "review_creation_date": dates + pd.Timedelta(days=20),
        "review_answer_timestamp": dates + pd.Timedelta(days=21),
    }).to_csv(out / "olist_order_reviews_dataset.csv", index=False)
    pd.DataFrame({
        "geolocation_zip_code_prefix": customers["customer_zip_code_prefix"].head(20),
        "geolocation_lat": rng.uniform(-30, -10, 20),
        "geolocation_lng": rng.uniform(-55, -40, 20),
        "geolocation_city": customers["customer_city"].head(20),
        "geolocation_state": customers["customer_state"].head(20),
    }).to_csv(out / "olist_geolocation_dataset.csv", index=False)
    print(f"Generated reproducible sample dataset in {out}")


if __name__ == "__main__":
    main()

