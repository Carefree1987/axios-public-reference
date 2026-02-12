from __future__ import annotations

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from axios_reference import EngineStub, RiskGate, Signal


def main() -> int:
    signal = Signal(score=0.72)
    decision = EngineStub().decide(signal)
    risk = RiskGate(max_confidence=0.85).validate(decision)

    print(f"signal={signal.score}")
    print(f"decision={decision.side} confidence={decision.confidence:.2f}")
    print(f"risk_allowed={risk.allowed} reason={risk.reason}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
