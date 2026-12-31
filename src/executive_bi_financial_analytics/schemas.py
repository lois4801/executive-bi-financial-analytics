"""Typed contracts for synthetic executive financial analytics."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from datetime import date
from typing import Any

INCOME_BANDS = (
    ("Under 40k", 0, 40_000),
    ("40k-60k", 40_000, 60_000),
    ("60k-80k", 60_000, 80_000),
    ("80k-120k", 80_000, 120_000),
    ("120k and above", 120_000, float("inf")),
)

PROCESS_STAGES = (
    "application_received",
    "document_collection",
    "credit_review",
    "appraisal",
    "underwriting",
    "closing",
)


@dataclass(frozen=True)
class MortgageApplication:
    application_id: str
    cohort_quarter: str
    annual_income: float
    loan_amount: float
    property_value: float
    monthly_debt_payments: float
    minority_population_pct_nearby: float
    region: str

    def validate(self) -> None:
        if not self.application_id:
            raise ValueError("application_id is required")
        if self.annual_income <= 0:
            raise ValueError("annual_income must be positive")
        if self.property_value <= 0:
            raise ValueError("property_value must be positive")
        if self.loan_amount < 0 or self.monthly_debt_payments < 0:
            raise ValueError("loan and debt amounts cannot be negative")
        if not 0 <= self.minority_population_pct_nearby <= 100:
            raise ValueError("minority_population_pct_nearby must be 0-100")

    @property
    def ltv(self) -> float:
        """Loan-to-Value (LTV) ratio as a percentage."""
        return round(100.0 * self.loan_amount / self.property_value, 2)

    @property
    def dti(self) -> float:
        """Debt-to-Income (DTI) ratio as a percentage of gross monthly income."""
        return round(100.0 * self.monthly_debt_payments / (self.annual_income / 12.0), 2)


@dataclass(frozen=True)
class ProcessStageEvent:
    application_id: str
    stage: str
    entered_at: str
    exited_at: str | None
    status: str  # completed | waiting | blocked

    def validate(self) -> None:
        if self.stage not in PROCESS_STAGES:
            raise ValueError(f"unknown stage: {self.stage}")
        date.fromisoformat(self.entered_at[:10])
        if self.status not in {"completed", "waiting", "blocked"}:
            raise ValueError(f"unknown status: {self.status}")


@dataclass
class AnalyticsReport:
    run_id: str
    synthetic: bool
    application_count: int
    ltv_by_income_band: list[dict[str, Any]]
    dti_risk_buckets: list[dict[str, Any]]
    income_leads: list[dict[str, Any]]
    process_bottlenecks: list[dict[str, Any]]
    cohort_kpis: list[dict[str, Any]]
    semantic_exports: list[str]

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)
