import json
from pathlib import Path

import pytest
import yaml

from executive_bi_financial_analytics import (
    __version__,
    generate_mortgages,
    generate_process_events,
    income_band,
    ltv_by_income_band,
    write_semantic_exports,
)
from executive_bi_financial_analytics.analytics import dti_bucket, dti_risk_buckets, ltv_segment, process_bottlenecks, cohort_kpis
from executive_bi_financial_analytics.cli import build_report, main
from executive_bi_financial_analytics.schemas import MortgageApplication


def test_version():
    assert __version__ == "0.1.0"


def test_generator_deterministic_and_valid():
    a = generate_mortgages(seed=9)
    b = generate_mortgages(seed=9)
    assert a == b
    assert len(a) == 800
    for app in a[:20]:
        app.validate()


def test_ltv_and_dti_properties():
    app = MortgageApplication("APP1", "2025-Q1", 60_000, 160_000, 200_000, 1_500, 20.0, "Atlantic")
    assert app.ltv == 80.0
    assert app.dti == 30.0


def test_validation_rejects_zero_property_value():
    with pytest.raises(ValueError):
        MortgageApplication("APP1", "2025-Q1", 60_000, 1, 0, 1, 20.0, "Atlantic").validate()


def test_income_band_boundaries():
    assert income_band(39_999) == "Under 40k"
    assert income_band(40_000) == "40k-60k"
    assert income_band(120_000) == "120k and above"


def test_ltv_segments_and_dti_buckets():
    assert ltv_segment(59.9) == "Low LTV (<60%)"
    assert ltv_segment(96) == "Very High LTV (>95%)"
    assert dti_bucket(20) == "Low Risk (<28%)"
    assert dti_bucket(50) == "High Risk (>=43%)"


def test_ltv_by_income_band_covers_all_bands_and_counts():
    apps = generate_mortgages(seed=42)
    rows = ltv_by_income_band(apps)
    assert len(rows) == 5
    assert sum(r["applications"] for r in rows) == len(apps)
    populated = [r for r in rows if r["applications"] > 5]
    assert populated[0]["average_ltv_pct"] > populated[-1]["average_ltv_pct"]


def test_dti_buckets_share_sums_to_100():
    rows = dti_risk_buckets(generate_mortgages(seed=42))
    assert len(rows) == 4
    assert abs(sum(r["share_pct"] for r in rows) - 100) < 0.1


def test_process_bottleneck_identifies_one_stage():
    apps = generate_mortgages(seed=42)
    events = generate_process_events(apps, seed=42)
    rows = process_bottlenecks(events)
    assert len(rows) == 6
    assert sum(1 for r in rows if r["is_primary_bottleneck"]) == 1
    assert all(r["average_days"] >= 0 for r in rows)


def test_cohort_rollups():
    rows = cohort_kpis(generate_mortgages(seed=42))
    assert [r["cohort_quarter"] for r in rows] == sorted(r["cohort_quarter"] for r in rows)
    assert sum(r["applications"] for r in rows) == 800


def test_semantic_exports(tmp_path):
    written = write_semantic_exports(tmp_path)
    assert set(written) == {"looker_views.sql", "powerbi_model.json", "tableau_schema.yaml"}
    model = json.loads((tmp_path / "powerbi_model.json").read_text())
    assert model["synthetic"] is True
    assert any("Loan-to-Value (LTV)" in m["name"] for m in model["measures"])
    tableau = yaml.safe_load((tmp_path / "tableau_schema.yaml").read_text())
    assert tableau["synthetic"] is True
    assert "vw_looker_ltv_by_income_band" in (tmp_path / "looker_views.sql").read_text()


def test_cli_outputs(tmp_path, capsys):
    assert main(["--out", str(tmp_path), "--format", "json"]) == 0
    payload = json.loads((tmp_path / "executive_bi_report.json").read_text())
    assert payload["synthetic"] is True
    assert (tmp_path / "semantic" / "tableau_schema.yaml").exists()
    printed = json.loads(capsys.readouterr().out)
    assert printed["application_count"] == 800


def test_report_income_leads_ranked():
    report = build_report(seed=42)
    ranks = [r["rank"] for r in report.income_leads]
    assert ranks == list(range(1, len(ranks) + 1))
    counts = [r["applications"] for r in report.income_leads]
    assert counts == sorted(counts, reverse=True)
