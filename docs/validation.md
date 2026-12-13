# Audit and validation record

## README release audit

The audit used a clean Git export of project code and assets at `0167aba` and a new Windows Python 3.13 virtual environment. Generated workbooks, notebook outputs and charts were written to the disposable copy. The final README links were checked against the tracked repository tree.

| Area | Evidence and outcome |
| --- | --- |
| Installation and SQL | Before installing packages, ran `python analysis/run.py` and all seven regression tests successfully. Installed the full root requirements into the new environment. `pip check` reported no broken requirements. |
| Source, calculations and workbook | Ran the model auditor against the published workbook and again after executing the workbook builder. Both runs reconciled all 52 rows and all metrics for all 17 SQL result rows. A fresh PBIX extraction was byte-identical to the tracked CSV. The workbook builder verified all reconstructed cells. |
| Notebooks and chart | All three notebooks executed through the published runner. Every code cell's saved text output matched its fresh output. The five-row advertising preview's 30 stored rate values also matched independently recomputed rates to the source precision. Ran the chart script and verified the generated PNG decoded. |
| Dashboard | Compared all eight displayed headline cards, including rounding and the three mean-of-weekly-rate cards, with source calculations. All 16 region-by-product conversion cells matched the screenshot. Reviewed the six optional DAX definitions against the corresponding scorecard formulas. DAX evaluation, slicer interaction and live refresh in Desktop remain unverified because Power BI Desktop was unavailable. |
| Documentation | All local Markdown file, directory and image links resolved in the tracked tree. Both published PNGs decoded. The three external badge URLs returned SVG images and the linked owner profile returned HTTP 200. |
| Credentials and personal information | Scanned the tracked text, notebook contents and saved outputs, accessible PBIX and XLSX archive text, extracted Power Query and business rows. Also checked 40 historical file blobs for common key, password, private-key and email patterns. No credential match was found. A binary email-pattern match in a compressed PNG did not appear in its metadata or visible chart. The **PBIX query retains a local Windows user-profile path**. The distributed data columns contain aggregate business measures and campaign attributes. This is a scoped inspection, not a guarantee about every opaque binary field. |
| Repository hygiene | Confirmed generated outputs, virtual environments, notebook checkpoints, bytecode, private originals and local environment files are ignored. No already-tracked files matched the ignore rules. The largest tracked asset was the dashboard screenshot at 207,351 bytes, well below the 100 MiB regular Git file limit. [GitHub file-size documentation](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github) |
| Dataset permissions | Reviewed the supplied project, original notebook materials and model provenance. No upstream license or written redistribution grant could be authenticated for the dashboard table or either supplementary dataset. Record the publisher, dataset version and applicable permission for each before making any licensing claim. |

The full original supplementary datasets were unavailable. Their population-level results could not be rerun. The clean installation covered Windows and Python 3.13. The audit did not perform an interactive Desktop session or test a clean installation on macOS or Linux.

## Independent portfolio review

The version reviewed was commit `5e40400`. The business question is where to test the next unit of acquisition spend. Weekly data from the imported Power BI model feeds the SQLite scorecard, the Python budget notebook, and the marketing decision brief. The campaign and platform notebooks are separate demonstrations.

| Review area | Score | Evidence |
| --- | ---: | --- |
| Business framing and requirements | 1.5 / 2 | The brief identifies the decision owner, trade-offs, pilot design and margin guardrail. A stakeholder-approved conversion definition and decision threshold are missing. |
| Data and KPI integrity | 2 / 2 | Field definitions, grain, denominator choice and reconciliations support the stated descriptive findings. |
| Analysis and interpretation | 1.5 / 2 | The analysis distinguishes volume, cost efficiency and revenue return. Channel exposure varies by week, and the source lacks a comparison group for estimating incremental lift. |
| Engineering and reproducibility | 1.5 / 2 | The primary analysis runs offline with standard Python and CI. Only previews of the two supplementary source files are recoverable. |
| Decision communication | 1.5 / 2 | The README and channel figure are easy to scan. In the Power BI report, 20 visual containers share one page, the quarter chart orders by value and three average cards require explanation. |
| **Overall** | **8 / 10** | Strong evidence of KPI definition, reconciliation, trade-off analysis and decision communication. Stakeholder elicitation, implementation ownership and realized business impact remain unverified. |

### Independent technical checks

Rerun `python analysis/audit_model.py` after installing the PBIX extraction and Excel dependencies listed in the [data guide](data-and-powerbi.md). This check reads the PBIX directly, compares every cell with the CSV and workbook, and rebuilds every metric for all 17 scorecard rows in pandas independently of the SQL.

* **Data and statistics.** The fact table contains zero missing cells, duplicate rows or duplicated dates. A 1.5 × IQR screen flagged six weekly CTRs, six CPCs and three ROI values, with zero flags on the five additive measures. Flags can overlap. All flagged ratios reconcile to their components and were retained. Leaving one week out at a time gives Email a spend-per-conversion range of 81.45–96.26 and Search Engine 110.30–134.74. The gap survives this sensitivity check. These ranges describe the observed weeks and carry no confidence level.
* **SQL.** One fact table supplies five grouping levels through two CTEs. Each row appears once per dimension. The resulting 260 intermediate rows are small enough for in-memory grouping. The independent check covers all segment memberships, totals, denominators and rounding. The analytical questions require neither joins nor window functions.
* **Python.** The review found that a caller could overwrite the source with its own export, split a channel with trailing whitespace, or label an extra observation in the same week as a second week. The CLI now protects the input path, the PBIX extractor protects its source, and the loader normalizes dimension labels and enforces the Sunday grain. Regression tests exercise the scorecard entry point.
* **Excel and Power BI.** The refresh workbook has one sheet, 13 headers, 52 data rows, zero formulas and zero pivots. It serves as a typed import table. The PBIX exposes one business table, two generated date tables, and 12 calculated calendar columns. The model reader returned no relationships in its relationship listing. Report layout inspection identified date, channel and product slicers. The six supplied DAX expressions are optional measures for a report copy. Desktop slicer behavior and measure execution still require interactive verification.
* **Inventory.** The original two-byte dataset placeholder, superseded notebooks and README are retained privately in the ignored local archive. The virtual environment, bytecode, build outputs and clean-checkout copies are generated local files. The tracked PBIX, CSV and Excel files each serve a different consumer. The screenshot preserves the original report view, while the new comparison figure explains the budget decision.
* **Business limits.** Spend and attributed revenue support ROAS. Missing cost of goods and fulfillment costs prevent a profit calculation. Missing customer identifiers prevent customer acquisition and retention measurement. Quarterly revenue changes are observable, but one year provides no year-over-year growth comparison. The original impact projections cannot be substantiated from these data.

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
