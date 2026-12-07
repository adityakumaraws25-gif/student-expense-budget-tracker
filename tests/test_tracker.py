import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from tracker import Expense, SummaryReport

class ExpenseTests(unittest.TestCase):
    def test_valid_expense(self):
        item = Expense("Lunch", "food", 80, "2026-12-07")
        self.assertEqual(item.title, "Lunch")
        self.assertEqual(item.category, "Food")
        self.assertEqual(item.amount, 80)

    def test_reject_empty_title(self):
        with self.assertRaises(ValueError):
            Expense(" ", "Food", 80, "2026-12-07")

    def test_reject_nonpositive_amount(self):
        with self.assertRaises(ValueError):
            Expense("Lunch", "Food", 0, "2026-12-07")

    def test_reject_bad_date(self):
        with self.assertRaises(ValueError):
            Expense("Lunch", "Food", 80, "07-12-2026")

    def test_summary_report(self):
        items = [
            Expense("Lunch", "Food", 100, "2026-12-01"),
            Expense("Bus", "Travel", 40, "2026-12-02"),
            Expense("Tea", "Food", 20, "2026-12-03"),
        ]
        report = SummaryReport().generate(items)
        self.assertEqual(report["count"], 3)
        self.assertEqual(report["total"], 160)
        self.assertEqual(report["by_category"]["Food"], 120)

if __name__ == "__main__":
    unittest.main()
