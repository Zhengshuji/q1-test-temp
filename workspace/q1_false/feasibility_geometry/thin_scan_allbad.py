"""Round 9: can a thin stratum be entirely bad?

Method (corrected: U = row H is enforced).  For a chart point U = span{u1, u2} we take
    H = rows (u1, u2, u1 + u2)          so that row H = U, q = 3, rank H = 2 = d',
and we test compatibility and feasibility of that U (with its own H).

We sweep many Z'' (rank-one and rank-two) and report, for each, how many chart points are
compatible and how many of those are feasible.  The question: does any Z'' produce compatible
points that are ALL bad?
"""
import itertools
import sympy as sp

lam = sp.Symbol("lam")
k, q, dp = 4, 3, 2
Tmat = sp.Matrix([[1, 0, 0, 0], [0, 1, 0, 0]])


def basis(i):
    return sp.Matrix([[1 if j == i else 0 for j in range(4)]])


e = [basis(i) for i in range(4)]


def chart(s, t, u):
    u1 = e[0]
    u2 = sp.Matrix([[s, 1 + t, 1, u]])
    return u1, u2


def test(Z, s, t, u):
    u1, u2 = chart(s, t, u)
    U = sp.Matrix.vstack(u1, u2)
    H = sp.Matrix.vstack(u1, u2, sp.expand(u1 + u2))
    UT = sp.Matrix.vstack(U, Tmat)
    if sp.Matrix.vstack(UT, U * Z).rank() != UT.rank():
        return "incompatible"
    HZ = H * Z
    NU = U.nullspace()
    NU = sp.Matrix.hstack(*NU) if NU else sp.zeros(k, 0)
    rows = []
    for i in range(q):
        a1, a2 = sp.symbols(f"a1_{i} a2_{i}")
        x = a1 * Tmat.row(0) + a2 * Tmat.row(1)
        A, b = sp.linear_eq_to_matrix([sp.expand(t) for t in list((x + HZ.row(i)) * NU)],
                                      [a1, a2])
        try:
            sol, _ = A.gauss_jordan_solve(-b)
        except ValueError:
            return "empty fibre"
        xpart = sp.expand(sol[0] * Tmat.row(0) + sol[1] * Tmat.row(1))
        rows.append(sp.expand(xpart + sp.Symbol(f"y{i}") * e[0]))
    P = lam * H - HZ - sp.Matrix.vstack(*rows)
    ms = [sp.expand(P[list(r), list(c)].det())
          for r in itertools.combinations(range(q), dp)
          for c in itertools.combinations(range(k), dp)]
    ms = [m for m in ms if m != 0]
    if not ms:
        return "all minors zero"
    g = sp.gcd_list(ms)
    g = g[0] if isinstance(g, list) else g
    return "feasible" if sp.degree(sp.Poly(g, lam)) == 0 else "BAD"


grid_s = (0, 1, 2)
grid_t = (-1, 0, 1, 2)
grid_u = (-1, 0, 1)

cases = []
for (i, j) in itertools.product(range(4), repeat=2):
    Z = sp.zeros(4, 4)
    Z[i, j] = 1
    cases.append((f"e{i+1} e{j+1}^T", Z))
for (i, j) in [(0, 2), (1, 3), (0, 3), (2, 3)]:
    Z = sp.zeros(4, 4)
    Z[0, 2] = 1
    Z[i, j] = 1
    cases.append((f"e1 e3^T + e{i+1} e{j+1}^T", Z))

print(f"chart grid: s in {grid_s}, t in {grid_t}, u in {grid_u}  -> {len(grid_s)*len(grid_t)*len(grid_u)} points each")
print(f"{'Z\u2032\u2032':<28} {'compat':>6} {'feas':>5} {'BAD':>4}  verdict")
tot_bad = 0
allbad_cases = []
for tag, Z in cases:
    comp = feas = bad = 0
    others = {}
    for s in grid_s:
        for t in grid_t:
            for u in grid_u:
                r = test(Z, s, t, u)
                if r == "incompatible":
                    continue
                comp += 1
                if r == "feasible":
                    feas += 1
                elif r == "BAD":
                    bad += 1
                else:
                    others[r] = others.get(r, 0) + 1
    tot_bad += bad
    verdict = "ALL FEASIBLE" if bad == 0 and feas == comp and comp else (
        "ALL BAD" if bad == comp and comp else "mixed")
    if verdict == "ALL BAD":
        allbad_cases.append(tag)
    extra = f"  {others}" if others else ""
    print(f"{tag:<28} {comp:>6} {feas:>5} {bad:>4}  {verdict}{extra}")

print(f"\ntotal BAD points over all Z'': {tot_bad};  all-bad Z'': {allbad_cases}")
