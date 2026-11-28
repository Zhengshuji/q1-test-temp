"""a = 2: does the spectral (spec-restricted) form still decide badness?

k=5, t=3, d'=3, q=4, T = span{e1,e2,e3}, U = span{e1,e2,w}, w = (a1,a2,1,g,d),
H = (e1; e2; w; e1+e2+w), Z'' = P idempotent (spec = {0,1}).

Criterion under test:
    U bad  <=>  exists lam in spec(P) with dim span(S, U(lam I - P)) < d',   S = T cap U.
"""
import itertools
import sympy as sp

lam = sp.Symbol("lam")
k, q, dp, tdim = 5, 4, 3, 3
Tmat = sp.Matrix([[1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0]])
e1 = sp.Matrix([[1, 0, 0, 0, 0]])
e2 = sp.Matrix([[0, 1, 0, 0, 0]])
ys = sp.symbols("y0:12")


def build(a1, a2, g, d):
    w = sp.Matrix([[a1, a2, 1, g, d]])
    U = sp.Matrix.vstack(e1, e2, w)
    H = sp.Matrix.vstack(e1, e2, w, sp.expand(e1 + e2 + w))
    return U, H


def fibre_bad(Z, U, H):
    HZ = H * Z
    NU = U.nullspace()
    NU = sp.Matrix.hstack(*NU) if NU else sp.zeros(k, 0)
    rows, yi = [], 0
    for i in range(q):
        a = sp.symbols(f"u0:{tdim}")
        x = a[0] * Tmat.row(0)
        for j in range(1, tdim):
            x = x + a[j] * Tmat.row(j)
        A, b = sp.linear_eq_to_matrix([sp.expand(e) for e in list((x + HZ.row(i)) * NU)], list(a))
        try:
            sol, _ = A.gauss_jordan_solve(-b)
        except ValueError:
            return None
        xp = sol[0] * Tmat.row(0)
        for j in range(1, tdim):
            xp = xp + sol[j] * Tmat.row(j)
        row = sp.expand(xp)
        S = sp.Matrix.vstack(*[Tmat.row(j) for j in range(tdim)
                               if sp.Matrix.vstack(U, Tmat.row(j)).rank() == U.rank()])
        for j in range(S.rows):
            row = sp.expand(row + ys[yi] * S.row(j))
            yi += 1
        rows.append(row)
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


def rho(Z, U, H, lam0):
    S = [Tmat.row(j) for j in range(tdim)
         if sp.Matrix.vstack(U, Tmat.row(j)).rank() == U.rank()]
    HZ = H * Z
    rows = S + [sp.Matrix([[sp.simplify(lam0 * H[i, j] - HZ[i, j]) for j in range(k)]])
                for i in range(q)]
    return sp.Matrix.vstack(*rows).rank()


Z = sp.zeros(k, k)
Z[0, 0] = 1
Z[1, 1] = 1

grid = [(a1, a2, g, d) for a1 in (0, 1) for a2 in (0, 1) for g in (-1, 0, 1) for d in (-1, 0, 1)]
ok = mm = comp = bad = 0
for (a1, a2, g, d) in grid:
    U, H = build(a1, a2, g, d)
    UT = sp.Matrix.vstack(U, Tmat)
    if sp.Matrix.vstack(UT, U * Z).rank() != UT.rank():
        continue
    Sdim = Tmat.rank() + U.rank() - sp.Matrix.vstack(U, Tmat).rank()
    if Sdim != 2:
        continue
    b = fibre_bad(Z, U, H)
    if b is None:
        continue
    comp += 1
    pred = (rho(Z, U, H, 0) < dp) or (rho(Z, U, H, 1) < dp)
    ok += 1 if pred == b else 0
    mm += 0 if pred == b else 1
    bad += 1 if b else 0
print(f"a=2, idempotent Z''=diag(1,1,0,0,0): compatible {comp}, bad {bad}")
print(f"spec-restricted criterion: match {ok}, mismatch {mm}")

print("\n--- scan over coordinate idempotents diag(1_S), looking for mixed cases ---")
for mask in range(32):
    Zs = sp.zeros(k, k)
    for i in range(k):
        if mask >> i & 1:
            Zs[i, i] = 1
    comp = badn = feasn = ok2 = mm2 = 0
    for (a1, a2, g, d) in grid:
        U, H = build(a1, a2, g, d)
        UT = sp.Matrix.vstack(U, Tmat)
        if sp.Matrix.vstack(UT, U * Zs).rank() != UT.rank():
            continue
        Sdim = Tmat.rank() + U.rank() - sp.Matrix.vstack(U, Tmat).rank()
        if Sdim != 2:
            continue
        b = fibre_bad(Zs, U, H)
        if b is None:
            continue
        comp += 1
        pred = (rho(Zs, U, H, 0) < dp) or (rho(Zs, U, H, 1) < dp)
        ok2 += 1 if pred == b else 0
        mm2 += 0 if pred == b else 1
        badn += 1 if b else 0
        feasn += 0 if b else 1
    if comp and 0 < badn < comp:
        S = [i + 1 for i in range(k) if mask >> i & 1]
        print(f"  MIXED S={S}: compat {comp}, bad {badn}, feasible {feasn}, match {ok2}, mismatch {mm2}")
