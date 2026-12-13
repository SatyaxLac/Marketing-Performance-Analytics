"""Validate the weekly snapshot and export its SQL scorecard. Python standard library."""

import argparse
import csv
import sqlite3
from datetime import date
from decimal import Decimal, InvalidOperation
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "data" / "weekly_marketing.csv"
DIMENSIONS = ("Date", "Region", "Product", "Channel", "Quarter")
COUNTS = ("Spend", "Impressions", "Clicks", "Conversions", "Revenue")
RATES = ("CTR", "CPC", "ROI")
FIELDS = DIMENSIONS + COUNTS + RATES


def read_weekly(path):
    records = []
    seen_dates = set()
    with path.open(encoding="utf-8-sig", newline="") as source:
        reader = csv.DictReader(source)
        if sorted(reader.fieldnames or []) != sorted(FIELDS):
            raise ValueError(f"Expected these CSV columns: {', '.join(FIELDS)}")
        for line, row in enumerate(reader, 2):
            try:
                if None in row or any(not (row[key] or "").strip() for key in FIELDS):
                    raise ValueError("extra or missing field")
                day = date.fromisoformat(row["Date"])
                if day.weekday() != 6:
                    raise ValueError("expected a Sunday week label")
                if day in seen_dates or row["Quarter"] != f"Q{(day.month - 1) // 3 + 1}":
                    raise ValueError("duplicate date or incorrect quarter")
                counts = [int(row[key]) for key in COUNTS]
                spend, impressions, clicks, conversions, revenue = counts
                if min(counts) < 0 or not conversions <= clicks <= impressions:
                    raise ValueError("invalid spend, revenue, or funnel counts")
                measures = ((clicks, impressions, 4), (spend, clicks, 2),
                            (revenue - spend, spend, 2))
                rates = [Decimal(row[key]) for key in RATES]
                for key, stored, (num, den, precision) in zip(RATES, rates, measures):
                    tolerance = Decimal(5).scaleb(-precision - 1)
                    if not den or not stored.is_finite() or abs(stored - Decimal(num) / den) > tolerance:
                        raise ValueError(f"{key} cannot be reconciled to its components")
                seen_dates.add(day)
                labels = (day.isoformat(), *(row[key].strip() for key in DIMENSIONS[1:]))
                records.append(labels + tuple(counts)
                               + tuple(float(rate) for rate in rates))
            except (ValueError, InvalidOperation) as err:
                raise ValueError(f"{path.name}, row {line}: {err}") from err
    if not records:
        raise ValueError("The snapshot is empty")
    return records


def build_scorecard(path=INPUT):
    records = read_weekly(path)
    definitions = ([f"{key} TEXT" for key in DIMENSIONS] +
                   [f"{key} INTEGER" for key in COUNTS] + [f"{key} REAL" for key in RATES])
    db = sqlite3.connect(":memory:")
    try:
        db.execute(f"CREATE TABLE weekly ({', '.join(definitions)})")
        db.executemany(f"INSERT INTO weekly VALUES ({', '.join('?' for _ in FIELDS)})", records)
        db.executescript((ROOT / "analysis" / "scorecard.sql").read_text(encoding="utf-8"))
        result = db.execute("SELECT * FROM scorecard ORDER BY dimension, segment")
        return [col[0] for col in result.description], result.fetchall()
    finally:
        db.close()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=INPUT)
    parser.add_argument("--output", type=Path, default=ROOT / "build" / "scorecard.csv")
    args = parser.parse_args()
    if args.output.exists() and args.input.exists() and args.output.samefile(args.input):
        parser.error("choose an output file different from the source CSV")
    fields, rows = build_scorecard(args.input)
    args.output.parent.mkdir(exist_ok=True, parents=True)
    with args.output.open("w", encoding="utf-8", newline="") as output:
        writer = csv.writer(output, lineterminator="\n")
        writer.writerow(fields)
        writer.writerows(rows)
    print(f"Wrote {len(rows)} scorecard rows to {args.output}")


if __name__ == "__main__":
    main()
