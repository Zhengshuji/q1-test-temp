"""Generalize the projection predicate to k = 5.

T = span{e1,e2}, d' = 2, a = 1, q = 3, chart w = (s, 1+t, 1, u4, u5), H = (e1; w; e1+w),
Z'' = diag(1_S) for S subset of [5].

Claim to test: all-bad  <=>  [2 in S] = [3 in S]    (independent of k).
"""
import itertools
import sympy as sp

lam = sp.Symbol("lam")
k, q, dp = 5, 3, 2
Tmat = sp.Matrix([[1, 0, 0, 0, 0], [0, 1, 0, 0, 0]])
e1 = sp.Matrix([[1, 0, 0, 0, 0]])
ys = sp.symbols("y0:3")


def build(s, t, u4, u5):
    w = sp.Matrix([[s, 1 + t, 1, u4, u5]])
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


grid = [(s, t, u4, u5) for s in (0, 1, 2) for t in (-1, 0, 1, 2)
        for u4 in (-1, 0, 1) for u5 in (-1, 0, 1)]
print(f"{len(grid)} chart points;  k = {k}\n")
print(f"{'S':<14} {'compat':>6} {'feas':>5} {'bad':>4}  verdict       predicted ([2]=[3])  agree?")
ok = tot = 0
for mask in range(32):
    Z = sp.zeros(k, k)
    for i in range(k):
        if mask >> i & 1:
            Z[i, i] = 1
    comp = feas = bad = 0
    for (s, t, u4, u5) in grid:
        U, H = build(s, t, u4, u5)
        UT = sp.Matrix.vstack(U, Tmat)
        if sp.Matrix.vstack(UT, U * Z).rank() != UT.rank():
            continue
        b = fibre_bad(Z, U, H)
        if b is None:
            continue
        comp += 1
        if b:
            bad += 1
        else:
            feas += 1
    if comp == 0:
        verdict = "no compat"
    elif bad == comp:
        verdict = "ALL BAD"
    elif feas == comp:
        verdict = "ALL FEASIBLE"
    else:
        verdict = "mixed"
    S = [i + 1 for i in range(k) if mask >> i & 1]
    pred_bits = ((2 in S) == (3 in S))
    pred = "ALL BAD" if pred_bits else "mixed/feas"
    agree = (verdict == "ALL BAD") == pred_bits if comp else True
    ok += agree
    tot += 1
    print(f"{str(S):<14} {comp:>6} {feas:>5} {bad:>4}  {verdict:<13} {pred:<20} {agree}")
print(f"\nagree: {ok}/{tot}")
