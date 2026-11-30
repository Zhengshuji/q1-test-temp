"""836 的定理核对：Z''(T)⊆T 时整层坏（任意 a<d'）。

[精确验证]：只对下列数据；命题本身是纸面证明（见 836 §"T-不变 ⇒ 整层坏"）。

命题：若 Z''(T)⊆T 且 a=dim(U∩T)<d'，则任何相容 U 都 bad。
证明要点：取 W'=q(U)、λ0 为 δ|_{W'} 的特征值；对任意行组合 c，
  q(cP(λ)) = R(λ)(q(cH)),  R(λ)=λI-δ|_{W'},
  cP(λ) ∈ U（纤维关系逐行相加），
故 im P(λ) ⊆ U ∩ q^{-1}(R(W'))，维数 a+rank R(λ)；λ0 处 rank R ≤ r-1，
所以 rank P(λ0) ≤ a+r-1 = d'-1。
"""

from itertools import combinations

import sympy as sp

lam = sp.symbols("lam")


def fibre_affine(H, Z, T):
    U = [H.row(i) for i in range(H.rows)]
    k = H.cols
    t = len(T)
    d = H.rank()
    out = []
    for i in range(H.rows):
        hz = H.row(i) * Z
        A = sp.zeros(k, t + d)
        b = sp.zeros(k, 1)
        for j in range(t):
            for r in range(k):
                A[r, j] = T[j][0, r]
        for c in range(d):
            for r in range(k):
                A[r, t + c] = -U[c][0, r]
        for r in range(k):
            b[r] = -hz[0, r]
        sol, params = A.gauss_jordan_solve(b)
        sub0 = {p: 0 for p in params}
        G0 = sum((sol[j] * T[j] for j in range(t)), sp.zeros(1, k)).subs(sub0)
        dirs = []
        for p in params:
            Gp = sum((sol[j] * T[j] for j in range(t)), sp.zeros(1, k)).subs(
                {**{q: 0 for q in params}, p: 1})
            dirs.append(sp.expand(Gp - G0))
        out.append((G0, dirs))
    return out


def gcddeg(H, Z, T, params):
    parts = fibre_affine(H, Z, T)
    G = sp.Matrix.vstack(*[G0 + sum((a * dd for a, dd in zip(params, dirs)), sp.zeros(1, H.cols))
                           for G0, dirs in parts])
    P = sp.expand(lam * H - H * Z - G)
    d0 = H.rank()
    mins = []
    for ri in combinations(range(H.rows), d0):
        for ci in combinations(range(H.cols), d0):
            dt = sp.expand(P[list(ri), list(ci)].det())
            if dt != 0:
                mins.append(dt)
    g = sp.Integer(0)
    for dt in mins:
        g = sp.gcd(g, dt)
    return sp.degree(sp.factor(g), lam) if g != 0 else None


e = lambda k, i: sp.Matrix([[1 if j == i else 0 for j in range(k)]])

# 1) 806 例：T=span{e1,e2}, Z=diag(0,0,1,0), U=span{e1,e2+e3}, q=3, a=1, d'=2
k = 4
T = [e(k, 0), e(k, 1)]
Z = sp.diag(0, 0, 1, 0)
H = sp.Matrix.vstack(e(k, 0), e(k, 1) + e(k, 2), e(k, 0) + e(k, 1) + e(k, 2))
assert H.rank() == 2
assert gcddeg(H, Z, T, [sp.Rational(1, 2), 1, -1]) >= 1

# 2) Z'': e3 -> e1（行作用），T=span{e1,e2}, U=span{e1,e3}, q=3
Z2 = sp.Matrix([[0, 0, 0, 0], [0, 0, 0, 0], [1, 0, 0, 0], [0, 0, 0, 0]])
assert (e(k, 0) * Z2).norm() == 0 and (e(k, 1) * Z2).norm() == 0  # Z(T)⊆T
H2 = sp.Matrix.vstack(e(k, 0), e(k, 2), e(k, 0) + e(k, 2))
assert gcddeg(H2, Z2, T, [sp.Rational(1, 2), 1, -1]) >= 1

# 3) Z=diag(1,...,4), T=span{e1,e2}, U=span{e1,e3}, q=3
Z3 = sp.diag(1, 2, 3, 4)
H3 = sp.Matrix.vstack(e(k, 0), e(k, 2), e(k, 0) + e(k, 2))
assert gcddeg(H3, Z3, T, [sp.Rational(1, 2), 1, -1]) >= 1

# 4) k=5, Z=diag(1..5), T=span{e1,e2}, U=span{e1,e4,e5}, q=4, d'=3, a=1
k = 5
T5 = [e(k, 0), e(k, 1)]
Z5 = sp.diag(1, 2, 3, 4, 5)
H5 = sp.Matrix.vstack(e(k, 0), e(k, 3), e(k, 4), e(k, 0) + e(k, 3))
assert H5.rank() == 3
assert gcddeg(H5, Z5, T5, [sp.Rational(1, 2), 1, -1, sp.Rational(2, 3)]) >= 1

print("OK: 四个 T-不变数据上 gcd 次数均 ≥1。")
