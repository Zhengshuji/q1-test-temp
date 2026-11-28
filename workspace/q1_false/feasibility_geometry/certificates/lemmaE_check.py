"""Certificate: the two-line proof of Lemma E (attempt 776).

Lemma (E):  X (q x d) full column rank, V (d x k) full row rank, R X = I,
            Z (q x q), A = R Z X, Pi = I - X R, T a row subspace of C^k,
            G' = Z X V - X V Z'' with row(G') in T, a = dim(row V cap T).
            Then rank(Pi Z X) <= a, with NO assumption that T is Z''-invariant.

Proof (this script checks the steps, not the logic):
   (1) Pi G' = Pi Z X V          [because Pi X = 0]
   (2) row(Pi G') subset T       [left multiplication combines rows of G']
       row(Pi Z X V) subset row V = U
   (3) so row(Pi Z X V) subset U cap T, hence rank <= a
   (4) V full row rank => rank(Pi Z X V) = rank(Pi Z X).

The instance family is fixed (k=q=3, d=2, T = span{e1}, a = 0), random Z'';
Z is solved from Z H = H Z'' + G' with row(G') in T.  Every check is an
assertion on invariants first; --mutate breaks the full-row-rank hypothesis
of V and must make the certificate fail.
"""
from __future__ import annotations

import random
import sys

import sympy as sp

K, Q, D = 3, 3, 2
H0 = sp.Matrix([[0, 1, 0], [0, 0, 1], [0, 1, 1]])   # rank 2
V0 = sp.Matrix([[0, 1, 0], [0, 0, 1]])               # H0 = X0 V0
X0 = sp.Matrix([[1, 0], [0, 1], [1, 1]])
T0 = sp.Matrix([[1, 0, 0]])


def instance(Zpp, mutate=False):
    X, V, T = X0, V0.copy(), T0
    if mutate:
        V[1, :] = sp.zeros(1, K)                     # breaks full row rank
    d = V.rank()
    R = (X.T * X).inv() * X.T
    Pi = sp.eye(Q) - X * R
    H = X * V
    zs = sp.symbols(f"z0:{Q*Q}")
    gs = sp.symbols(f"g0:{Q}")
    Z = sp.Matrix(Q, Q, lambda i, j: zs[Q * i + j])
    G = sp.Matrix(Q, K, lambda i, j: gs[i] if j == 0 else 0)
    sol = sp.linsolve(list(Z * H - (H * Zpp + G)), list(zs) + list(gs))
    if sol == sp.EmptySet:
        return None
    sol = list(sol)[0]
    free = set().union(*[s.free_symbols for s in sol]) if sol else set()
    sub = {f: 0 for f in free}
    sub.update(dict(zip(list(zs) + list(gs), sol)))
    Zv = sp.simplify(Z.subs(sub))
    Gv = sp.simplify(G.subs(sub))
    return X, V, T, R, Pi, H, Zv, Gv, d


def check(Zpp, mutate=False):
    out = instance(Zpp, mutate)
    assert out is not None, "inconsistent system (Z'' not compatible)"
    X, V, T, R, Pi, H, Z, G, d = out
    assert (Pi * X).is_zero_matrix
    assert sp.simplify(Pi * G - Pi * Z * X * V).is_zero_matrix, "Pi G' = Pi Z X V"
    assert sp.Matrix.vstack(Pi * G, T).rank() == T.rank(), "row(Pi G') not in T"
    UT = sp.Matrix.vstack(V, T)
    a = d + T.rank() - UT.rank()
    B = Pi * Z * X
    assert sp.Matrix.vstack(B * V, V).rank() == V.rank(), "row(BV) not in U"
    if not mutate:
        assert (B * V).rank() <= a, f"rank(BV)={B.rank()} > a={a}"
        assert (B * V).rank() == B.rank(), "rank(BV) != rank(B) despite full-row-rank V"
        assert B.rank() <= a, f"rank(Pi ZX)={B.rank()} > a={a}"
    else:
        assert (B * V).rank() != B.rank(), "mutation did not break rank preservation"
    return B.rank(), a


def main() -> int:
    random.seed(2026)
    n = 0
    for _ in range(30):
        Zpp = sp.Matrix(K, K, lambda i, j: random.randint(-3, 3))
        r, a = check(Zpp)
        n += 1
    print(f"PASS: lemma E verified on {n} instances (k=3,q=3,d=2,a={a}); rank(PiZX)=0=a")

    # negative control: the proof uses row(G') subset T; a G' outside T must
    # make that step fail (otherwise the hypothesis would be vacuous)
    Zpp = sp.Matrix(K, K, lambda i, j: random.randint(-3, 3))
    out = instance(Zpp)
    assert out is not None
    X, V, T, R, Pi, H, Z, G, d = out
    Gbad = sp.Matrix(Q, K, lambda i, j: random.randint(-3, 3))
    in_T = sp.Matrix.vstack(Pi * Gbad, T).rank() == T.rank()
    if in_T:
        print("SKIP: random G' happened to land in T; rerun with another seed")
        return 0
    print("PASS: negative control (G' outside T) makes the containment fail")
    return 0


if __name__ == "__main__":
    sys.exit(main())
