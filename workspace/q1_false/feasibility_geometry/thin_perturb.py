"""Perturbation scan: is "the whole thin stratum is feasible" stable?

Base instance (attempts/801): k=4, q=3, d'=2, t=2, T = span{e1,e2},
    Z'' = e1 e3^T,  H = rows e1^T, (e2+e3)^T, (e1+e2+e3)^T,
chart  U(s,t,u) = span{ e1, (s, 1+t, 1, u) }  (thin: a = 1, U > U0).

We perturb Z'' and H and, for every chart point that is compatible, ask whether it is feasible.
The question: can a perturbation produce a thin stratum whose compatible points are ALL bad?

SAMPLING ONLY across perturbations and chart points -> [初步验证].
"""
import itertools
import sympy as sp

lam = sp.Symbol("lam")
k, q, dp = 4, 3, 2
e = [sp.Matrix([[1 if j == i else 0 for j in range(4)]]) for i in range(4)]
Tmat = sp.Matrix([[1, 0, 0, 0], [0, 1, 0, 0]])

H_base = sp.Matrix([[1, 0, 0, 0], [0, 1, 1, 0], [1, 1, 1, 0]])
Z_base = sp.zeros(4, 4)
Z_base[0, 2] = 1


def chart(s, t, u):
    return sp.Matrix.vstack(e[0], sp.Matrix([[s, 1 + t, 1, u]]))


def analyse(H, Z, grid=(-1, 0, 1, 2)):
    HZ = H * Z
    comp_pts, feas_pts = [], []
    for s in grid:
        for t in grid:
            for u in grid:
                U = chart(s, t, u)
                UT = sp.Matrix.vstack(U, Tmat)
                if sp.Matrix.vstack(UT, U * Z).rank() != UT.rank():
                    continue
                comp_pts.append((s, t, u))
                NU = U.nullspace()
                NU = sp.Matrix.hstack(*NU) if NU else sp.zeros(k, 0)
                rows = []
                ok = True
                for i in range(q):
                    a1, a2 = sp.symbols(f"a1_{i} a2_{i}")
                    x = a1 * Tmat.row(0) + a2 * Tmat.row(1)
                    sol = sp.solve(list(sp.expand((x + HZ.row(i)) * NU)), [a1, a2], dict=True)
                    if not sol:
                        ok = False
                        break
                    s_ = sol[0]
                    base = sp.expand(s_.get(a1, 0) * Tmat.row(0) + s_.get(a2, 0) * Tmat.row(1))
                    rows.append(sp.expand(base + sp.Symbol(f"y{i}") * e[0]))
                if not ok:
                    continue
                P = lam * H - HZ - sp.Matrix.vstack(*rows)
                ms = [sp.expand(P[list(r), list(c)].det())
                      for r in itertools.combinations(range(q), dp)
                      for c in itertools.combinations(range(k), dp)]
                ms = [m for m in ms if m != 0]
                if not ms:
                    continue
                g = sp.gcd_list(ms)
                g = g[0] if isinstance(g, list) else g
                if g != 0 and sp.degree(sp.Poly(g, lam)) == 0:
                    feas_pts.append((s, t, u))
    return comp_pts, feas_pts


def report(tag, H, Z):
    comp, feas = analyse(H, Z)
    print(f"{tag:<38} compatible {len(comp):>3}   feasible {len(feas):>3}"
          f"   {'ALL FEASIBLE' if comp and len(comp) == len(feas) else ('some bad' if comp else 'no compat pts')}")


print("grid: s,t,u in {-1,0,1,2}")
report("base", H_base, Z_base)

# perturbations of Z''
for (i, j) in [(0, 3), (1, 2), (1, 3), (2, 3), (0, 1), (3, 2), (2, 0)]:
    Z = Z_base.copy()
    Z[i, j] += 1
    report(f"Z'' += e{i+1} e{j+1}^T", H_base, Z)

# perturbations of H
H2 = sp.Matrix([[1, 0, 0, 0], [0, 1, 1, 0], [1, 2, 1, 0]])
report("H row3 = e1 + 2 e2 + e3", H2, Z_base)
H3 = sp.Matrix([[1, 0, 0, 0], [0, 1, 1, 0], [1, 1, 2, 0]])
report("H row3 = e1 + e2 + 2 e3", H3, Z_base)
H4 = sp.Matrix([[1, 0, 0, 0], [0, 1, 1, 0], [1, 1, 0, 1]])
report("H row3 = e1 + e2 + e4", H4, Z_base)
