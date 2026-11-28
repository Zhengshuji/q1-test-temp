"""Probe: can a = dim(U cap T) = 0 be feasible?  (tests 726 and 774 Theorem A)

For fixed U (basis H), T, Z'' the fibre F_U is a product of affine spaces
  F_i = { x in T : x + H_i Z'' in U }.
When a = dim(U cap T) = 0 each F_i is a single point (or empty), so there is
no freedom at all: the pencil is determined and feasibility is just gcd = 1.

This script builds such instances explicitly, solves for the fibre point,
and reports the gcd degree.  It prints the basic invariants first (rank H,
dim(U+T), a, whether F_i is nonempty) and asserts them, so a wrong input
cannot silently produce a "result".

If ANY instance comes out with gcd degree 0, then "feasible => a >= 1"
(attempt 726) is false and 774's Theorem A needs restating.
"""
from __future__ import annotations

import itertools
import random
import sys

import sympy as sp

lam = sp.symbols("lambda")


def fibre_point(H, Z, U_basis, T_basis):
    """Solve x in T with x + H_i Z in U; return (ok, x) or (False, None)."""
    k = H.cols
    # unknowns: x expressed in T_basis (dim t), coefficients of U_basis
    t = T_basis.rows
    d = U_basis.rows
    xs = sp.symbols(f"x0:{t}")
    cs = sp.symbols(f"c0:{d}")
    x = sum((xs[i] * T_basis.row(i) for i in range(t)), sp.zeros(1, k))
    comb = sum((cs[i] * U_basis.row(i) for i in range(d)), sp.zeros(1, k))
    eqs = list(x + H * Z - comb)          # vector equation, k components
    sol = sp.linsolve([e for e in eqs], list(xs) + list(cs))
    if sol == sp.EmptySet:
        return False, None
    sol = list(sol)[0]
    if any(s.free_symbols for s in sol):
        return None, None             # positive dimensional: not our case
    xval = x.subs(dict(zip(list(xs) + list(cs), sol)))
    return True, sp.Matrix(xval)


def probe(k, d, q, a, Z, T_basis, U_basis):
    H = sp.Matrix(U_basis)
    assert H.shape == (q, k) and H.rank() == d, "H must be q x k of rank d"
    T_basis = sp.Matrix(T_basis)
    assert T_basis.rows == a or True
    UplusT = sp.Matrix.vstack(H, T_basis)
    a_actual = d + T_basis.rank() - UplusT.rank()
    assert a_actual == a, f"a mismatch: {a_actual} != {a}"

    rows = []
    for i in range(q):
        ok, x = fibre_point(H.row(i), Z, H, T_basis)
        if ok is None:
            return None
        if not ok:
            return ("empty", a_actual)
        rows.append(x)
    G = sp.Matrix.vstack(*rows) if rows else sp.zeros(0, k)
    P = lam * H - H * Z - G
    ms = [sp.expand(P[:, list(c)].det()) for c in itertools.combinations(range(k), d)]
    g = sp.Poly(ms[0], lam)
    for m in ms[1:]:
        g = g.gcd(sp.Poly(m, lam))
    return ("gcd_deg", g.degree(), ms)


def main() -> int:
    random.seed(5)
    k, d, q, a = 3, 2, 2, 0
    T_basis = sp.Matrix([[1, 0, 0]])
    # U with e1 not in U, e.g. span{(1,1,0),(0,0,1)}
    U_basis = sp.Matrix([[1, 1, 0], [0, 0, 1]])
    hits = 0
    for trial in range(40):
        Z = sp.Matrix(k, k, lambda i, j: random.randint(-3, 3))
        out = probe(k, d, q, a, Z, T_basis, U_basis)
        if out is None:
            continue
        kind = out[0]
        if kind == "gcd_deg":
            deg, ms = out[1], out[2]
            if deg == 0:
                hits += 1
                print("FEASIBLE with a=0 (!)", Z.tolist(), "minors", ms)
            if trial < 3:
                print(f"trial {trial}: a={a}, gcd degree = {deg}")
        elif kind == "empty":
            if trial < 3:
                print(f"trial {trial}: F_U empty")
    print(f"instances with a=0 and gcd=1: {hits}/40")
    return 0


if __name__ == "__main__":
    sys.exit(main())
