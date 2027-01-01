
"""Load and clean the loan default dataset."""

import pandas as pd


def load_data(path: str) -> pd.DataFrame:
    """Load the dataset from a CSV file."""
    try:
        return pd.read_csv(path)
    except FileNotFoundError:
        raise FileNotFoundError(f"Dataset file not found: {path}")


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """Fill missing numeric values using column means."""
    if df.empty:
        raise ValueError("The dataset is empty.")

    cleaned_df = df.copy()
    cleaned_df = cleaned_df.fillna(
        cleaned_df.mean(numeric_only=True)
    )
    return cleaned_df
