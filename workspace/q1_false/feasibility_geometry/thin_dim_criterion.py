"""A dimension criterion for feasibility at a thin-stratum point (hunting for the converse).

For U with U = row H, S = T cap U, and G' ranging over the fibre (rows in S + offsets), the maximum
possible rank of P(lam) = lam H - H Z'' - G' is

    rho(lam) = dim span( S , { lam H_i - H_i Z'' : i = 1..q } )      (<= d')

("some G' attains rho" holds for generic choices inside the affine fibre).  Paper V, Theorem 13
(q > d') then says: U is bad iff there is a lam_0 with rho(lam_0) < d'; equivalently U is feasible
iff rho(lam) >= d' for every lam.

This script computes rho(lam) symbolically for the eight representative cases and compares with the
computed bad/feasible verdict.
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


def S_of(U):
    rows = [Tmat.row(i) for i in range(2)
            if sp.Matrix.vstack(U, Tmat.row(i)).rank() == U.rank()]
    return sp.Matrix.vstack(*rows) if rows else sp.zeros(0, k)


def rho(Z, U, H):
    S = S_of(U)
    HZ = H * Z
    rows = [S.row(i) for i in range(S.rows)] if S.rows else []
    for i in range(q):
        rows.append(sp.Matrix([[sp.expand(lam * H[i, j] - HZ[i, j]) for j in range(k)]]))
    M = sp.Matrix.vstack(*rows)
    # rank over Q(lam): count nonzero pivots after fraction-free elimination
    r = 0
    Mm = M.copy()
    nrows, ncols = Mm.shape
    col = 0
    for row in range(nrows):
        piv = None
        for j in range(col, ncols):
            if sp.simplify(Mm[row, j]) != 0:
                piv = j
                break
        if piv is None:
            continue
        Mm[row, :], Mm[r, :] = Mm[r, :], Mm[row, :]
        Mm = Mm.expand()
        for i2 in range(nrows):
            if i2 != r and sp.simplify(Mm[i2, piv]) != 0:
                Mm[i2, :] = [sp.simplify(Mm[i2, j] - Mm[i2, piv] * Mm[r, j] / Mm[r, piv])
                             for j in range(ncols)]
        r += 1
        col = piv + 1
        if r == nrows:
            break
    return r


def bad_verdict(Z, U, H):
    """direct gcd test at a generic fibre point."""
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
            return "empty"
        xpart = sp.expand(sol[0] * Tmat.row(0) + sol[1] * Tmat.row(1))
        rows.append(sp.expand(xpart + ys[i] * e1))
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

print(f"{'Z\u2032\u2032':<8} {'chart pt':<12} {'verdict':<9} {'rho(lam)':<10} min rho >= d'?")
for tag, (i, j), (s, t, u) in cases:
    Z = sp.zeros(4, 4)
    Z[i, j] = 1
    U, H = build(s, t, u)
    v = bad_verdict(Z, U, H)
    if v == "empty":
        print(f"{tag:<8} ({s},{t},{u})   incompatible")
        continue
    # rho is a rank of a matrix over Q(lam); if it never drops, it is constant -- check at a few lam
    vals = []
    for lam0 in [0, 1, -1, 2, sp.Rational(1, 2)]:
        S = S_of(U)
        HZ = H * Z
        rows = [S.row(kk) for kk in range(S.rows)] if S.rows else []
        for ii in range(q):
            rows.append(sp.Matrix([[sp.simplify(lam0 * H[ii, jj] - HZ[ii, jj]) for jj in range(k)]]))
        vals.append(sp.Matrix.vstack(*rows).rank())
    print(f"{tag:<8} ({s},{t},{u})   {v:<9} {str(vals):<10} {min(vals) >= dp}")
