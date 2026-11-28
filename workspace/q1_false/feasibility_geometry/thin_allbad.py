"""The bad thin stratum: Z'' = e1 e3^T + e2 e4^T.

Same k=4, q=3, d'=2, t=2, T = span{e1,e2}, H = rows e1^T, (e2+e3)^T, (e1+e2+e3)^T,
chart U(s,t,u) = span{ e1, (s, 1+t, 1, u) }.

The perturbation scan found that here the compatible points of the chart are ALL bad.
This script prints the compatible points and the gcd of the minors at each, exactly.
"""
import itertools
import sympy as sp

lam = sp.Symbol("lam")
k, q, dp = 4, 3, 2
Tmat = sp.Matrix([[1, 0, 0, 0], [0, 1, 0, 0]])
e1 = sp.Matrix([[1, 0, 0, 0]])

H = sp.Matrix([[1, 0, 0, 0], [0, 1, 1, 0], [1, 1, 1, 0]])
Z = sp.zeros(4, 4)
Z[0, 2] = 1
Z[1, 3] = 1
HZ = H * Z
print("Z'' =", [list(Z.row(i)) for i in range(4)])
print("H Z'' =", [list(HZ.row(i)) for i in range(q)])


def analyse(s, t, u):
    U = sp.Matrix.vstack(e1, sp.Matrix([[s, 1 + t, 1, u]]))
    UT = sp.Matrix.vstack(U, Tmat)
    comp = sp.Matrix.vstack(UT, U * Z).rank() == UT.rank()
    if not comp:
        return None
    NU = U.nullspace()
    NU = sp.Matrix.hstack(*NU) if NU else sp.zeros(k, 0)
    rows = []
    for i in range(q):
        a1, a2 = sp.symbols(f"a1_{i} a2_{i}")
        x = a1 * Tmat.row(0) + a2 * Tmat.row(1)
        sol = sp.solve(list(sp.expand((x + HZ.row(i)) * NU)), [a1, a2], dict=True)
        if not sol:
            return "empty fibre"
        s_ = sol[0]
        base = sp.expand(s_.get(a1, 0) * Tmat.row(0) + s_.get(a2, 0) * Tmat.row(1))
        rows.append(sp.expand(base + sp.Symbol(f"y{i}") * e1))
    P = lam * H - HZ - sp.Matrix.vstack(*rows)
    ms = [sp.expand(P[list(r), list(c)].det())
          for r in itertools.combinations(range(q), dp)
          for c in itertools.combinations(range(k), dp)]
    ms = [m for m in ms if m != 0]
    if not ms:
        return "all minors zero"
    g = sp.gcd_list(ms)
    g = g[0] if isinstance(g, list) else g
    return sp.factor(g), sp.degree(sp.Poly(g, lam))


print("\ncompatible chart points (grid -1..2) and the gcd of their minors:")
ncomp = nbad = nfeas = 0
for s in (-1, 0, 1, 2):
    for t in (-1, 0, 1, 2):
        for u in (-1, 0, 1, 2):
            r = analyse(s, t, u)
            if r is None:
                continue
            ncomp += 1
            if isinstance(r, tuple) and r[1] == 0:
                nfeas += 1
                tag = "FEASIBLE"
            else:
                nbad += 1
                tag = "BAD"
            print(f"  (s,t,u)=({s:>2},{t:>2},{u:>2})  {tag}  gcd = {r[0] if isinstance(r, tuple) else r}")
print(f"\ncompatible {ncomp}, feasible {nfeas}, bad {nbad}")
