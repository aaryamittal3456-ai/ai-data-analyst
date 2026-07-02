"""
data_loader.py
Handles loading and cleaning raw data for the AI Data Analyst.
"""

import pandas as pd


def load_data(filepath: str) -> pd.DataFrame:
    """Load a CSV file into a DataFrame."""
    df = pd.read_csv(filepath, parse_dates=["Date"])
    return df


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """
    Basic cleaning pipeline:
    - Drop exact duplicate rows
    - Drop rows with missing critical values
    - Ensure numeric columns are numeric
    - Reset index
    """
    df = df.drop_duplicates()

    critical_cols = ["Date", "Product", "Units_Sold", "Unit_Price", "Revenue"]
    df = df.dropna(subset=[c for c in critical_cols if c in df.columns])

    numeric_cols = ["Units_Sold", "Unit_Price", "Revenue", "Customer_Satisfaction"]
    for col in numeric_cols:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    df = df.dropna(subset=[c for c in numeric_cols if c in df.columns])
    df = df.reset_index(drop=True)
    return df
