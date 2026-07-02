"""
insights_generator.py
Turns raw statistical results into plain-English insights, the way a
human analyst would summarize findings for a stakeholder.
"""


def generate_insights(stats: dict, trend: dict, anomalies_df, category_df) -> list:
    insights = []

    insights.append(
        f"Between {stats['date_range'][0]} and {stats['date_range'][1]}, "
        f"total revenue reached ${stats['total_revenue']:,.2f} across "
        f"{stats['total_units_sold']:,} units sold."
    )

    insights.append(
        f"'{stats['top_product_by_revenue']}' is the top-performing product by revenue, "
        f"and the '{stats['top_category_by_revenue']}' category leads overall sales."
    )

    insights.append(
        f"The '{stats['best_region']}' region generates the most revenue, "
        f"making it the strongest current market."
    )

    insights.append(
        f"Average customer satisfaction sits at {stats['average_satisfaction']}/5.0."
    )

    if trend["direction"] == "upward":
        insights.append(
            f"Revenue shows a statistically noticeable upward trend "
            f"(~${trend['slope_per_day']:.2f}/day increase, R²={trend['r_squared']}), "
            f"suggesting sustained growth."
        )
    elif trend["direction"] == "downward":
        insights.append(
            f"Revenue shows a downward trend "
            f"(~${trend['slope_per_day']:.2f}/day decline, R²={trend['r_squared']}), "
            f"which may warrant investigation."
        )
    else:
        insights.append(
            "Revenue is roughly flat over the observed period, indicating stable, "
            "predictable demand rather than growth or decline."
        )

    if not anomalies_df.empty:
        insights.append(
            f"Detected {len(anomalies_df)} anomalous transaction(s) with unusually high "
            f"or low revenue — these are worth a manual review, as they may indicate "
            f"data entry errors, bulk orders, or promotional spikes."
        )
    else:
        insights.append("No significant anomalies were detected in the revenue data.")

    top_cat = category_df.index[0]
    top_cat_share = category_df.iloc[0]["Total_Revenue"] / category_df["Total_Revenue"].sum() * 100
    insights.append(
        f"The '{top_cat}' category alone accounts for {top_cat_share:.1f}% of total revenue, "
        f"indicating some concentration risk if that category underperforms."
    )

    return insights
