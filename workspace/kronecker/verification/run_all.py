#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Run every exact-arithmetic verification program; exit nonzero on failure."""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
JOBS = [
    ("pipeline", [sys.executable, str(HERE / "verify_pinned_pipeline.py")]),
    ("invariants", [sys.executable, str(HERE / "verify_pinned_invariants.py")]),
    ("direct_dec", [sys.executable, str(HERE / "verify_pinned_direct_dec.py")]),
    ("original", [sys.executable, str(HERE / "verify_pinned_original.py")]),
    ("paper_ii_example", [sys.executable, str(HERE / "kronecker_paper_ii_example.py")]),
    ("general_solver_self_test", [sys.executable, str(HERE / "general_solver" / "q1_paper2_general.py"), "--self-test"]),
]


def main() -> int:
    failed = []
    for name, cmd in JOBS:
        print(f"\n=== {name} ===", flush=True)
        proc = subprocess.run(cmd, cwd=str(HERE))
        if proc.returncode != 0:
            failed.append(name)
    print("\n=== summary ===")
    if failed:
        print("FAIL:", ", ".join(failed))
        return 1
    print("PASS: all verification programs")
    return 0


if __name__ == "__main__":
    sys.exit(main())
