#!/usr/bin/env python3
"""Create a compact Markdown inventory for all files in a case directory."""
from __future__ import annotations

import csv
import re
import sys
import zipfile
import xml.etree.ElementTree as ET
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


def column_number(cell_reference: str) -> int:
    match = re.match(r"([A-Z]+)", cell_reference.upper())
    if not match:
        return 0
    number = 0
    for character in match.group(1):
        number = number * 26 + ord(character) - ord("A") + 1
    return number


def xlsx_profile(path: Path) -> list[dict]:
    main_ns = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"
    rel_ns = "http://schemas.openxmlformats.org/package/2006/relationships"
    office_rel_ns = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
    with zipfile.ZipFile(path) as archive:
        workbook = ET.fromstring(archive.read("xl/workbook.xml"))
        relationships = ET.fromstring(archive.read("xl/_rels/workbook.xml.rels"))
        targets = {
            item.attrib["Id"]: item.attrib["Target"]
            for item in relationships.findall(f"{{{rel_ns}}}Relationship")
        }
        profiles = []
        for sheet in workbook.findall(f".//{{{main_ns}}}sheet"):
            relationship_id = sheet.attrib[f"{{{office_rel_ns}}}id"]
            target = targets[relationship_id].lstrip("/")
            sheet_path = target if target.startswith("xl/") else f"xl/{target}"
            root = ET.fromstring(archive.read(sheet_path))
            rows = root.findall(f".//{{{main_ns}}}row")
            cells = root.findall(f".//{{{main_ns}}}c")
            profiles.append({
                "name": sheet.attrib.get("name", "unnamed"),
                "state": sheet.attrib.get("state", "visible"),
                "rows": max((int(row.attrib.get("r", "0")) for row in rows), default=0),
                "columns": max((column_number(cell.attrib.get("r", "")) for cell in cells), default=0),
                "formulas": len(root.findall(f".//{{{main_ns}}}f")),
            })
    return profiles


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

    xlsx_files = [path for path in files if path.suffix.lower() == ".xlsx"]
    for path in xlsx_files:
        profiles = xlsx_profile(path)
        lines.extend([
            "",
            f"## XLSX Profile — {path.relative_to(case_dir)}",
            "",
            "> Do not assume what the workbook represents. Inspect sheet names, headers, units, keys and formulas before choosing the analysis.",
            "",
            "| Sheet | State | Used rows | Used columns | Formula cells |",
            "|---|---|---:|---:|---:|",
        ])
        for profile in profiles:
            lines.append(
                f"| {profile['name']} | {profile['state']} | {profile['rows']} | "
                f"{profile['columns']} | {profile['formulas']} |"
            )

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
