import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "prepare_case.py"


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
