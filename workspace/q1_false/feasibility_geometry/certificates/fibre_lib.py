"""Reusable fibre helper (attempt 797's lesson): solve the FULL membership system.

Given H (q x k, rank d'), Z'' (k x k), T (t x k basis of the row space T), and
U = row H, the fibre of row i is

    F_i = { x in row T : x + H_i Z'' in row H }.

This is a linear system in (x-coordinates, U-coefficients); it must be solved
COMPLETELY (k equations, t + d' unknowns).  The previous quick scripts solved
only one scalar equation and got wrong fibres.

inner_deg() then computes the degree of gcd_{C(p)[lam]} of all d'-minors of
lam*H - H*Z'' - G'(p), which is 0 exactly when the fibre is feasible (773).

Calibration (run this file): 733 must give degree 0; 782's U must give 1.
"""
from __future__ import annotations

import itertools
import sys

import sympy as sp

lam = sp.symbols("lambda")


def fibre(H, Z, T):
    q, k = H.shape
    d = H.rank()
    t = T.rows
    ps = sp.symbols(f"p0:{q * (t + d)}")          # generous pool
    G = sp.zeros(q, k)
    xs = ps[: t * q]
    for i in range(q):
        xv = [xs[i * t + j] for j in range(t)]
        # use ALL q rows of H (its first d rows need not be independent, e.g. 733)
        cs = sp.symbols(f"c{i}_0:{q}")
        x = sum((xv[j] * T.row(j) for j in range(t)), sp.zeros(1, k))
        comb = sum((cs[l] * H.row(l) for l in range(q)), sp.zeros(1, k))
        eqs = list(sp.expand(x + H.row(i) * Z - comb))
        sol = sp.linsolve(eqs, list(xv) + list(cs))
        if sol == sp.EmptySet:
            return None, None
        sol = list(sol)[0]
        sub = dict(zip(list(xv) + list(cs), sol))
        G[i, :] = sp.Matrix([[sp.simplify(x.subs(sub)[0, j]) for j in range(k)]])
    return G, ps


def inner_deg(H, Z, G):
    q, k = H.shape
    d = H.rank()
    P = lam * H - H * Z - G
    ms = [sp.expand(P[list(rs), list(cs)].det())
          for rs in itertools.combinations(range(q), d)
          for cs in itertools.combinations(range(k), d)]
    nz = [m for m in ms if sp.expand(m) != 0]
    if not nz:
        return -1, None
    g = nz[0]
    for m in nz[1:]:
        g = sp.gcd(g, m)
    return (sp.degree(g, lam) if g != 0 else -2), g


def main() -> int:
    # ---- calibration 1: 733 (must be feasible, degree 0)
    H = sp.Matrix([[2, 2], [-1, -1], [2, 1]])
    Z = sp.Matrix([[1, 2], [1, 1]])
    T = sp.Matrix([[1, 0]])
    G, ps = fibre(H, Z, T)
    assert G is not None, "733: fibre should be nonempty"
    deg, g = inner_deg(H, Z, G)
    print("733:    fibre dim params =", len(ps), " gcd degree =", deg)
    assert deg == 0, f"733 must be feasible, got {deg}"

    # ---- calibration 2: 782's bad U (must be bad, gcd = lambda + 3)
    H2 = sp.Matrix([[1, 0, 0], [0, 1, 1], [0, 0, 0]])
    Z2 = sp.Matrix([[-2, -2, 0], [-2, 1, -2], [1, 0, -1]])
    T2 = sp.Matrix([[1, 0, 0], [0, 1, 0]])
    G2, ps2 = fibre(H2, Z2, T2)
    assert G2 is not None
    deg2, g2 = inner_deg(H2, Z2, G2)
    print("782-U:  gcd =", sp.factor(g2), " degree =", deg2)
    assert deg2 == 1 and sp.simplify(g2 - (lam + 3)) == 0, "782's U must give lambda+3"

    print("PASS: helper calibrated on 733 (feasible) and 782 (bad)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
