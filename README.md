# AI Data Analyst

A Python tool that analyzes sales data and automatically generates plain-English
insights, charts, and a summary report — like a junior data analyst in a box.

Give it a CSV of sales records, and it will:
- Clean and validate the data
- Compute key business metrics (revenue, top products, best regions, etc.)
- Detect the overall trend using **linear regression**
- Flag unusual transactions using **z-score anomaly detection**
- Generate charts (trend line, category breakdown, correlation heatmap, anomalies)
- Write a plain-English **AI-generated report** summarizing everything

## Why this project

Most "data analysis" scripts just print numbers. This one goes a step further and
translates statistics into narrative insights a non-technical stakeholder could read directly —
the core loop behind AI-assisted analytics tools.

## Project structure

```
ai-data-analyst/
├── data/
│   └── sales_data.csv          # sample dataset (synthetic sales data)
├── src/
│   ├── data_loader.py          # load + clean data
│   ├── analyzer.py             # stats, trend detection, anomaly detection
│   ├── visualizer.py           # matplotlib/seaborn chart generation
│   ├── insights_generator.py   # turns stats into plain-English insights
│   └── main.py                 # orchestrates the full pipeline (entry point)
├── outputs/
│   ├── charts/                 # generated PNG charts
│   └── reports/                # generated text report
├── generate_sample_data.py     # script used to create the sample dataset
├── requirements.txt
└── README.md
```

## Setup

```bash
python -m venv venv
source venv/bin/activate        # on Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Usage

Run on the included sample dataset:

```bash
python src/main.py
```

Run on your own data:

```bash
python src/main.py --input path/to/your_data.csv
```

Your CSV should have (at minimum) these columns:
`Date, Product, Category, Region, Units_Sold, Unit_Price, Revenue, Customer_Satisfaction`

## Output

After running, check:
- `outputs/charts/` — revenue trend, category breakdown, correlation heatmap, anomaly scatter plot
- `outputs/reports/report.txt` — full written report with key insights and stats

Example insight generated automatically from the sample data:

> "Revenue shows a statistically noticeable upward trend (~$5.11/day increase, R²=0.05),
> suggesting sustained growth."

> "The 'Furniture' category alone accounts for 78.6% of total revenue, indicating some
> concentration risk if that category underperforms."

## How it works

| Step | Technique | Library |
|------|-----------|---------|
| Data cleaning | Dedup, type coercion, null handling | `pandas` |
| Trend detection | Linear regression on daily revenue | `scikit-learn` |
| Anomaly detection | Z-score outlier flagging | `numpy` / `pandas` |
| Visualization | Trend lines, bar charts, heatmaps | `matplotlib`, `seaborn` |
| Insight generation | Rule-based natural language templating | pure Python |

## Possible extensions

- Swap the rule-based insight generator for an LLM call (e.g. the Anthropic API) to
  turn the computed stats into a free-form written narrative
- Add a Streamlit or Flask dashboard on top of `outputs/`
- Support multiple file formats (Excel, JSON, SQL databases)
- Add forecasting (e.g. Prophet or ARIMA) on top of the existing trend detection

## Tech stack

Python · pandas · NumPy · scikit-learn · matplotlib · seaborn

---

### Resume bullet point ideas

- Built an end-to-end Python data analysis pipeline that cleans raw sales data,
  detects trends and statistical anomalies, and auto-generates plain-English
  insight reports for non-technical stakeholders.
- Implemented trend detection using linear regression (scikit-learn) and anomaly
  detection using z-score statistics, achieving automated flagging of outlier
  transactions without manual review.
- Designed a modular architecture (data loading, analysis, visualization, and
  natural-language insight generation as separate components) to keep the
  codebase testable and extensible.
