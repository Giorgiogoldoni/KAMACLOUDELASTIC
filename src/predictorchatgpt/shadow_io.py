from __future__ import annotations

from pathlib import Path

import pandas as pd


def read_csv_or_empty(path: Path, columns: list[str]) -> pd.DataFrame:
    """Read a CSV ledger, treating a missing or zero-byte file as an empty schema."""
    if not path.exists() or path.stat().st_size == 0:
        return pd.DataFrame(columns=columns)
    try:
        frame = pd.read_csv(path)
    except pd.errors.EmptyDataError:
        return pd.DataFrame(columns=columns)
    if len(frame.columns) == 0:
        return pd.DataFrame(columns=columns)
    return frame
