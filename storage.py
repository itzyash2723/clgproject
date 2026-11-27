# This file saves and reads waste records using a CSV file.

import csv
import os

DATA_FOLDER = "data"
REPORT_FOLDER = "reports"


def make_csv_file(file_name):
    if not os.path.exists(DATA_FOLDER):
        os.makedirs(DATA_FOLDER)

    # Create the CSV file and its headings if it is new.
    if not os.path.exists(file_name):
        with open(file_name, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["date", "category", "quantity"])


def load_records(file_name):
    make_csv_file(file_name)
    records = []

    with open(file_name, "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            try:
                quantity = float(row["quantity"])

                if quantity > 0 and row["date"] and row["category"]:
                    record = {
                        "date": row["date"],
                        "category": row["category"],
                        "quantity": quantity
                    }
                    records.append(record)
            except (ValueError, KeyError):
                print("Skipping an invalid row in the CSV file.")

    return records


def save_record(file_name, record):
    make_csv_file(file_name)

    with open(file_name, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            record["date"],
            record["category"],
            record["quantity"]
        ])


def export_summary(summary):
    if not os.path.exists(REPORT_FOLDER):
        os.makedirs(REPORT_FOLDER)

    file_name = REPORT_FOLDER + "/ecosort_summary.txt"

    with open(file_name, "w") as file:
        file.write("ECOSORT - HOUSEHOLD WASTE SUMMARY\n")
        file.write("======================================\n")
        file.write("Total waste: " + str(round(summary["total_waste"], 2)) + " kg\n")
        file.write("Recoverable share: " + str(round(summary["recoverable_share"], 1)) + "%\n")
        file.write("\nCategory-wise waste:\n")

        for category in summary["category_totals"]:
            amount = summary["category_totals"][category]
            file.write(category + ": " + str(round(amount, 2)) + " kg\n")

        file.write("\nFormula: (Wet + Recyclable) / Total waste * 100.\n")

    return file_name
