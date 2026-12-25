import tempfile
import unittest
from pathlib import Path
from storage import load_expenses, save_expenses

class TestStorage(unittest.TestCase):
    def test_missing_file_returns_empty_list(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "expenses.json"
            self.assertEqual(load_expenses(path), [])

    def test_save_empty_list(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "expenses.json"
            save_expenses([], path)
            self.assertEqual(load_expenses(path), [])

if __name__ == "__main__":
    unittest.main()
