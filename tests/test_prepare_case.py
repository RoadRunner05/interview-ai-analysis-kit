import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "prepare_case.py"


def write_minimal_xlsx(path: Path):
    workbook = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"
 xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">
 <sheets>
  <sheet name="Inputs" sheetId="1" r:id="rId1"/>
  <sheet name="Analysis" sheetId="2" state="hidden" r:id="rId2"/>
 </sheets>
</workbook>"""
    relationships = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
 <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet1.xml"/>
 <Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet2.xml"/>
</Relationships>"""
    sheet1 = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><sheetData>
 <row r="1"><c r="A1" t="inlineStr"><is><t>id</t></is></c><c r="B1" t="inlineStr"><is><t>score</t></is></c><c r="C1" t="inlineStr"><is><t>group</t></is></c></row>
 <row r="2"><c r="A2"><v>1</v></c><c r="B2"><v>10</v></c><c r="C2" t="inlineStr"><is><t>A</t></is></c></row>
 <row r="3"><c r="A3"><v>2</v></c><c r="B3"><v>20</v></c><c r="C3" t="inlineStr"><is><t>B</t></is></c></row>
</sheetData></worksheet>"""
    sheet2 = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"><sheetData>
 <row r="1"><c r="A1" t="inlineStr"><is><t>metric</t></is></c><c r="B1" t="inlineStr"><is><t>value</t></is></c></row>
 <row r="2"><c r="A2" t="inlineStr"><is><t>total</t></is></c><c r="B2"><f>SUM(Inputs!B2:B3)</f><v>30</v></c></row>
</sheetData></worksheet>"""
    with zipfile.ZipFile(path, "w") as archive:
        archive.writestr("xl/workbook.xml", workbook)
        archive.writestr("xl/_rels/workbook.xml.rels", relationships)
        archive.writestr("xl/worksheets/sheet1.xml", sheet1)
        archive.writestr("xl/worksheets/sheet2.xml", sheet2)


class PrepareCaseTests(unittest.TestCase):
    def test_creates_inventory_with_csv_quality_checks_and_other_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            case = Path(tmp)
            (case / "data.csv").write_text(
                "id,value,theme\n1,10,good\n2,,bad\n2,20,bad\n2,20,bad\n",
                encoding="utf-8",
            )
            (case / "notes.txt").write_text("management says demand improved", encoding="utf-8")

            result = subprocess.run(
                [sys.executable, str(SCRIPT), str(case)],
                text=True,
                capture_output=True,
            )

            self.assertEqual(result.returncode, 0, result.stderr)
            inventory = (case / "CASE_INVENTORY.md").read_text(encoding="utf-8")
            self.assertIn("data.csv", inventory)
            self.assertIn("notes.txt", inventory)
            self.assertIn("Rows | 4", inventory)
            self.assertIn("Columns | 3", inventory)
            self.assertIn("Duplicate full rows | 1", inventory)
            self.assertIn("value | 1", inventory)
            self.assertNotIn("CASE_INVENTORY.md |", inventory)

    def test_profiles_excel_sheets_without_assuming_their_business_domain(self):
        with tempfile.TemporaryDirectory() as tmp:
            case = Path(tmp)
            write_minimal_xlsx(case / "unknown_case.xlsx")

            result = subprocess.run(
                [sys.executable, str(SCRIPT), str(case)],
                text=True,
                capture_output=True,
            )

            self.assertEqual(result.returncode, 0, result.stderr)
            inventory = (case / "CASE_INVENTORY.md").read_text(encoding="utf-8")
            self.assertIn("XLSX Profile — unknown_case.xlsx", inventory)
            self.assertIn("| Inputs | visible | 3 | 3 | 0 |", inventory)
            self.assertIn("| Analysis | hidden | 2 | 2 | 1 |", inventory)
            self.assertIn("Do not assume what the workbook represents", inventory)

    def test_fails_cleanly_when_case_directory_does_not_exist(self):
        with tempfile.TemporaryDirectory() as tmp:
            missing = Path(tmp) / "missing"
            result = subprocess.run(
                [sys.executable, str(SCRIPT), str(missing)],
                text=True,
                capture_output=True,
            )

            self.assertEqual(result.returncode, 2)
            self.assertIn("Case directory not found", result.stderr)


if __name__ == "__main__":
    unittest.main()
