# Task 3 Submission Notes

## Project Title

Data Analysis with Pandas

## Objective

The objective of this task is to demonstrate basic data analysis using Pandas by loading a CSV file, cleaning messy values, filtering rows, grouping data, and creating simple insights.

## Dataset Description

The dataset contains sales records with these columns:

- `order_id`
- `date`
- `region`
- `category`
- `product`
- `quantity`
- `unit_price`

The dataset includes missing values, a negative quantity, and invalid text in a numeric column so that data cleaning can be demonstrated.

## Code Explanation

The script loads the CSV dataset using `pd.read_csv()`. It inspects the number of rows, column names, and missing values.

The cleaning step converts date, quantity, and price columns into correct data types. Missing values and invalid values are replaced using median values from valid rows. A new `revenue` column is created by multiplying quantity and unit price.

The filtering step finds high-value orders where revenue is greater than or equal to 5000.

The grouping and aggregation step calculates total revenue, total quantity, average order value, and order count by region and category.

Finally, the script writes cleaned data, summary CSV files, and a short insight report to the `output` folder.

## Sample Terminal Output

```text
Task 3: Data Analysis with Pandas
Rows before cleaning: 15
Missing values before cleaning: 2
Rows after cleaning: 15
Total revenue: 64090.00

Revenue by region:
region  total_revenue  total_quantity  orders
  West        22000.0              25       3
 South        19190.0              30       4
  East        16750.0              36       4
 North         6150.0              44       4

Revenue by category:
   category  total_revenue  average_order_value  orders
Electronics        39800.0          6633.333333       6
      Books        13600.0          3400.000000       4
 Stationery        10690.0          2138.000000       5
```

## Insights

Electronics generated the highest revenue with `39800.00`, mainly because electronics products have higher unit prices.

The West region generated the highest regional revenue with `22000.00`.

The dataset needed cleaning because it contained missing quantities, missing prices, negative quantities, and invalid text inside a numeric column.

## Generated Files

- `output/cleaned_sales_data.csv`
- `output/high_value_orders.csv`
- `output/region_summary.csv`
- `output/category_summary.csv`
- `output/insight_summary.txt`

## Screenshots To Add

- Code editor showing `pandas_analysis.py`.
- Dataset preview showing `data/sales_data.csv`.
- Terminal after running `python pandas_analysis.py`.
- Output folder showing generated CSV and TXT files.
- Preview of `insight_summary.txt`.

