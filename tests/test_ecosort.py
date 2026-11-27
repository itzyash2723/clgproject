import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from validation import validate_date, normalize_category, validate_quantity
from analysis import calculate_summary, find_largest_category
from suggestions import generate_suggestions

class TestEcoSort(unittest.TestCase):
    def setUp(self):
        self.records = [
            {"date":"2026-11-25","category":"Wet","quantity":"4"},
            {"date":"2026-11-25","category":"Dry","quantity":"3"},
            {"date":"2026-11-25","category":"Recyclable","quantity":"4.5"},
            {"date":"2026-11-25","category":"Hazardous","quantity":"1"}]
    def test_date(self):
        self.assertTrue(validate_date("2026-11-25"))
        self.assertFalse(validate_date("25-11-2026"))
    def test_category(self):
        self.assertEqual(normalize_category("reCYclable"), "Recyclable")
        self.assertIsNone(normalize_category("unknown"))
    def test_quantity(self):
        self.assertEqual(validate_quantity("2.5"), 2.5)
        self.assertIsNone(validate_quantity("0"))
        self.assertIsNone(validate_quantity("text"))
    def test_analysis(self):
        result = calculate_summary(self.records)
        self.assertAlmostEqual(result["total_waste"], 12.5)
        self.assertAlmostEqual(result["recoverable_share"], 68.0)
        self.assertEqual(find_largest_category(result["category_totals"]), ("Recyclable", 4.5))
    def test_suggestions(self):
        self.assertTrue(generate_suggestions(calculate_summary(self.records)))

if __name__ == "__main__": unittest.main()
