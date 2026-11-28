"""Refined criterion for idempotent Z'' = P (a = 1, d' = 2).

rho(lam) = dim span( S , U(lam I - P) ),   S = T cap U.
At an eigenvalue:
    lam = 0:  U(0*I - P) = -U P,        dim = 2 - dim(U cap ker P)
    lam = 1:  U(1*I - P) =  U (I - P),  dim = 2 - dim(U cap im P)
so rho(lam) < 2  <=>  dim U(lam I - P) = 1 and that line equals S.

Claim: U bad  <=>  (dim U P = 1 and rowspace(UP) = S)  or  (dim U(I-P) = 1 and rowspace(U(I-P)) = S).
"""
import itertools
import sympy as sp

lam = sp.Symbol("lam")
k, q, dp = 4, 3, 2
Tmat = sp.Matrix([[1, 0, 0, 0], [0, 1, 0, 0]])
e1 = sp.Matrix([[1, 0, 0, 0]])
ys = sp.symbols("y0:3")


def build(s, t, u):
    w = sp.Matrix([[s, 1 + t, 1, u]])
    U = sp.Matrix.vstack(e1, w)
    H = sp.Matrix.vstack(e1, w, sp.expand(e1 + w))
    return U, H


def fibre_bad(Z, U, H):
    HZ = H * Z
    NU = U.nullspace()
    NU = sp.Matrix.hstack(*NU) if NU else sp.zeros(k, 0)
    rows = []
    for i in range(q):
        a1, a2 = sp.symbols(f"a1_{i} a2_{i}")
        x = a1 * Tmat.row(0) + a2 * Tmat.row(1)
        A, b = sp.linear_eq_to_matrix([sp.expand(e) for e in list((x + HZ.row(i)) * NU)], [a1, a2])
        try:
            sol, _ = A.gauss_jordan_solve(-b)
        except ValueError:
            return None
        xp = sp.expand(sol[0] * Tmat.row(0) + sol[1] * Tmat.row(1))
        rows.append(sp.expand(xp + ys[i] * e1))
    P = lam * H - HZ - sp.Matrix.vstack(*rows)
    ms = [sp.expand(P[list(r), list(c)].det())
          for r in itertools.combinations(range(q), dp)
          for c in itertools.combinations(range(k), dp)]
    ms = [m for m in ms if m != 0]
    if not ms:
        return True
    g = sp.gcd_list(ms)
    g = g[0] if isinstance(g, list) else g
    return sp.degree(sp.Poly(g, lam)) > 0


def predicate(P, U):
    """(dim UP == 1 and rowspace == S) or (dim U(I-P) == 1 and rowspace == S)"""
    S = sp.Matrix.vstack(*[Tmat.row(i) for i in range(2)
                           if sp.Matrix.vstack(U, Tmat.row(i)).rank() == U.rank()])
    out = []
    for M in [P, sp.eye(4) - P]:
        UM = sp.expand(U * M)
        d = UM.rank()
        if d == 1:
            same = (sp.Matrix.vstack(S, UM).rank() == S.rank())
            out.append(same)
        else:
            out.append(False)
    return any(out)


Vs = {
    "coord (V=I)": sp.eye(4),
    "general A": sp.Matrix([[1, 0, 0, 0], [0, 1, 0, 0], [1, 0, 1, 0], [0, 1, 0, 1]]),
    "general B": sp.Matrix([[1, 2, 0, 0], [0, 1, 0, 0], [1, 0, 1, 0], [1, 1, 0, 1]]),
}
grid = [(s, t, u) for s in (0, 1, 2) for t in (-1, 0, 1, 2) for u in (-1, 0, 1)]

for tag, V in Vs.items():
    P = sp.simplify(V * sp.diag(1, 1, 0, 0) * V.inv())
    ok = mm = comp = bad = 0
    for (s, t, u) in grid:
        U, H = build(s, t, u)
        UT = sp.Matrix.vstack(U, Tmat)
        if sp.Matrix.vstack(UT, U * P).rank() != UT.rank():
            continue
        b = fibre_bad(P, U, H)
        if b is None:
            continue
        comp += 1
        pred = predicate(P, U)
        if pred == b:
            ok += 1
        else:
            mm += 1
        bad += 1 if b else 0
    print(f"{tag:<14} P={P.tolist()}")
    print(f"   compatible {comp}, bad {bad}:  refined criterion match {ok}, mismatch {mm}")
