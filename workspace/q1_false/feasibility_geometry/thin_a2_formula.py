"""a = 2, d' = 3: express badness through the two intersection numbers.

For an idempotent Z'' = P and a point U with S = T cap U, the general criterion is

    bad  <=>  exists lam in spec(P): dim span(S, U(lam I - P)) < d',

and the span dimension is computed by the standard formula

    dim span(S, U(lam I - P)) = dim S + dim U(lam I - P) - dim( S cap U(lam I - P) ),
    dim U(lam I - P)          = d' - dim( U cap ker(lam I - P) ).

So badness is decided by two intersection numbers per eigenvalue.  This script checks the formula
against the direct fibre computation at a = 2, d' = 3.
"""
import itertools
import sympy as sp

lam = sp.Symbol("lam")
k, q, dp, tdim = 5, 4, 3, 3
Tmat = sp.Matrix([[1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0]])
e1 = sp.Matrix([[1, 0, 0, 0, 0]])
e2 = sp.Matrix([[0, 1, 0, 0, 0]])
ys = sp.symbols("y0:12")


def build(a1, a2, g, d):
    w = sp.Matrix([[a1, a2, 1, g, d]])
    U = sp.Matrix.vstack(e1, e2, w)
    H = sp.Matrix.vstack(e1, e2, w, sp.expand(e1 + e2 + w))
    return U, H


def S_of(U):
    rows = [Tmat.row(j) for j in range(tdim)
            if sp.Matrix.vstack(U, Tmat.row(j)).rank() == U.rank()]
    return sp.Matrix.vstack(*rows) if rows else sp.zeros(0, k)


def fibre_bad(Z, U, H):
    HZ = H * Z
    NU = U.nullspace()
    NU = sp.Matrix.hstack(*NU) if NU else sp.zeros(k, 0)
    S = S_of(U)
    rows, yi = [], 0
    for i in range(q):
        a = sp.symbols(f"u0:{tdim}")
        x = a[0] * Tmat.row(0)
        for j in range(1, tdim):
            x = x + a[j] * Tmat.row(j)
        A, b = sp.linear_eq_to_matrix([sp.expand(e) for e in list((x + HZ.row(i)) * NU)], list(a))
        try:
            sol, _ = A.gauss_jordan_solve(-b)
        except ValueError:
            return None
        xp = sol[0] * Tmat.row(0)
        for j in range(1, tdim):
            xp = xp + sol[j] * Tmat.row(j)
        row = sp.expand(xp)
        for j in range(S.rows):
            row = sp.expand(row + ys[yi] * S.row(j))
            yi += 1
        rows.append(row)
    P = lam * H - HZ - sp.Matrix.vstack(*rows)
    ms = [sp.expand(P[list(r), list(c)].det())
          for r in itertools.combinations(range(q), dp)
          for c in itertools.combinations(range(k), dp)]
    ms = [m for m in ms if m != 0]
    if not ms:
        return True
    g = sp.gcd_list(ms)
    g = g[0] if isinstance(g, list) else g
    return sp.degree(sp.Poly(g, lam)) > 0


def formula_bad(P, U):
    """bad via the two intersection numbers, for spec(P) subset of {0,1}."""
    S = S_of(U)
    dS = S.rank()
    for lam0 in (0, 1):
        M = lam0 * sp.eye(k) - P
        UM = sp.expand(U * M)
        dUM = UM.rank()
        # dim(S cap UM)
        both = sp.Matrix.vstack(S, UM)
        dcap = dS + dUM - both.rank()
        if dS + dUM - dcap < dp:
            return True
    return False


Zs = {}
P1 = sp.zeros(k, k)
for i in range(3):
    P1[i, i] = 1
Zs["diag(1,1,1,0,0)"] = P1
P2 = sp.zeros(k, k)
for i in (0, 1, 4):
    P2[i, i] = 1
Zs["diag(1,1,0,0,1)"] = P2

grid = [(a1, a2, g, d) for a1 in (0, 1) for a2 in (0, 1) for g in (-1, 0, 1) for d in (-1, 0, 1)]
for tag, P in Zs.items():
    comp = bad = ok = mm = 0
    for (a1, a2, g, d) in grid:
        U, H = build(a1, a2, g, d)
        UT = sp.Matrix.vstack(U, Tmat)
        if sp.Matrix.vstack(UT, U * P).rank() != UT.rank():
            continue
        if S_of(U).rank() != 2:
            continue
        b = fibre_bad(P, U, H)
        if b is None:
            continue
        comp += 1
        bad += 1 if b else 0
        pred = formula_bad(P, U)
        ok += 1 if pred == b else 0
        mm += 0 if pred == b else 1
    print(f"{tag:<18} compatible {comp}, bad {bad}: intersection-formula match {ok}, mismatch {mm}")
