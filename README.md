EcoSort - Beginner Friendly Python Project

Files:
- main.py: menu and program features
- validation.py: checks date, category and quantity
- storage.py: saves and reads CSV data and exports a text report
- analysis.py: calculates category totals and recoverable percentage
- suggestions.py: gives rule-based suggestions
- data/waste_records.csv: saved waste entries
- reports/: generated summary report
- tests/test_ecosort.py: automated tests

How to run:
1. Open this folder in VS Code.
2. Open the terminal in this folder (the folder containing main.py).
3. Run: python main.py

How to run tests:
python -m unittest discover -s tests -v

Menu options 1-5 pause until Enter is pressed. Option 6 exits.
This beginner version uses simple loops, if/else statements, dictionaries,
lists, functions, CSV file handling and basic exception handling.
