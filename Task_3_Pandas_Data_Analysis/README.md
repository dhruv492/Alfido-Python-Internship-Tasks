# Task 3: Data Analysis with Pandas

## Goal

Demonstrate basic data analysis skills using Pandas.

## Dataset

The script uses a sample sales dataset located at:

```text
data/sales_data.csv
```

The dataset intentionally includes missing and incorrect values so the cleaning process can be demonstrated.

## What This Script Does

1. Loads and inspects a CSV dataset.
2. Cleans missing values and incorrect numeric data.
3. Adds a calculated `revenue` column.
4. Filters high-value orders.
5. Groups and aggregates sales by region and category.
6. Writes cleaned data, summary tables, and a short insight report.

## How To Run

Install dependencies from this task folder:

```bash
pip install -r requirements.txt
```

Then run:

```bash
python pandas_analysis.py
```

## Expected Output

Generated files are saved inside the `output` folder:

- `cleaned_sales_data.csv`
- `region_summary.csv`
- `category_summary.csv`
- `high_value_orders.csv`
- `insight_summary.txt`

The `output` folder is generated automatically when the script runs and is not committed to Git. The `data` folder is committed because it contains the input CSV dataset.
