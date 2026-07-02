"""
analyzer.py
Core analysis engine: summary statistics, trend detection (linear regression),
and anomaly detection (z-score) — the "AI" reasoning layer of the analyst.
"""

import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression


def summary_statistics(df: pd.DataFrame) -> dict:
    """Return a dict of high-level summary stats."""
    return {
        "total_revenue": round(df["Revenue"].sum(), 2),
        "total_units_sold": int(df["Units_Sold"].sum()),
        "average_order_value": round(df["Revenue"].mean(), 2),
        "average_satisfaction": round(df["Customer_Satisfaction"].mean(), 2),
        "top_product_by_revenue": (
            df.groupby("Product")["Revenue"].sum().idxmax()
        ),
        "top_category_by_revenue": (
            df.groupby("Category")["Revenue"].sum().idxmax()
        ),
        "best_region": (
            df.groupby("Region")["Revenue"].sum().idxmax()
        ),
        "date_range": (df["Date"].min().date(), df["Date"].max().date()),
    }


def correlation_matrix(df: pd.DataFrame) -> pd.DataFrame:
    """Correlation between numeric columns."""
    numeric_df = df.select_dtypes(include=[np.number])
    return numeric_df.corr()


def detect_trend(df: pd.DataFrame) -> dict:
    """
    Fit a simple linear regression of daily revenue over time to
    detect whether the business is trending up, down, or flat.
    """
    daily = df.groupby(df["Date"].dt.date)["Revenue"].sum().reset_index()
    daily.columns = ["Date", "Revenue"]
    daily["day_index"] = np.arange(len(daily))

    X = daily[["day_index"]].values
    y = daily["Revenue"].values

    model = LinearRegression()
    model.fit(X, y)

    slope = model.coef_[0]
    r_squared = model.score(X, y)

    if abs(slope) < 1:
        direction = "flat"
    elif slope > 0:
        direction = "upward"
    else:
        direction = "downward"

    return {
        "slope_per_day": round(slope, 2),
        "direction": direction,
        "r_squared": round(r_squared, 3),
        "daily_series": daily,
    }


def detect_anomalies(df: pd.DataFrame, column: str = "Revenue", z_thresh: float = 3.0) -> pd.DataFrame:
    """
    Flag rows whose value in `column` is a statistical outlier
    (z-score beyond z_thresh standard deviations from the mean).
    """
    mean = df[column].mean()
    std = df[column].std()
    df = df.copy()
    df["z_score"] = (df[column] - mean) / std
    anomalies = df[df["z_score"].abs() >= z_thresh]
    return anomalies.sort_values("z_score", ascending=False)


def category_breakdown(df: pd.DataFrame) -> pd.DataFrame:
    """Revenue and units sold grouped by category."""
    return (
        df.groupby("Category")
        .agg(Total_Revenue=("Revenue", "sum"), Total_Units=("Units_Sold", "sum"))
        .sort_values("Total_Revenue", ascending=False)
    )
