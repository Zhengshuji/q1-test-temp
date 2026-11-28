"""Robust fibre routine + perturbation scan (v2).

The previous version used sp.solve on the fibre equations, which silently returns [] for
consistent under-determined systems at degenerate parameters, producing a spurious "empty fibre".
Here the fibre row is obtained by a linear-algebra solve (gauss_jordan_solve): particular
solution + kernel directions, so a nonempty fibre is always detected.
"""
import itertools
import sympy as sp

lam = sp.Symbol("lam")
k, q, dp = 4, 3, 2
Tmat = sp.Matrix([[1, 0, 0, 0], [0, 1, 0, 0]])
e1 = sp.Matrix([[1, 0, 0, 0]])

H_base = sp.Matrix([[1, 0, 0, 0], [0, 1, 1, 0], [1, 1, 1, 0]])
Z_base = sp.zeros(4, 4)
Z_base[0, 2] = 1


def fibre_rows(H, Z, U):
    """Return (ok, rows) where row i is a generic point of T cap (U - H_i Z'')."""
    HZ = H * Z
    NU = U.nullspace()
    NU = sp.Matrix.hstack(*NU) if NU else sp.zeros(k, 0)
    rows = []
    for i in range(q):
        off = HZ.row(i)
        a1, a2 = sp.symbols(f"a1_{i} a2_{i}")
        x = a1 * Tmat.row(0) + a2 * Tmat.row(1)
        eqs = list(sp.expand((x + off) * NU))
        A, b = sp.linear_eq_to_matrix([sp.expand(e) for e in eqs], [a1, a2])
        try:
            sol, params = A.gauss_jordan_solve(-b)
        except ValueError:
            return False, None
        xpart = sp.expand((sol[0]) * Tmat.row(0) + (sol[1]) * Tmat.row(1))
        rows.append(sp.expand(xpart + sp.Symbol(f"y{i}") * e1))
    return True, rows


def status(H, Z, s, t, u):
    U = sp.Matrix.vstack(e1, sp.Matrix([[s, 1 + t, 1, u]]))
    UT = sp.Matrix.vstack(U, Tmat)
    if sp.Matrix.vstack(UT, U * Z).rank() != UT.rank():
        return "incompatible"
    ok, rows = fibre_rows(H, Z, U)
    if not ok:
        return "EMPTY FIBRE (impossible if compatible -> bug)"
    P = lam * H - H * Z - sp.Matrix.vstack(*rows)
    ms = [sp.expand(P[list(r), list(c)].det())
          for r in itertools.combinations(range(q), dp)
          for c in itertools.combinations(range(k), dp)]
    ms = [m for m in ms if m != 0]
    if not ms:
        return "all minors zero"
    g = sp.gcd_list(ms)
    g = g[0] if isinstance(g, list) else g
    d = sp.degree(sp.Poly(g, lam))
    return "feasible" if d == 0 else f"bad(deg={d})"


def scan(tag, H, Z, grid=(-1, 0, 1, 2)):
    res = {}
    for s in grid:
        for t in grid:
            for u in grid:
                r = status(H, Z, s, t, u)
                res[r] = res.get(r, 0) + 1
    comp = sum(v for key, v in res.items() if key not in ("incompatible",))
    feas = res.get("feasible", 0)
    print(f"{tag:<34} {res}")
    return comp, feas


print("grid s,t,u in {-1,0,1,2}; 64 points per row\n")
scan("base", H_base, Z_base)
for (i, j) in [(0, 3), (1, 2), (1, 3), (2, 3), (0, 1), (3, 2), (2, 0)]:
    Z = Z_base.copy()
    Z[i, j] += 1
    scan(f"Z'' += e{i+1} e{j+1}^T", H_base, Z)
for tag, H in [("H row3 = e1+2e2+e3", sp.Matrix([[1,0,0,0],[0,1,1,0],[1,2,1,0]])),
               ("H row3 = e1+e2+2e3", sp.Matrix([[1,0,0,0],[0,1,1,0],[1,1,2,0]])),
               ("H row3 = e1+e2+e4", sp.Matrix([[1,0,0,0],[0,1,1,0],[1,1,0,1]]))]:
    scan(tag, H, Z_base)
