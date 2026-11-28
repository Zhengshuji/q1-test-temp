"""Check the clean form of the badness criterion: U Z'' <= T cap U.

Proposition (attempts/802, clean form): if U is compatible, a = dim(U cap T) < d', and
U Z'' <= T cap U, then every point of the fibre fails (5b) at lambda = 0, i.e. U is uniformly bad.

The point of the clean form is that the hypothesis mentions only (U, Z'', T): the rows of H Z''
span exactly U Z'' (the rows of H span U), so "H Z'' <= (T cap U)^q" is the same condition.

This script checks the hypothesis and the certificate at the chart points used in attempts/802.
"""
import itertools
import sympy as sp

lam = sp.Symbol("lam")
k, q, dp = 4, 3, 2
Tmat = sp.Matrix([[1, 0, 0, 0], [0, 1, 0, 0]])
e1 = sp.Matrix([[1, 0, 0, 0]])
ys = sp.symbols("y0:3")


def build(s, t, u, Z):
    u2 = sp.Matrix([[s, 1 + t, 1, u]])
    U = sp.Matrix.vstack(e1, u2)
    H = sp.Matrix.vstack(e1, u2, sp.expand(e1 + u2))
    return U, H


def check(Z, s, t, u):
    U, H = build(s, t, u, Z)
    UT = sp.Matrix.vstack(U, Tmat)
    comp = sp.Matrix.vstack(UT, U * Z).rank() == UT.rank()
    # S = T cap U  (as a row space)
    ST = sp.Matrix.vstack(Tmat, U)
    a = Tmat.rank() + U.rank() - ST.rank()
    # hypothesis: U Z'' <= S
    S_basis = None
    # rows of Tmat that lie in U:
    rows_in = [Tmat.row(i) for i in range(2) if sp.Matrix.vstack(U, Tmat.row(i)).rank() == U.rank()]
    S = sp.Matrix.vstack(*rows_in) if rows_in else sp.zeros(0, k)
    hyp = (sp.Matrix.vstack(S, U * Z).rank() == S.rank()) if S.rows else (U * Z == sp.zeros(2, 4))
    # certificate: does lambda_0 = 0 kill every d'-minor for all fibre points?
    HZ = H * Z
    NU = U.nullspace()
    NU = sp.Matrix.hstack(*NU) if NU else sp.zeros(k, 0)
    rows = []
    for i in range(q):
        a1, a2 = sp.symbols(f"a1_{i} a2_{i}")
        x = a1 * Tmat.row(0) + a2 * Tmat.row(1)
        A, b = sp.linear_eq_to_matrix(list(sp.expand((x + HZ.row(i)) * NU)), [a1, a2])
        try:
            sol, _ = A.gauss_jordan_solve(-b)
        except ValueError:
            return comp, a, hyp, "incompatible/empty"
        xpart = sp.expand(sol[0] * Tmat.row(0) + sol[1] * Tmat.row(1))
        rows.append(sp.expand(xpart + ys[i] * e1))
    P = lam * H - HZ - sp.Matrix.vstack(*rows)
    ms = [sp.expand(P[list(r), list(c)].det())
          for r in itertools.combinations(range(q), dp)
          for c in itertools.combinations(range(k), dp)]
    ms = [m for m in ms if m != 0]
    cert = all(sp.simplify(m.subs(lam, 0)) == 0 for m in ms)
    return comp, a, hyp, cert


print(" Z''        chart point     compat  a  UZ''<=T∩U  λ0=0 杀掉全部子式")
cases = [("e1e1", (0, 0), (1, 1, 0)), ("e2e1", (1, 0), (1, 1, 0)),
         ("e2e4", (1, 3), (0, -1, 0)), ("e3e1", (2, 0), (1, 1, 0)),
         ("e4e1", (3, 0), (1, 1, 0)), ("e4e3", (3, 2), (1, 1, 0)),
         ("e4e4", (3, 3), (1, 1, 0)), ("e1e3", (0, 2), (1, 1, 0))]
for tag, (i, j), (s, t, u) in cases:
    Z = sp.zeros(4, 4)
    Z[i, j] = 1
    comp, a, hyp, cert = check(Z, s, t, u)
    print(f"{tag:<10} ({s:>2},{t:>2},{u:>2})   {str(comp):<6} {a:>2}  {str(hyp):<9} {cert}")
