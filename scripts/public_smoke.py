#!/usr/bin/env python3
from __future__ import annotations

from pathlib import Path
import py_compile
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
PATTERNS = [
    re.compile(r"ghp_[A-Za-z0-9]{20,}"),
    re.compile(r"gho_[A-Za-z0-9]{20,}"),
    re.compile(r"sk-[A-Za-z0-9]{20,}"),
    re.compile(r"BEGIN (RSA|OPENSSH|EC) PRIVATE KEY"),
]


def scan_secrets() -> None:
    for path in ROOT.rglob("*"):
        if not path.is_file():
            continue
        if any(part in {".git", "node_modules", "__pycache__"} for part in path.parts):
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        for i, line in enumerate(text.splitlines(), 1):
            for p in PATTERNS:
                if p.search(line):
                    raise RuntimeError(f"secret pattern: {path}:{i}")


def smoke() -> None:
    targets = [
        ROOT / "examples" / "paper_walkthrough.py",
        ROOT / "src" / "axios_reference" / "contracts.py",
        ROOT / "src" / "axios_reference" / "engine_stub.py",
        ROOT / "src" / "axios_reference" / "risk_guard.py",
    ]
    for t in targets:
        py_compile.compile(str(t), doraise=True)


def main() -> int:
    smoke()
    scan_secrets()
    print("public smoke: passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
