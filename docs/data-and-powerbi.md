# Data, metrics and Power BI

## Three inputs with different grains

| Asset | Grain and coverage | Provenance and use |
| --- | --- | --- |
| [Weekly marketing](../data/weekly_marketing.csv) | 52 dates, one row per week, 13 fields | Full export of imported table `Sheet1` in the provided PBIX, sorted by date. Primary source for every budget finding. |
| [Campaign preview](../data/examples/campaign_preview.csv) | First five displayed campaign IDs | The original campaign notebook reported a 200,000-row, 16-column input. The preview preserves the five displayed records. |
| [Advertising preview](../data/examples/ads_preview.csv) | Five displayed dates with both platforms in each row | The original advertising notebook reported a 5,500-row, 17-column input. Each platform has separate views, clicks, conversions and spend. |

The two notebook inputs have different identifier systems and no demonstrated join to the dashboard. Their original full files and upstream collection methods were unavailable at audit time. The optional notebooks accept replacement source files for local analysis.

## Weekly data dictionary

| Field | Meaning and unit |
| --- | --- |
| Date | ISO date of the observation. Dates are seven days apart. |
| Region, Product, Channel | Recorded geography, product label and marketing channel. There are four values in each dimension. |
| Quarter | Calendar quarter of the recorded date, Q1 through Q4. |
| Spend, Revenue | Recorded media spend and revenue, in unspecified currency units. |
| Impressions, Clicks, Conversions | Recorded event counts. Conversions can include repeated people. |
| CTR | Clicks / impressions as a fraction, rounded in the model to four decimal places. |
| CPC | Spend / clicks in currency units, rounded to two decimal places. |
| ROI | Source label for (revenue − spend) / spend, rounded to two decimal places. It excludes product costs, overhead and other expenses. |

The SQL scorecard sums additive values within each slice before division. Conversion rate is conversions / clicks. Cost per conversion is spend / conversions. ROAS is revenue / spend. Return on spend is (revenue − spend) / spend. Percentage columns use a 0–100 scale, and ROAS uses a multiple. Undefined scorecard ratios export as empty fields. In this snapshot each date occurs once, so the reported week count also equals the row count. Each dimension partitions the same data. Select one dimension before adding segment totals.

## Reconcile the original cards

With all channels, products and dates selected, the original report averages the weekly CTR, CPC and ROI columns. The SQL uses the underlying numerator and denominator for the selected population.

| KPI | Mean of weekly source values | Calculated across the full portfolio |
| --- | ---: | ---: |
| CTR | 12.16% (card displays 12%) | 9.33% |
| CPC | 7.13 | 5.19 |
| Return on spend | 4.33× | 3.11× (310.95%) |

The historical card captioned “Net Conversion” sums `Conversions`. The source contains no refund or reversal field. The archived quarter comparison visually orders quarters by value. Use Q1–Q4 in the [scorecard](../analysis/scorecard.csv) for a chronological review.

## Open and refresh

1. Download the [Power BI report](../powerbi/Marketing_Dashboard.pbix) and the [reconstructed Excel workbook](../powerbi/marketing_data_with_metrics.xlsx). Open the report in Power BI Desktop to explore the imported data.
2. To refresh, open **Data source settings**, select the existing Excel source, choose **Change Source**, and browse to the downloaded workbook. Apply the change and refresh. The workbook contains sheet `Sheet1`; its input column `Marketing_Channel` becomes `Channel` in the original Power Query steps.
3. Clear slicers, include the full date range and compare the cards and matrix against 569,620 revenue, 138,612 spend and 1,377 conversions. The dashboard rounds large totals for display.
4. To use portfolio-weighted ratios in a report copy, create each supplied [DAX measure](../powerbi/portfolio-measures.dax) separately, format percentage measures as percentages, and replace the corresponding average cards. Compare with the portfolio column above. The original PBIX contains implicit aggregations.

## Regenerate the source artifacts

The scorecard can be reproduced directly from the CSV with standard Python. To repeat extraction or rebuild the Excel file, run these optional commands from the repository root.

~~~sh
python -m pip install pbixray==0.15.5 openpyxl==3.1.5
python analysis/extract_model.py build/re-extracted.csv
python powerbi/build_workbook.py
~~~

The workbook builder verifies the re-opened sheet's headers and every date, dimension and numeric value. The Excel workbook reconstructs the report's input contract from imported values. Upstream workbook formatting, formulas and collection metadata were unavailable.

To regenerate the README figure, install `matplotlib==3.10.3` and run `python analysis/channel_figure.py`.
