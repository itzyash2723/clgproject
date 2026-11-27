# This file gives suggestions using simple if conditions.


def generate_suggestions(summary):
    totals = summary["category_totals"]
    suggestions = []

    if totals["Recyclable"] > 0:
        suggestions.append("Keep recyclable waste clean and separate from wet waste.")

    if totals["Wet"] > 0:
        suggestions.append("Separate wet waste and compost suitable food and garden waste.")

    if totals["Dry"] > totals["Wet"]:
        suggestions.append("Dry waste is higher. Sort paper, plastic, metal and glass before disposal.")

    if totals["Hazardous"] > 0:
        suggestions.append("Keep hazardous waste separate and use an authorized collection facility.")

    if summary["recoverable_share"] < 40:
        suggestions.append("Recoverable share is below 40%. Improve waste segregation.")
    elif summary["recoverable_share"] >= 70:
        suggestions.append("Good progress! Continue separating waste categories.")

    if len(suggestions) == 0:
        suggestions.append("Add more waste records to receive suggestions.")

    return suggestions
