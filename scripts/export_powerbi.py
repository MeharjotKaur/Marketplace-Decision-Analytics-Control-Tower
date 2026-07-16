import argparse
import sqlite3
import sys
from pathlib import Path
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from marketplace_mis.scorecards import build_customer_summary, build_seller_scorecard


def main() -> None:
    parser = argparse.ArgumentParser(description="Export controlled Power BI input tables.")
    parser.add_argument("--database", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=Path("powerbi/data"))
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)

    with sqlite3.connect(args.database) as connection:
        integrity = connection.execute("PRAGMA integrity_check").fetchone()[0]
        if integrity != "ok":
            raise RuntimeError(
                f"SQLite integrity check failed: {integrity}. Rebuild the database with run_pipeline.py."
            )
        tables = [
            "fact_orders", "fact_order_items", "dim_customers", "dim_sellers",
            "dim_products", "dim_date", "vw_executive_monthly_kpis", "vw_delivery_root_cause"
        ]
        extracted = {}
        for table in tables:
            frame = pd.read_sql_query(f'SELECT * FROM "{table}"', connection)
            frame.to_csv(args.output / f"{table}.csv", index=False)
            extracted[table] = frame
            print(f"Exported {table}: {len(frame):,} rows")

    seller_scorecard = build_seller_scorecard(extracted["fact_order_items"])
    seller_scorecard.to_csv(args.output / "seller_management_scorecard.csv", index=False)
    customer_summary = build_customer_summary(extracted["fact_orders"])
    customer_summary.to_csv(args.output / "customer_summary.csv", index=False)

    exception_path = Path("artifacts/kpi_exceptions.csv")
    if exception_path.exists():
        pd.read_csv(exception_path).to_csv(args.output / "kpi_exceptions.csv", index=False)
    print(f"Created seller and customer analytical outputs in {args.output}")


if __name__ == "__main__":
    main()
