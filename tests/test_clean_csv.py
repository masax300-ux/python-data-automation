import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from clean_csv import clean_rows, snake_case  # noqa: E402


class TestCleanCsv(unittest.TestCase):
    def test_snake_case(self):
        self.assertEqual(snake_case(" Employee ID "), "employee_id")
        self.assertEqual(snake_case("Work-Date"), "work_date")
        self.assertEqual(snake_case(""), "column")

    def test_trims_and_renames(self):
        cleaned, _ = clean_rows([{"Employee ID": " EMP001 ", "Department": " IT "}])
        self.assertEqual(cleaned, [{"employee_id": "EMP001", "department": "IT"}])

    def test_duplicates_and_empty_removed(self):
        rows = [{"A": "1"}, {"A": "1"}, {"A": "  "}, {"A": "2"}]
        cleaned, report = clean_rows(rows)
        self.assertEqual(len(cleaned), 2)
        self.assertEqual(report["duplicates_removed"], 1)
        self.assertEqual(report["empty_rows_removed"], 1)

    def test_empty_input(self):
        cleaned, report = clean_rows([])
        self.assertEqual(cleaned, [])
        self.assertEqual(report["output_rows"], 0)


if __name__ == "__main__":
    unittest.main()
