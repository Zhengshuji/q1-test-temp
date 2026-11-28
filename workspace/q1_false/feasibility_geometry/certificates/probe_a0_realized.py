"""Certificate: a = dim(U cap T) = 0 CAN be feasible -> attempt 726 is false.

Construction (standard block form, N = [I_k; 0]):
  n = k + t + p,  N = [I_k; 0]_{n x k}
  W_bot = (n-k) x k with row space T (dim t)
  W = [W_top; W_bot],  W_top = 0  =>  Z'' = Z'
  A[:, :k] = N Z'' + [0; W_bot]     (this is A N)
  A[:, k:] = free (chosen so that CA != 0)
  C = [0 | C2] with C2 W_bot = 0 and C2 != 0

Then ker[C; CA] = im N (checked), and for an arbitrary H (q x k) with row
space U and a fibre point G' in T^q, L = [H | M] with M W_bot = G' gives
LN = H and LAN = H Z'' + G'.

The script checks, for a = 0, the ORIGINAL conditions (5a) and (5b) on
(A, C, L), not just the compressed gcd.  Assertions on the invariants
(rank N, dim K0, LN, LAN) come first.
"""
from __future__ import annotations

import itertools
import random
import sys

import sympy as sp

lam = sp.symbols("lambda")


def build_instance(Zpp, W_bot, C2):
    k = Zpp.rows
    n = k + W_bot.rows
    N = sp.Matrix.vstack(sp.eye(k), sp.zeros(n - k, k))
    AN = N * Zpp + sp.Matrix.vstack(sp.zeros(k, k), W_bot)
    A = sp.zeros(n, n)
    A[:, :k] = AN
    # free block: put a 1 in the last-but-one column to make CA != 0
    A[n - 1, n - 2] = 1
    C = sp.zeros(C2.rows, n)
    C[:, k:] = C2
    W = sp.Matrix.vstack(sp.zeros(k, k), W_bot)
    return A, C, N, W


def main() -> int:
    random.seed(5)
    k, t, p = 3, 1, 1
    W_bot = sp.Matrix([[1, 0, 0], [0, 0, 0]])          # row space = span{e1}
    C2 = sp.Matrix([[0, 1]])                            # C2 W_bot = 0, C2 != 0
    T = sp.Matrix([[1, 0, 0]])
    H = sp.Matrix([[0, 1, 0], [0, 0, 1]])               # U = span{e2,e3}, e1 not in U
    assert H.rank() == 2
    assert sp.Matrix.vstack(H, T).rank() == 3           # a = 2+1-3 = 0
    hits = 0
    for trial in range(20):
        Zpp = sp.Matrix(k, k, lambda i, j: random.randint(-3, 3))
        A, C, N, W = build_instance(Zpp, W_bot, C2)
        # invariants
        assert (A * N - (N * Zpp + sp.Matrix.vstack(sp.zeros(k, k), W_bot))).is_zero_matrix
        K = sp.Matrix.vstack(C, C * A)
        assert K.nullspace() and sp.Matrix.hstack(*K.nullspace()).rank() == k, "dim K0 != k"
        # fibre point (unique: a = 0)
        G = sp.zeros(2, k)
        ok = True
        for i in range(2):
            hz = H.row(i) * Zpp
            # x in T: x = s*e1 ; need x + hz in U = row H
            s = sp.symbols("s")
            x = s * T.row(0)
            eq = x + hz
            # solve eq = c1*H1 + c2*H2
            c1, c2 = sp.symbols("c1 c2")
            sol = sp.solve(list(eq - c1 * H.row(0) - c2 * H.row(1)), [s, c1, c2], dict=True)
            if not sol:
                ok = False
                break
            G[i, 0] = sol[0][s]
        if not ok:
            continue
        # build L
        M = sp.zeros(2, W_bot.rows)
        for i in range(2):
            M[i, 0] = G[i, 0]          # M W_bot = G since W_bot row 0 = e1
        L = sp.Matrix.hstack(H, M)
        assert (L * N - H).is_zero_matrix
        assert (L * A * N - (H * Zpp + G)).is_zero_matrix
        # original (5a)
        lhs = sp.Matrix.vstack(L * A, L, C * A, C)
        rhs = sp.Matrix.vstack(L, C * A, C)
        if lhs.rank() != rhs.rank():
            print(f"trial {trial}: (5a) fails (ranks {lhs.rank()} vs {rhs.rank()})")
            continue
        # original (5b): gcd of the maximal minors of Q at size m = rank[L;CA;C]
        R0 = sp.Matrix.vstack(L, C * A, C)
        m = R0.rank()
        Q = sp.Matrix.vstack(lam * L - L * A, C * A, C)
        minors = []
        for rs in itertools.combinations(range(Q.rows), m):
            for cs in itertools.combinations(range(Q.cols), m):
                minors.append(sp.expand(Q[list(rs), list(cs)].det()))
        g = sp.Poly(minors[0], lam)
        for d in minors[1:]:
            g = g.gcd(sp.Poly(d, lam))
        if g.degree() == 0:
            hits += 1
            if hits <= 3:
                print(f"trial {trial}: a=0 FEASIBLE on the original matrices; Z''={Zpp.tolist()}")
    print(f"a=0 feasible instances: {hits}/20")
    return 0


if __name__ == "__main__":
    sys.exit(main())
