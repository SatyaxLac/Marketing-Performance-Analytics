# Marketing performance analytics

![Python 3.13](https://img.shields.io/badge/Python-3.13-3776AB) ![SQLite](https://img.shields.io/badge/SQL-SQLite-0F6674) ![Power BI dashboard](https://img.shields.io/badge/Power%20BI-Dashboard-EAC442)

## Executive summary

**Should a marketing team move spend from Search Engine to Email?** Across 52 weekly records in 2023, Email spent **88.99 per conversion** and Search Engine spent **119.74**. Yet their revenue per unit spent was nearly identical at **3.87×** and **3.89×**. Email merits a controlled budget test. A permanent shift would require evidence about incremental conversions and margin.

[Read the business decision brief](docs/business-review.md) · [Explore the executed analysis](notebooks/01_budget_review.ipynb) · [Download the Power BI report](powerbi/Marketing_Dashboard.pbix)

## Business problem and objectives

A budget owner can rank channels by conversion volume, cost efficiency, or revenue return. Each objective identifies a different leader. This case study establishes a comparable baseline, identifies where the funnel differs, and specifies the evidence needed before changing spend.

| Business question | Metric used to answer it |
| --- | --- |
| Which channel delivered the most activity? | Recorded conversions, total spend and weeks observed |
| Where did the cost of a conversion diverge? | Spend per click, conversions per click and spend per conversion |
| Would the cheapest conversions also deliver the best revenue return? | Revenue per recorded conversion and return on ad spend (ROAS) |

## Data and workflow

The primary source is the imported Excel table preserved inside the original Power BI report. The [weekly CSV](data/weekly_marketing.csv) contains 13 fields and 52 Sunday observations from January 1 through December 24, 2023. Each row records one channel, product and region, with spend, revenue, impressions, clicks and conversions. Monetary values use the source's unspecified currency units.

1. **Recover and validate.** Python exports the Power BI table and checks required fields, unique Sunday dates, quarters, numeric types, funnel ordering and rounded source rates. A rebuilt Excel workbook preserves the input schema for refresh.
2. **Calculate.** SQLite groups the rows by channel, product, region and quarter. Each rate uses summed numerators and denominators within its group, so a low-volume week does not receive the same weight as a high-volume week.
3. **Cross-check and interpret.** A separate pandas calculation reads the Power BI model and reconciles the CSV, workbook and all 17 published scorecard rows. The budget notebook investigates the channel and product mix, and Matplotlib renders the comparison below. [SQL](analysis/scorecard.sql) · [Scorecard](reports/scorecard.csv) · [Data dictionary and formulas](docs/data-and-powerbi.md)

The [campaign exploration](notebooks/02_campaign_exploration.ipynb) and [ad platform comparison](notebooks/03_ad_platform_comparison.ipynb) use five-row previews recovered from separate notebooks. Their full inputs were unavailable, and neither contributes to the budget findings.

## Portfolio KPIs

| Metric | Result | Interpretation |
| --- | ---: | --- |
| Recorded revenue / spend | 569,620 / 138,612 | **4.11× ROAS** before product costs and overhead |
| Clicks / impressions | 26,699 / 286,241 | **9.33%** portfolio click-through rate |
| Conversions / clicks | 1,377 / 26,699 | **5.16%** recorded click-to-conversion rate |
| Spend / conversions | 138,612 / 1,377 | **100.66** spend units per recorded conversion |

## Dashboard preview

![Original Power BI report showing the date and channel filters, revenue and spend cards, channel comparisons, and region-by-product conversion matrix](powerbi/Marketing%20Dashboard.png)

The date, product and channel slicers support drill-down. The original CTR card displays **12%** because it averages weekly rates. Dividing all clicks by all impressions gives **9.33%**, the figure used for portfolio decisions. The matrix shows the unrounded conversion total of **1,377**. [Refresh instructions and card reconciliation](docs/data-and-powerbi.md)

## Key findings and recommendations

![Channel comparison showing conversions, spend per conversion and revenue per spend unit for four marketing channels](reports/channel-performance.png)

| Finding | Proposed business action |
| --- | --- |
| Direct Mail led volume with 431 conversions over 15 observed weeks. Email recorded 397 over 15 weeks and had the lowest cost per conversion. | Use Direct Mail as the volume benchmark and Email as the efficiency benchmark. Agree on the objective before ranking channels. |
| Search Engine bought cheaper clicks than Email (4.96 versus 5.67), but fewer clicks converted (4.14% versus 6.38%). | Check event definitions, attribution windows, audience intent and landing pages before changing bids. |
| Search Engine recorded 466.12 revenue units per conversion against Email's 344.26. Social Media led on ROAS at 4.49× across nine weeks. | Ask Finance to reconcile product mix and margin. Treat Social Media's response to a larger budget as an open question. |

**Decision value.** The analysis identifies a candidate for testing and a reason to protect margin. If the two channels can reach comparable eligible audiences, test the current allocation against a limited shift toward Email at equal planned spend. Compare conversions and contribution margin per assigned audience member. The pilot, stakeholder roles and decision criteria are proposals. The dataset contains no measured lift, realized savings or profit impact. [Pilot design](docs/business-review.md)

## Repository structure

| Directory | Contents |
| --- | --- |
| [data](data/) | Weekly snapshot and two supplementary previews |
| [analysis](analysis/) | Python validation, Power BI extraction, SQLite query and chart generation |
| [notebooks](notebooks/) | Three executed analyses, runner and notebook dependencies |
| [powerbi](powerbi/) | Original dashboard, screenshot, reconstructed Excel source and optional DAX measures |
| [reports](reports/) | Published scorecard and channel chart |
| [docs](docs/) · [tests](tests/) | Decision brief, data guide, audit evidence and regression tests |

## Installation and execution

From the repository root, use Python 3.13. The scorecard and regression tests require only the standard library.

~~~sh
python analysis/run.py
python -m unittest discover -s tests -v
~~~

The first command validates the weekly CSV and writes the result to `build/scorecard.csv`. For the optional audit, notebooks and chart, create a virtual environment with `python -m venv .venv`. Use its Python executable for the following commands. On Windows, this is `.venv\Scripts\python.exe`; on macOS and Linux it is `.venv/bin/python`.

~~~sh
python -m pip install -r requirements.txt
python analysis/audit_model.py
python notebooks/run_all.py
python analysis/channel_figure.py
~~~

The notebook runner updates the saved notebook outputs. To recreate the CSV from the PBIX or rebuild the Excel refresh workbook, follow the [source artifact instructions](docs/data-and-powerbi.md). The [validation record](docs/validation.md) identifies what was executed and what requires Power BI Desktop.

## Limitations and future improvements

Only one channel appears each week. Differences in timing, product, region and audience can affect the comparisons. Conversion events do not identify unique customers, and the source provides no unit costs, refunds or attribution rules. A comparable channel-by-week extract and deduplicated events linked to order values and costs would make the proposed test more informative.

**Dataset permissions.** The supplied materials identify the immediate sources but contain no verified upstream license or redistribution permission. Confirm terms with the rights holder before reusing the datasets.

## Author

This portfolio is maintained by [SatyaxLac on GitHub](https://github.com/SatyaxLac).
