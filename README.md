# Marketing performance analytics

**Which channel deserves the next budget test?** Across 52 weekly observations in 2023, Direct Mail delivered the most conversions (431), Email had the lowest spend per conversion (88.99), and Social Media returned the most revenue per unit spent (4.49×). Each metric points to a different channel. For a team prioritizing acquisition efficiency, Email is the first candidate for a controlled test.

![Channel comparison showing Direct Mail leading conversions, Email leading cost efficiency, and Social Media leading return on ad spend](docs/channel-performance.png)

## The budget decision

| Channel | Weeks observed | Spend | Conversions | Spend per conversion | Revenue / spend |
| --- | ---: | ---: | ---: | ---: | ---: |
| Direct Mail | 15 | 42,453 | 431 | 98.50 | 4.31× |
| Email | 15 | 35,328 | 397 | 88.99 | 3.87× |
| Search Engine | 13 | 38,317 | 320 | 119.74 | 3.89× |
| Social Media | 9 | 22,514 | 229 | 98.31 | 4.49× |
| **Portfolio** | **52** | **138,612** | **1,377** | **100.66** | **4.11×** |

Search Engine spent about 35% more per conversion than Email. Its cost per click was lower (4.96 versus 5.67), but a smaller share of clicks converted (4.14% versus 6.38%). Marketing Operations can use that gap to prioritize a review of the journey from click to conversion. The dataset records one channel each week, so product mix, audience and timing could explain some of the difference.

For the next budget review, verify the conversion event and attribution window across channels. If Email and Search can reach comparable eligible audiences, test a capped reallocation against a holdout. Agree on cost per incremental conversion and a contribution-margin guardrail with Finance before launch. [Decision brief and evidence limits](docs/business-review.md)

## Explore the evidence

| Deliverable | What to look for |
| --- | --- |
| [Budget review notebook](notebooks/01_budget_review.ipynb) | Executed analysis of channel efficiency, product mix and weighted rates |
| [SQL scorecard](analysis/scorecard.sql) · [Results](analysis/scorecard.csv) | Portfolio, channel, product, region and quarter comparisons |
| [Power BI report](powerbi/Marketing_Dashboard.pbix) · [Dashboard preview](powerbi/Marketing%20Dashboard.png) | Original interactive report with date, product and channel filters |
| [Data and KPI guide](docs/data-and-powerbi.md) | Field definitions, source lineage, filter scope and Power BI refresh instructions |
| [QA and audit record](docs/validation.md) | Reconciliations, corrected claims, automated checks and validation boundaries |
| [Campaign exploration](notebooks/02_campaign_exploration.ipynb) · [Ad platform comparison](notebooks/03_ad_platform_comparison.ipynb) | Separate five-row source previews recovered from the original notebooks |

## Reproduce the scorecard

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

The original dashboard shows an average weekly CTR of 12%. Across the full portfolio, 26,699 clicks divided by 286,241 impressions gives **9.33%**. The distinction matters whenever high-volume weeks have different rates from low-volume weeks. [Calculation and refresh guide](docs/data-and-powerbi.md)
