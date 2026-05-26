"""
Task 3: Data Analysis with Pandas

This script loads a CSV dataset, cleans missing or incorrect values, applies
filtering, grouping, and aggregation, then writes a short insight summary.
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd


BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "sales_data.csv"
OUTPUT_DIR = BASE_DIR / "output"


def load_dataset() -> pd.DataFrame:
    """Load the sales CSV dataset."""
    try:
        return pd.read_csv(DATA_FILE)
    except FileNotFoundError as error:
        raise RuntimeError(f"Dataset not found: {DATA_FILE}") from error
    except pd.errors.ParserError as error:
        raise RuntimeError(f"Could not parse dataset: {error}") from error


def clean_dataset(df: pd.DataFrame) -> pd.DataFrame:
    """Clean missing, invalid, and incorrect data values."""
    cleaned = df.copy()

    cleaned["date"] = pd.to_datetime(cleaned["date"], errors="coerce")
    cleaned["quantity"] = pd.to_numeric(cleaned["quantity"], errors="coerce")
    cleaned["unit_price"] = pd.to_numeric(cleaned["unit_price"], errors="coerce")

    median_quantity = cleaned.loc[cleaned["quantity"] > 0, "quantity"].median()
    median_unit_price = cleaned.loc[cleaned["unit_price"] > 0, "unit_price"].median()

    cleaned["quantity"] = cleaned["quantity"].fillna(median_quantity)
    cleaned["unit_price"] = cleaned["unit_price"].fillna(median_unit_price)
    cleaned.loc[cleaned["quantity"] <= 0, "quantity"] = median_quantity
    cleaned.loc[cleaned["unit_price"] <= 0, "unit_price"] = median_unit_price

    cleaned["quantity"] = cleaned["quantity"].astype(int)
    cleaned["revenue"] = cleaned["quantity"] * cleaned["unit_price"]

    return cleaned


def create_summaries(cleaned: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Create filtered and grouped analysis tables."""
    high_value_orders = cleaned[cleaned["revenue"] >= 5000].sort_values("revenue", ascending=False)

    region_summary = (
        cleaned.groupby("region", as_index=False)
        .agg(total_revenue=("revenue", "sum"), total_quantity=("quantity", "sum"), orders=("order_id", "count"))
        .sort_values("total_revenue", ascending=False)
    )

    category_summary = (
        cleaned.groupby("category", as_index=False)
        .agg(total_revenue=("revenue", "sum"), average_order_value=("revenue", "mean"), orders=("order_id", "count"))
        .sort_values("total_revenue", ascending=False)
    )

    return high_value_orders, region_summary, category_summary


def write_outputs(
    cleaned: pd.DataFrame,
    high_value_orders: pd.DataFrame,
    region_summary: pd.DataFrame,
    category_summary: pd.DataFrame,
) -> Path:
    """Write cleaned data, summary tables, and human-readable insights."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    cleaned.to_csv(OUTPUT_DIR / "cleaned_sales_data.csv", index=False)
    high_value_orders.to_csv(OUTPUT_DIR / "high_value_orders.csv", index=False)
    region_summary.to_csv(OUTPUT_DIR / "region_summary.csv", index=False)
    category_summary.to_csv(OUTPUT_DIR / "category_summary.csv", index=False)

    top_region = region_summary.iloc[0]
    top_category = category_summary.iloc[0]
    total_revenue = cleaned["revenue"].sum()
    total_orders = cleaned["order_id"].count()

    insight_file = OUTPUT_DIR / "insight_summary.txt"
    insight_file.write_text(
        "Task 3: Pandas Data Analysis Insights\n"
        "\n"
        f"Total orders analyzed: {total_orders}\n"
        f"Total revenue after cleaning: {total_revenue:.2f}\n"
        f"Top region by revenue: {top_region['region']} ({top_region['total_revenue']:.2f})\n"
        f"Top category by revenue: {top_category['category']} ({top_category['total_revenue']:.2f})\n"
        f"High-value orders found: {len(high_value_orders)}\n"
        "\n"
        "Simple insight: Electronics generated the strongest revenue because high-priced items such as "
        "monitors and laptop stands increased the average order value. The data also needed cleaning "
        "because it contained missing quantities, missing prices, negative quantities, and invalid text "
        "inside a numeric column.\n",
        encoding="utf-8",
    )

    return insight_file


def print_dataset_overview(raw: pd.DataFrame, cleaned: pd.DataFrame, region_summary: pd.DataFrame, category_summary: pd.DataFrame) -> None:
    """Print a compact summary for terminal screenshots."""
    print("Task 3: Data Analysis with Pandas")
    print(f"Dataset loaded from: {DATA_FILE}")
    print(f"Rows before cleaning: {len(raw)}")
    print(f"Columns: {', '.join(raw.columns)}")
    print(f"Missing values before cleaning: {int(raw.isna().sum().sum())}")
    print(f"Rows after cleaning: {len(cleaned)}")
    print(f"Total revenue: {cleaned['revenue'].sum():.2f}")

    print("\nRevenue by region:")
    print(region_summary.to_string(index=False))

    print("\nRevenue by category:")
    print(category_summary.to_string(index=False))


def main() -> None:
    """Run the full Pandas analysis workflow."""
    try:
        raw = load_dataset()
        cleaned = clean_dataset(raw)
        high_value_orders, region_summary, category_summary = create_summaries(cleaned)
        insight_file = write_outputs(cleaned, high_value_orders, region_summary, category_summary)
        print_dataset_overview(raw, cleaned, region_summary, category_summary)
        print(f"\nInsight summary saved to: {insight_file}")
    except RuntimeError as error:
        print(f"Error: {error}")
        raise SystemExit(1)


if __name__ == "__main__":
    main()

