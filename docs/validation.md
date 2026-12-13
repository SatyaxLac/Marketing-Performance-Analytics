# Audit and validation record

## Changes backed by evidence

| Finding in the supplied project | Resolution |
| --- | --- |
| The file named Dataset contained only a newline. Both notebooks depended on Colab paths. | Exported all 52 imported dashboard rows and rebuilt an Excel refresh source. Reworked the supplementary notebooks around their own recoverable previews and configurable file paths. |
| The overview described SQL Server ingestion and advanced DAX, without runnable SQL or explicit model measures. | Supplied a tested SQLite workflow. Inspected the PBIX Power Query, model and visual definitions. The original source is Excel, and the original report uses implicit aggregations. Optional DAX definitions are included separately. |
| The overview ranked Search Engine second for conversions. | Summing the weekly rows gives Direct Mail 431, Email 397, Search Engine 320 and Social Media 229. These sum to the dashboard matrix total of 1,377. |
| The original overview projected percentage improvements and asserted a strong engagement–ROI relationship. | Removed the projections and the correlation claim from the case findings. The weekly model has no engagement score, and the recoverable campaign preview is too small to establish population-level correlation. |
| The notebook named A/B Testing compared platforms descriptively. | Relabeled the analysis and recomputed rates from counts. The supplied fields provide no random assignment or control arm. Its saved full-input summary included click-to-view ratios above one, so the revised notebook flags such rows for definition review. |
| The dashboard used average weekly rates across an uneven mix of weeks. | Documented the average/weighted distinction, checked both calculations, and supplied DAX equivalents for the weighted SQL metrics. |

## Acceptance checks

| Check | Outcome |
| --- | --- |
| Source completeness | The 52 dates form an uninterrupted weekly sequence from 2023-01-01 to 2023-12-24. Required fields, unique dates, calendar quarters, nonnegative totals and funnel ordering pass. |
| Row-level rate reconciliation | Every imported CTR, CPC and ROI matches its numerator/denominator within half the last stored decimal place. Negative weekly returns are valid when revenue falls below spend. |
| Portfolio totals | Independent Python sums and SQL agree on 286,241 impressions, 26,699 clicks, 1,377 conversions, 138,612 spend and 569,620 revenue. |
| Segmented totals | Each of the four dimensions independently sums to the portfolio on all five additive metrics and observed weeks. The published CSV matches a fresh SQL run. |
| Failure paths | Tests exercise duplicate dates, incorrect quarters, invalid rates, missing dimensions, impossible funnel counts and zero conversions. Zero conversions yield undefined spend per conversion. |
| Source round trip | Two independent runs of the PBIX export yielded the same CSV SHA-256, `6a79165d7791d2d0f416ebf3567b9ae410931f9e4b30d856fba45466bbe8ab3e`. The Excel refresh file was reopened and compared cell by cell. |
| Notebook execution | The budget notebook executed on the full model export. Both supplementary notebooks executed on their included five-row inputs. |
| Power BI coverage | Inspected the saved report layout and semantic model, matched headline cards and the region/product matrix grand total to the source, and checked the Excel input schema. Desktop interaction, DAX execution and refresh were not exercised. |

Run the [automated tests](../tests/test_scorecard.py) with `python -m unittest discover -s tests -v`. GitHub Actions is configured to run the standard-library scorecard and tests on pushes and pull requests.
