"""Semantic Business Intelligence (BI) schema exports for Looker Studio, Power BI, and Tableau."""

from __future__ import annotations

import json
from pathlib import Path

LOOKER_SQL = """-- Google Looker Studio semantic views over the synthetic mortgage mart.
-- Load mart_mortgage_applications (one row per synthetic application) first.

CREATE VIEW vw_looker_ltv_by_income_band AS
SELECT
  income_band,
  COUNT(*) AS applications,
  ROUND(AVG(ltv_pct), 2) AS average_ltv_pct,
  ROUND(AVG(minority_population_pct_nearby), 2) AS average_minority_population_pct_nearby
FROM mart_mortgage_applications
GROUP BY income_band;

CREATE VIEW vw_looker_dti_risk_buckets AS
SELECT
  dti_risk_bucket,
  COUNT(*) AS applications,
  ROUND(AVG(ltv_pct), 2) AS average_ltv_pct
FROM mart_mortgage_applications
GROUP BY dti_risk_bucket;

CREATE VIEW vw_looker_cohort_kpis AS
SELECT
  cohort_quarter,
  COUNT(*) AS applications,
  ROUND(AVG(loan_amount), 2) AS average_loan_amount,
  ROUND(AVG(ltv_pct), 2) AS average_ltv_pct,
  ROUND(AVG(dti_pct), 2) AS average_dti_pct
FROM mart_mortgage_applications
GROUP BY cohort_quarter;
"""

POWERBI_MODEL = {
    "name": "Executive Mortgage BI Semantic Model",
    "synthetic": True,
    "tables": [
        {
            "name": "mart_mortgage_applications",
            "columns": [
                {"name": "application_id", "dataType": "string"},
                {"name": "cohort_quarter", "dataType": "string"},
                {"name": "income_band", "dataType": "string"},
                {"name": "annual_income", "dataType": "double"},
                {"name": "loan_amount", "dataType": "double"},
                {"name": "property_value", "dataType": "double"},
                {"name": "ltv_pct", "dataType": "double"},
                {"name": "dti_pct", "dataType": "double"},
                {"name": "dti_risk_bucket", "dataType": "string"},
                {"name": "minority_population_pct_nearby", "dataType": "double"},
                {"name": "region", "dataType": "string"},
            ],
        },
        {
            "name": "mart_process_stages",
            "columns": [
                {"name": "application_id", "dataType": "string"},
                {"name": "stage", "dataType": "string"},
                {"name": "duration_days", "dataType": "double"},
                {"name": "status", "dataType": "string"},
            ],
        },
    ],
    "relationships": [
        {
            "fromTable": "mart_process_stages",
            "fromColumn": "application_id",
            "toTable": "mart_mortgage_applications",
            "toColumn": "application_id",
            "cardinality": "many-to-one",
        }
    ],
    "measures": [
        {"name": "Average Loan-to-Value (LTV)", "expression": "AVERAGE(mart_mortgage_applications[ltv_pct])"},
        {"name": "Average Debt-to-Income (DTI)", "expression": "AVERAGE(mart_mortgage_applications[dti_pct])"},
        {"name": "Applications", "expression": "COUNTROWS(mart_mortgage_applications)"},
        {"name": "Average Stage Days", "expression": "AVERAGE(mart_process_stages[duration_days])"},
    ],
}

TABLEAU_YAML = """# Tableau semantic schema for the synthetic executive mortgage dataset.
datasource: synthetic_executive_mortgage_bi
synthetic: true
tables:
  - name: mart_mortgage_applications
    fields:
      - { name: application_id, role: dimension, type: string }
      - { name: cohort_quarter, role: dimension, type: string }
      - { name: income_band, role: dimension, type: string }
      - { name: region, role: dimension, type: string }
      - { name: dti_risk_bucket, role: dimension, type: string }
      - { name: annual_income, role: measure, type: float, aggregation: avg }
      - { name: loan_amount, role: measure, type: float, aggregation: sum }
      - { name: property_value, role: measure, type: float, aggregation: sum }
      - { name: ltv_pct, role: measure, type: float, aggregation: avg }
      - { name: dti_pct, role: measure, type: float, aggregation: avg }
      - { name: minority_population_pct_nearby, role: measure, type: float, aggregation: avg }
  - name: mart_process_stages
    fields:
      - { name: stage, role: dimension, type: string }
      - { name: status, role: dimension, type: string }
      - { name: duration_days, role: measure, type: float, aggregation: avg }
relationships:
  - from: mart_process_stages.application_id
    to: mart_mortgage_applications.application_id
    cardinality: many-to-one
calculated_fields:
  - name: Loan-to-Value (LTV) Segment
    formula: >-
      IF [ltv_pct] < 60 THEN 'Low LTV (<60%)'
      ELSEIF [ltv_pct] < 80 THEN 'Standard LTV (60-80%)'
      ELSEIF [ltv_pct] <= 95 THEN 'High LTV (80-95%)'
      ELSE 'Very High LTV (>95%)' END
"""


def write_semantic_exports(directory: Path) -> list[str]:
    directory.mkdir(parents=True, exist_ok=True)
    files = {
        "looker_views.sql": LOOKER_SQL,
        "powerbi_model.json": json.dumps(POWERBI_MODEL, indent=2) + "\n",
        "tableau_schema.yaml": TABLEAU_YAML,
    }
    written = []
    for name, content in files.items():
        path = directory / name
        path.write_text(content, encoding="utf-8")
        written.append(name)
    return written
