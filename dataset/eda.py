"""Member 1: add dataset loading and exploratory data analysis here."""

from pathlib import Path
import pandas as pd

DATA_PATH = Path(__file__).parent / "water_potability.csv"

def load_dataset(path: Path = DATA_PATH) -> pd.DataFrame:
    """Load the team's raw CSV dataset."""
    if not path.exists():
        raise FileNotFoundError(
            f"Dataset not found at {path}. Read dataset/README.md for setup."
        )
    return pd.read_csv(path)

if __name__ == "__main__":
    df = load_dataset()
    print("Shape:", df.shape)
    print("\nColumns:", df.columns.tolist())
    print("\nMissing values:\n", df.isna().sum())
    print("\nTarget distribution:\n", df["Potability"].value_counts(dropna=False))
