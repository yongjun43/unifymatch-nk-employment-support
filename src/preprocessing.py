"""Preprocessing placeholder for the UnifyMatch project.

This file is intentionally lightweight.
Replace the placeholder logic with the real preprocessing pipeline
if you want to re-run the analysis from raw data.
"""

from pathlib import Path
import pandas as pd


def load_csv(path: str | Path) -> pd.DataFrame:
    """Load a CSV file into a DataFrame."""
    return pd.read_csv(path)


def basic_cleaning(df: pd.DataFrame) -> pd.DataFrame:
    """Apply minimal cleaning steps.

    Notes:
    - Customize column renaming, missing-value handling,
      and category normalization for the real dataset.
    """
    cleaned = df.copy()
    cleaned.columns = [str(c).strip() for c in cleaned.columns]
    return cleaned


if __name__ == "__main__":
    print("Preprocessing placeholder. Add your real pipeline here.")
