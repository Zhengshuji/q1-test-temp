"""Symbolic upgrade: the whole compatibility hyperplane of the thin stratum is feasible.

Instance (from attempts/801): k=4, q=3, d'=2, t=2,
    T = span{e1,e2},  Z'' = e1 e3^T,  U0 = span{e1},
chart  U(s,t) = span{ e1, (s, 1+t, 1, 0) }        (the compatibility locus u = 0),
    H = rows e1^T, (e2+e3)^T, (e1+e2+e3)^T.

Claim to certify symbolically over Q(s,t):
    the 2-minors of lambda H - H Z'' - G'  (G' in the fibre) have gcd 1 in Q(s,t)[lambda]
for every (s,t) in a nonempty (Zariski open) set of parameters, i.e. the whole hyperplane is
feasible, not just the sampled rational points.
"""
import itertools
import sympy as sp

lam, s, t = sp.symbols("lam s t")
y1, y2, y3 = sp.symbols("y1 y2 y3")

k, q, dp = 4, 3, 2
Z = sp.zeros(k, k)
Z[0, 2] = 1
H = sp.Matrix([[1, 0, 0, 0], [0, 1, 1, 0], [1, 1, 1, 0]])
HZ = H * Z
Tmat = sp.Matrix([[1, 0, 0, 0], [0, 1, 0, 0]])

e1 = sp.Matrix([[1, 0, 0, 0]])
w = sp.Matrix([[s, 1 + t, 1, 0]])
U = sp.Matrix.vstack(e1, w)

print("U =", [list(U.row(i)) for i in range(2)])
UT = sp.Matrix.vstack(U, Tmat)
print("rank(U+T) =", UT.rank(), " (want 3)")
print("compatible: rank[U+T; U Z''] =", sp.Matrix.vstack(UT, U * Z).rank(),
      " (want 3)")

# fibre row i: {x in T : x + H_i Z'' in U}
NU = U.nullspace()
NU = sp.Matrix.hstack(*NU) if NU else sp.zeros(k, 0)
print("nullspace basis of U:", [list(NU.col(j)) for j in range(NU.cols)])

rows = []
for i in range(q):
    off = HZ.row(i)
    a1, a2 = sp.symbols(f"a1_{i} a2_{i}")
    x = a1 * Tmat.row(0) + a2 * Tmat.row(1)
    eqs = list(sp.expand((x + off) * NU))
    sol = sp.solve(eqs, [a1, a2], dict=True)
    print(f"row {i}: H_i Z'' = {list(off)}  ->  fibre solution {sol}")
    s_ = sol[0] if sol else {}
    a1v = s_.get(a1, 0)
    a2v = s_.get(a2, 0)
    base = sp.expand(a1v * Tmat.row(0) + a2v * Tmat.row(1))
    rows.append(sp.expand(base + sp.Symbol(f"y{i}") * e1))

G = sp.Matrix.vstack(*rows)
print("fibre rows:")
for i in range(q):
    print("   F_%d:" % i, list(G.row(i)))

P = lam * H - HZ - G
minors = []
for r in itertools.combinations(range(q), dp):
    for c in itertools.combinations(range(k), dp):
        m = sp.expand(P[list(r), list(c)].det())
        if sp.simplify(m) != 0:
            minors.append(((r, c), sp.factor(m)))
print("nonzero 2-minors:", len(minors))
for rc, m in minors:
    print("   ", rc, ":", m)

# take two members and certify coprimality by a nonzero resultant in Q(s,t)
(m1_rc, m1), (m2_rc, m2) = minors[0], minors[2]
res = sp.factor(sp.resultant(sp.Poly(m1, lam), sp.Poly(m2, lam)))
print("\nresultant of", m1_rc, "and", m2_rc, "=", res)
print("nonzero (=> coprime over Q(s,t)):", sp.simplify(res) != 0)
print("nonzero on a nonempty open set, e.g. at (s,t)=(0,0):",
      sp.simplify(res.subs({s: 0, t: 0})) != 0)
