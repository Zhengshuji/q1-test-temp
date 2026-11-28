"""Verify the spectral form on block-Jordan Z'' (eigenspaces are coordinate subspaces).

Z''_J = diag(J2(0), J2(1)):
    e1 -> e2,  e3 -> e3 + e4,  others -> 0
so spec(Z'') = {0, 1}, ker Z'' = span{e2, e4}, ker(Z'' - I) = span{e4}.

Spectral form (proved, attempts/803):  U bad  <=>  exists lam0 in spec(Z'') with rho(lam0) < d'.
Test it against the fibre-level verdict on the thin chart.
"""
import itertools
import sympy as sp

lam = sp.Symbol("lam")
k, q, dp = 4, 3, 2
Tmat = sp.Matrix([[1, 0, 0, 0], [0, 1, 0, 0]])
e1 = sp.Matrix([[1, 0, 0, 0]])
ys = sp.symbols("y0:3")


def build(s, t, u):
    u2 = sp.Matrix([[s, 1 + t, 1, u]])
    U = sp.Matrix.vstack(e1, u2)
    H = sp.Matrix.vstack(e1, u2, sp.expand(e1 + u2))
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


def rho_at(Z, U, H, lam0):
    S0 = [Tmat.row(i) for i in range(2)
          if sp.Matrix.vstack(U, Tmat.row(i)).rank() == U.rank()]
    HZ = H * Z
    rows = S0 + [sp.Matrix([[sp.simplify(lam0 * H[i, j] - HZ[i, j]) for j in range(k)]])
                 for i in range(q)]
    return sp.Matrix.vstack(*rows).rank()


def spectral_bad(Z, U, H, spec):
    return any(rho_at(Z, U, H, l0) < dp for l0 in spec)


# block-Jordan examples
Zs = {}
Z = sp.zeros(4, 4)
Z[0, 1] = 1
Z[2, 2] = 1
Z[2, 3] = 1
Zs["diag(J2(0),J2(1))"] = (Z, [0, 1])

Z2 = sp.zeros(4, 4)
Z2[0, 1] = 1
Z2[2, 3] = 1
Zs["diag(J2(0),J2(0))"] = (Z2, [0])

Z3 = sp.zeros(4, 4)
Z3[0, 1] = 1
Z3[2, 2] = 2
Zs["diag(J2(0),2)"] = (Z3, [0, 2])

grid = [(s, t, u) for s in (0, 1, 2) for t in (-1, 0, 1, 2) for u in (-1, 0, 1)]
for tag, (Z, spec) in Zs.items():
    ok = mm = nbad = nf = 0
    for (s, t, u) in grid:
        U, H = build(s, t, u)
        UT = sp.Matrix.vstack(U, Tmat)
        if sp.Matrix.vstack(UT, U * Z).rank() != UT.rank():
            continue
        b = fibre_bad(Z, U, H)
        if b is None:
            continue
        pred = spectral_bad(Z, U, H, spec)
        if pred == b:
            ok += 1
        else:
            mm += 1
        nbad += 1 if b else 0
        nf += 0 if b else 1
    print(f"{tag:<22} spec={spec}   match {ok:>3}  mismatch {mm:>2}   (bad {nbad}, feasible {nf})")
