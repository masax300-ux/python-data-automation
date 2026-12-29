"""Generic CSV cleaner CLI.

Trims whitespace, normalises header names to snake_case, removes exact
duplicate rows and fully empty rows, and prints a short summary.

Usage:
    python clean_csv.py input.csv --output cleaned.csv
    python clean_csv.py input.csv --output cleaned.csv --report report.json
"""
from __future__ import annotations

import argparse
import csv
import json
import re
from pathlib import Path


def snake_case(name: str) -> str:
    name = re.sub(r"[^0-9a-zA-Z]+", "_", (name or "").strip()).strip("_").lower()
    return name or "column"


def clean_rows(rows: list[dict]) -> tuple[list[dict], dict]:
    if not rows:
        return [], {"input_rows": 0, "output_rows": 0,
                    "duplicates_removed": 0, "empty_rows_removed": 0}
    headers = []
    seen_headers: dict[str, int] = {}
    for raw in rows[0].keys():
        name = snake_case(raw or "")
        seen_headers[name] = seen_headers.get(name, 0) + 1
        headers.append(name if seen_headers[name] == 1
                       else f"{name}_{seen_headers[name]}")

    cleaned, seen = [], set()
    duplicates = empty = 0
    for row in rows:
        values = [(row.get(k) or "").strip() for k in row.keys()]
        if not any(values):
            empty += 1
            continue
        key = tuple(values)
        if key in seen:
            duplicates += 1
            continue
        seen.add(key)
        cleaned.append(dict(zip(headers, values)))

    report = {"input_rows": len(rows), "output_rows": len(cleaned),
              "duplicates_removed": duplicates, "empty_rows_removed": empty,
              "columns": headers}
    return cleaned, report


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input")
    parser.add_argument("--output", required=True)
    parser.add_argument("--report")
    args = parser.parse_args()

    with Path(args.input).open(newline="", encoding="utf-8-sig") as fh:
        rows = list(csv.DictReader(fh))
    cleaned, report = clean_rows(rows)

    if cleaned:
        with Path(args.output).open("w", newline="", encoding="utf-8") as fh:
            writer = csv.DictWriter(fh, fieldnames=list(cleaned[0]))
            writer.writeheader()
            writer.writerows(cleaned)
    else:
        Path(args.output).write_text("", encoding="utf-8")
    if args.report:
        Path(args.report).write_text(json.dumps(report, indent=2) + "\n",
                                      encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
