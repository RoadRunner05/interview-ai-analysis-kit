#!/usr/bin/env python3
"""Profile a CSV using only Python's standard library.

Usage: python3 scripts/profile_csv.py path/to/file.csv
"""
from __future__ import annotations

import csv
import json
import math
import statistics
import sys
from collections import Counter
from pathlib import Path


def as_number(value: str):
    value = value.strip().replace(",", "")
    if value == "":
        return None
    try:
        number = float(value)
        return number if math.isfinite(number) else None
    except ValueError:
        return None


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python3 scripts/profile_csv.py path/to/file.csv", file=sys.stderr)
        return 2

    path = Path(sys.argv[1])
    if not path.is_file():
        print(f"File not found: {path}", file=sys.stderr)
        return 2

    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames:
            print("CSV has no header", file=sys.stderr)
            return 2
        rows = list(reader)

    report = {
        "file": str(path),
        "row_count": len(rows),
        "column_count": len(reader.fieldnames),
        "columns": {},
        "duplicate_full_rows": len(rows)
        - len({tuple(row.get(column, "") for column in reader.fieldnames) for row in rows}),
    }

    for column in reader.fieldnames:
        values = [(row.get(column) or "").strip() for row in rows]
        missing = sum(value == "" for value in values)
        nonmissing = [value for value in values if value != ""]
        numeric = [number for value in nonmissing if (number := as_number(value)) is not None]
        details = {
            "missing": missing,
            "unique_nonmissing": len(set(nonmissing)),
            "sample": nonmissing[:5],
            "top_values": Counter(nonmissing).most_common(5),
        }
        if numeric and len(numeric) == len(nonmissing):
            details["numeric"] = {
                "min": min(numeric),
                "max": max(numeric),
                "mean": statistics.fmean(numeric),
                "median": statistics.median(numeric),
            }
        report["columns"][column] = details

    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
