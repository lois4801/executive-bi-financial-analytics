from executive_bi_financial_analytics.analytics import (
    dti_bucket,
    dti_risk_buckets,
    income_band,
    income_leads,
    ltv_by_income_band,
    ltv_segment,
)
from executive_bi_financial_analytics.generator import generate_mortgages, generate_process_events
from executive_bi_financial_analytics.semantic import write_semantic_exports


def test_income_band_monotonic_buckets():
    assert income_band(45000) != income_band(250000)


def test_ltv_segment_boundaries():
    assert ltv_segment(50.0) != ltv_segment(90.0)


def test_dti_bucket_boundaries():
    assert dti_bucket(20.0) != dti_bucket(50.0)


def test_generate_mortgages_deterministic():
    m1 = generate_mortgages(seed=11, rows=25)
    m2 = generate_mortgages(seed=11, rows=25)
    assert len(m1) == 25 and m1 == m2


def test_generate_process_events_covers_applications():
    apps = generate_mortgages(seed=5, rows=15)
    events = generate_process_events(apps, seed=5)
    assert len(events) >= len(apps)


def test_ltv_by_income_band_and_dti_risk_buckets():
    apps = generate_mortgages(seed=9, rows=40)
    assert len(ltv_by_income_band(apps)) > 0
    assert len(dti_risk_buckets(apps)) > 0


def test_income_leads_respects_top_n():
    apps = generate_mortgages(seed=9, rows=30)
    leads = income_leads(apps, top_n=5)
    assert len(leads) <= 5


def test_write_semantic_exports_creates_files(tmp_path):
    write_semantic_exports(tmp_path)
    files = list(tmp_path.iterdir())
    assert len(files) >= 1
