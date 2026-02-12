# AXIOS Public Reference (Redacted)

[![CI](https://github.com/Carefree1987/axios-public-reference/actions/workflows/ci.yml/badge.svg)](https://github.com/Carefree1987/axios-public-reference/actions/workflows/ci.yml)
![Status](https://img.shields.io/badge/status-public_reference-blue)
![Boundary](https://img.shields.io/badge/boundary-redacted-important)

A public, recruiter-focused reference project that demonstrates architecture, safety engineering, and delivery discipline without exposing proprietary trading IP.

## Executive Summary (60 seconds)

This repository demonstrates how I design and ship risk-first systems:

- clear architecture contracts (`signal -> decision -> risk gate`)
- deterministic behavior for reviewability and testing
- security hygiene in CI (secret-pattern scan + smoke checks)
- explicit public/private boundary management

This is intentionally not a production trading engine.

## What This Proves

1. System design maturity
- Typed contracts and modular boundaries in `src/axios_reference/contracts.py`.

2. Risk-first engineering
- Hard gating behavior in `src/axios_reference/risk_guard.py`.

3. Delivery quality
- Automated validation in `scripts/public_smoke.py` and `.github/workflows/ci.yml`.

## 5-Minute Reviewer Walkthrough

```bash
python scripts/public_smoke.py
python examples/paper_walkthrough.py
```

Expected output:
- `public smoke: passed`
- `signal=...`
- `decision=...`
- `risk_allowed=...`

## Public Boundary (Intentional Redaction)

Included:
- architecture patterns
- typed interfaces
- toy orchestration flow
- CI quality controls

Excluded:
- production strategy logic
- calibrated alpha/risk parameters
- exchange/live execution connectors
- private operational runbooks

## Interview Navigation

- Architecture: `docs/ARCHITECTURE.md`
- Portfolio profile: `docs/PORTFOLIO_PROFILE.md`
- Talk track: `docs/INTERVIEW_TALKTRACK.md`

## License

Educational/reference use. No production deployment, no financial advice.
