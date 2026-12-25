import unittest
from datetime import date
from models import Expense
from reports import calculate_total, category_totals

class TestReports(unittest.TestCase):
    def test_total(self):
        items = [
            Expense(1, "Bus", 30, "Transport", date(2026, 12, 1), "Cash"),
            Expense(2, "Lunch", 100, "Food", date(2026, 12, 1), "UPI"),
        ]
        self.assertEqual(calculate_total(items), 130)

    def test_empty_total(self):
        self.assertEqual(calculate_total([]), 0)

if __name__ == "__main__":
    unittest.main()
