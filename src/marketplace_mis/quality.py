from dataclasses import dataclass, asdict
import pandas as pd


@dataclass
class QualityCheck:
    check_name: str
    table_name: str
    failed_rows: int
    total_rows: int
    status: str


def _result(name: str, table: str, failures: int, total: int) -> QualityCheck:
    return QualityCheck(name, table, int(failures), int(total), "PASS" if failures == 0 else "WARN")


def run_quality_checks(t: dict[str, pd.DataFrame]) -> pd.DataFrame:
    checks: list[QualityCheck] = []
    key_checks = {
        "orders": "order_id",
        "customers": "customer_id",
        "sellers": "seller_id",
        "products": "product_id",
    }
    for table, key in key_checks.items():
        df = t[table]
        checks.append(_result(f"{key}_not_null", table, df[key].isna().sum(), len(df)))
        checks.append(_result(f"{key}_unique", table, df[key].duplicated().sum(), len(df)))

    items = t["order_items"]
    checks.append(_result("non_negative_price", "order_items", (items["price"] < 0).sum(), len(items)))
    checks.append(_result("non_negative_freight", "order_items", (items["freight_value"] < 0).sum(), len(items)))
    checks.append(_result("known_order", "order_items", (~items["order_id"].isin(t["orders"]["order_id"])).sum(), len(items)))
    checks.append(_result("known_seller", "order_items", (~items["seller_id"].isin(t["sellers"]["seller_id"])).sum(), len(items)))

    orders = t["orders"].copy()
    delivered = pd.to_datetime(orders["order_delivered_customer_date"], errors="coerce")
    purchased = pd.to_datetime(orders["order_purchase_timestamp"], errors="coerce")
    impossible = (delivered.notna() & purchased.notna() & (delivered < purchased)).sum()
    checks.append(_result("delivery_after_purchase", "orders", impossible, len(orders)))
    return pd.DataFrame([asdict(check) for check in checks])

