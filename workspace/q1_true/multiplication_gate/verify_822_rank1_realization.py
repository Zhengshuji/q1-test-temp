#!/usr/bin/env python3
"""Certificate for 822 (corrected instance, n=6).

Checks, on the raw matrices:
  * K0 = ker[C;CA] = im N  (this is what the old n=4 instance failed),
  * (5a) and (5b),
  * H = u v^T, H_A = a v^T with a not in span{u}.
The rank checks are necessary conditions, not a proof of the general criterion.
"""
import sympy as sp

n = 6
A = sp.zeros(n, n)
A[2, 0] = 1   # A e1 = e3
A[3, 1] = 1   # A e2 = e4
A[4, 2] = 1   # A e3 = e5
A[5, 3] = 1   # A e4 = e6
C = sp.zeros(2, n)
C[0, 4] = 1
C[1, 5] = 1
N = sp.zeros(n, 2)
N[0, 0] = 1
N[1, 1] = 1
L = sp.Matrix([[1, 1, 0, 0, 0, 0], [0, 0, 1, 1, 0, 0]])

CA = C * A
assert sp.Matrix.vstack(C, CA).rank() == 4, "dim K0 != 2"
assert sp.Matrix.vstack(C, CA) * N == sp.zeros(4, 2), "im N not in K0"
assert N.rank() == 2, "N not injective"
print("K0 = im N: OK (rank[C;CA] = 4, N rank 2)")

LA = L * A
stack = sp.Matrix.vstack(LA, L, CA, C)
base = sp.Matrix.vstack(L, CA, C)
assert stack.rank() == base.rank() == 5, "(5a) fails"
for lam in [0, 1, 2, sp.Rational(1, 2), -3]:
    assert sp.Matrix.vstack(lam * L - LA, CA, C).rank() == 5, f"(5b) fails at {lam}"

H = L * N
HA = L * A * N
u = sp.Matrix([1, 0]); v = sp.Matrix([1, 1]); a = sp.Matrix([0, 1])
assert H == u * v.T and HA == a * v.T
assert sp.Matrix.hstack(u, a).rank() == 2, "a in span{u}"
print("(5a) 5=5; (5b) 5=5; H=uv^T, H_A=av^T, a notin span{u}: OK")
