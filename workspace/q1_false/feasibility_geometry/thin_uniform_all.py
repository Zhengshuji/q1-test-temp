"""Uniform-badness certificates for every all-bad Z'' found in attempts/802.

For each candidate Z'', at the chart point (s,t,u) = (1,1,0) with H rebuilt from U, we compute the
d'-minors symbolically in the fibre parameters and test which lambda_0 (if any) makes ALL of them
vanish identically.  A single such lambda_0 certifies uniform badness (Paper V, Proposition 11).
"""
import itertools
import sympy as sp

lam = sp.Symbol("lam")
k, q, dp = 4, 3, 2
Tmat = sp.Matrix([[1, 0, 0, 0], [0, 1, 0, 0]])
e1 = sp.Matrix([[1, 0, 0, 0]])

u1 = e1
u2 = sp.Matrix([[1, 2, 1, 0]])          # s=1, t=1, u=0
U = sp.Matrix.vstack(u1, u2)
H = sp.Matrix.vstack(u1, u2, sp.expand(u1 + u2))
NU = U.nullspace()
NU = sp.Matrix.hstack(*NU) if NU else sp.zeros(k, 0)
ys = sp.symbols("y0:3")


def minors_for(Z, Uloc=U, NUloc=NU):
    HZ = H * Z
    rows = []
    for i in range(q):
        a1, a2 = sp.symbols(f"a1_{i} a2_{i}")
        x = a1 * Tmat.row(0) + a2 * Tmat.row(1)
        A, b = sp.linear_eq_to_matrix(list(sp.expand((x + HZ.row(i)) * NUloc)), [a1, a2])
        try:
            sol, _ = A.gauss_jordan_solve(-b)
        except ValueError:
            return HZ, None
        xpart = sp.expand(sol[0] * Tmat.row(0) + sol[1] * Tmat.row(1))
        rows.append(sp.expand(xpart + ys[i] * e1))
    P = lam * H - HZ - sp.Matrix.vstack(*rows)
    ms = [sp.expand(P[list(r), list(c)].det())
          for r in itertools.combinations(range(q), dp)
          for c in itertools.combinations(range(k), dp)]
    return HZ, [m for m in ms if m != 0]


allbad = [("e1e1", (0, 0)), ("e2e1", (1, 0)), ("e2e4", (1, 3)),
          ("e3e1", (2, 0)), ("e4e1", (3, 0)), ("e4e3", (3, 2)), ("e4e4", (3, 3))]

print("Z''        HZ'' rows in T cap U?   lambda_0 that kills all minors")
for tag, (i, j) in allbad:
    Z = sp.zeros(4, 4)
    Z[i, j] = 1
    HZ, ms = minors_for(Z)
    if ms is None:
        # this chart point is incompatible; try the others
        HZ = H * Z
        for (ss, tt, uu) in [(1,0,0),(2,1,0),(0,-1,0),(2,0,0),(1,2,0),(0,1,0)]:
            U2 = sp.Matrix.vstack(e1, sp.Matrix([[ss, 1+tt, 1, uu]]))
            H2 = sp.Matrix.vstack(e1, sp.Matrix([[ss,1+tt,1,uu]]), sp.expand(e1 + sp.Matrix([[ss,1+tt,1,uu]])))
            NU2 = U2.nullspace(); NU2 = sp.Matrix.hstack(*NU2) if NU2 else sp.zeros(k,0)
            rows2 = []
            okall = True
            for i in range(q):
                a1, a2 = sp.symbols(f"b1_{i} b2_{i}")
                x = a1 * Tmat.row(0) + a2 * Tmat.row(1)
                A2, b2 = sp.linear_eq_to_matrix(list(sp.expand((x + (H2*Z).row(i)) * NU2)), [a1,a2])
                try:
                    s2, _ = A2.gauss_jordan_solve(-b2)
                except ValueError:
                    okall = False; break
                xp = sp.expand(s2[0]*Tmat.row(0) + s2[1]*Tmat.row(1))
                rows2.append(sp.expand(xp + ys[i]*e1))
            if okall:
                P2 = lam*H2 - H2*Z - sp.Matrix.vstack(*rows2)
                ms2 = [sp.expand(P2[list(r), list(c)].det()) for r in itertools.combinations(range(q),dp) for c in itertools.combinations(range(k),dp)]
                ms = [m for m in ms2 if m != 0]
                HZ = H2*Z
                print(f"   ({tag}) used chart point ({ss},{tt},{uu})")
                break
        if ms is None:
            print(f"{tag:<8}   no compatible chart point in the tried list")
            continue
    in_cap = all(all(sp.simplify(HZ[a, b]) == 0 for b in range(1, 4))
                 for a in range(q))
    found = []
    for lam0 in [0, 1, -1, 2, -2, 3, sp.Rational(1, 2), -sp.Rational(1, 2)]:
        vals = [sp.simplify(m.subs(lam, lam0)) for m in ms]
        if all(sp.simplify(v) == 0 for v in vals):
            found.append(lam0)
    print(f"{tag:<8}   {str(in_cap):<20}   {found if found else 'none in the candidate list'}")
