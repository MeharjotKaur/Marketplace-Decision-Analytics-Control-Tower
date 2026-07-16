import sqlite3
from pathlib import Path
import pandas as pd


def write_sqlite(tables: dict[str, pd.DataFrame], database: Path) -> None:
    database.parent.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(database) as connection:
        for name, frame in tables.items():
            serializable = frame.copy()
            for column in serializable.select_dtypes(include=["datetime", "datetimetz"]).columns:
                serializable[column] = serializable[column].astype("string")
            serializable.to_sql(name, connection, if_exists="replace", index=False, chunksize=5000)

