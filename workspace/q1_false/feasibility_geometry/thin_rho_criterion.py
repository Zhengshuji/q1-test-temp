"""The rho-criterion as a finite algebraic test.

rho(lam) = dim span(S, {lam H_i - H_i Z''}),  S = T cap U.
rho(lam) >= d' for ALL lam  <=>  some d'-minor of the matrix

    M(lam) = [ rows of a basis of S ; lam H_i - H_i Z'' (i = 1..q) ]

is nonzero at lam  <=>  gcd over C[lam] of all d'-minors of M(lam) has degree 0.

So the criterion of attempts/802 can be tested by exactly the same kind of gcd computation Paper V
uses for feasibility — a finite, symbolic test.  This script verifies that the two tests agree on the
ten representative cases.
"""
import itertools
import sympy as sp

lam = sp.Symbol("lam")
k, q, dp = 4, 3, 2
Tmat = sp.Matrix([[1, 0, 0, 0], [0, 1, 0, 0]])
e1 = sp.Matrix([[1, 0, 0, 0]])
ys = sp.symbols("y0:3")


def build(s, t, u):
    u2 = sp.Matrix([[s, 1 + t, 1, u]])
    U = sp.Matrix.vstack(e1, u2)
    H = sp.Matrix.vstack(e1, u2, sp.expand(e1 + u2))
    return U, H


def S_basis(U):
    rows = [Tmat.row(i) for i in range(2)
            if sp.Matrix.vstack(U, Tmat.row(i)).rank() == U.rank()]
    return sp.Matrix.vstack(*rows) if rows else sp.zeros(0, k)


def rho_minor_gcd_degree(Z, U, H):
    S = S_basis(U)
    HZ = H * Z
    rows = ([S.row(i) for i in range(S.rows)] if S.rows else []) + \
           [sp.Matrix([[sp.expand(lam * H[i, j] - HZ[i, j]) for j in range(k)]]) for i in range(q)]
    M = sp.Matrix.vstack(*rows)
    n = M.rows
    if n < dp:
        return None
    ms = []
    for rr in itertools.combinations(range(n), dp):
        for cc in itertools.combinations(range(k), dp):
            m = sp.expand(M[list(rr), list(cc)].det())
            if m != 0:
                ms.append(m)
    if not ms:
        return 0  # rho < d' identically
    g = sp.gcd_list(ms)
    g = g[0] if isinstance(g, list) else g
    return sp.degree(sp.Poly(g, lam))


def fibre_verdict(Z, U, H):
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
            return "incompatible"
        xp = sp.expand(sol[0] * Tmat.row(0) + sol[1] * Tmat.row(1))
        rows.append(sp.expand(xp + ys[i] * e1))
    P = lam * H - HZ - sp.Matrix.vstack(*rows)
    ms = [sp.expand(P[list(r), list(c)].det())
          for r in itertools.combinations(range(q), dp)
          for c in itertools.combinations(range(k), dp)]
    ms = [m for m in ms if m != 0]
    if not ms:
        return "allzero"
    g = sp.gcd_list(ms)
    g = g[0] if isinstance(g, list) else g
    return "bad" if sp.degree(sp.Poly(g, lam)) > 0 else "feasible"


cases = [("e1e1", (0, 0), (1, 1, 0)), ("e2e1", (1, 0), (1, 1, 0)),
         ("e2e4", (1, 3), (0, -1, 0)), ("e3e1", (2, 0), (1, 1, 0)),
         ("e4e1", (3, 0), (1, 1, 0)), ("e4e3", (3, 2), (1, 1, 0)),
         ("e4e4", (3, 3), (1, 1, 0)), ("e1e3", (0, 2), (1, 1, 0)),
         ("e1e2", (0, 1), (1, 1, 0)), ("e3e2", (2, 1), (1, 1, 0))]

print(f"{'Z\u2032\u2032':<8} {'verdict':<10} {'deg gcd of rho-minors':<22} {'rho-criterion':<14} agree?")
for tag, (i, j), (s, t, u) in cases:
    Z = sp.zeros(4, 4)
    Z[i, j] = 1
    U, H = build(s, t, u)
    v = fibre_verdict(Z, U, H)
    if v == "incompatible":
        print(f"{tag:<8} incompatible")
        continue
    d = rho_minor_gcd_degree(Z, U, H)
    crit = "feasible" if d == 0 else "bad"
    print(f"{tag:<8} {v:<10} {str(d):<22} {crit:<14} {v == crit}")
