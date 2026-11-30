"""845 的 Kronecker 约化核对：[初步验证]。

在 m=3, b=2, R_T=Ce1 的随机样本上比较
  (原条件)  A_Q(E) ⊆ R_T + E
与审读的 Kronecker 条件
  B(F) ⊆ W,  D(W) ⊆ p(W),   F=E∩R_T, W=q(E), q:V̄→V̄/R_T, S=im(qA_Q|_R_T), p:V̄/R_T→(V̄/R_T)/S.
覆盖范围：仅这一族随机整数样本；不是证明，也不覆盖一般 m,b。
"""

import random

import sympy as sp


def rk(M):
    return sp.Matrix(M).rank()


def cols(M):
    return [M[:, i] for i in range(M.cols)]


random.seed(1)
m, b = 3, 2
mismatch = 0
total = 0
for _ in range(120):
    A = sp.Matrix(m, m, lambda i, j: random.randint(-2, 2))
    q = lambda v: sp.Matrix([v[1], v[2]])          # V̄/R_T，R_T=Ce1
    R = [sp.Matrix([1, 0, 0])]
    E = [sp.Matrix([random.randint(-2, 2) for _ in range(m)]) for _ in range(b)]
    if rk(sp.Matrix.hstack(*E)) < b:
        continue
    e1 = sp.Matrix([1, 0, 0])
    inE = rk(sp.Matrix.hstack(*E, e1)) == b
    F = [e1] if inE else []

    compat = rk(sp.Matrix.hstack(*[A * e for e in E], *R, *E)) == rk(sp.Matrix.hstack(*R, *E))

    Wm = sp.Matrix.hstack(*[q(e) for e in E])
    W = cols(Wm)
    cond1 = all(rk(sp.Matrix.hstack(Wm, q(A * f))) == Wm.rank() for f in F)

    S = [q(A * r) for r in R]
    s = S[0]
    if s.norm() == 0:
        p = lambda v: v
    else:
        p = lambda v: v - s * ((v.dot(s)) / (s.dot(s)))
    PW = sp.Matrix.hstack(*[p(w) for w in W])
    DW = sp.Matrix.hstack(*[p(q(A * sp.Matrix([0, w[0], w[1]]))) for w in W])
    cond2 = rk(sp.Matrix.hstack(PW, DW)) == PW.rank()

    pred = cond1 and cond2
    total += 1
    if pred != compat:
        mismatch += 1

print("Kronecker 条件与原条件：", total, "组样本，", mismatch, "处不一致")
assert mismatch == 0
print("OK（[初步验证]，不是证明）")
