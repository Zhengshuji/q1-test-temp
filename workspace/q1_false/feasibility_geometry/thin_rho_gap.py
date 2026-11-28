"""Certificate for attempt 806: 802/803's rho criterion is only sufficient.

Data: k=4, q=3, d'=2, t=2, T=span(e1,e2), Z''=diag(0,0,1,0),
      H = rows (e1, e2+e3, e1+e2+e3), U = row H.
Then a=dim(U cap T)=1 and d'+t-k = 0 < a = 1 < 2 = d': a strict thin stratum.
U is compatible: UZ'' = C e3 is contained in U+T = span(e1,e2,e3).

The rho criterion of 802/803 says: U is bad iff there is lambda with
    rho(lambda) = dim span(T cap U, {lambda H_i - H_i Z''}) < d'.
Here rho(0)=rho(1)=2=d', so the criterion declares U feasible.  But the fibre is

    G = [[c0,0,0,0],[c1,1,0,0],[c2,1,0,0]],

and at lambda=1 every row of P(1)=H-HZ''-G lies in C e1, so rank P(1)=1<2 for
every point of the fibre: U is bad.  The gcd of the 2-minors is lambda-1.
"""

from __future__ import annotations

import itertools

import sympy as sp

import fibre

LAM = sp.symbols("lambda")


def main() -> int:
    H = sp.Matrix([[1, 0, 0, 0], [0, 1, 1, 0], [1, 1, 1, 0]])
    T = sp.Matrix([[1, 0, 0, 0], [0, 1, 0, 0]])
    Z = sp.diag(0, 0, 1, 0)
    d = H.rank()
    assert d == 2, "d' must be 2"
    assert H.rank() + T.rank() - sp.Matrix.vstack(H, T).rank() == 1, "a must be 1"

    # compatibility: UZ'' subset U+T
    UT = sp.Matrix.vstack(H, T)
    assert sp.Matrix.vstack(UT, H * Z).rank() == UT.rank(), "U must be compatible"

    # fibre and the true badness
    G, _ = fibre.fibre(H, Z, T)
    assert G is not None, "the fibre must be nonempty"
    deg, g = fibre.inner_deg(H, Z, G)
    assert deg == 1 and sp.expand(g - (LAM - 1)) == 0, f"expected lambda-1, got {g}"

    # every row of P(1) lies in C e1
    P1 = sp.expand((LAM * H - H * Z - G).subs(LAM, 1))
    for i in range(P1.rows):
        for j in range(1, 4):
            assert sp.simplify(P1[i, j]) == 0, f"row {i} leaves C e1 at lambda=1"
    assert P1.rank() == 1, "P(1) must have rank 1"
    minors = [sp.expand(P1[list(r), list(c)].det())
              for r in itertools.combinations(range(3), d)
              for c in itertools.combinations(range(4), d)]
    assert all(m == 0 for m in minors), "all 2-minors must vanish at lambda=1"
    print("true badness: gcd lambda-1, rank P(1)=1 < d'=2 for every fibre point")

    # the rho criterion at the two eigenvalues
    S = sp.Matrix([[1, 0, 0, 0]])       # T cap U = C e1
    rho = {}
    for lv in (0, 1):
        M = sp.Matrix.vstack(S, H * (lv * sp.eye(4) - Z))
        rho[lv] = M.rank()
        print(f"rho({lv}) = {rho[lv]}")
    assert all(r >= d for r in rho.values()), "no rho < d'"
    print("rho criterion declares feasible, but U is bad -> the criterion is only sufficient")
    print("PASS: 802/803's rho criterion is not necessary")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
