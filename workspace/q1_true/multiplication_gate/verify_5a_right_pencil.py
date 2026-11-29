#!/usr/bin/env python3
"""Verify the (5a) gap for the right-pencil gates 598/601/613.

For H_A = H Z' (i.e. AN = NZ', W = 0) and H = L N, one has
  (5a)  <=>  H Z' (ker H) = 0,
because for v = N w: L v = 0 <=> H w = 0 and LA v = H_A w = H Z' w.
This script checks the rank form on explicit q1 data for each gate point
(the gate parameter values used in the attempts).  Failure means the
attempt's "feasible <=> gate" claim only verified (5b), not (5a).
"""
import sympy as sp

def ranks(A, C, L):
    CA = C * A
    LA = L * A
    r1 = sp.Matrix.vstack(LA, L, CA, C).rank()
    r2 = sp.Matrix.vstack(L, CA, C).rank()
    return r1, r2

def build_598():
    n = 5
    A = sp.zeros(n, n); A[1, 1] = 1; A[4, 3] = 1
    C = sp.zeros(1, n); C[0, 4] = 1
    H = sp.Matrix([[2, 6, 0], [1, 3, 0], [0, 0, 0]])  # r1=2, z=6, r2=3
    L = sp.Matrix.hstack(H, sp.zeros(3, 2))
    return A, C, L, "598 gate point (r1,r2,z)=(2,3,6)"

def build_601():
    n = 5
    J = sp.Matrix([[0, 1, 0], [0, 0, 1], [0, 0, 0]])
    A = sp.zeros(n, n)
    for i in range(3):
        for j in range(3):
            A[i, j] = J[i, j]
    A[4, 3] = 1
    C = sp.zeros(1, n); C[0, 4] = 1
    H = sp.Matrix([[1, 0, 0], [0, 0, 0], [0, 0, 0]])  # r1 = 0 (gate side)
    L = sp.Matrix.hstack(H, sp.zeros(3, 2))
    return A, C, L, "601 gate side r1=0"

def build_613():
    n = 5
    C3 = sp.Matrix([[0, 0, 1], [1, 0, 0], [0, 1, 0]])
    A = sp.zeros(n, n)
    for i in range(3):
        for j in range(3):
            A[i, j] = C3[i, j]
    A[4, 3] = 1
    C = sp.zeros(1, n); C[0, 4] = 1
    H = sp.Matrix([[2, 6, 0], [1, 3, 0], [0, 0, 1]])  # gate point
    L = sp.Matrix.hstack(H, sp.zeros(3, 2))
    return A, C, L, "613 gate point (r1,r2,z)=(2,3,6)"

if __name__ == "__main__":
    bad = 0
    for build in (build_598, build_601, build_613):
        A, C, L, name = build()
        r1, r2 = ranks(A, C, L)
        ok = (r1 == r2)
        print(f"{name}: rank[LA;L;CA;C]={r1}, rank[L;CA;C]={r2}, (5a)={'OK' if ok else 'FAIL'}")
        if not ok:
            bad += 1
    assert bad == 3, "expected all three gate points to violate (5a)"
    print("all three right-pencil gate points violate (5a)")
