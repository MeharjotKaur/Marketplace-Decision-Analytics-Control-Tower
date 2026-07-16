from pathlib import Path
import pandas as pd

from .config import REQUIRED_FILES


def load_raw_tables(input_dir: Path) -> dict[str, pd.DataFrame]:
    missing = [name for name in REQUIRED_FILES.values() if not (input_dir / name).exists()]
    if missing:
        raise FileNotFoundError(f"Missing required Olist files: {', '.join(missing)}")
    return {
        key: pd.read_csv(input_dir / filename, low_memory=False)
        for key, filename in REQUIRED_FILES.items()
    }

