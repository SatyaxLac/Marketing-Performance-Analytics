import csv
import tempfile
import subprocess
import sys
import unittest
from datetime import date, timedelta
from pathlib import Path

from analysis.run import FIELDS, INPUT, ROOT, build_scorecard, read_weekly


class ScorecardTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with INPUT.open(newline="", encoding="utf-8") as source:
            cls.raw = list(csv.DictReader(source))
        fields, rows = build_scorecard()
        cls.summary = [dict(zip(fields, row)) for row in rows]
        cls.portfolio = next(row for row in cls.summary if row["dimension"] == "Portfolio")

    def test_weekly_grain_and_coverage(self):
        expected = [date(2023, 1, 1) + timedelta(weeks=i) for i in range(52)]
        self.assertEqual([date.fromisoformat(row["Date"]) for row in self.raw], expected)

    def test_independent_totals_and_ratios(self):
        totals = {"Spend": 138612, "Revenue": 569620, "Clicks": 26699,
                  "Impressions": 286241, "Conversions": 1377}
        for field, expected in totals.items():
            self.assertEqual(sum(int(row[field]) for row in self.raw), expected)
            self.assertEqual(self.portfolio[field.lower()], expected)
        for metric, expected in {"ctr_pct": 9.33, "cvr_pct": 5.16, "cpc": 5.19,
                                 "cost_per_conversion": 100.66, "roas": 4.11,
                                 "return_on_spend_pct": 310.95}.items():
            self.assertEqual(self.portfolio[metric], expected)

    def test_segment_reconciliation(self):
        for dimension in ("Channel", "Quarter", "Product", "Region"):
            rows = [row for row in self.summary if row["dimension"] == dimension]
            self.assertEqual(len(rows), 4)
            for field in ("weeks", "spend", "revenue", "clicks", "impressions", "conversions"):
                self.assertEqual(sum(row[field] for row in rows), self.portfolio[field])

    def test_published_scorecard(self):
        with (ROOT / "analysis" / "scorecard.csv").open(newline="", encoding="utf-8") as src:
            expected = list(csv.DictReader(src))
        self.assertEqual([{k: str(v) for k, v in r.items()} for r in self.summary], expected)

    def test_bad_source_rows_are_rejected(self):
        first = self.raw[0]
        cases = [([first, first], "duplicate date"), ([dict(first, Quarter="Q4")], "quarter"),
                 ([dict(first, CPC="0")], "CPC"), ([dict(first, ROI="NaN")], "ROI"),
                 ([dict(first, Conversions="99999")], "funnel"),
                 ([dict(first, Date="2023-01-02")], "Sunday"),
                 ([dict(first, Region="")], "missing field")]
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "sample.csv"
            for records, message in cases:
                with self.subTest(message=message):
                    with path.open("w", newline="", encoding="utf-8") as dest:
                        writer = csv.DictWriter(dest, FIELDS)
                        writer.writeheader()
                        writer.writerows(records)
                    with self.assertRaisesRegex(ValueError, message):
                        read_weekly(path)

    def test_protect_source_and_normalize_channel(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "weekly.csv"
            with path.open("w", newline="", encoding="utf-8") as dest:
                writer = csv.DictWriter(dest, FIELDS)
                writer.writeheader()
                writer.writerow(dict(self.raw[0], Channel=" Direct Mail "))
            original = path.read_bytes()
            self.assertEqual(read_weekly(path)[0][FIELDS.index("Channel")], "Direct Mail")
            result = subprocess.run([sys.executable, str(ROOT / "analysis/run.py"),
                                     "--input", str(path), "--output", str(path)],
                                    capture_output=True, text=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertIn("different from the source", result.stderr)
            self.assertEqual(path.read_bytes(), original)

    def test_zero_conversions_leave_cost_per_conversion_undefined(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "zero.csv"
            with path.open("w", newline="", encoding="utf-8") as output:
                writer = csv.DictWriter(output, FIELDS)
                writer.writeheader()
                writer.writerow(dict(self.raw[0], Conversions="0"))
            fields, rows = build_scorecard(path)
            self.assertTrue(all(row[fields.index("cost_per_conversion")] is None for row in rows))


if __name__ == "__main__":
    unittest.main()
