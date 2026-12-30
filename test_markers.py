import csv
import runpy
import unittest
from pathlib import Path

root = Path(__file__).resolve().parent
audit = runpy.run_path(str(root / ".claude/skills/roblox-animation-check/check.py"))["audit"]
sample = (root / "example.csv").read_text(encoding="utf-8-sig")

class MarkerTests(unittest.TestCase):
    def check(self, data):
        return audit(csv.DictReader(data.splitlines()))

    def test_sample(self):
        self.assertEqual(self.check(sample), [])

    def test_invalid_inputs(self):
        for case, reason in [
            ("", "No attacks"),
            (sample.replace("0.23", "0.51"), "must precede"),
            (sample.replace("0.23", "nan"), "invalid seconds"),
            (sample.replace("Impact", "Hit"), "missing Impact"),
            (sample + "SlashA,Impact,0.26\n", "duplicate Impact"),
            (sample.replace("0.12", "-1"), "invalid seconds"),
        ]:
            with self.subTest(reason=reason, case=case):
                self.assertIn(reason, "\n".join(self.check(case)))

if __name__ == "__main__":
    unittest.main()
