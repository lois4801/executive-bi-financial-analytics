"""Synthetic executive Business Intelligence (BI) and mortgage exploratory analytics kit."""

from .analytics import cohort_kpis, dti_risk_buckets, income_band, ltv_by_income_band, process_bottlenecks
from .generator import generate_mortgages, generate_process_events
from .semantic import write_semantic_exports

__version__ = "0.1.0"
__all__ = [
    "__version__",
    "cohort_kpis",
    "dti_risk_buckets",
    "generate_mortgages",
    "generate_process_events",
    "income_band",
    "ltv_by_income_band",
    "process_bottlenecks",
    "write_semantic_exports",
]
