# This file checks the values entered by the user.

from datetime import datetime

CATEGORIES = ["Wet", "Dry", "Recyclable", "Hazardous"]


def validate_date(date_text):
    try:
        datetime.strptime(date_text, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def get_valid_date():
    while True:
        date_text = input("Enter date (YYYY-MM-DD): ")

        if validate_date(date_text):
            return date_text

        print("Invalid date. Example: 2026-11-25")



def normalize_category(value):
    entered_category = value.strip().lower()

    for category in CATEGORIES:
        if entered_category == category.lower():
            return category

    return None


def get_valid_category():
    print("Categories:", CATEGORIES)

    while True:
        category = normalize_category(input("Enter category: "))

        if category is not None:
            return category

        print("Invalid category. Choose Wet, Dry, Recyclable or Hazardous.")



def validate_quantity(quantity_text):
    try:
        quantity = float(quantity_text)
        if quantity > 0:
            return quantity
        return None
    except ValueError:
        return None


def get_valid_quantity():
    while True:
        quantity_text = input("Enter quantity in kg: ")

        quantity = validate_quantity(quantity_text)

        if quantity is not None:
            return quantity

        print("Please enter a number greater than zero, such as 2 or 2.5.")
