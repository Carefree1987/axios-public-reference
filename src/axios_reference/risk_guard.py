from __future__ import annotations

from .contracts import Decision, RiskResult


class RiskGate:
    """Toy risk gate for public demonstration only."""

    def __init__(self, max_confidence: float = 0.85) -> None:
        self.max_confidence = max_confidence

    def validate(self, decision: Decision) -> RiskResult:
        if decision.confidence > self.max_confidence:
            return RiskResult(False, "blocked: confidence above public limit")
        if decision.side not in {"long", "flat"}:
            return RiskResult(False, "blocked: side not allowed in public demo")
        return RiskResult(True, "allowed")
