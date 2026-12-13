# Marketing performance analytics

**Should a marketing team move spend from Search Engine to Email?** Across 52 weekly observations in 2023, Email had the lowest spend per recorded conversion (88.99). Yet Email and Search Engine returned nearly the same revenue per unit spent (3.87× and 3.89×). The case study uses that trade-off to identify what a budget owner should test before shifting spend.

![Channel comparison showing Direct Mail leading conversions, Email leading cost efficiency, and Social Media leading return on ad spend](reports/channel-performance.png)

## The budget decision

| Channel | Weeks observed | Spend | Conversions | Spend per conversion | Revenue / spend |
| --- | ---: | ---: | ---: | ---: | ---: |
| Direct Mail | 15 | 42,453 | 431 | 98.50 | 4.31× |
| Email | 15 | 35,328 | 397 | 88.99 | 3.87× |
| Search Engine | 13 | 38,317 | 320 | 119.74 | 3.89× |
| Social Media | 9 | 22,514 | 229 | 98.31 | 4.49× |
| **Portfolio** | **52** | **138,612** | **1,377** | **100.66** | **4.11×** |

Search Engine spent about 35% more per conversion than Email. Its cost per click was lower (4.96 versus 5.67), but a smaller share of clicks converted (4.14% versus 6.38%). Marketing Operations can use that gap to prioritize a review of the journey from click to conversion. The dataset records one channel each week, so product mix, audience and timing could explain some of the difference.

**Recommendation.** First verify that both channels count the same conversion event. If they can reach comparable audiences, test a limited shift toward Email against the current allocation at equal budgets. Measure conversions per eligible audience member and check whether contribution margin holds up. The records support a test candidate. They supply no measured lift or savings. [Decision brief, proposed owners and pilot criteria](docs/business-review.md)

## Scope and method

The objective is to identify which channel merits a conversion-efficiency test and whether the revenue evidence supports the same choice. The primary source is the complete weekly table recovered from the Power BI report. Python validates the grain and source rates. SQLite sums spend, revenue and funnel counts within each group before calculating ratios. An independent pandas check reconciles all 17 scorecard rows to the report model. Two five-row notebook previews illustrate separate analyses and contribute no evidence to the budget decision. [Data sources and KPI definitions](docs/data-and-powerbi.md)

## Explore the evidence

| Deliverable | What to look for |
| --- | --- |
| [Budget review notebook](notebooks/01_budget_review.ipynb) | Executed analysis of channel efficiency, product mix and weighted rates |
| [SQL scorecard](analysis/scorecard.sql) · [Results](reports/scorecard.csv) | Portfolio, channel, product, region and quarter comparisons |
| [Power BI report](powerbi/Marketing_Dashboard.pbix) · [Dashboard preview](powerbi/Marketing%20Dashboard.png) | Original interactive report with date, product and channel filters |
| [Data and KPI guide](docs/data-and-powerbi.md) | Field definitions, source lineage, filter scope and Power BI refresh instructions |
| [QA and audit record](docs/validation.md) | Reconciliations, corrected claims, automated checks and validation boundaries |
| [Campaign exploration](notebooks/02_campaign_exploration.ipynb) · [Ad platform comparison](notebooks/03_ad_platform_comparison.ipynb) | Separate five-row source previews recovered from the original notebooks |

## Reproduce the scorecard

Source snapshots live in `data/`, Python and SQL in `analysis/`, and published results in `reports/`. The `powerbi/` directory keeps the report, its refresh workbook and measures together. Decision and technical documentation live in `docs/`.

From the repository root, run these commands with Python 3.13. The main analysis uses the Python standard library and SQLite.

~~~sh
python analysis/run.py
python -m unittest discover -s tests -v
~~~

The first command validates the 52 source rows and writes **build/scorecard.csv**. The tests reconcile the results to the published scorecard. The source snapshot contains 569,620 revenue units, 138,612 spend units, 286,241 impressions, 26,699 clicks and 1,377 conversions. Its currency and attribution methodology are unspecified.

To execute the notebooks, install the optional requirements in a virtual environment and run the notebook script from the repository root.

~~~sh
python -m pip install -r notebooks/requirements.txt
python notebooks/run_all.py
~~~

For the full audit and chart toolset, install `requirements.txt` from the repository root. Then run `python analysis/audit_model.py` to compare the CSV, Excel workbook and published results with the Power BI model.

The original dashboard shows an average weekly CTR of 12%. Across the full portfolio, 26,699 clicks divided by 286,241 impressions gives **9.33%**. The distinction matters whenever high-volume weeks have different rates from low-volume weeks. [Calculation and refresh guide](docs/data-and-powerbi.md)
