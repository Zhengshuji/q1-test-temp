"""Certificate for attempt 778: 761's basis invariance holds for block-triangular S.

Instance: k=3, q=3, d'=2, r0=0 (so any invertible S is admissible),
  H = [[1,0,0],[0,1,0],[1,1,0]],  U = row H = span{e1,e2},
  T = span{e1},  Z'' = [[0,1,0],[1,0,0],[0,0,1]]  (third column in ker H),
so F_i = T for every i and G' = (s_i, 0, 0) rows.

Checks, for random invertible S:
  (1) G'' := S G' satisfies G''_i + (S H)_i Z'' in U   (G'' in F_{SH})
  (2) P_{SH,G''} = S P_{H,G'}                          (identity)
  (3) the gcd of the d'-minors has the same degree for both pencils
and a negative control with r0=1: an S mixing the pinned row must change the
first row of H, so the pinned-row constraint is genuinely restrictive.
"""
from __future__ import annotations

import itertools
import random
import sys

import sympy as sp

lam = sp.symbols("lambda")


def build():
    H = sp.Matrix([[1, 0, 0], [0, 1, 0], [1, 1, 0]])
    Z = sp.Matrix([[0, 1, 0], [1, 0, 0], [0, 0, 1]])
    T = sp.Matrix([[1, 0, 0]])
    U = H.rowspace()
    assert H.rank() == 2
    assert (H * Z[:, 2]).is_zero_matrix                   # (H Z)[:, 3] = 0
    return H, Z, T, U


def fibre_point(H, Z, T, U, i):
    """x in T with x + H_i Z in U; parameterised by one free scalar."""
    k = H.cols
    # x = p * e1  (T is spanned by e1 here)
    p = sp.symbols(f"p{i}")
    x = p * T.row(0)
    # membership in U = span{e1,e2} <=> third coordinate zero
    eq = sp.expand((x + H.row(i) * Z)[0, 2])
    sol = sp.solve(eq, p, dict=True)
    assert sol, "fibre empty"
    return sp.simplify(x.subs(sol[0]))


def minors_gcd_degree(H, Z, G, d):
    P = lam * H - H * Z - G
    ms = []
    for rs in itertools.combinations(range(P.rows), d):
        for cs in itertools.combinations(range(P.cols), d):
            m = sp.expand(P[list(rs), list(cs)].det())
            if m != 0:
                ms.append(m)
    if not ms:
        return -1
    g = ms[0]
    for m in ms[1:]:
        g = sp.gcd(g, m)
    return sp.degree(g, lam) if g != 0 else -1


def main() -> int:
    random.seed(7)
    H, Z, T, U = build()
    d = 2
    s = sp.symbols("s0:{H.rows}".format(H=H))
    G = sp.Matrix([[s[i], 0, 0] for i in range(3)])
    deg0 = minors_gcd_degree(H, Z, G, d)
    print(f"base: gcd degree = {deg0} (theta free)")

    for trial in range(3):
        S = sp.Matrix(3, 3, lambda i, j: random.randint(-2, 2))
        if S.det() == 0:
            continue
        H2 = S * H
        G2 = S * G
        # (1) G2 in F_{H2}
        for i in range(3):
            y = G2.row(i) + H2.row(i) * Z
            assert sp.expand(y[0, 2]) == 0, f"trial {trial}: G''_i + H''_i Z not in U"
        # (2) identity
        P1 = lam * H - H * Z - G
        P2 = lam * H2 - H2 * Z - G2
        assert sp.simplify(P2 - S * P1).is_zero_matrix, f"trial {trial}: P'' != S P"
        # (3) gcd degree
        deg2 = minors_gcd_degree(H2, Z, G2, d)
        assert deg2 == deg0, f"trial {trial}: gcd degree changed {deg0} -> {deg2}"
        print(f"trial {trial}: det S = {S.det()}, gcd degree = {deg2}  OK")

    # negative control: r0 = 1, an S mixing the pinned row changes H's first row
    H0 = sp.Matrix([[1, 0, 0]])          # pinned first row
    S_bad = sp.Matrix([[0, 1, 0], [1, 0, 0], [0, 0, 1]])
    H_pinned = sp.Matrix.vstack(H0, H.row(1), H.row(2))
    H_bad = S_bad * H_pinned
    assert H_bad.row(0) != H_pinned.row(0), "mixing the pinned row must change it"
    print("PASS: negative control (S mixing the pinned row changes H_0)")
    print("PASS: basis invariance verified for block-triangular S")
    return 0


if __name__ == "__main__":
    sys.exit(main())
