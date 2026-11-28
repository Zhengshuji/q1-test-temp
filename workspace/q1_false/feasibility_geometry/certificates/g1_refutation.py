"""Certificate: a FEASIBLE instance with t = dim T = 2 and a = dim(U cap T) = 1 < t.

This refutes conjecture G1 (attempt 777).  Compressed data:
  k = 3, q = 3, d' = 2, T = span{e1,e2}, U = span{e1,e3}  (a = 1),
  Z'' = [[1,2,1],[1,2,2],[-1,-1,2]],
  fibre: x in T with x + H_i Z'' in U  =>  x = (p_i, -(H_i Z'')_2, 0),
  pencil P = lam H - H Z'' - G'(p); its nonzero 2x2 minors have gcd 1.

The script (1) checks the compressed criterion symbolically (gcd degree 0),
(2) REALISES the data as an actual (A, C, L) with n = 7 by searching a small
integer free block for rank[C;CA] = n - k and ker[C;CA] = im N,
(3) checks the ORIGINAL (5a) and (5b) on that realisation.
"""
from __future__ import annotations

import itertools
import random
import sys

import sympy as sp

lam = sp.symbols("lambda")
K, Q, D = 3, 3, 2
H = sp.Matrix([[1, 0, 0], [0, 0, 1], [1, 0, 1]])       # row space U = span{e1,e3}
Z = sp.Matrix([[1, 2, 1], [1, 2, 2], [-1, -1, 2]])
T = sp.Matrix([[1, 0, 0], [0, 1, 0]])


def fibre(pvals):
    G = sp.zeros(Q, K)
    for i in range(Q):
        hz = H.row(i) * Z
        G[i, :] = sp.Matrix([[pvals[i], -hz[0, 1], 0]])
    return G


def compressed_check():
    ps = sp.symbols("p0:3")
    G = fibre(ps)
    P = lam * H - H * Z - G
    ms = [sp.expand(P[list(rs), list(cs)].det())
          for rs in itertools.combinations(range(Q), D)
          for cs in itertools.combinations(range(K), D)]
    ms = [m for m in ms if sp.expand(m) != 0]
    g = ms[0]
    for m in ms[1:]:
        g = sp.gcd(g, m)
    return sp.degree(g, lam), ms


def realise():
    """Find (A, C, N, W_bot) with ker[C;CA] = im N, n = 7, p = 2."""
    n, p = 7, 2
    N = sp.Matrix.vstack(sp.eye(K), sp.zeros(n - K, K))
    W_bot = sp.Matrix([[1, 0, 0], [0, 1, 0], [0, 0, 0], [0, 0, 0]])
    C2 = sp.Matrix([[0, 0, 1, 0], [0, 0, 0, 1]])
    C = sp.zeros(p, n)
    C[:, K:] = C2
    AN = N * Z + sp.Matrix.vstack(sp.zeros(K, K), W_bot)
    random.seed(3)
    for _ in range(4000):
        F = sp.Matrix(n - K, n - K, lambda i, j: random.randint(-2, 2))
        A = sp.zeros(n, n)
        A[:, :K] = AN
        A[K:, K:] = F
        Kmat = sp.Matrix.vstack(C, C * A)
        if Kmat.rank() == n - K:
            ker = sp.Matrix.hstack(*Kmat.nullspace())
            if ker.rank() == K and (ker.columnspace() == N.columnspace()
                                    or sp.Matrix.hstack(ker, N).rank() == K):
                return A, C, N, W_bot
    return None


def main() -> int:
    deg, ms = compressed_check()
    print(f"compressed: {len(ms)} nonzero 2x2 minors, gcd degree = {deg}")
    assert deg == 0, "compressed criterion fails"

    out = realise()
    assert out is not None, "no realisation found"
    A, C, N, W_bot = out
    n = A.rows
    assert sp.Matrix.vstack(C, C * A).nullspace()[0].shape[0] == n

    # build L = [H | M] with M W_bot = G' for a concrete fibre point
    p0 = (0, 1, -1)
    G = fibre(p0)
    M = sp.zeros(Q, n - K)
    M[:, 0] = G[:, 0]
    M[:, 1] = G[:, 1]
    assert (M * W_bot - G).is_zero_matrix, "M W_bot != G'"
    L = sp.Matrix.hstack(H, M)
    assert (L * N - H).is_zero_matrix
    assert (L * A * N - (H * Z + G)).is_zero_matrix, "LAN != H Z'' + G'"

    # original (5a)
    lhs = sp.Matrix.vstack(L * A, L, C * A, C)
    rhs = sp.Matrix.vstack(L, C * A, C)
    print(f"(5a): rank {lhs.rank()} = {rhs.rank()}?  {lhs.rank() == rhs.rank()}")
    assert lhs.rank() == rhs.rank()

    # original (5b): gcd of maximal minors of [lam L - LA; CA; C]
    R0 = sp.Matrix.vstack(L, C * A, C)
    m = R0.rank()
    Qm = sp.Matrix.vstack(lam * L - L * A, C * A, C)
    mins = [sp.expand(Qm[list(rs), list(cs)].det())
            for rs in itertools.combinations(range(Qm.rows), m)
            for cs in itertools.combinations(range(n), m)]
    mins = [x for x in mins if sp.expand(x) != 0]
    g = mins[0]
    for x in mins[1:]:
        g = sp.gcd(g, x)
    print(f"(5b): maximal-minor size {m}, {len(mins)} nonzero, gcd = {sp.factor(g)}")
    assert sp.degree(g, lam) == 0, "(5b) fails"
    print("PASS: t=2, a=1 FEASIBLE on the original matrices  =>  G1 is refuted")
    return 0


if __name__ == "__main__":
    sys.exit(main())
