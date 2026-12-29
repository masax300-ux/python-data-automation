# Python Data Automation

Small, honest Python utilities for everyday data work — the kind of cleaning
and reporting tasks behind employee/attendance data administration and Excel
reporting, which I have done since December 2020.

## Contents
| File | What it does |
|---|---|
| `clean_csv.py` | CLI that trims whitespace, normalises headers to snake_case, removes duplicate and empty rows, and prints/writes a JSON summary |
| `tests/test_clean_csv.py` | unittest suite for the cleaner |

A larger end-to-end example (seeded synthetic attendance data, cleaning with a
quality report, charts, SQL KPIs) is in the `employee-attendance-analytics`
repository.

## Usage
```bash
python clean_csv.py input.csv --output cleaned.csv --report report.json
python -m unittest discover -s tests -v
```
Standard library only — no dependencies.

## Skills
Python 3 · argparse CLIs · csv/json handling · data cleaning ·
defensive input handling · unit testing.

## Author
Mohammed Adel Saeed Ali — IT graduate (2026); completed Python, SQL and
Power BI training. GitHub: https://github.com/masax300-ux
