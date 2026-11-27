# This file calculates waste totals and percentages.

CATEGORIES = ["Wet", "Dry", "Recyclable", "Hazardous"]


def calculate_summary(records):
    totals = {
        "Wet": 0.0,
        "Dry": 0.0,
        "Recyclable": 0.0,
        "Hazardous": 0.0
    }

    for record in records:
        category = record["category"]
        quantity = float(record["quantity"])

        if category in totals:
            totals[category] = totals[category] + quantity

    total_waste = 0
    for category in totals:
        total_waste = total_waste + totals[category]

    recoverable_amount = totals["Wet"] + totals["Recyclable"]

    if total_waste > 0:
        recoverable_share = (recoverable_amount / total_waste) * 100
    else:
        recoverable_share = 0

    summary = {
        "total_waste": total_waste,
        "category_totals": totals,
        "recoverable_amount": recoverable_amount,
        "recoverable_share": recoverable_share
    }

    return summary


def find_largest_category(category_totals):
    largest_name = "N/A"
    largest_amount = 0

    for category in category_totals:
        if category_totals[category] > largest_amount:
            largest_name = category
            largest_amount = category_totals[category]

    return largest_name, largest_amount


def print_summary(summary):
    print("\n--- Waste Analysis ---")
    print("Total Waste:", round(summary["total_waste"], 2), "kg")

    for category in summary["category_totals"]:
        amount = summary["category_totals"][category]
        print(category + ":", round(amount, 2), "kg")

    print("Recoverable Share:", round(summary["recoverable_share"], 1), "%")
