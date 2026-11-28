"""Complete the picture: what happens at the two excluded parameters t=0 and t=-1?

For the realised example (attempts/801), compatibility is the hyperplane u=0 and every point
with t not in {0,-1} is feasible.  Here we check the two remaining lines of the hyperplane
by exact computation, to see whether they are bad or merely excluded by the certificate.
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


def check(s_val, t_val):
    U = sp.Matrix.vstack(e1, sp.Matrix([[s_val, 1 + t_val, 1, 0]]))
    UT = sp.Matrix.vstack(U, Tmat)
    comp = sp.Matrix.vstack(UT, U * Z).rank() == UT.rank()
    NU = U.nullspace()
    NU = sp.Matrix.hstack(*NU) if NU else sp.zeros(k, 0)
    rows = []
    for i in range(q):
        off = HZ.row(i)
        a1, a2 = sp.symbols(f"a1_{i} a2_{i}")
        x = a1 * Tmat.row(0) + a2 * Tmat.row(1)
        sol = sp.solve(list(sp.expand((x + off) * NU)), [a1, a2], dict=True)
        if not sol:
            return comp, None, "empty fibre"
        s_ = sol[0]
        base = sp.expand(s_.get(a1, 0) * Tmat.row(0) + s_.get(a2, 0) * Tmat.row(1))
        rows.append(sp.expand(base + sp.Symbol(f"y{i}") * e1))
    G = sp.Matrix.vstack(*rows)
    P = lam * H - HZ - G
    ms = []
    for r in itertools.combinations(range(q), dp):
        for c in itertools.combinations(range(k), dp):
            m = sp.expand(P[list(r), list(c)].det())
            if m != 0:
                ms.append(m)
    if not ms:
        return comp, None, "all minors zero"
    g = sp.gcd_list(ms)
    g = g[0] if isinstance(g, list) else g
    deg = sp.degree(sp.Poly(g, lam)) if g != 0 else None
    return comp, deg, f"gcd = {sp.factor(g)}"


print("  s   t | compat | deg_lam(gcd) | note")
for t_val in [0, -1]:
    for s_val in [0, 1, 2, 5]:
        comp, deg, note = check(s_val, t_val)
        print(f"{s_val:>3} {t_val:>3} | {str(comp):>6} | {str(deg):>12} | {note}")
