#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Kronecker line: exact verification + repository hygiene gates.

Usage:
    python workspace/kronecker/check.py [--lean]

--lean additionally runs lean/build.sh (requires WSL / the MyProof tree).
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
AUDITS = [
    "audit_layout.py",
    "audit_retractions.py",
    "audit_lean_coverage.py",
    "audit_proof_map.py",
]


def run(cmd: list[str], cwd: Path) -> int:
    print(f"\n=== {' '.join(str(c) for c in cmd)} ===", flush=True)
    return subprocess.run(cmd, cwd=str(cwd)).returncode


def main(argv: list[str]) -> int:
    failed = []
    if run([sys.executable, str(HERE / "verification" / "run_all.py")], HERE) != 0:
        failed.append("verification")
    for name in AUDITS:
        if run([sys.executable, str(ROOT / "tools" / "hygiene" / name)], ROOT) != 0:
            failed.append(name)
    if "--lean" in argv:
        if run(["bash", str(HERE / "lean" / "build.sh")], HERE) != 0:
            failed.append("lean")
    print("\n=== check summary ===")
    if failed:
        print("FAIL:", ", ".join(failed))
        return 1
    print("PASS: verification + hygiene gates" + (" + lean" if "--lean" in argv else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
