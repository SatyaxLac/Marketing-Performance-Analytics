"""Independently reconcile the published files to the imported Power BI data."""

from pathlib import Path

import pandas as pd
from pbixray import PBIXRay


ROOT = Path(__file__).resolve().parents[1]


def main():
    model = PBIXRay(str(ROOT / "powerbi/Marketing_Dashboard.pbix"))
    source = model.get_table("Sheet1").sort_values("Date").reset_index(drop=True)
    csv_rows = pd.read_csv(ROOT / "data/weekly_marketing.csv", parse_dates=["Date"])
    excel = pd.read_excel(ROOT / "powerbi/marketing_data_with_metrics.xlsx", sheet_name="Sheet1")
    for artifact in (csv_rows, excel.rename(columns={"Marketing_Channel": "Channel"})):
        pd.testing.assert_frame_equal(source, artifact, check_dtype=False, check_exact=True)

    expected = []
    for dimension in ("Channel", "Portfolio", "Product", "Quarter", "Region"):
        groups = [("All", source)] if dimension == "Portfolio" else source.groupby(dimension)
        for segment, group in groups:
            spend, revenue, impressions, clicks, conversions = group[
                ["Spend", "Revenue", "Impressions", "Clicks", "Conversions"]
            ].sum()
            expected.append((dimension, segment, len(group), spend, revenue, impressions,
                             clicks, conversions, 100 * clicks / impressions,
                             100 * conversions / clicks, spend / clicks, spend / conversions,
                             revenue / spend, 100 * (revenue - spend) / spend))
    columns = ("dimension segment weeks spend revenue impressions clicks conversions ctr_pct "
               "cvr_pct cpc cost_per_conversion roas return_on_spend_pct").split()
    calculated = pd.DataFrame(expected, columns=columns).round(2)
    published = pd.read_csv(ROOT / "analysis/scorecard.csv")
    pd.testing.assert_frame_equal(calculated, published, check_dtype=False, check_exact=True)
    print(f"Reconciled {len(source)} source rows and {len(expected)} scorecard rows.")

    for field in ("Spend", "Revenue", "Impressions", "Clicks", "Conversions", "CTR", "CPC", "ROI"):
        values = source[field]
        low, high = values.quantile([0.25, 0.75])
        margin = 1.5 * (high - low)
        print(f"{field}: {(~values.between(low - margin, high + margin)).sum()} IQR flags")
    for channel, group in source.groupby("Channel"):
        rates = (group.Spend.sum() - group.Spend) / (group.Conversions.sum() - group.Conversions)
        print(f"{channel}: leave-one-week-out spend per conversion {rates.min():.2f} to {rates.max():.2f}")


if __name__ == "__main__":
    main()
