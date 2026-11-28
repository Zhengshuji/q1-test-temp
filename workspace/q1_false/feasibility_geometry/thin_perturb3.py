"""Perturbation scan (v3) — with the consistency constraint U = row H enforced.

Paper V fixes H and then studies U = row H; the chart therefore has to move H together with U.
(v2 varied U while keeping H, which violates U = row H and produces spurious "empty fibre" cases.)
For a chart point with basis rows (u1, u2) we take H = rows (u1, u2, u1 + u2), so that
row H = U, q = 3, rank H = 2 = d'.
"""
import itertools
import sympy as sp

lam = sp.Symbol("lam")
k, q, dp = 4, 3, 2
Tmat = sp.Matrix([[1, 0, 0, 0], [0, 1, 0, 0]])
e1 = sp.Matrix([[1, 0, 0, 0]])

Z_base = sp.zeros(4, 4)
Z_base[0, 2] = 1


def chart(s, t, u):
    u1 = sp.Matrix([[1, 0, 0, 0]])
    u2 = sp.Matrix([[s, 1 + t, 1, u]])
    return u1, u2


def H_from(U1, U2):
    return sp.Matrix.vstack(U1, U2, sp.expand(U1 + U2))


def fibre_rows(H, Z, U):
    HZ = H * Z
    NU = U.nullspace()
    NU = sp.Matrix.hstack(*NU) if NU else sp.zeros(k, 0)
    rows = []
    for i in range(q):
        off = HZ.row(i)
        a1, a2 = sp.symbols(f"a1_{i} a2_{i}")
        x = a1 * Tmat.row(0) + a2 * Tmat.row(1)
        eqs = [sp.expand(e) for e in list((x + off) * NU)]
        A, b = sp.linear_eq_to_matrix(eqs, [a1, a2])
        try:
            sol, _ = A.gauss_jordan_solve(-b)
        except ValueError:
            return False, None
        xpart = sp.expand(sol[0] * Tmat.row(0) + sol[1] * Tmat.row(1))
        rows.append(sp.expand(xpart + sp.Symbol(f"y{i}") * e1))
    return True, rows


def status(Z, s, t, u):
    U1, U2 = chart(s, t, u)
    U = sp.Matrix.vstack(U1, U2)
    H = H_from(U1, U2)
    UT = sp.Matrix.vstack(U, Tmat)
    if sp.Matrix.vstack(UT, U * Z).rank() != UT.rank():
        return "incompatible"
    ok, rows = fibre_rows(H, Z, U)
    if not ok:
        return "empty fibre"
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


def scan(tag, Z, grid=(-1, 0, 1, 2)):
    res = {}
    for s in grid:
        for t in grid:
            for u in grid:
                r = status(Z, s, t, u)
                res[r] = res.get(r, 0) + 1
    print(f"{tag:<34} {res}")


print("grid s,t,u in {-1,0,1,2}; 64 points per row;  H recomputed from U\n")
scan("base", Z_base)
for (i, j) in [(0, 3), (1, 2), (1, 3), (2, 3), (0, 1), (3, 2), (2, 0)]:
    Z = Z_base.copy()
    Z[i, j] += 1
    scan(f"Z'' += e{i+1} e{j+1}^T", Z)
