"""836 的补充算例：badness 在同一个分支 X_{W'} 上**不是**常数。

[精确验证]（只对这一组矩阵）。设置：
  k=4, T=Ce1 (t=1), d'=1, a=0, Z''=diag(1,2,3,4).
  W'=Ce3 = q(U)（q: V→V/T 取后 3 个坐标）。
  E=q^{-1}(W')=span{e1,e3}; X_{W'} = Gr(1,E) \\ {Ce1}，连通（≅ A^1）。
两个点：
  U1=Ce3      -> gcd = λ-3  -> bad
  U2=span{e3+e1} -> gcd = 1 -> good
薄层条件：d'+t-k = 1+1-4 = -2 < a=0 < d'=1。
a=0 时纤维是单点：G 由 hZ'' 的 T-分量唯一确定。
"""

import sympy as sp

lam = sp.symbols("lam")
Z = sp.diag(1, 2, 3, 4)


def fibre_pencil(h):
    """a=0, T=Ce1: G=-(hZ'')_{e1} e1 使 hZ''+G ∈ U。"""
    h = sp.Matrix([h])
    hz = h * Z
    G = sp.Matrix([[-hz[0, 0], 0, 0, 0]])
    return sp.expand(lam * h - hz - G)


def gcd_entries(P):
    g = sp.Integer(0)
    for j in range(P.cols):
        e = sp.expand(P[0, j])
        if e != 0:
            g = sp.gcd(g, e)
    return sp.factor(g)


k, t, d, a = 4, 1, 1, 0
assert d + t - k < a < d, "必须落在薄层"

e1 = [1, 0, 0, 0]
e3 = [0, 0, 1, 0]

P1 = fibre_pencil(e3)
P2 = fibre_pencil([1, 0, 1, 0])  # e3+e1

# 两个点的 W'=q(U) 都是 Ce3（a=0 时 q 就是后三位，w'=e3）
for P in (P1, P2):
    assert P[0, 1] == 0 and P[0, 3] == 0
    assert P[0, 2] != 0, "q(U) 的 e3 分量非零"

g1 = gcd_entries(P1)
g2 = gcd_entries(P2)
print("U=Ce3       : P =", P1.tolist(), " gcd =", g1, " deg =", sp.degree(g1, lam))
print("U=span(e3+e1): P =", P2.tolist(), " gcd =", g2, " deg =", sp.degree(g2, lam))

assert sp.degree(g1, lam) == 1, "Ce3 应当 bad"
assert sp.degree(g2, lam) == 0, "e3+e1 应当 good"
print("OK: 同一分支 X_{Ce3} 上一个 bad、一个 good。")
