-- Google Looker Studio semantic views over the synthetic mortgage mart.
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
