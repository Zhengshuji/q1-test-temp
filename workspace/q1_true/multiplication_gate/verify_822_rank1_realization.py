#!/usr/bin/env python3
"""Certificate for 822: explicit W != 0 rank-one escape in q1.

n=4, q=2, L0=0.  H = L N = u v^T,  H_A = L A N = a v^T with a not in span{u}.
Checks (5a) and (5b) on the raw matrices.
"""
import sympy as sp

n = 4
A = sp.zeros(n, n)
A[2, 0] = 1
A[3, 1] = 1
C = sp.zeros(2, n)
C[0, 2] = 1
C[1, 3] = 1
L = sp.Matrix([[1, 1, 0, 0], [0, 0, 1, 1]])
N = sp.Matrix([[1, 0], [0, 1], [0, 0], [0, 0]])

LA = L * A
CA = C * A
stack = sp.Matrix.vstack(LA, L, CA, C)
base = sp.Matrix.vstack(L, CA, C)
assert stack.rank() == base.rank() == 4, " (5a) fails"

for lam in [0, 1, 2, sp.Rational(1, 2), -3]:
    P = lam * L - LA
    assert sp.Matrix.vstack(P, CA, C).rank() == 4, f"(5b) fails at {lam}"

H = L * N
HA = L * A * N
u = sp.Matrix([1, 0])
v = sp.Matrix([1, 1])
a = sp.Matrix([0, 1])
assert H == u * v.T, "H != u v^T"
assert HA == a * v.T, "H_A != a v^T"
assert sp.Matrix.hstack(u, a).rank() == 2, "a in span{u}"

print("(5a): rank[LA;L;CA;C] = rank[L;CA;C] =", stack.rank())
print("(5b): rank[P;CA;C] = 4 for all sampled lambda")
print("H = u v^T, H_A = a v^T, a notin span{u}: OK")
