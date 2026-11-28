"""Path 2: coordinate-projection Z'' and the combinatorial shape of "whole stratum bad".

Take Z''_S = diag(1_S), i.e. the projection onto the coordinate subset S (row action v -> v|_S).
For the thin chart U(s,t,u) = span{e1, (s,1+t,1,u)} with H rebuilt from U, we count compatible /
feasible / bad points and look for a combinatorial pattern in S.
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


def test(Z, s, t, u):
    U, H = build(s, t, u)
    UT = sp.Matrix.vstack(U, Tmat)
    if sp.Matrix.vstack(UT, U * Z).rank() != UT.rank():
        return "incompatible"
    HZ = H * Z
    NU = U.nullspace()
    NU = sp.Matrix.hstack(*NU) if NU else sp.zeros(k, 0)
    rows = []
    for i in range(q):
        a1, a2 = sp.symbols(f"a1_{i} a2_{i}")
        x = a1 * Tmat.row(0) + a2 * Tmat.row(1)
        A, b = sp.linear_eq_to_matrix([sp.expand(e) for e in list((x + HZ.row(i)) * NU)], [a1, a2])
        try:
            sol, _ = A.gauss_jordan_solve(-b)
        except ValueError:
            return "empty"
        xp = sp.expand(sol[0] * Tmat.row(0) + sol[1] * Tmat.row(1))
        rows.append(sp.expand(xp + ys[i] * e1))
    P = lam * H - HZ - sp.Matrix.vstack(*rows)
    ms = [sp.expand(P[list(r), list(c)].det())
          for r in itertools.combinations(range(q), dp)
          for c in itertools.combinations(range(k), dp)]
    ms = [m for m in ms if m != 0]
    if not ms:
        return "bad"
    g = sp.gcd_list(ms)
    g = g[0] if isinstance(g, list) else g
    return "feasible" if sp.degree(sp.Poly(g, lam)) == 0 else "bad"


grid = [(s, t, u) for s in (0, 1, 2) for t in (-1, 0, 1, 2) for u in (-1, 0, 1)]
print(f"{len(grid)} chart points;  Z''_S = diag(1_S)\n")
print(f"{'S':<12} {'compat':>6} {'feas':>5} {'bad':>4}   verdict")
for mask in range(16):
    S = [i + 1 for i in range(4) if mask >> i & 1]
    Z = sp.zeros(4, 4)
    for i in range(4):
        if mask >> i & 1:
            Z[i, i] = 1
    comp = feas = bad = 0
    for (s, t, u) in grid:
        r = test(Z, s, t, u)
        if r == "incompatible":
            continue
        comp += 1
        if r == "feasible":
            feas += 1
        elif r == "bad":
            bad += 1
    if comp == 0:
        verdict = "no compat pts"
    elif bad == comp:
        verdict = "ALL BAD"
    elif feas == comp:
        verdict = "ALL FEASIBLE"
    else:
        verdict = "mixed"
    print(f"{str(S):<12} {comp:>6} {feas:>5} {bad:>4}   {verdict}")
