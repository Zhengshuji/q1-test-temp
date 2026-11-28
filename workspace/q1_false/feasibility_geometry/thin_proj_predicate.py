"""Is badness for projection Z''=diag(1_S) exactly the lambda=0 condition?

Conjecture tested: for a compatible thin point U,
    U is bad  <=>  dim span( T cap U , pi_S(U) ) < d'
where pi_S is the coordinate projection (row action of diag(1_S)).

If this holds, "whole stratum bad" becomes a purely combinatorial statement about
dim span(T cap U, pi_S(U)), i.e. a linear-algebra predicate in (S, U).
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


grid = [(s, t, u) for s in (0, 1, 2) for t in (-1, 0, 1, 2) for u in (-1, 0, 1)]
print(f"{'S':<12} {'compat':>6} {'match lambda0-test':>18} {'mismatch':>9}")
total_ok = total_bad = 0
for mask in range(16):
    Z = sp.zeros(4, 4)
    for i in range(4):
        if mask >> i & 1:
            Z[i, i] = 1
    ok = mm = comp = 0
    for (s, t, u) in grid:
        U, H = build(s, t, u)
        UT = sp.Matrix.vstack(U, Tmat)
        if sp.Matrix.vstack(UT, U * Z).rank() != UT.rank():
            continue
        comp += 1
        bad = fibre_bad(Z, U, H)
        if bad is None:
            continue
        S0 = [Tmat.row(i) for i in range(2)
              if sp.Matrix.vstack(U, Tmat.row(i)).rank() == U.rank()]
        H = sp.Matrix.vstack(e1, sp.Matrix([[s, 1 + t, 1, u]]),
                             sp.expand(e1 + sp.Matrix([[s, 1 + t, 1, u]])))
        HZ = H * Z
        pred = False
        for lam0 in [0, 1]:
            rws = S0 + [sp.Matrix([[sp.simplify(lam0 * H[i, j] - HZ[i, j]) for j in range(k)]])
                        for i in range(q)]
            if sp.Matrix.vstack(*rws).rank() < dp:
                pred = True
                break
        if pred == bad:
            ok += 1
        else:
            mm += 1
    total_ok += ok
    total_bad += mm
    name = "{" + ",".join(str(i + 1) for i in range(4) if mask >> i & 1) + "}"
    print(f"{name:<12} {comp:>6} {ok:>18} {mm:>9}")

print(f"\nmatching points: {total_ok},  mismatching: {total_bad}")
