import unittest
from datetime import date
from models import Expense

class TestExpenseModel(unittest.TestCase):
    def test_valid_expense(self):
        item = Expense(1, "Lunch", 120.0, "Food", date(2026, 12, 25), "UPI")
        self.assertEqual(item.title, "Lunch")

    def test_negative_amount_rejected(self):
        with self.assertRaises(ValueError):
            Expense(1, "Lunch", -10.0, "Food", date(2026, 12, 25), "UPI")

if __name__ == "__main__":
    unittest.main()
