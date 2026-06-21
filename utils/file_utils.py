"""File and CSV helpers shared by the scraping pipeline."""

from datetime import datetime
from pathlib import Path

import pandas as pd

from config.settings import DATE_FORMAT


def ensure_directory_exists(path: str | Path) -> None:
    """Create a directory if it does not already exist."""
    Path(path).mkdir(parents=True, exist_ok=True)


def save_records_to_csv(records: list[dict], filepath: str | Path) -> None:
    """Save a list of dictionaries to a CSV file."""
    output_path = Path(filepath)
    ensure_directory_exists(output_path.parent)
    pd.DataFrame(records).to_csv(output_path, index=False)


def build_raw_filename(source_name: str) -> str:
    """Return a dated raw data filename for a source."""
    date_stamp = datetime.now().strftime(DATE_FORMAT)
    return f"raw_{source_name}_{date_stamp}.csv"


def get_latest_cleaned_csv(cleaned_dir: str | Path) -> Path | None:
    """Return the newest cleaned CSV path, or None when no file exists."""
    cleaned_path = Path(cleaned_dir)
    cleaned_files = sorted(
        cleaned_path.glob("cleaned_jobs_*.csv"),
        key=lambda path: path.stat().st_mtime,
        reverse=True,
    )
    return cleaned_files[0] if cleaned_files else None
