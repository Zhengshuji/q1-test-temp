"""Thin-stratum coordinate probe for Paper V (final).

Instance: k=4, t=2, d'=2, q=3; T = span{e1,e2}; U0 = span{e1}; Z'' with e1 -> e3;
H = rows e1^T, e2^T, e1^T+e2^T; chart U = span{e1, e2 + alpha e3 + gamma e4}.

Verified here:
  (1) dim(U cap T) = 1 for all chart points  (thin: d'+t-k = 0 < s = 1)
  (2) compatibility U Z'' <= U + T  <=>  gamma = 0
  (3) at alpha=1, gamma=0 the fibre rows are the affine lines
        F_1 = {y e1 + e2},  F_2 = F_3 = {y e1}
  (4) the gcd criterion: degree of the gcd of all 2-minors of lam H - H Z'' - G'
"""
import itertools
import sympy as sp

lam, y1, y2, y3 = sp.symbols("lam y1 y2 y3")

k, tp, dp, q = 4, 2, 2, 3
Tmat = sp.Matrix([[1, 0, 0, 0], [0, 1, 0, 0]])
Zpp = sp.zeros(4, 4)
Zpp[0, 2] = 1                      # row-vector action: e1 -> e3
H = sp.Matrix([[1, 0, 0, 0], [0, 1, 0, 0], [1, 1, 0, 0]])


def Umat(a, g):
    return sp.Matrix([[1, 0, 0, 0], [0, 1, a, g]])


def compatible(a, g):
    U = Umat(a, g)
    UT = sp.Matrix.vstack(Tmat, U)
    return sp.Matrix.vstack(UT, U * Zpp).rank() == UT.rank()


print("(1) thin-ness: same dim(U cap T) at every chart point")
for a, g in [(1, 0), (2, 0), (1, 1), (0, 1), (-3, 7)]:
    U = Umat(a, g)
    dim_int = Tmat.rank() + U.rank() - sp.Matrix.vstack(Tmat, U).rank()
    print(f"    alpha={a:>2} gamma={g:>2}: dim(U)={U.rank()}, dim(U+T)="
          f"{sp.Matrix.vstack(Tmat, U).rank()}, dim(U cap T)={dim_int}"
          f"   (d'+t-k = {dp + tp - k})")

print("(2) compatibility  U Z'' <= U + T  <=>  gamma = 0")
for a, g in [(1, 0), (2, 0), (0, 0), (1, 1), (0, 1), (5, -2)]:
    print(f"    alpha={a:>2} gamma={g:>2}: {compatible(a,g)}")

print("(3) fibre rows at alpha=1, gamma=0  (U = span{e1, e2+e3})")
U = Umat(1, 0)
claims = {0: sp.Matrix([[1, 1, 0, 0]]),      # F_1 = e1-line + e2
          1: sp.Matrix([[1, 0, 0, 0]]),      # F_2 = e1-line
          2: sp.Matrix([[1, 0, 0, 0]])}      # F_3 = e1-line
for i in range(q):
    off = sp.Matrix(H.row(i)) * Zpp        # H_i Z''  (row vector)
    C = claims[i]
    ok_dir = sp.Matrix.vstack(Tmat, C, U).rank() == sp.Matrix.vstack(Tmat, U).rank()
    ok_cos = sp.Matrix.vstack(Tmat, C, U, off).rank() == sp.Matrix.vstack(Tmat, C, U).rank()
    print(f"    row {i}: H_i Z'' = {list(off)};  direction in T cap U: {ok_dir};"
          f"  coset point satisfies x + H_i Z'' in U: {ok_cos}")

print("(4) gcd criterion on P(lam) = lam H - H Z'' - G'")
HZ = sp.Matrix.vstack(*[(sp.Matrix(H.row(i)) * Zpp) for i in range(q)])
G = sp.Matrix([[y1, 1, 0, 0],
               [y2, 0, 0, 0],
               [y3, 0, 0, 0]])
P = lam * H - HZ - G
minors = [sp.expand(P[list(r), list(c)].det())
          for r in itertools.combinations(range(q), dp)
          for c in itertools.combinations(range(k), dp)]
nz = [m for m in minors if m != 0]
print("    total 2-minors:", len(minors), "  nonzero:", len(nz))
gl = sp.gcd_list(nz)
g = gl[0] if isinstance(gl, list) else gl
print("    gcd =", sp.factor(g), "   degree in lam =",
      sp.degree(sp.Poly(g, lam)) if g != 0 else "all zero")


def deg_at(vals):
    sub = {y1: vals[0], y2: vals[1], y3: vals[2]}
    ms = [sp.expand(m.subs(sub)) for m in nz]
    ms = [m for m in ms if m != 0]
    if not ms:
        return "all zero"
    gg = sp.gcd_list(ms)
    gg = gg[0] if isinstance(gg, list) else gg
    return sp.degree(sp.Poly(gg, lam))


print("    specialised gcd degree at rational fibre points:")
for vals in [(1, 2, 3), (0, 0, 0), (1, 1, 1), (2, 5, 7)]:
    print("      y =", vals, "->", deg_at(vals))
