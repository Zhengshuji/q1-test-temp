"""Certificate for attempt 805: 803's generic-point test looks at S_a, not C_a.

Data (the thin example of Paper V, Section VI(A)):
  k=4, t=2, d'=2, T=span(e1,e2), Z''=e1 e3^T,
  U = span(e1, (s, 1+t, 1, u)).
Here U Z'' = C e3, U + T = span(e1, e2, (s,1+t,1,u)), hence
  U compatible  <=>  e3 in U + T  <=>  u = 0.
So C_a is the proper hyperplane {u=0} of the stratum S_a (a=1), while the generic
point of S_a has u transcendental and is incompatible.  A test that only evaluates the
generic point of S_a therefore sees an incompatible point and cannot decide C_a <= B_a.

The script proves the equivalence symbolically and asserts the two facts.
"""

from __future__ import annotations

import sympy as sp

e = [sp.Matrix([[1 if j == i else 0 for j in range(4)]]) for i in range(4)]
T = sp.Matrix([[1, 0, 0, 0], [0, 1, 0, 0]])
Z = sp.zeros(4, 4)
Z[0, 2] = 1                     # e1 e3^T, row action e1 -> e3

s, t, u = sp.symbols("s t u")


def chart(sv, tv, uv):
    return sp.Matrix.vstack(e[0], sp.Matrix([[sv, 1 + tv, 1, uv]]))


def compatible(U):
    UT = sp.Matrix.vstack(U, T)
    return sp.Matrix.vstack(UT, U * Z).rank() == UT.rank()


def main() -> int:
    U = chart(s, t, u)
    assert U.rank() == 2
    assert sp.Matrix.vstack(U, T).rank() == 3, "thin: U + T must be proper"
    assert (U * Z).row(0) == e[2], "U Z'' must lie in C e3"
    assert (U * Z).rank() <= 1

    # compatibility equation: e3 = alpha e1 + beta e2 + gamma v
    alpha, beta, gamma = sp.symbols("alpha beta gamma")
    v = sp.Matrix([[s, 1 + t, 1, u]])
    expr = sp.expand(alpha * e[0] + beta * e[1] + gamma * v - e[2])
    eqs = list(expr)
    print("compatibility equations:", eqs)
    sol = sp.solve(eqs, [alpha, beta, gamma, u], dict=True)
    print("solutions:", sol)
    assert sol, "u=0 must be compatible"
    assert all(sp.simplify(item[u]) == 0 for item in sol), "compatibility must force u = 0"
    assert all(sp.simplify(item[gamma]) == 1 for item in sol)

    # concrete: u=0 compatible, u=1 incompatible
    assert compatible(chart(1, 2, 0)), "u=0 must be compatible"
    assert not compatible(chart(1, 2, 1)), "u=1 must be incompatible"
    print("C_a = {u=0} is a proper closed subset of the stratum; generic u is incompatible")
    print("PASS: 803's generic point of S_a is not in C_a")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
