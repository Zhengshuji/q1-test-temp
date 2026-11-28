"""Round 15: does the rho-criterion still hold when a = dim(U cap T) >= 2?

Larger thin instance:
    k = 5, t = 3, d' = 3, q = 4,  T = span{e1,e2,e3},  U0 = span{e1,e2} (s = 2),
    chart  U = span{ e1, e2, w },  w = e3 + a1 e1 + a2 e2 + g e4 + d e5,
so that dim(U cap T) = 2 for (g,d) != (0,0), and thin means d' + t - k = 1 < s = 2.
H = rows (e1, e2, w, e1 + e2 + w): q = 4, rank 3 = d', row H = U.

For several Z'' (5x5) we compare
    (a) the fibre-level verdict      (gcd over Q(lam) of the 3-minors of lam H - H Z'' - G')
    (b) the finite rho-criterion     (gcd degree of the 3-minors of [T cap U ; lam H - H Z''])
"""
import itertools
import sympy as sp

lam = sp.Symbol("lam")
k, q, dp, tdim = 5, 4, 3, 3
Tmat = sp.Matrix([[1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0]])
e1 = sp.Matrix([[1, 0, 0, 0, 0]])
e2 = sp.Matrix([[0, 1, 0, 0, 0]])
ys = sp.symbols("y0:8")


def build(a1, a2, g, d):
    w = sp.Matrix([[a1, a2, 1, g, d]])
    U = sp.Matrix.vstack(e1, e2, w)
    H = sp.Matrix.vstack(e1, e2, w, sp.expand(e1 + e2 + w))
    return U, H


def S_basis(U):
    rows = [Tmat.row(i) for i in range(tdim)
            if sp.Matrix.vstack(U, Tmat.row(i)).rank() == U.rank()]
    return sp.Matrix.vstack(*rows) if rows else sp.zeros(0, k)


def fibre_verdict(Z, U, H):
    HZ = H * Z
    NU = U.nullspace()
    NU = sp.Matrix.hstack(*NU) if NU else sp.zeros(k, 0)
    S = S_basis(U)
    rows = []
    yidx = 0
    for i in range(q):
        # particular solution on T plus a basis of S
        a = sp.symbols(f"a0:{tdim}")
        x = a[0] * Tmat.row(0)
        for j in range(1, tdim):
            x = x + a[j] * Tmat.row(j)
        A, b = sp.linear_eq_to_matrix(
            [sp.expand(e) for e in list((x + HZ.row(i)) * NU)], list(a))
        try:
            sol, _ = A.gauss_jordan_solve(-b)
        except ValueError:
            return "incompatible"
        xp = sol[0] * Tmat.row(0)
        for j in range(1, tdim):
            xp = xp + sol[j] * Tmat.row(j)
        xp = sp.expand(xp)
        row = xp
        for j in range(S.rows):
            row = sp.expand(row + ys[yidx] * S.row(j))
            yidx += 1
        rows.append(row)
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


def rho_verdict(Z, U, H):
    S = S_basis(U)
    HZ = H * Z
    rows = ([S.row(i) for i in range(S.rows)] if S.rows else []) + \
           [sp.Matrix([[sp.expand(lam * H[i, j] - HZ[i, j]) for j in range(k)]]) for i in range(q)]
    M = sp.Matrix.vstack(*rows)
    n = M.rows
    ms = []
    for rr in itertools.combinations(range(n), dp):
        for cc in itertools.combinations(range(k), dp):
            m = sp.expand(M[list(rr), list(cc)].det())
            if m != 0:
                ms.append(m)
    if not ms:
        return "bad"
    g = sp.gcd_list(ms)
    g = g[0] if isinstance(g, list) else g
    return "feasible" if sp.degree(sp.Poly(g, lam)) == 0 else "bad"


chart = (1, 1, 1, 0)       # a1=1, a2=1, g=1, d=0  -> (g,d) != (0,0) so a = 2
U, H = build(*chart)
print("U =", [list(U.row(i)) for i in range(3)])
print("a = dim(U cap T) =", Tmat.rank() + U.rank() - sp.Matrix.vstack(Tmat, U).rank(),
      "   d'+t-k =", dp + tdim - k)
print(f"\n{'Z\u2032\u2032':<12} {'fibre verdict':<14} {'rho verdict':<12} agree?")
tests = [((0, 0), None), ((0, 1), None), ((0, 3), None), ((0, 4), None),
         ((1, 0), None), ((3, 4), None)]
for (i, j), _ in tests:
    Z = sp.zeros(k, k)
    Z[i, j] = 1
    v1 = fibre_verdict(Z, U, H)
    v2 = rho_verdict(Z, U, H)
    print(f"e{i+1} e{j+1}^T     {v1:<14} {v2:<12} {v1 == v2}")
