"""
main.py
Entry point for the AI Data Analyst.

Run with:
    python src/main.py --input data/sales_data.csv

Produces:
    - outputs/charts/*.png     (visualizations)
    - outputs/reports/report.txt (plain-English AI-generated report)
"""

import argparse
import os
import sys

# Allow running as `python src/main.py` from the project root
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from data_loader import load_data, clean_data
from analyzer import (
    summary_statistics,
    correlation_matrix,
    detect_trend,
    detect_anomalies,
    category_breakdown,
)
from visualizer import (
    plot_revenue_trend,
    plot_category_breakdown,
    plot_correlation_heatmap,
    plot_anomalies,
)
from insights_generator import generate_insights


def run_analysis(input_path: str, charts_dir: str, reports_dir: str):
    print(f"[1/6] Loading data from {input_path} ...")
    df = load_data(input_path)
    df = clean_data(df)
    print(f"      -> {len(df)} clean rows loaded.")

    print("[2/6] Computing summary statistics ...")
    stats = summary_statistics(df)

    print("[3/6] Detecting trend (linear regression) ...")
    trend = detect_trend(df)

    print("[4/6] Detecting anomalies (z-score) ...")
    anomalies = detect_anomalies(df)

    print("[5/6] Building category breakdown & correlation matrix ...")
    cat_breakdown = category_breakdown(df)
    corr = correlation_matrix(df)

    print("[6/6] Generating charts and AI-written insights ...")
    os.makedirs(charts_dir, exist_ok=True)
    os.makedirs(reports_dir, exist_ok=True)

    plot_revenue_trend(trend["daily_series"], charts_dir)
    plot_category_breakdown(cat_breakdown, charts_dir)
    plot_correlation_heatmap(corr, charts_dir)
    plot_anomalies(df, anomalies, charts_dir)

    insights = generate_insights(stats, trend, anomalies, cat_breakdown)

    report_path = os.path.join(reports_dir, "report.txt")
    with open(report_path, "w") as f:
        f.write("AI DATA ANALYST — SUMMARY REPORT\n")
        f.write("=" * 40 + "\n\n")
        f.write("KEY INSIGHTS\n")
        f.write("-" * 40 + "\n")
        for i, insight in enumerate(insights, 1):
            f.write(f"{i}. {insight}\n\n")

        f.write("\nRAW SUMMARY STATISTICS\n")
        f.write("-" * 40 + "\n")
        for k, v in stats.items():
            f.write(f"{k}: {v}\n")

        f.write("\nTOP ANOMALIES (by |z-score|)\n")
        f.write("-" * 40 + "\n")
        if not anomalies.empty:
            f.write(
                anomalies[["Date", "Product", "Revenue", "z_score"]]
                .head(10)
                .to_string(index=False)
            )
        else:
            f.write("None detected.\n")

    print("\nDone! Report and charts saved to:")
    print(f"  {report_path}")
    print(f"  {charts_dir}/*.png")

    print("\n" + "=" * 40)
    print("QUICK PREVIEW OF INSIGHTS")
    print("=" * 40)
    for i, insight in enumerate(insights, 1):
        print(f"{i}. {insight}\n")


def main():
    parser = argparse.ArgumentParser(description="AI Data Analyst - analyze a sales CSV")
    parser.add_argument("--input", default="data/sales_data.csv", help="Path to input CSV")
    parser.add_argument("--charts_dir", default="outputs/charts", help="Where to save charts")
    parser.add_argument("--reports_dir", default="outputs/reports", help="Where to save report")
    args = parser.parse_args()

    run_analysis(args.input, args.charts_dir, args.reports_dir)


if __name__ == "__main__":
    main()
