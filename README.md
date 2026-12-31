<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/hero-light.svg">
  <img src="assets/hero-light.svg" alt="executive-bi-financial-analytics — synthetic executive business intelligence and mortgage analytics" width="1000">
</picture>

<br/>

![Python](https://img.shields.io/badge/python-3.10%2B-4338CA?style=flat-square)
![Data](https://img.shields.io/badge/data-100%25%20synthetic-3730A3?style=flat-square)
![BI](https://img.shields.io/badge/BI-Tableau%20%7C%20Power%20BI%20%7C%20Looker%20Studio-1E1B4B?style=flat-square)
![License](https://img.shields.io/badge/license-MIT-334155?style=flat-square)

<p>Strictly synthetic executive <strong>Business Intelligence (BI)</strong> and mortgage exploratory analytics: <strong>Loan-to-Value (LTV)</strong> by income band, Debt-to-Income (DTI) risk buckets, process-mapping bottleneck metrics, cohort Key Performance Indicator (KPI) rollups, and semantic schema exports for Tableau, Power BI, and Google Looker Studio.</p>

</div>

<img src="assets/divider.svg" alt="" width="100%">

> [!IMPORTANT]
> Every mortgage application and process-stage event is generated synthetically. No lender, borrower, or client data is used.

## What Is This Repository For? (Plain-English Overview)

Executives often ask simple questions that require careful data preparation: Do lower-income applicants borrow a larger share of a home's value? Which applicants carry heavier debt relative to income? Where does the application process slow down?

**`executive-bi-financial-analytics`** answers those questions on synthetic mortgage history:

1. **LTV by income band:** average and median Loan-to-Value (LTV), the mix of LTV segments, and the average nearby minority population percentage for each annual income band.
2. **DTI risk buckets:** applications grouped into Low, Moderate, Elevated, and High Debt-to-Income (DTI) risk.
3. **Income leads:** income bands ranked by application volume.
4. **Process mapping:** average and median days in each stage from application received through closing, plus blocked and waiting counts, with the slowest stage flagged as the primary bottleneck.
5. **Cohort KPIs:** quarterly rollups of volume, average loan amount, average LTV, average DTI, and high-LTV share.
6. **Semantic BI schemas:** the same field definitions exported for Google Looker Studio (`semantic/looker_views.sql`), Power BI (`semantic/powerbi_model.json`), and Tableau (`semantic/tableau_schema.yaml`).

## Animated Flow

<div align="center">
  <img src="assets/bi-financial-flow.gif" alt="Executive mortgage analytics and semantic BI flow" width="850">
</div>

**Plain-English Explanation:** Step 01 creates synthetic mortgage applications with income, loan amount, property value, and monthly debt. Step 02 compares Loan-to-Value (LTV) across income bands, showing whether borrowing is higher relative to property value for some income groups. Step 03 groups applicants by Debt-to-Income (DTI) risk. Step 04 follows each application through its processing stages and identifies the stage that takes the longest or stalls most often. Step 05 publishes the same definitions to Tableau, Power BI, and Looker Studio so each dashboard tells the same story. The highlighted card shows the active step.

## Quick Start

```bash
pip install -r requirements.txt
pip install -e ".[dev]"
pytest -v --tb=short
python -m executive_bi_financial_analytics --out reports
```

## Repository Layout

| Path | Purpose |
|---|---|
| `src/executive_bi_financial_analytics/schemas.py` | Mortgage application, process stage, and report contracts |
| `src/executive_bi_financial_analytics/generator.py` | Deterministic synthetic mortgage and process data |
| `src/executive_bi_financial_analytics/analytics.py` | LTV, DTI, income leads, bottleneck, and cohort calculations |
| `src/executive_bi_financial_analytics/semantic.py` | Looker Studio, Power BI, and Tableau semantic exports |
| `src/executive_bi_financial_analytics/cli.py` | Command-line interface and report export |
| `semantic/` | Committed semantic schema files |
| `tests/` | Unit and integration tests |

## Design Decisions, Tradeoffs & Known Limitations

- **One definition, three BI tools:** income bands, LTV segments, and DTI buckets are calculated once in Python and described consistently in the semantic exports.
- **Standard library analytics:** calculations use the Python standard library so results are easy to audit. PyYAML is used only by the test suite to confirm the Tableau schema parses.
- **Bottleneck flag:** the primary bottleneck is the stage with the highest average completed duration. Stall rate is reported alongside it so a fast but frequently blocked stage is still visible.
- **Known scope boundary:** this is exploratory analytics, not a credit decision model, and it does not estimate approval outcomes.

## Scoped Pull Request History

| PR | Branch | Scope |
|---|---|---|
| #1 | `feat/core-schemas` | Mortgage, process-stage, and report contracts + unit tests |
| #2 | `feat/core-engine` | Synthetic generator, LTV/DTI/process/cohort analytics, semantic BI schemas |
| #3 | `feat/cli-and-reporting` | Command-line interface, JSON and CSV reports, integration tests |
| #4 | `docs/animated-readme-and-architecture` | Dark/Light animated SVG hero banners, studio-grade animated GIF, and this README |
