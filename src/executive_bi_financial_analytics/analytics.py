"""Loan-to-Value (LTV), Debt-to-Income (DTI), process, and cohort analytics."""

from __future__ import annotations

from collections import defaultdict
from datetime import date
from statistics import median
from typing import Any

from .schemas import INCOME_BANDS, PROCESS_STAGES, MortgageApplication, ProcessStageEvent


def income_band(income: float) -> str:
    for name, lo, hi in INCOME_BANDS:
        if lo <= income < hi:
            return name
    return INCOME_BANDS[-1][0]


def ltv_segment(ltv: float) -> str:
    if ltv < 60:
        return "Low LTV (<60%)"
    if ltv < 80:
        return "Standard LTV (60-80%)"
    if ltv <= 95:
        return "High LTV (80-95%)"
    return "Very High LTV (>95%)"


def dti_bucket(dti: float) -> str:
    if dti < 28:
        return "Low Risk (<28%)"
    if dti < 36:
        return "Moderate Risk (28-36%)"
    if dti < 43:
        return "Elevated Risk (36-43%)"
    return "High Risk (>=43%)"


def _mean(values: list[float]) -> float:
    return round(sum(values) / len(values), 2) if values else 0.0


def ltv_by_income_band(apps: list[MortgageApplication]) -> list[dict[str, Any]]:
    grouped: dict[str, list[MortgageApplication]] = defaultdict(list)
    for app in apps:
        grouped[income_band(app.annual_income)].append(app)
    rows = []
    for name, _, _ in INCOME_BANDS:
        group = grouped.get(name, [])
        ltvs = [a.ltv for a in group]
        segments: dict[str, int] = defaultdict(int)
        for v in ltvs:
            segments[ltv_segment(v)] += 1
        rows.append(
            {
                "income_band": name,
                "applications": len(group),
                "average_ltv_pct": _mean(ltvs),
                "median_ltv_pct": round(median(ltvs), 2) if ltvs else 0.0,
                "average_minority_population_pct_nearby": _mean([a.minority_population_pct_nearby for a in group]),
                "ltv_segments": dict(sorted(segments.items())),
            }
        )
    return rows


def dti_risk_buckets(apps: list[MortgageApplication]) -> list[dict[str, Any]]:
    order = ["Low Risk (<28%)", "Moderate Risk (28-36%)", "Elevated Risk (36-43%)", "High Risk (>=43%)"]
    grouped: dict[str, list[MortgageApplication]] = defaultdict(list)
    for app in apps:
        grouped[dti_bucket(app.dti)].append(app)
    total = len(apps) or 1
    return [
        {
            "dti_risk_bucket": bucket,
            "applications": len(grouped.get(bucket, [])),
            "share_pct": round(100.0 * len(grouped.get(bucket, [])) / total, 2),
            "average_ltv_pct": _mean([a.ltv for a in grouped.get(bucket, [])]),
        }
        for bucket in order
    ]


def income_leads(apps: list[MortgageApplication], top_n: int = 5) -> list[dict[str, Any]]:
    """Income bands ranked by application volume — the 'annual income leads' view."""
    counts: dict[str, int] = defaultdict(int)
    for app in apps:
        counts[income_band(app.annual_income)] += 1
    ranked = sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))[:top_n]
    return [{"rank": i, "income_band": band, "applications": n} for i, (band, n) in enumerate(ranked, start=1)]


def process_bottlenecks(events: list[ProcessStageEvent]) -> list[dict[str, Any]]:
    by_stage: dict[str, list[ProcessStageEvent]] = defaultdict(list)
    for e in events:
        by_stage[e.stage].append(e)
    rows = []
    for stage in PROCESS_STAGES:
        group = by_stage.get(stage, [])
        durations = []
        for e in group:
            if e.exited_at:
                durations.append((date.fromisoformat(e.exited_at[:10]) - date.fromisoformat(e.entered_at[:10])).days)
        blocked = sum(1 for e in group if e.status == "blocked")
        waiting = sum(1 for e in group if e.status == "waiting")
        rows.append(
            {
                "stage": stage,
                "events": len(group),
                "average_days": _mean([float(d) for d in durations]),
                "median_days": float(median(durations)) if durations else 0.0,
                "blocked_count": blocked,
                "waiting_count": waiting,
                "stall_rate_pct": round(100.0 * (blocked + waiting) / len(group), 2) if group else 0.0,
            }
        )
    if rows:
        slowest = max(rows, key=lambda r: (r["average_days"], r["stall_rate_pct"]))
        for r in rows:
            r["is_primary_bottleneck"] = r["stage"] == slowest["stage"]
    return rows


def cohort_kpis(apps: list[MortgageApplication]) -> list[dict[str, Any]]:
    grouped: dict[str, list[MortgageApplication]] = defaultdict(list)
    for app in apps:
        grouped[app.cohort_quarter].append(app)
    rows = []
    for quarter in sorted(grouped):
        group = grouped[quarter]
        rows.append(
            {
                "cohort_quarter": quarter,
                "applications": len(group),
                "average_loan_amount": _mean([a.loan_amount for a in group]),
                "average_ltv_pct": _mean([a.ltv for a in group]),
                "average_dti_pct": _mean([a.dti for a in group]),
                "high_ltv_share_pct": round(100.0 * sum(1 for a in group if a.ltv >= 80) / len(group), 2),
            }
        )
    return rows
