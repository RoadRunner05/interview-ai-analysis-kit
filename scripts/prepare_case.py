#!/usr/bin/env python3
"""Create a compact Markdown inventory for all files in a case directory."""
from __future__ import annotations

import csv
import sys
from collections import Counter
from pathlib import Path

OUTPUT_NAME = "CASE_INVENTORY.md"


def csv_profile(path: Path) -> dict:
    with path.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        columns = reader.fieldnames or []
        rows = list(reader)
    row_tuples = [tuple((row.get(column) or "").strip() for column in columns) for row in rows]
    missing = {
        column: sum((row.get(column) or "").strip() == "" for row in rows)
        for column in columns
    }
    unique = {
        column: len({(row.get(column) or "").strip() for row in rows if (row.get(column) or "").strip() != ""})
        for column in columns
    }
    return {
        "rows": len(rows),
        "columns": columns,
        "duplicates": len(row_tuples) - len(set(row_tuples)),
        "missing": missing,
        "unique": unique,
    }


def build_inventory(case_dir: Path) -> str:
    files = sorted(
        path for path in case_dir.rglob("*")
        if path.is_file() and path.name != OUTPUT_NAME
    )
    lines = [
        "# Case Inventory",
        "",
        "> Generated locally. Confirm definitions and source meaning before analysis.",
        "",
        "## Files",
        "",
        "| File | Type | Bytes |",
        "|---|---|---:|",
    ]
    for path in files:
        lines.append(f"| {path.relative_to(case_dir)} | {path.suffix.lower() or 'none'} | {path.stat().st_size} |")

    csv_files = [path for path in files if path.suffix.lower() == ".csv"]
    for path in csv_files:
        profile = csv_profile(path)
        lines.extend([
            "",
            f"## CSV Profile — {path.relative_to(case_dir)}",
            "",
            "| Check | Result |",
            "|---|---:|",
            f"| Rows | {profile['rows']} |",
            f"| Columns | {len(profile['columns'])} |",
            f"| Duplicate full rows | {profile['duplicates']} |",
            "",
            "| Column | Missing | Unique non-missing |",
            "|---|---:|---:|",
        ])
        for column in profile["columns"]:
            lines.append(f"| {column} | {profile['missing'][column]} | {profile['unique'][column]} |")

    lines.extend([
        "",
        "## Immediate Questions",
        "",
        "- What decision is this case asking me to support?",
        "- Which files are primary evidence versus commentary?",
        "- What are the date cut-off, units, populations and methodology changes?",
        "- Which three calculations are essential?",
        "- What missing evidence could change the answer?",
        "",
    ])
    return "\n".join(lines)


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python3 scripts/prepare_case.py case", file=sys.stderr)
        return 2
    case_dir = Path(sys.argv[1])
    if not case_dir.is_dir():
        print(f"Case directory not found: {case_dir}", file=sys.stderr)
        return 2
    output = case_dir / OUTPUT_NAME
    output.write_text(build_inventory(case_dir), encoding="utf-8")
    print(output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
