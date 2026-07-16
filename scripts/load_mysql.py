import argparse
import os
import sqlite3
from pathlib import Path
import pandas as pd


def main() -> None:
    parser = argparse.ArgumentParser(description="Copy curated SQLite tables to MySQL for Power BI.")
    parser.add_argument("--sqlite", type=Path, default=Path("artifacts/marketplace_mis.db"))
    parser.add_argument("--mysql-url", default=os.getenv("DATABASE_URL"))
    args = parser.parse_args()
    if not args.mysql_url:
        raise SystemExit("Set DATABASE_URL or provide --mysql-url. See .env.example.")
    try:
        from sqlalchemy import create_engine
    except ImportError as exc:
        raise SystemExit("Install requirements first: pip install -r requirements.txt") from exc

    engine = create_engine(args.mysql_url)
    with sqlite3.connect(args.sqlite) as source:
        names = pd.read_sql_query(
            "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'", source
        )["name"].tolist()
        for name in names:
            frame = pd.read_sql_query(f'SELECT * FROM "{name}"', source)
            frame.to_sql(name, engine, if_exists="replace", index=False, chunksize=5000)
            print(f"Loaded {name}: {len(frame):,} rows")


if __name__ == "__main__":
    main()

