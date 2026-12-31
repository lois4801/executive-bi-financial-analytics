"""Command-line interface for synthetic executive BI and mortgage analytics."""

from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

from .analytics import cohort_kpis, dti_risk_buckets, income_leads, ltv_by_income_band, process_bottlenecks
from .generator import generate_mortgages, generate_process_events
from .schemas import AnalyticsReport
from .semantic import write_semantic_exports


def build_report(seed: int = 42, semantic_dir: Path | None = None, run_id: str = "synthetic-executive-bi-001") -> AnalyticsReport:
    apps = generate_mortgages(seed=seed)
    for app in apps:
        app.validate()
    events = generate_process_events(apps, seed=seed)
    exports: list[str] = []
    if semantic_dir is not None:
        exports = write_semantic_exports(semantic_dir)
    return AnalyticsReport(
        run_id=run_id,
        synthetic=True,
        application_count=len(apps),
        ltv_by_income_band=ltv_by_income_band(apps),
        dti_risk_buckets=dti_risk_buckets(apps),
        income_leads=income_leads(apps),
        process_bottlenecks=process_bottlenecks(events),
        cohort_kpis=cohort_kpis(apps),
        semantic_exports=exports,
    )


def _write_csv(path: Path, rows: list[dict]) -> None:
    if not rows:
        return
    keys = list(rows[0].keys())
    with path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=keys)
        writer.writeheader()
        for row in rows:
            writer.writerow({k: json.dumps(v) if isinstance(v, (dict, list)) else v for k, v in row.items()})


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="executive-bi", description="Run synthetic executive Business Intelligence (BI) mortgage analytics.")
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--out", default=None, help="Optional folder for reports and semantic exports.")
    parser.add_argument("--format", choices=["json", "summary"], default="summary")
    args = parser.parse_args(argv)

    semantic_dir = Path(args.out) / "semantic" if args.out else None
    report = build_report(seed=args.seed, semantic_dir=semantic_dir)
    payload = report.to_dict()
    if args.out:
        out = Path(args.out)
        out.mkdir(parents=True, exist_ok=True)
        (out / "executive_bi_report.json").write_text(json.dumps(payload, indent=2), encoding="utf-8")
        _write_csv(out / "ltv_by_income_band.csv", payload["ltv_by_income_band"])
        _write_csv(out / "process_bottlenecks.csv", payload["process_bottlenecks"])

    if args.format == "json":
        json.dump(payload, sys.stdout, indent=2)
        sys.stdout.write("\n")
    else:
        print(f"Run {report.run_id} | synthetic applications: {report.application_count}")
        print("Loan-to-Value (LTV) by income band:")
        for row in report.ltv_by_income_band:
            print(f"  {row['income_band']:<16} n={row['applications']:<4} avg LTV={row['average_ltv_pct']}%")
        bottleneck = next(r for r in report.process_bottlenecks if r["is_primary_bottleneck"])
        print(f"Primary process bottleneck: {bottleneck['stage']} ({bottleneck['average_days']} avg days)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
