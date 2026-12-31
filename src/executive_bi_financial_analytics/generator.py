"""Deterministic synthetic mortgage and process-stage data. No real lender or client records."""

from __future__ import annotations

import random
from datetime import date, timedelta

from .schemas import PROCESS_STAGES, MortgageApplication, ProcessStageEvent

REGIONS = ("Atlantic", "Central", "Mountain", "Pacific")


def generate_mortgages(seed: int = 42, rows: int = 800) -> list[MortgageApplication]:
    rng = random.Random(seed)
    apps: list[MortgageApplication] = []
    for i in range(1, rows + 1):
        income = round(rng.lognormvariate(11.05, 0.42), 2)
        income = min(max(income, 22_000), 320_000)
        value = round(income * rng.uniform(2.2, 5.5), 2)
        # Lower-income applicants tend to borrow a higher share of property value.
        base_ltv = 0.92 - min(income, 200_000) / 200_000 * 0.22 + rng.uniform(-0.08, 0.08)
        ltv = min(max(base_ltv, 0.45), 1.05)
        loan = round(value * ltv, 2)
        monthly_income = income / 12.0
        debt = round(monthly_income * rng.uniform(0.12, 0.55), 2)
        quarter = f"2025-Q{rng.randint(1, 4)}"
        apps.append(
            MortgageApplication(
                application_id=f"APP{i:05d}",
                cohort_quarter=quarter,
                annual_income=round(income, 2),
                loan_amount=loan,
                property_value=value,
                monthly_debt_payments=debt,
                minority_population_pct_nearby=round(rng.uniform(2, 68), 1),
                region=rng.choice(REGIONS),
            )
        )
    return apps


def generate_process_events(applications: list[MortgageApplication], seed: int = 42) -> list[ProcessStageEvent]:
    rng = random.Random(seed + 11)
    stage_days = {
        "application_received": (0.2, 1.0),
        "document_collection": (1.0, 6.0),
        "credit_review": (0.5, 3.0),
        "appraisal": (2.0, 9.0),
        "underwriting": (1.0, 7.0),
        "closing": (0.5, 3.0),
    }
    events: list[ProcessStageEvent] = []
    for app in applications:
        cursor = date(2025, 1, 1) + timedelta(days=rng.randint(0, 300))
        for stage in PROCESS_STAGES:
            lo, hi = stage_days[stage]
            duration = rng.uniform(lo, hi)
            roll = rng.random()
            status = "completed"
            exited: str | None = (cursor + timedelta(days=duration)).isoformat()
            if roll < 0.04:
                status = "blocked"
                exited = None
            elif roll < 0.09:
                status = "waiting"
                exited = None
            events.append(
                ProcessStageEvent(
                    application_id=app.application_id,
                    stage=stage,
                    entered_at=cursor.isoformat(),
                    exited_at=exited,
                    status=status,
                )
            )
            if exited is None:
                break
            cursor = date.fromisoformat(exited)
    return events
