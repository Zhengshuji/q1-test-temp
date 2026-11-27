"""Certificate: degree strata of the d'-minors in the 733 family.

Purpose
-------
Check, for the explicit instance of attempts/733 (n=4, k=2, q=3, r0=0,
Z'=[[1,2],[1,1]], W=e3 e1^T, T=S=span{e1}), that

  (1) the documented witness L is feasible by direct rank/gcd tests on the
      ORIGINAL matrices (not only in the compressed form);
  (2) the degree vector (deg_lambda of the three 2-minors) at the witness is
      (1,2,2), not (2,2,2): one minor drops already because a 2x2 minor of H
      vanishes identically;
  (3) the drop of that minor's degree is STRUCTURAL (a minor of H), while the
      top coefficient of every minor is theta-independent;
  (4) on a fixed deterministic sample of theta in T^q = C^3, gcd = 1 for the
      vast majority -- i.e. in this family the good set is NOT thin;
      the degenerate point G=0 (first minor identically zero) is infeasible.

Every check is an assert on invariants (ranks, dimensions, degrees) BEFORE the
conclusion, per CLAUDE.md section 21.  Running it on a mutated H (see the
--mutate switch) makes it fail, so the asserts are not vacuous.

Exact arithmetic only (sympy Rational / Poly).  This is NOT a proof.
"""
from __future__ import annotations

import itertools
import sys

import sympy as sp

lam = sp.symbols("lambda")


def build():
    A = sp.zeros(4, 4)
    # A e1 = e1 + e2 + e3, A e2 = 2 e1 + e2, A e3 = e4, A e4 = 0
    A[:, 0] = sp.Matrix([1, 1, 1, 0])
    A[:, 1] = sp.Matrix([2, 1, 0, 0])
    A[:, 2] = sp.Matrix([0, 0, 0, 1])
    A[:, 3] = sp.Matrix([0, 0, 0, 0])
    C = sp.Matrix([[0, 0, 0, 1]])
    H = sp.Matrix([[2, 2], [-1, -1], [2, 1]])
    Zp = sp.Matrix([[1, 2], [1, 1]])
    Z = sp.Matrix([[4, -3, -5], [-2, -3, -2], [sp.Rational(7, 2), -3, -5]])
    L = sp.Matrix.hstack(H, sp.Matrix([-3, -3, -3]), sp.zeros(3, 1))
    return A, C, H, Zp, Z, L


def kernel_basis(M: sp.Matrix) -> sp.Matrix:
    """Columns = basis of ker M, integer/rational."""
    ns = M.nullspace()
    return sp.Matrix.hstack(*ns) if ns else sp.zeros(M.cols, 0)


def minors_2x2(P: sp.Matrix):
    """The three 2x2 minors of a 3x2 polynomial matrix, expanded."""
    out = []
    for i, j in itertools.combinations(range(P.rows), 2):
        out.append(sp.expand(P[i, 0] * P[j, 1] - P[i, 1] * P[j, 0]))
    return out


def gcd_deg(polys):
    g = sp.Poly(polys[0], lam)
    for p in polys[1:]:
        g = g.gcd(sp.Poly(p, lam))
    return g.degree(), sp.expand(g.as_expr())


def degree_vector(polys):
    return tuple(sp.Poly(p, lam).degree() if sp.expand(p) != 0 else -1 for p in polys)


def check_instance(A, C, H, Zp, Z, L):
    # ---- invariants first -------------------------------------------------
    assert A.shape == (4, 4) and C.shape == (1, 4) and L.shape == (3, 4)
    assert H.shape == (3, 2) and H.rank() == 2, "H must be 3x2 of rank 2"
    N = kernel_basis(sp.Matrix.vstack(C, C * A))
    assert N.shape == (4, 2), f"dim ker[C;CA] must be 2, got {N.shape}"
    assert (L * N - H).is_zero_matrix, "LN = H is the compression identity"
    HA = L * A * N
    assert (HA - Z * H).is_zero_matrix, "(5a) in compressed form: H_A = Z H"
    assert (L * A * N - (H * Zp + (Z * H - H * Zp))).is_zero_matrix

    # ---- (5a) on the original matrices ------------------------------------
    lhs = sp.Matrix.vstack(L * A, L, C * A, C)
    rhs = sp.Matrix.vstack(L, C * A, C)
    assert lhs.rank() == rhs.rank(), "(5a) fails on the original matrices"

    # ---- (5b) in compressed form -----------------------------------------
    P = lam * H - HA
    ms = minors_2x2(P)
    d, g = gcd_deg(ms)
    assert d == 0, f"(5b) compressed: gcd must be constant, got degree {d}"

    # ---- (5b) on the original pencil [lam L - LA; CA; C] -------------------
    Q = sp.Matrix.vstack(lam * L - L * A, C * A, C)
    size = Q.rows
    # maximal minors of a (rows x 4) matrix: 4x4 minors
    gq = None
    for rows in itertools.combinations(range(size), 4):
        det = sp.expand(Q[list(rows), :].det())
        gq = sp.Poly(det, lam) if gq is None else gq.gcd(sp.Poly(det, lam))
    assert gq is not None and gq.degree() == 0, "(5b) fails on the original pencil"
    return ms, N, HA


def main(mutate: bool = False) -> int:
    A, C, H, Zp, Z, L = build()
    if mutate:  # a bad input must make the certificate fail
        H = sp.Matrix([[2, 2], [-1, -1], [2, 1]]) + sp.Matrix([[0, 0], [0, 1], [0, 0]])
    ms, N, HA = check_instance(A, C, H, Zp, Z, L)
    print("PASS  (5a) rank[LA;L;CA;C] = rank[L;CA;C];  (5b) compressed gcd = 1")
    print("      (5b) original pencil gcd = 1")

    # ---- degree strata ----------------------------------------------------
    degs = degree_vector(ms)
    print(f"witness degree vector = {degs}  (max possible is (2,2,2))")
    top = [sp.Poly(m, lam).coeff_monomial(lam**2) for m in ms]
    print(f"lambda^2 coefficients = {[sp.expand(t) for t in top]}")
    print("  = the three 2x2 minors of H; one vanishes identically")
    assert degs[0] == 1, "the first minor must drop to degree 1 at the witness"

    # theta only moves the constant term; the lambda^2 coefficients are fixed
    def pencil_at(s):
        G = sp.Matrix([[s[0], 0], [s[1], 0], [s[2], 0]])
        return lam * H - H * Zp - G

    for s in [(0, 0, 0), (1, 0, 0), (-3, -3, -3), (5, 7, -11)]:
        P = pencil_at(s)
        m2 = minors_2x2(P)
        assert [sp.Poly(m, lam).coeff_monomial(lam**2) for m in m2] == top, (
            "lambda^2 coefficients must not depend on theta"
        )

    # ---- generic feasibility in this family -------------------------------
    sample = [(a, b, c) for a in range(-3, 4) for b in range(-3, 4) for c in range(-3, 4)]
    good, bad, degsets = 0, 0, {}
    for s in sample:
        m2 = minors_2x2(pencil_at(s))
        d, _ = gcd_deg(m2)
        dv = degree_vector(m2)
        degsets[dv] = degsets.get(dv, 0) + 1
        if d == 0:
            good += 1
        else:
            bad += 1
    print(f"grid |s_i|<=3 ({len(sample)} points): gcd constant {good}, not constant {bad}")
    print(f"degree vectors seen: {degsets}")
    assert good > bad, "this family is expected to be generically feasible"
    assert (-1, 2, 2) in degsets, "the degenerate stratum (first minor == 0) must appear"

    # ---- the degenerate point G = 0 ---------------------------------------
    d0, g0 = gcd_deg(minors_2x2(pencil_at((0, 0, 0))))
    print(f"G=0: first minor identically zero; gcd degree = {d0} (infeasible)")
    assert d0 > 0, "G=0 must be infeasible"
    return 0


if __name__ == "__main__":
    sys.exit(main(mutate="--mutate" in sys.argv))
