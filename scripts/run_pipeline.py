import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from marketplace_mis.config import ARTIFACTS_DIR
from marketplace_mis.database import write_sqlite
from marketplace_mis.io import load_raw_tables
from marketplace_mis.quality import run_quality_checks
from marketplace_mis.transform import build_warehouse


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--database", type=Path, default=ARTIFACTS_DIR / "marketplace_mis.db")
    args = parser.parse_args()
    raw = load_raw_tables(args.input)
    quality = run_quality_checks(raw)
    warehouse = build_warehouse(raw)
    write_sqlite(warehouse, args.database)
    ARTIFACTS_DIR.mkdir(exist_ok=True)
    quality.to_csv(ARTIFACTS_DIR / "data_quality_report.csv", index=False)
    print(f"Loaded {len(warehouse)} analytical tables into {args.database}")
    print(quality.to_string(index=False))


if __name__ == "__main__":
    main()

