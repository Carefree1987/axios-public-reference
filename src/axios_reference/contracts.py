from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Signal:
    score: float


@dataclass(frozen=True)
class Decision:
    side: str
    confidence: float


@dataclass(frozen=True)
class RiskResult:
    allowed: bool
    reason: str
