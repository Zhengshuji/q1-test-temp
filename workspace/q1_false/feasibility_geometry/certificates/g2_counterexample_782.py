"""Certificate: an observer-level counterexample to G2 (attempt 782).

k=3, q=3, d'=2, T = span{e1,e2}, Z'' as below, U = {y : y3 = y2} = span{e1, e2+e3}.
a = dim(U cap T) = 1, U+T = C^3 (compatibility automatic), q = 3 > d' = 2.
The fibre is positive dimensional (one parameter per row), yet every 2x2 minor
of the pencil carries the theta-independent factor (lambda + 3): by 773 the
fibre is infeasible.  Checks: invariants, fibre membership, minors, gcd.
"""
from __future__ import annotations

import itertools
import sys

import sympy as sp

lam = sp.symbols("lambda")
K, Q, D = 3, 3, 2
Z = sp.Matrix([[-2, -2, 0], [-2, 1, -2], [1, 0, -1]])
T = sp.Matrix([[1, 0, 0], [0, 1, 0]])
H = sp.Matrix([[1, 0, 0], [0, 1, 1], [0, 0, 0]])   # U = {y3 = y2}


def u_member(y):
    """U = span{e1, e2+e3} = {y : y3 = y2}."""
    return sp.simplify(y[0, 2] - y[0, 1]) == 0


def main() -> int:
    assert H.rank() == D
    assert sp.Matrix.vstack(H, T).rank() == 3            # U + T = C^3
    a = D + T.rank() - sp.Matrix.vstack(H, T).rank()
    assert a == 1, f"a = {a}"

    ps = sp.symbols("p0:3")
    G = sp.zeros(Q, K)
    for i in range(Q):
        y = H.row(i) * Z
        # x = (p, q, 0) in T; want x + y in U  <=>  (x+y)_3 = (x+y)_2
        qv = sp.simplify(y[0, 2] - y[0, 1])              # from y3 = q + y2  (x3 = 0)
        G[i, :] = sp.Matrix([[ps[i], qv, 0]])
        x = G.row(i)
        assert u_member(x + y), f"row {i}: x + H_i Z not in U"
        assert sp.simplify(x[0, 2]) == 0                 # x in T

    P = lam * H - H * Z - G
    ms = [sp.expand(P[list(rs), list(cs)].det())
          for rs in itertools.combinations(range(Q), D)
          for cs in itertools.combinations(range(K), D)]
    nz = [sp.factor(m) for m in ms if sp.expand(m) != 0]
    print("nonzero 2x2 minors:")
    for m in nz:
        print("   ", m)
    g = ms[0]
    for m in ms[1:]:
        g = sp.gcd(g, m)
    print("gcd =", sp.factor(g))
    assert sp.degree(g, lam) == 1 and sp.factor(g) == lam + 3, "expected gcd = lambda + 3"
    assert not sp.expand(g).free_symbols.difference({lam}), "gcd must not depend on p"
    print("PASS: every fibre point is bad  =>  G2 refuted at the observer level")
    return 0


if __name__ == "__main__":
    sys.exit(main())
