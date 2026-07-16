import argparse
import sqlite3
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--database", type=Path, required=True)
    args = parser.parse_args()
    sql_path = Path(__file__).resolve().parents[1] / "sql" / "sqlite_kpi_views.sql"
    with sqlite3.connect(args.database) as connection:
        connection.executescript(sql_path.read_text())
    print("Created analytical KPI views.")


if __name__ == "__main__":
    main()

