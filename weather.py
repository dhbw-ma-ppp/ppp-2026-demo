"""Load the DWD daily climate data for Mannheim."""

from pathlib import Path

import pandas as pd

# The DWD's column name -> ours
COLUMNS = {"MESS_DATUM": "date", "TXK": "max_temp", "RSK": "rain"}


def load_weather(path: Path) -> pd.DataFrame:
    """Read a DWD daily file: our columns, -999 (missing) as NaN, and the year as an int."""
    weather = pd.read_csv(path, sep=";", skipinitialspace=True, na_values=[-999])
    weather = weather[list(COLUMNS)].rename(columns=COLUMNS)
    weather["year"] = weather["date"] // 10000
    return weather
