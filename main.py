# EcoSort - Household Waste Management Analyzer
from storage import load_records, save_record, export_summary
from validation import get_valid_date, get_valid_category, get_valid_quantity
from analysis import calculate_summary, find_largest_category, print_summary
from suggestions import generate_suggestions

DATA_FILE = "data/waste_records.csv"


def add_waste():
    print("\n--- Add Waste Record ---")

    date = get_valid_date()
    category = get_valid_category()
    quantity = get_valid_quantity()

    record = {
        "date": date,
        "category": category,
        "quantity": quantity
    }

    save_record(DATA_FILE, record)
    print("Record saved successfully.")


def view_records():
    records = load_records(DATA_FILE)

    print("\n--- Saved Waste Records ---")

    if len(records) == 0:
        print("No records found.")
        return

    print("No.  Date         Category       Quantity (kg)")
    print("---------------------------------------------")

    number = 1
    for record in records:
        print(number, record["date"], record["category"], record["quantity"], "kg")
        number = number + 1

    print("Total records:", len(records))


def analyze_waste():
    records = load_records(DATA_FILE)

    if len(records) == 0:
        print("No records available for analysis.")
        return

    summary = calculate_summary(records)
    print_summary(summary)

    name, amount = find_largest_category(summary["category_totals"])
    print("Largest waste category:", name, "(", amount, "kg)")


def show_suggestions():
    records = load_records(DATA_FILE)

    if len(records) == 0:
        print("No records available. Add waste first.")
        return

    summary = calculate_summary(records)
    suggestions = generate_suggestions(summary)

    print("\n--- Eco Suggestions ---")
    number = 1
    for suggestion in suggestions:
        print(str(number) + ". " + suggestion)
        number = number + 1


def export_report():
    records = load_records(DATA_FILE)

    if len(records) == 0:
        print("No records available to export.")
        return

    summary = calculate_summary(records)
    file_name = export_summary(summary)
    print("Report exported to:", file_name)


def main():
    while True:
        print("\n===========================================")
        print("       EcoSort - Waste Management")
        print("===========================================")
        print("1. Add Waste")
        print("2. View Data")
        print("3. Analyze Waste")
        print("4. Suggestions")
        print("5. Export Summary Report")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ")

        if choice == "1":
            add_waste()
        elif choice == "2":
            view_records()
        elif choice == "3":
            analyze_waste()
        elif choice == "4":
            show_suggestions()
        elif choice == "5":
            export_report()
        elif choice == "6":
            print("Thank you for using EcoSort. Goodbye!")
            break
        else:
            print("Invalid choice. Enter a number from 1 to 6.")

        input("\nPress Enter to return to the main menu...")


main()
