<div align="center">

<img src="assets/hero-banner.svg" alt="executive-bi-financial-analytics — Mahogany Espresso & Sovereign Gold" width="1000">

<br/>

[![CI](https://github.com/lois4801/executive-bi-financial-analytics/actions/workflows/ci.yml/badge.svg?style=flat-square)](https://github.com/lois4801/executive-bi-financial-analytics/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/python-3.10%2B-1A1210?style=flat-square&labelColor=D4AF37)
![Dependencies](https://img.shields.io/badge/dependencies-PyYAML-1E293B?style=flat-square)
![Tests](https://img.shields.io/badge/tests-22%20passing-10B981?style=flat-square)
![License](https://img.shields.io/badge/license-MIT-334155?style=flat-square)

<p><strong>Executive BI & Financial Analytics</strong> — Mortgage portfolio LTV/DTI risk segmentation, underwriting process bottleneck analytics, high-value lead scoring, and semantic-layer YAML exports.</p>

</div>

---

## 1. Architecture & Workflow Visuals

### Visual 1: Bi Financial Flow

<div align="center">
  <img src="assets/bi-financial-flow.gif" alt="executive-bi-financial-analytics — Bi Financial Flow" width="940">
</div>

**What this visual shows and why it matters:** Traces synthetic mortgage applications and underwriting events through LTV/DTI risk segmentation, bottleneck analysis, and governed semantic-layer exports.

---

## 2. Why This Matters

Financial leadership needs consistent LTV/DTI risk definitions, underwriting turnaround visibility, and governed semantic metrics across BI tools—not contradictory ad-hoc spreadsheets. This repository provides deterministic portfolio analytics, underwriting stage telemetry, and version-controlled semantic layer exports.

---

## 3. Module & Capability Matrix

| Module | Core Primitives | Guarantees & Failure Modes Handled |
| --- | --- | --- |
| `analytics.py` | income_band, ltv_segment, dti_bucket, ltv_by_income_band, dti_risk_buckets, income_leads | Portfolio segmentation, risk bucketing, and top-lead prioritization |
| `generator.py` | generate_mortgages, generate_process_events | Seed-reproducible synthetic mortgage applications and stage-transition logs |
| `semantic.py` | write_semantic_exports | Generates governed semantic-layer metric definitions for BI tools |
| `schemas.py / cli.py` | MortgageApplication, AnalyticsReport, executive-bi CLI | Validated domain records and runnable reporting CLI |

---

## 4. Quickstart & Runnable Walkthrough

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
pytest -q
executive-bi --help
```

---

## 5. Verification & Quality Summary

| Check | Status | Details |
| --- | --- | --- |
| Automated Test Suite | Passing (`22` tests) | Covers core paths, boundary conditions, failure/recovery, adversarial inputs, and CLI smoke tests |
| Visual Identity | Bespoke Luxury Theme | `Mahogany Espresso & Sovereign Gold` animated SVG hero (`assets/hero-banner.svg`) + animated workflow visual(s) |
| Runtime Footprint | `PyYAML` | Deterministic, local-first execution with reproducible seeds |
| Security & IP Hygiene | Verified (`0` leaks) | Zero secrets, zero private URLs, zero external credentials — see [`SECURITY.md`](SECURITY.md) |

---

## 6. Security & Scope Boundary

This repository is strictly a **standalone, synthetic open-source reference kit** designed for reproducible engineering verification, architecture evaluation, and CI testing. It contains **no production credentials, no private endpoints, and no proprietary application internals**. See [`SECURITY.md`](SECURITY.md) for responsible disclosure guidelines and [`LICENSE`](LICENSE) for MIT licensing terms.
---

## Multi-Language Proof Suite

This repository is part of a **37-repository polyglot open-source engineering suite** spanning 7 production languages and infrastructure stacks. Explore the full [AI Engineering Proof Hub](https://github.com/lois4801/ai-engineering-proof-hub) or jump directly to native flagship repositories:

| Language / Stack | Flagship Repository | Focus Area |
| :--- | :--- | :--- |
| **Python** | [ai-systems-engineering-capstone-kit](https://github.com/lois4801/ai-systems-engineering-capstone-kit) | Unified 6-role AI, ML, Gen AI, Agentic, SWE & FDE primitives |
| **TypeScript** | [ts-agentic-streaming-sdk-kit](https://github.com/lois4801/ts-agentic-streaming-sdk-kit) | SSE/NDJSON streaming, incremental PII redaction & HITL tool sandbox |
| **Go** | [go-ai-gateway-rate-limiter](https://github.com/lois4801/go-ai-gateway-rate-limiter) | Race-free sharded rate limiter, failover router & idempotency middleware |
| **Java 21** | [java-enterprise-ai-workflow-engine](https://github.com/lois4801/java-enterprise-ai-workflow-engine) | Immutable DAG Saga orchestrator, tenant RBAC & SHA-256 audit ledger |
| **C# / .NET 8** | [dotnet-ai-adapter-kit](https://github.com/lois4801/dotnet-ai-adapter-kit) | Enterprise .NET AI provider adapter, circuit breaker & escalation hooks |
| **SQL / dbt** | [sql-dbt-data-quality-kit](https://github.com/lois4801/sql-dbt-data-quality-kit) | ELT runner, data quality gates & dbt staging/mart schema tests |
| **Terraform HCL** | [multicloud-ai-terraform-iac](https://github.com/lois4801/multicloud-ai-terraform-iac) | Multi-cloud AI infrastructure, budget guardrails & policy-as-code |
