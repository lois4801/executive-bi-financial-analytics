-- Executive BI & Compliance KPI Queries (executive-bi-financial-analytics)
SELECT business_unit, gross_margin_pct, trir_rate, runway_months
FROM financial_kpi_periods
ORDER BY gross_margin_pct DESC;

SELECT alert_flag, COUNT(*) AS units, ROUND(AVG(trir_rate), 2) AS avg_trir
FROM financial_kpi_periods
GROUP BY alert_flag;

SELECT ROUND(AVG(gross_margin_pct), 2) AS portfolio_margin_pct, ROUND(MIN(runway_months), 1) AS min_runway_months
FROM financial_kpi_periods;
