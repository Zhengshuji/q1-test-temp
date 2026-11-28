"""Structure of the feasible locus inside the thin stratum, for the realised example.

System: n=8, k=4 (as in thin_realise.py), compressed data
    T = span{e1,e2},  Z'' = e1 e3^T,  U0 = span{e1}.
Chart inside the thin stratum (a = dim(U cap T) = 1):
    U(s,t,u) = span{ e1 , w },   w = e2 + e3 + s e1 + t e2 + u e4 .
For every (s,t,u) in the chart: dim(U cap T) = 1 and U > U0, so we stay in the thin stratum
(d' + t - k = 0 < s = 1).

For each chart point we test
    (i)  compatibility  U Z'' <= U + T,
    (ii) feasibility    deg_lam gcd(all 2-minors of lam H - H Z'' - G') = 0  for some G' in F_U,
by computing the fibre and the gcd exactly with sympy.

Output: a table over a rational grid.  SAMPLING ONLY -> [初步验证], not a proof.
"""
import itertools
import sympy as sp

lam = sp.Symbol("lam")
k, q, dp = 4, 3, 2
Z = sp.zeros(k, k)
Z[0, 2] = 1
H = sp.Matrix([[1, 0, 0, 0], [0, 1, 1, 0], [1, 1, 1, 0]])
HZ = H * Z
Tmat = sp.Matrix([[1, 0, 0, 0], [0, 1, 0, 0]])
e1 = sp.Matrix([[1, 0, 0, 0]])


def chart_point(s, t, u):
    w = sp.Matrix([[s, 1 + t, 1, u]])
    return sp.Matrix.vstack(e1, w)


def compatible(U):
    UT = sp.Matrix.vstack(U, Tmat)
    return sp.Matrix.vstack(UT, U * Z).rank() == UT.rank()


def feasible(U):
    """fibre rows, then gcd of the 2-minors, at a generic fibre point."""
    HZloc = H * Z
    if not compatible(U):
        return None
    NU = U.nullspace()
    NU = sp.Matrix.hstack(*NU) if NU else sp.zeros(k, 0)
    Tb = sp.Matrix.vstack(*[Tmat.row(i) for i in range(2)])
    # fibre row i: {x in T : x + (H_i Z'') in U}
    sols = []
    for i in range(q):
        off = HZloc.row(i)
        a1, a2 = sp.symbols(f"a1_{i} a2_{i}")
        x = a1 * Tb.row(0) + a2 * Tb.row(1)
        eqs = list((x + off) * NU)
        s_ = sp.solve(eqs, [a1, a2], dict=True)
        if not s_:
            return False
        sols.append(s_[0])
    ys = sp.symbols(f"y0:{q}")
    rows = []
    for i in range(q):
        a1v = sols[i].get(sp.symbols(f"a1_{i}"), 0)
        a2v = sols[i].get(sp.symbols(f"a2_{i}"), 0)
        x = a1v * Tb.row(0) + a2v * Tb.row(1)
        # add the parameter along T cap U
        TU = sp.Matrix.vstack(*[v.T for v in (U.T * Tmat.T).columnspace()]).T if False else None
        rows.append(x + ys[i] * e1)
    G = sp.Matrix.vstack(*rows)
    P = lam * H - HZloc - G
    ms = []
    for r in itertools.combinations(range(q), dp):
        for c in itertools.combinations(range(k), dp):
            m = sp.expand(P[list(r), list(c)].det())
            if m != 0:
                ms.append(m)
    if not ms:
        return False
    g = sp.gcd_list(ms)
    g = g[0] if isinstance(g, list) else g
    return g != 0 and sp.degree(sp.Poly(g, lam)) == 0


print(" s  t  u | compatible | feasible")
vals = [0, 1, 2, -1, 3]
n = 0
comp = 0
feas = 0
for s in vals:
    for t in vals:
        for u in vals:
            U = chart_point(s, t, u)
            c = compatible(U)
            f = feasible(U) if c else None
            n += 1
            if c:
                comp += 1
            if f:
                feas += 1
            print(f"{s:>2} {t:>2} {u:>2} | {str(c):>10} | {f}")
print(f"\npoints: {n}, compatible: {comp}, feasible: {feas}")
