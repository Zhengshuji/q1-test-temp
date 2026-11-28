"""Realisation of the thin-stratum probe (Paper V, open problem (A)).

Builds an actual system (A, C, L0) with n = 8, k = 4 and verifies, in exact arithmetic,
that the compressed data is

    T   = span{e1, e2}                 (t = 2)
    Z'' : e1 -> e3                     (Z''_{1,3} = 1, rest 0)      [Z'' != 0]
    U   = span{e1, e2 + e3}            (d' = 2, row space of H)
    U0  = span{e1}                     (s = 1)
    d' + t - k = 0 < s = 1             (thin)

and that U is *compatible* (U Z'' <= U + T, a genuine constraint: dim(U+T) = 3 < 4)
while the fibre is *feasible* (gcd of all 2-minors of lambda H - H Z'' - G' is 1).

This turns the conditional probe of attempt 801 into an unconditional counterexample to
"the thin stratum is always bad" in the case Z'' != 0 with compatibility a real constraint.

Construction: coordinates chosen so that K0 = ker[C; CA] = span{e1..e4};
N = [I4; 0], N2 = [0; I4]; C = [0 | (I2 | 0)];
A = [[Z'', 0], [R, B]] with R = e1, e2 placed in rows 7, 8 and B = e7, e8 in rows 5, 6.
"""
import itertools
import sympy as sp

lam, y1, y2, y3 = sp.symbols("lam y1 y2 y3")
n, k, q, dp = 8, 4, 3, 2

N = sp.Matrix.vstack(sp.eye(k), sp.zeros(n - k, k))
N2 = sp.Matrix.vstack(sp.zeros(k, n - k), sp.eye(n - k))

C = sp.zeros(2, n)
C[0, 4] = 1
C[1, 5] = 1

Z = sp.zeros(k, k)
Z[0, 2] = 1

R = sp.zeros(n - k, k)
R[2, 0] = 1
R[3, 1] = 1

A = sp.zeros(n, n)
A[:k, :k] = Z
A[k:, :k] = R
A[4, 6] = 1
A[5, 7] = 1

H = sp.Matrix([[1, 0, 0, 0],
               [0, 1, 1, 0],
               [1, 1, 1, 0]])
U0 = sp.Matrix([[1, 0, 0, 0]])

L = sp.Matrix.hstack(H, sp.zeros(q, n - k))     # L N = H
L0 = L.row(0) * 1                                # first prescribed row

print("=== construction")
stack = sp.Matrix.vstack(C, C * A)
K0m = sp.Matrix.hstack(*stack.nullspace())
print("  rank[C;CA] =", stack.rank(), "= n-k:", (stack.rank() == n - k))
print("  ker[C;CA] = col(N):", sp.Matrix.hstack(N, K0m).rank() == k)
AN = A * N
Zpp = sp.Matrix.hstack(sp.eye(k), sp.zeros(k, n - k)) * AN
Tmat = sp.Matrix.hstack(sp.zeros(n - k, k), sp.eye(n - k)) * AN
print("  Z'' = P1 A N:", Zpp == Z, "  nonzero:", Zpp != sp.zeros(k, k))
print("  T = row(P2 A N):", Tmat.rank() == 2)
print("  L N = H:", (L * N) == H, "   rank[L;C] =", sp.Matrix.vstack(L, C).rank(), "<= n")

print("=== compressed data and thin-ness")
HZ = H * Zpp
UT = sp.Matrix.vstack(H, Tmat)
print("  dim U =", H.rank(), " dim T =", Tmat.rank(), " dim(U+T) =", UT.rank(),
      " a =", H.rank() + Tmat.rank() - UT.rank())
print("  compatibility U Z'' <= U + T:", sp.Matrix.vstack(UT, H * Zpp).rank() == UT.rank())
print("  s = dim(U0 cap T) =", U0.rank() + Tmat.rank() - sp.Matrix.vstack(U0, Tmat).rank())
print("  thin: d'+t-k =", dp + Tmat.rank() - k, " < s =",
      U0.rank() + Tmat.rank() - sp.Matrix.vstack(U0, Tmat).rank())

print("=== fibre and criterion")
Tbasis = sp.Matrix.vstack(*[Tmat.row(i) for i in range(Tmat.rows)
                            if Tmat.row(i).norm() != 0])
NU = sp.Matrix.hstack(*H.nullspace())
for i in range(q):
    off = HZ.row(i)
    a1, a2 = sp.symbols(f"a1_{i} a2_{i}")
    x = a1 * Tbasis.row(0) + a2 * Tbasis.row(1)
    print(f"  row {i}: H_i Z'' = {list(off)} -> fibre params",
          sp.solve(list((x + off) * NU), [a1, a2], dict=True))

G = sp.Matrix([[y1, 1, 0, 0],
               [y2, 0, 0, 0],
               [y3, 1, 0, 0]])
P = lam * H - HZ - G
minors = [sp.expand(P[list(r), list(c)].det())
          for r in itertools.combinations(range(q), dp)
          for c in itertools.combinations(range(k), dp)]
nz = [m for m in minors if m != 0]
gl = sp.gcd_list(nz)
g = gl[0] if isinstance(gl, list) else gl
print("  nonzero 2-minors:", len(nz), "of", len(minors))
print("  gcd =", sp.factor(g), " -> degree in lam =",
      sp.degree(sp.Poly(g, lam)) if g != 0 else "all zero")
print("  FEASIBLE:", g != 0 and sp.degree(sp.Poly(g, lam)) == 0)
