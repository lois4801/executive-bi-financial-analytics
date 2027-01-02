-- Executive BI Gross Margin, EBITDA & Runway Engine — SQLite Schema & Synthetic KPI Seed (executive-bi-financial-analytics)
CREATE TABLE IF NOT EXISTS financial_kpi_periods (
    period_id INTEGER PRIMARY KEY AUTOINCREMENT,
    business_unit TEXT NOT NULL,
    gross_margin_pct REAL NOT NULL,
    trir_rate REAL NOT NULL,
    runway_months REAL NOT NULL,
    alert_flag INTEGER NOT NULL CHECK (alert_flag IN (0, 1)),
    period_label TEXT NOT NULL
);

INSERT INTO financial_kpi_periods (business_unit, gross_margin_pct, trir_rate, runway_months, alert_flag, period_label) VALUES
('north-ops', 71.5, 0.9, 18.0, 0, '2026-Q4'),
('atlantic-hub', 68.2, 1.2, 15.5, 0, '2026-Q4'),
('west-plant', 54.0, 2.8, 7.5, 1, '2026-Q4');
