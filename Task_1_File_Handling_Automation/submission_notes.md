# Task 1 Submission Notes

## Project Title

Python File Handling & Automation

## Objective

The objective of this task is to demonstrate Python file handling, automation logic, and exception handling by working with TXT and CSV files.

## Code Explanation

The program creates a small file-processing workspace with `input`, `output`, `processed`, and `archive` folders. It then creates sample TXT and CSV files so the script can run without any external setup.

The TXT automation reads `daily_notes.txt`, removes blank lines and extra spaces, and writes the cleaned content to `cleaned_notes.txt`.

The CSV automation reads `sales_data.csv`, calculates total sales by category, and writes the result to `category_summary.csv`.

The file operation automation renames `monthly_report_draft.txt` to `final_monthly_report.txt`, moves it to the archive folder, and deletes a temporary `.tmp` file.

The script uses `try-except` blocks around file operations so missing files, invalid CSV data, and operating system errors are handled safely.

## Sample Terminal Output

```text
Starting Task 1 file automation workflow...

Created project folders.
Created sample TXT, CSV, report, and temporary files.
Cleaned notes written to cleaned_notes.txt.
Sales summary written to category_summary.csv.
Renamed monthly_report_draft.txt to final_monthly_report.txt.
Moved final_monthly_report.txt to archive.
Deleted temporary file: temp_file.tmp.

Task 1 automation completed successfully.
```

## Generated Files

- `workspace/output/cleaned_notes.txt`
- `workspace/output/category_summary.csv`
- `workspace/archive/final_monthly_report.txt`

## Screenshots To Add

- Code editor showing `file_automation.py`.
- Terminal after running `python file_automation.py`.
- Output folder showing `cleaned_notes.txt` and `category_summary.csv`.
- Archive folder showing `final_monthly_report.txt`.

