import argparse
import sqlite3
import sys
from pathlib import Path
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from marketplace_mis.anomaly import robust_kpi_exceptions


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--database", type=Path, required=True)
    args = parser.parse_args()
    with sqlite3.connect(args.database) as connection:
        monthly = pd.read_sql_query("SELECT * FROM vw_executive_monthly_kpis ORDER BY purchase_month", connection)
    exceptions = robust_kpi_exceptions(monthly)
    Path("artifacts").mkdir(exist_ok=True)
    exceptions.to_csv("artifacts/kpi_exceptions.csv", index=False)
    print(f"Generated {len(exceptions)} KPI exception records.")


if __name__ == "__main__":
    main()

