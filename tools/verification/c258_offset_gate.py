"""Offset invariant-gate instance: (5a) and (5b) coexist (attempt 258).

n=7, p=1, q=3.  S=span{e5,e6,e7}, Q=span{e1,e2,e3,e4}.
A on Q is diag(1,1,2,2); A e5 = e5 + e1 + e7 (offset line O=<e1>),
A e6 = A e7 = 0.  C=e7, L0=e6, so CA=e5 and L0A=0.

Rows
  l1 = (0,0,-1,-1,-1,1,1)
  l2 = (1,-1,-1,-1,-1,1,0)
satisfy (5a); the 2x2 minors of P=lambda H - H_A have gcd 1, so (5b) holds.

Run: python tools/verification/c258_offset_gate.py
"""
import itertools
import sympy as sp

lam = sp.symbols('lam')


def main():
    n = 7
    A = sp.zeros(n, n)
    A[0, 0] = 1
    A[1, 1] = 1
    A[2, 2] = 2
    A[3, 3] = 2
    A[4, 4] = 1
    A[0, 4] = 1      # offset e1
    A[6, 4] = 1      # CA = e5
    C = sp.Matrix([[0, 0, 0, 0, 0, 0, 1]])
    L0 = sp.Matrix([[0, 0, 0, 0, 0, 1, 0]])
    l1 = sp.Matrix([[0, 0, -1, -1, -1, 1, 1]])
    l2 = sp.Matrix([[1, -1, -1, -1, -1, 1, 0]])
    L = sp.Matrix.vstack(L0, l1, l2)
    CA = C * A
    S = sp.Matrix.vstack(L0, CA, C)
    print('rank S =', S.rank(), 'CA =', CA, 'L0A =', L0 * A)
    assert S.rank() == 3
    assert sp.expand(L0 * A) == sp.zeros(1, n)

    base = sp.Matrix.vstack(L, CA, C)
    full = sp.Matrix.vstack(L * A, L, CA, C)
    print('rank[LA;L;CA;C] =', full.rank(), 'rank[L;CA;C] =', base.rank())
    assert full.rank() == base.rank(), '(5a) should hold'

    K = sp.Matrix.vstack(C, CA).nullspace()
    N = sp.Matrix.hstack(*K)
    H = sp.expand(L * N)
    HA = sp.expand(L * A * N)
    P = sp.expand(lam * H - HA)
    print('rank H =', H.rank())
    print('P =', P)
    assert H.rank() >= 2

    mins = []
    for rs in itertools.combinations(range(3), 2):
        for cs in itertools.combinations(range(5), 2):
            mins.append(sp.expand(P.extract(rs, cs).det()))
    g = mins[0]
    for m in mins[1:]:
        g = sp.gcd(g, m)
    print('gcd of 2x2 minors =', sp.factor(g))
    assert sp.degree(sp.factor(g), lam) == 0
    print('PASS: offset instance satisfies (5a) and (5b)')


if __name__ == '__main__':
    main()
