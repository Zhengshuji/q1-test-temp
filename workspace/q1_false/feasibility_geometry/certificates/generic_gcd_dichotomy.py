"""Certificate: the generic-gcd dichotomy on the two available feasible instances.

Statement being checked (see attempts/773):

  Fix U (hence H up to GL) and the affine fibre F_U of 761/768.  Let
  f_1,...,f_m be the d'-minors of the pencil, viewed in C[theta][lambda],
  and let g = gcd(f_1,...,f_m) in C(theta)[lambda] (theta = the fibre
  coordinates, algebraically independent).

  (i)  deg_lambda g = 0  ==>  the instance is feasible and the good set
       {theta : gcd_lambda f(theta,.) = 1} is Zariski-open dense in F_U;
  (ii) deg_lambda g >= 1 and lead(g) a nonzero constant
       ==>  the whole fibre is infeasible;
  (iii) otherwise the good set is contained in the hypersurface
       {lead(g) = 0} (the drop locus).

This script checks, for the two instances whose fibre is positive
dimensional and feasible (733 and 764), that the generic gcd is 1 --
i.e. that they fall in branch (i), which is what the grid computations
of 772 found.  It also checks that specialising theta to the documented
witness reproduces gcd = 1, so the symbolic and the numeric pictures agree.

Exact arithmetic only; the gcd is taken over QQ(theta)[lambda] through
sympy's fraction-field domain, NOT over QQ[theta, lambda] (the two differ
by the content in theta, which is a unit in the fraction field).

This is a certificate for two instances, not a proof of the theorem.
"""
from __future__ import annotations

import itertools
import sys

import sympy as sp

lam = sp.symbols("lambda")


def minors_of(P, m):
    """All m x m minors of the (rows x cols) polynomial matrix P."""
    out = []
    for rows in itertools.combinations(range(P.rows), m):
        for cols in itertools.combinations(range(P.cols), m):
            out.append(sp.expand(P[list(rows), list(cols)].det()))
    return out


def generic_gcd(polys, params):
    K = sp.QQ.frac_field(*params) if params else sp.QQ
    ps = [sp.Poly(p, lam, domain=K) for p in polys]
    nz = [p for p in ps if p.degree() >= 0]          # drop the zero polynomials
    if not nz:
        return sp.Poly(0, lam, domain=K)             # all minors vanish
    g = nz[0]
    for p in nz[1:]:
        g = g.gcd(p)
    return g


# ---------------------------------------------------------------- instance 733
def instance_733():
    A = sp.zeros(4, 4)
    A[:, 0] = sp.Matrix([1, 1, 1, 0])
    A[:, 1] = sp.Matrix([2, 1, 0, 0])
    A[:, 2] = sp.Matrix([0, 0, 0, 1])
    C = sp.Matrix([[0, 0, 0, 1]])
    W = sp.zeros(4, 2)
    W[2, 0] = 1                      # W = e3 e1^T
    Zp = sp.Matrix([[1, 2], [1, 1]])
    H = sp.Matrix([[2, 2], [-1, -1], [2, 1]])
    s1, s2, s3 = sp.symbols("s1 s2 s3")
    Gp = sp.Matrix([[s1, 0], [s2, 0], [s3, 0]])
    witness = {s1: -3, s2: -3, s3: -3}
    return A, C, W, Zp, H, Gp, (s1, s2, s3), witness


# ---------------------------------------------------------------- instance 764
def instance_764():
    A = sp.Matrix([[1, 1, 0, 0, 0, 0],
                   [1, 0, 0, 0, 0, 0],
                   [0, 0, 0, 0, 1, 0],
                   [0, 0, 0, 0, 0, 1],
                   [1, 0, 0, 0, 0, 0],
                   [0, 1, 0, 0, 0, 0]])
    C = sp.Matrix([[0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0]])
    W = sp.Matrix([[1, 0], [0, 0], [0, 0], [0, 0], [1, 0], [0, 1]])
    Zp = sp.Matrix([[0, 1], [1, 0]])
    H = sp.Matrix([[1, 0], [1, 0]])          # LN for the documented L
    t1, t2 = sp.symbols("t1 t2")
    Gp = sp.Matrix([[t1 - 1, -1], [t2 - 1, -1]])
    witness = {t1: 0, t2: 1}
    return A, C, W, Zp, H, Gp, (t1, t2), witness


def check(name, A, C, W, Zp, H, Gp, params, witness):
    n = A.rows
    k = W.cols
    # --- invariants --------------------------------------------------------
    assert A.shape == (n, n) and C.shape[1] == n
    N = sp.Matrix.hstack(*sp.Matrix.vstack(C, C * A).nullspace())
    assert N.shape == (n, k), f"{name}: dim ker[C;CA] = {N.shape[1]} != k = {k}"
    assert (A * N - (N * Zp + W)).is_zero_matrix, f"{name}: AN = N Z' + W fails"
    Wtop, Wbot = W[:k, :], W[k:, :]
    Zpp = Zp + Wtop
    T = Wbot.rowspace()
    assert len(T) == Wbot.rank()
    U = H.rowspace()
    d = len(U)
    assert d == H.rank(), f"{name}: rank H != dim U"

    # G' must sit in the fibre F_U = prod_i T cap (U - H_i Z'')
    for i in range(H.rows):
        row = Gp.row(i)
        shift = H.row(i) * Zpp
        # G'_i + H_i Z'' must lie in U = row H
        stacked = sp.Matrix.vstack(sp.Matrix(row + shift), H)
        assert stacked.rank() == H.rank(), f"{name}: G'_i + H_i Z'' not in U"
    for i in range(Gp.rows):  # G'_i in T
        assert sp.Matrix.vstack(Gp.row(i), Wbot).rank() == Wbot.rank(), \
            f"{name}: G'_i not in T"

    # --- the pencil and its generic gcd ------------------------------------
    P = lam * H - H * Zpp - Gp
    f = minors_of(P, H.rank())

    # hypothesis of the (=>) direction: some d'-minor has a NONZERO CONSTANT
    # lambda-leading coefficient (it is the corresponding minor of H)
    lead = [sp.Poly(fi, lam).coeff_monomial(lam**d) if sp.Poly(fi, lam).degree() == d else 0
            for fi in f]
    lead = [sp.simplify(x) for x in lead]
    nonzero_const = [x for x in lead if x != 0 and not sp.sympify(x).free_symbols]
    assert nonzero_const, f"{name}: no d'-minor with a nonzero constant leading coeff"
    assert all(not sp.sympify(x).free_symbols for x in lead if x != 0), \
        f"{name}: a leading coefficient depends on theta (hypothesis violated)"

    g = generic_gcd(f, params)
    deg = g.degree()
    dimU, dimT = H.rank(), Wbot.rank()
    dim_sum = sp.Matrix.vstack(*[sp.Matrix(v) for v in U + T]).rank()
    a = dimU + dimT - dim_sum
    print(f"{name}: d'={dimU}, a=dim(U cap T)={a}, "
          f"#{len(params)} fibre params, lam^{d}-coefficients {nonzero_const}, "
          f"generic gcd degree = {deg}")
    assert deg == 0, f"{name}: generic gcd has positive degree => infeasible (773)"

    # --- specialisation at the documented witness --------------------------
    fs = [sp.expand(fi.subs(witness)) for fi in f]
    gw = generic_gcd(fs, [])
    assert gw.degree() == 0, f"{name}: witness does not have gcd = 1"
    # and the specialised gcd equals the generic one (both 1)
    print(f"        witness theta={witness}: gcd degree = {gw.degree()}")
    return deg


def main() -> int:
    for name, build in (("733", instance_733), ("764", instance_764)):
        A, C, W, Zp, H, Gp, params, witness = build()
        check(name, A, C, W, Zp, H, Gp, params, witness)
    print("PASS: both instances have generic gcd 1, hence are feasible (773)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
