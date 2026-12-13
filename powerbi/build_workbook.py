"""Recreate the refresh workbook from the checked-in model snapshot (openpyxl)."""

import csv
from datetime import date
from pathlib import Path

from openpyxl import Workbook, load_workbook


ROOT = Path(__file__).resolve().parents[1]


def main():
    with (ROOT / "data" / "weekly_marketing.csv").open(encoding="utf-8", newline="") as source:
        reader = csv.DictReader(source)
        headers = ["Marketing_Channel" if key == "Channel" else key for key in reader.fieldnames]
        rows = []
        for record in reader:
            values = []
            for key in reader.fieldnames:
                value = record[key]
                if key == "Date":
                    value = date.fromisoformat(value)
                elif key in ("Spend", "Impressions", "Clicks", "Conversions", "Revenue"):
                    value = int(value)
                elif key in ("CTR", "CPC", "ROI"):
                    value = float(value)
                values.append(value)
            rows.append(values)
    book = Workbook()
    sheet = book.active
    sheet.title = "Sheet1"
    sheet.append(headers)
    for values in rows:
        sheet.append(values)
    sheet.freeze_panes = "B2"
    sheet.auto_filter.ref = sheet.dimensions
    path = ROOT / "powerbi" / "marketing_data_with_metrics.xlsx"
    book.save(path)
    saved = load_workbook(path, read_only=True, data_only=True)
    try:
        result = iter(saved["Sheet1"].values)
        if tuple(headers) != next(result):
            raise ValueError("Workbook headers changed on export")
        restored = [(row[0].date(), *row[1:]) for row in result]
        if restored != [tuple(values) for values in rows]:
            raise ValueError("Workbook cells changed on export")
    finally:
        saved.close()
    print(f"Verified {len(rows)} workbook rows in {path.name}")


if __name__ == "__main__":
    main()
