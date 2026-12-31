import pytest

from executive_bi_financial_analytics.schemas import MortgageApplication, ProcessStageEvent


def test_ltv_and_dti_properties():
    app = MortgageApplication("APP1", "2025-Q1", 60_000, 160_000, 200_000, 1_500, 20.0, "Atlantic")
    assert app.ltv == 80.0
    assert app.dti == 30.0


def test_validation_rejects_zero_property_value():
    with pytest.raises(ValueError):
        MortgageApplication("APP1", "2025-Q1", 60_000, 1, 0, 1, 20.0, "Atlantic").validate()


def test_validation_rejects_non_positive_income():
    with pytest.raises(ValueError):
        MortgageApplication("APP1", "2025-Q1", 0, 1, 100, 1, 20.0, "Atlantic").validate()


def test_process_stage_rejects_unknown_stage():
    with pytest.raises(ValueError):
        ProcessStageEvent("APP1", "unknown_stage", "2025-01-01", None, "waiting").validate()
