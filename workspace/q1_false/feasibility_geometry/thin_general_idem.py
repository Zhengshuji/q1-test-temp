"""General (non-coordinate) idempotent Z'': do the eigenspaces decide badness?

Z'' = P with P^2 = P, rank 2, P = V diag(1,1,0,0) V^{-1} for a general integer V.
Then spec(P) = {0,1}, ker P = im(I-P) and ker(P-I) = im P are *general* subspaces.

Kernel form (attempts/803): U bad at lam requires U cap ker(lam I - P) != 0.
Here we check how badness relates to the two eigenspaces on the thin chart.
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


def meets(U, Kbasis):
    """does U meet the subspace spanned by the rows of Kbasis?"""
    if Kbasis.rows == 0:
        return False
    return sp.Matrix.vstack(U, Kbasis).rank() < U.rank() + Kbasis.rank()


Vs = {
    "coord (V=I)": sp.eye(4),
    "general A": sp.Matrix([[1, 0, 0, 0], [0, 1, 0, 0], [1, 0, 1, 0], [0, 1, 0, 1]]),
    "general B": sp.Matrix([[1, 2, 0, 0], [0, 1, 0, 0], [1, 0, 1, 0], [1, 1, 0, 1]]),
    "general C": sp.Matrix([[1, 0, 1, 0], [0, 1, 0, 1], [1, 1, 1, 0], [0, 1, 1, 1]]),
}
grid = [(s, t, u) for s in (0, 1, 2) for t in (-1, 0, 1, 2) for u in (-1, 0, 1)]

for tag, V in Vs.items():
    if V.det() == 0:
        print(tag, "singular V, skipped")
        continue
    P = V * sp.diag(1, 1, 0, 0) * V.inv()
    P = sp.simplify(P)
    print(f"\n=== {tag}   P = {P.tolist()}")
    def rowbasis(vecs):
        return sp.Matrix.hstack(*vecs).T if vecs else sp.zeros(0, k)
    # row-vector convention: ker of the action v |-> v P is the LEFT nullspace, i.e. nullspace of P^T
    K0 = rowbasis(P.T.nullspace())                       # {x : x P = 0}
    K1 = rowbasis((P - sp.eye(4)).T.nullspace())         # {x : x (P - I) = 0}
    print("  ker P basis:", [list(K0.row(i)) for i in range(K0.rows)])
    print("  im P  basis:", [list(K1.row(i)) for i in range(K1.rows)])
    comp = feas = bad = 0
    meet_and_bad = meet_only = bad_only = 0
    for (s, t, u) in grid:
        U, H = build(s, t, u)
        UT = sp.Matrix.vstack(U, Tmat)
        if sp.Matrix.vstack(UT, U * P).rank() != UT.rank():
            continue
        b = fibre_bad(P, U, H)
        if b is None:
            continue
        comp += 1
        meets_any = meets(U, K0) or meets(U, K1)
        if b:
            bad += 1
            if bad <= 4 and tag.startswith("general A"):
                print("   BAD point:", (s,t,u), " meets kerP:", meets(U,K0), " meets imP:", meets(U,K1))
            if meets_any:
                meet_and_bad += 1
            else:
                bad_only += 1
        else:
            feas += 1
            if meets_any:
                meet_only += 1
    print(f"  compatible {comp}: bad {bad}, feasible {feas}")
    print(f"  bad & meets an eigenspace: {meet_and_bad};  bad & meets none: {bad_only};"
          f"  feasible & meets one: {meet_only}")
