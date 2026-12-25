import unittest
from validators import parse_amount, parse_date

class TestValidators(unittest.TestCase):
    def test_valid_amount(self):
        self.assertEqual(parse_amount("99.5"), 99.5)

    def test_zero_amount_rejected(self):
        with self.assertRaises(ValueError):
            parse_amount("0")

    def test_valid_date(self):
        self.assertEqual(str(parse_date("2026-12-25")), "2026-12-25")

if __name__ == "__main__":
    unittest.main()
