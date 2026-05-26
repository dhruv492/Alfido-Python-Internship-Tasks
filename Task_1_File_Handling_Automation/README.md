# Task 1: Python File Handling & Automation

## Goal

Demonstrate Python file handling, simple automation, and exception handling.

## What This Script Does

The script performs the following operations:

1. Creates input, processed, archive, and output folders.
2. Creates sample TXT and CSV files.
3. Reads a TXT file and writes a cleaned version.
4. Reads a CSV file and writes a summary CSV.
5. Renames a report file.
6. Moves processed files to an archive folder.
7. Deletes a temporary file.
8. Uses `try-except` blocks to handle file errors safely.

## How To Run

From this task folder, run:

```bash
python file_automation.py
```

## Expected Output

The script prints each completed automation step in the terminal and creates files inside the `workspace` folder.

Important generated files:

- `workspace/output/cleaned_notes.txt`
- `workspace/output/category_summary.csv`
- `workspace/archive/final_monthly_report.txt`

The `workspace` folder is generated automatically when the script runs and is not committed to Git.

## Submission Notes

For the final internship document, include:

- Screenshot of the project folder.
- Screenshot of the terminal output after running the script.
- Screenshot of generated output files.
- Short explanation of the automation steps.
