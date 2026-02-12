# Interview Talk Track

## 10-minute version

1. Context and objective (1 min)
- Goal: demonstrate engineering quality publicly without exposing proprietary IP.

2. Architecture walkthrough (3 min)
- Show contract-first structure in `src/axios_reference/contracts.py`.
- Explain deterministic decision stub in `src/axios_reference/engine_stub.py`.

3. Risk and safety (3 min)
- Walk through guard logic in `src/axios_reference/risk_guard.py`.
- Show how gating prevents unsafe actions.

4. Delivery discipline (2 min)
- Run `python scripts/public_smoke.py`.
- Show CI workflow and expected checks.

5. Boundary management (1 min)
- Explain what is intentionally excluded and why.

## Fast Q&A prompts

- Why redacted? -> IP protection + security hygiene.
- Why toy engine? -> deterministic reviewability and clear architecture proof.
- How scales to production? -> same boundary model, richer implementations behind private interfaces.
