"""
Task 1: Python File Handling & Automation

This script demonstrates reading and writing TXT/CSV files, automating file
operations, and handling common file errors with try-except blocks.
"""

from __future__ import annotations

import csv
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
WORKSPACE_DIR = BASE_DIR / "workspace"
INPUT_DIR = WORKSPACE_DIR / "input"
OUTPUT_DIR = WORKSPACE_DIR / "output"
PROCESSED_DIR = WORKSPACE_DIR / "processed"
ARCHIVE_DIR = WORKSPACE_DIR / "archive"


def create_folders() -> None:
    """Create all folders required by the automation workflow."""
    for folder in [INPUT_DIR, OUTPUT_DIR, PROCESSED_DIR, ARCHIVE_DIR]:
        folder.mkdir(parents=True, exist_ok=True)
    print("Created project folders.")


def create_sample_files() -> None:
    """Create sample TXT and CSV files so the script can run independently."""
    notes_file = INPUT_DIR / "daily_notes.txt"
    sales_file = INPUT_DIR / "sales_data.csv"
    report_file = INPUT_DIR / "monthly_report_draft.txt"
    temp_file = INPUT_DIR / "temp_file.tmp"

    notes_file.write_text(
        "  Python automation saves time.  \n"
        "\n"
        "  File handling is useful for reports.  \n"
        "  Exception handling makes scripts safer.  \n",
        encoding="utf-8",
    )

    with sales_file.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["category", "item", "quantity", "price"])
        writer.writerow(["Stationery", "Notebook", 12, 45])
        writer.writerow(["Stationery", "Pen", 30, 10])
        writer.writerow(["Electronics", "Mouse", 5, 450])
        writer.writerow(["Electronics", "Keyboard", 3, 900])
        writer.writerow(["Books", "Python Guide", 4, 550])

    report_file.write_text("Monthly report draft ready for review.", encoding="utf-8")
    temp_file.write_text("Temporary data that should be deleted.", encoding="utf-8")
    print("Created sample TXT, CSV, report, and temporary files.")


def clean_notes_file() -> None:
    """Read a TXT file, clean empty spaces, and write the result to a new file."""
    source = INPUT_DIR / "daily_notes.txt"
    destination = OUTPUT_DIR / "cleaned_notes.txt"

    try:
        lines = source.read_text(encoding="utf-8").splitlines()
        cleaned_lines = [line.strip() for line in lines if line.strip()]
        destination.write_text("\n".join(cleaned_lines), encoding="utf-8")
        print(f"Cleaned notes written to {destination.name}.")
    except FileNotFoundError:
        print(f"Error: {source.name} was not found.")
    except OSError as error:
        print(f"Error while processing notes file: {error}")


def summarize_sales_data() -> None:
    """Read a CSV file and write total sales amount grouped by category."""
    source = INPUT_DIR / "sales_data.csv"
    destination = OUTPUT_DIR / "category_summary.csv"
    category_totals: dict[str, float] = {}

    try:
        with source.open("r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for row in reader:
                category = row["category"]
                quantity = int(row["quantity"])
                price = float(row["price"])
                category_totals[category] = category_totals.get(category, 0) + quantity * price

        with destination.open("w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["category", "total_sales"])
            for category, total_sales in sorted(category_totals.items()):
                writer.writerow([category, f"{total_sales:.2f}"])

        print(f"Sales summary written to {destination.name}.")
    except FileNotFoundError:
        print(f"Error: {source.name} was not found.")
    except (KeyError, ValueError) as error:
        print(f"Error: invalid CSV data - {error}")
    except OSError as error:
        print(f"Error while processing CSV file: {error}")


def rename_report_file() -> Path | None:
    """Rename a draft report file and return the new file path."""
    old_path = INPUT_DIR / "monthly_report_draft.txt"
    new_path = PROCESSED_DIR / "final_monthly_report.txt"

    try:
        old_path.replace(new_path)
        print(f"Renamed {old_path.name} to {new_path.name}.")
        return new_path
    except FileNotFoundError:
        print(f"Error: {old_path.name} was not found.")
    except OSError as error:
        print(f"Error while renaming report file: {error}")

    return None


def move_to_archive(file_path: Path | None) -> None:
    """Move a processed file to the archive folder."""
    if file_path is None:
        print("Skipping archive step because no processed report was available.")
        return

    try:
        destination = ARCHIVE_DIR / file_path.name
        file_path.replace(destination)
        print(f"Moved {file_path.name} to archive.")
    except FileNotFoundError:
        print(f"Error: {file_path.name} was not found for archiving.")
    except OSError as error:
        print(f"Error while moving file to archive: {error}")


def delete_temporary_file() -> None:
    """Delete a temporary file that is no longer needed."""
    temp_file = INPUT_DIR / "temp_file.tmp"

    try:
        temp_file.unlink()
        print(f"Deleted temporary file: {temp_file.name}.")
    except FileNotFoundError:
        print(f"Error: {temp_file.name} was already deleted or missing.")
    except OSError as error:
        print(f"Error while deleting temporary file: {error}")


def main() -> None:
    """Run the complete file automation workflow."""
    print("Starting Task 1 file automation workflow...\n")
    create_folders()
    create_sample_files()
    clean_notes_file()
    summarize_sales_data()
    renamed_report = rename_report_file()
    move_to_archive(renamed_report)
    delete_temporary_file()
    print("\nTask 1 automation completed successfully.")


if __name__ == "__main__":
    main()
