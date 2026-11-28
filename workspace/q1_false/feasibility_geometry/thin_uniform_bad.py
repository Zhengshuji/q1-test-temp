"""Uniform-badness certificate for the all-bad thin stratum (Z'' = e1 e1^T).

Paper V, Proposition 11: U is *uniformly* bad iff the coefficient family {q_{I,m}} has a common
root lambda_0, i.e. iff there is a single lambda_0 at which every d'-minor vanishes identically in
the fibre parameters.

Here we check, for the chart point (s,t,u) = (1,1,0) with H rebuilt from U, whether such a
lambda_0 exists for Z'' = e_1 e_1^T.  If it does, the "whole stratum is bad" statement is certified
by Proposition 11 rather than by the sampling of attempts/802.
"""
import itertools
import sympy as sp

lam = sp.Symbol("lam")
k, q, dp = 4, 3, 2
Tmat = sp.Matrix([[1, 0, 0, 0], [0, 1, 0, 0]])
e1 = sp.Matrix([[1, 0, 0, 0]])

u1 = e1
u2 = sp.Matrix([[1, 2, 1, 0]])            # s = 1, t = 1, u = 0
U = sp.Matrix.vstack(u1, u2)
H = sp.Matrix.vstack(u1, u2, sp.expand(u1 + u2))
Z = sp.zeros(4, 4)
Z[0, 0] = 1
HZ = H * Z

print("U rows:", [list(U.row(i)) for i in range(2)])
NU = U.nullspace()
NU = sp.Matrix.hstack(*NU) if NU else sp.zeros(k, 0)

# fibre rows: x in T with x + H_i Z'' in U
ys = sp.symbols("y0:3")
rows = []
for i in range(q):
    a1, a2 = sp.symbols(f"a1_{i} a2_{i}")
    x = a1 * Tmat.row(0) + a2 * Tmat.row(1)
    A, b = sp.linear_eq_to_matrix(list(sp.expand((x + HZ.row(i)) * NU)), [a1, a2])
    sol, _ = A.gauss_jordan_solve(-b)
    xpart = sp.expand(sol[0] * Tmat.row(0) + sol[1] * Tmat.row(1))
    rows.append(sp.expand(xpart + ys[i] * e1))
G = sp.Matrix.vstack(*rows)
print("fibre rows:", [list(G.row(i)) for i in range(q)])

P = lam * H - HZ - G
minors = [sp.expand(P[list(r), list(c)].det())
          for r in itertools.combinations(range(q), dp)
          for c in itertools.combinations(range(k), dp)]
nz = [m for m in minors if m != 0]
print("nonzero minors:", len(nz))

print("\nevaluation at candidate lambda_0 (all must vanish identically in y):")
for lam0 in [0, 1, 2, -1]:
    vals = [sp.simplify(m.subs(lam, lam0)) for m in nz]
    allzero = all(sp.simplify(v) == 0 for v in vals)
    print(f"  lambda_0 = {lam0:>2}: all vanish identically = {allzero}")
    if not allzero:
        print("     surviving:", [v for v in vals if sp.simplify(v) != 0][:3])
