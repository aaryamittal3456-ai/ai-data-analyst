"""
visualizer.py
Generates and saves charts summarizing the analysis, using matplotlib/seaborn.
"""

import os
import matplotlib
matplotlib.use("Agg")  # non-interactive backend, safe for scripts/servers
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_theme(style="whitegrid")


def _savefig(fig, out_dir, filename):
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, filename)
    fig.savefig(path, bbox_inches="tight", dpi=150)
    plt.close(fig)
    return path


def plot_revenue_trend(daily_series, out_dir):
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(daily_series["Date"], daily_series["Revenue"], color="#4C72B0", linewidth=1.5)
    ax.set_title("Daily Revenue Trend")
    ax.set_xlabel("Date")
    ax.set_ylabel("Revenue ($)")
    fig.autofmt_xdate()
    return _savefig(fig, out_dir, "revenue_trend.png")


def plot_category_breakdown(category_df, out_dir):
    fig, ax = plt.subplots(figsize=(8, 5))
    category_df["Total_Revenue"].plot(kind="bar", ax=ax, color="#55A868")
    ax.set_title("Revenue by Category")
    ax.set_xlabel("Category")
    ax.set_ylabel("Total Revenue ($)")
    plt.xticks(rotation=30, ha="right")
    return _savefig(fig, out_dir, "category_breakdown.png")


def plot_correlation_heatmap(corr_df, out_dir):
    fig, ax = plt.subplots(figsize=(6, 5))
    sns.heatmap(corr_df, annot=True, cmap="coolwarm", center=0, ax=ax, fmt=".2f")
    ax.set_title("Correlation Matrix")
    return _savefig(fig, out_dir, "correlation_heatmap.png")


def plot_anomalies(df, anomalies_df, out_dir, column="Revenue"):
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.scatter(df["Date"], df[column], color="#4C72B0", alpha=0.4, label="Normal", s=15)
    if not anomalies_df.empty:
        ax.scatter(anomalies_df["Date"], anomalies_df[column], color="#C44E52", label="Anomaly", s=50, zorder=5)
    ax.set_title(f"Anomaly Detection in {column}")
    ax.set_xlabel("Date")
    ax.set_ylabel(column)
    ax.legend()
    fig.autofmt_xdate()
    return _savefig(fig, out_dir, "anomalies.png")
