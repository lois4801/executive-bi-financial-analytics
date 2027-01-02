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

## Multi-Language Implementations (TypeScript, Go, Java, C, C# / .NET 8 & SQLite SQL)

Alongside the primary Python package in `src/`, this repository includes native, zero-dependency domain implementations of **Executive BI Gross Margin, EBITDA & Runway Engine** under `implementations/` so engineering teams can adopt or benchmark the same core logic across polyglot stacks:

| Language / Runtime | Directory | Run / Verification Command |
| :--- | :--- | :--- |
| **TypeScript (Node 24)** | `implementations/typescript/` | `node --test implementations/typescript/index.test.ts` |
| **Go (1.21+)** | `implementations/go/` | `cd implementations/go && go test -v ./...` |
| **Java (21 LTS)** | `implementations/java/` | `cd implementations/java && javac CoreEngine.java CoreEngineTest.java && java CoreEngineTest` |
| **C (C11 / GCC)** | `implementations/c/` | `gcc -std=c11 -Wall -Wextra -Werror implementations/c/core.c implementations/c/test_core.c -lm -o /tmp/test_core && /tmp/test_core` |
| **C# / .NET 8 (xUnit)** | `implementations/csharp/` | `dotnet test implementations/csharp/CoreEngine.csproj` |
| **SQLite SQL** | `implementations/sql/` | `python3 -c "import sqlite3; c=sqlite3.connect(':memory:'); c.executescript(open('implementations/sql/schema.sql').read()); print('SQLite schema & seed OK')"` |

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
