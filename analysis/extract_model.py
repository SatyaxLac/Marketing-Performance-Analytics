"""Export the imported Power BI fact table. Optional dependency: pbixray==0.15.5."""

import argparse
from pathlib import Path

from pbixray import PBIXRay


ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    source = ROOT / "powerbi" / "Marketing_Dashboard.pbix"
    if args.output.exists() and args.output.samefile(source):
        parser.error("choose an output file different from the source PBIX")
    model = PBIXRay(str(source))
    rows = model.get_table("Sheet1").sort_values("Date")
    args.output.parent.mkdir(exist_ok=True, parents=True)
    rows.to_csv(args.output, index=False, date_format="%Y-%m-%d", lineterminator="\n")


if __name__ == "__main__":
    main()
