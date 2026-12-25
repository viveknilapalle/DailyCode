import unittest
from datetime import date
from models import Expense
from services import add_expense, find_expense, next_expense_id

class TestServices(unittest.TestCase):
    def setUp(self):
        self.items = [Expense(1, "Bus", 30, "Transport", date(2026, 12, 1), "Cash")]

    def test_next_id(self):
        self.assertEqual(next_expense_id(self.items), 2)

    def test_find_existing(self):
        self.assertEqual(find_expense(self.items, 1).title, "Bus")

    def test_add_duplicate_id_rejected(self):
        with self.assertRaises(ValueError):
            add_expense(self.items, self.items[0])

if __name__ == "__main__":
    unittest.main()
