# Public Architecture

## Layers

1. Contracts layer (`contracts.py`)
- Shared typed structures for signal, decision, and risk result.

2. Decision stub layer (`engine_stub.py`)
- Deterministic signal-to-decision transformation.
- No external APIs, no market connectors.

3. Risk layer (`risk_guard.py`)
- Simple hard-stop checks to show risk-first gating behavior.

## Why this is safe to publish

- No proprietary alpha logic
- No private data feeds
- No execution adapters
- No credential handling beyond placeholders
