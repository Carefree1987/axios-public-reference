# Portfolio Profile (One Page)

## Positioning

I build risk-aware, production-minded systems with clear interfaces, operational safeguards, and testable behavior.

## Demonstrated Competencies

1. Architecture and modularity
- Evidence: `src/axios_reference/contracts.py`, `src/axios_reference/engine_stub.py`
- Outcome: isolated responsibilities and reviewable data flow.

2. Risk and controls
- Evidence: `src/axios_reference/risk_guard.py`
- Outcome: explicit gate behavior before action execution.

3. Software delivery hygiene
- Evidence: `.github/workflows/ci.yml`, `scripts/public_smoke.py`
- Outcome: automated quality checks on every push.

4. Security posture for public artifacts
- Evidence: `.gitignore`, `.env.example`, secret scan in `scripts/public_smoke.py`
- Outcome: reduced leakage risk in open repositories.

## Why This Is Redacted

The public repository intentionally excludes proprietary strategy and deployment details.
This preserves IP while still demonstrating engineering quality and senior-level decision making.

## Suggested Interview Flow

1. start with architecture contracts
2. show risk gate behavior in the walkthrough
3. explain CI and boundary controls
4. map repository choices to real production constraints
