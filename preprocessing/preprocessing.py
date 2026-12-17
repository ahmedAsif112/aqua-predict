"""Member 2: implement the project's preprocessing pipeline here."""

from pathlib import Path
import pandas as pd

FEATURE_COLUMNS = [
    "ph", "Hardness", "Solids", "Chloramines", "Sulfate",
    "Conductivity", "Organic_carbon", "Trihalomethanes", "Turbidity",
]
TARGET_COLUMN = "Potability"

def load_data(path: str | Path) -> pd.DataFrame:
    """Load raw data. Add validation after confirming the actual CSV headers."""
    return pd.read_csv(path)

def prepare_data(df: pd.DataFrame):
    """TODO: clean data, split X/y, split train/test, and scale without leakage."""
    raise NotImplementedError("Member 2: implement and document preprocessing.")
