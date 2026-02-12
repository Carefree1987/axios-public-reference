from __future__ import annotations

from .contracts import Decision, Signal


class EngineStub:
    """Deterministic, non-proprietary decision stub."""

    def decide(self, signal: Signal) -> Decision:
        if signal.score >= 0.6:
            return Decision(side="long", confidence=min(signal.score, 0.95))
        return Decision(side="flat", confidence=max(0.0, signal.score))
