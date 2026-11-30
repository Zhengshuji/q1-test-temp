"""836 的 r=1 完整分类核对（三项）。

[精确验证]：只对下列数据；定理是纸面证明（见 836 §"r=1 的完整分类"）。

数据：V=C^3, T=Ce1, U=span{e1,e2}, S=Ce1, u0=e2, d'=2, a=1.
  B 由 Z'' 决定：
    Z1: e1 -> e2  ⇒ B(e1)=π(e2)≠0
    Z0: e1 -> e1  ⇒ B=0
三种情形：
  (i)  Z1, q=3 > d'  ⇒ 存在 good 纤维点（一般点 good）；
  (ii) Z0, q=3       ⇒ 所有纤维点 bad（B=0）；
  (iii)Z1, q=2 = d'  ⇒ 所有纤维点 bad（方阵铅笔）。
"""

import random
from itertools import combinations

import sympy as sp

lam = sp.symbols("lam")


def E(k, i):
    return sp.Matrix([[1 if j == i else 0 for j in range(k)]])


def gcddeg(H, Z, T, sig):
    """sig: 每行的 σ_i∈S=Ce1。"""
    k = H.cols
    G = sp.Matrix.vstack(*[sig[i] * E(k, 0) for i in range(H.rows)])
    P = sp.expand(lam * H - H * Z - G)
    mins = []
    for ri in combinations(range(H.rows), 2):
        for ci in combinations(range(k), 2):
            d = sp.expand(P[list(ri), list(ci)].det())
            if d != 0:
                mins.append(d)
    g = sp.Integer(0)
    for d in mins:
        g = sp.gcd(g, d)
    return sp.degree(sp.factor(g), lam) if g != 0 else None


k = 3
T = [E(k, 0)]
Z1 = sp.zeros(k, k)
Z1[0, 1] = 1  # e1 -> e2
Z0 = sp.zeros(k, k)
Z0[0, 0] = 1  # e1 -> e1（B=0）

H3 = sp.Matrix.vstack(E(k, 0), E(k, 1), E(k, 0) + E(k, 1))
H2 = sp.Matrix.vstack(E(k, 0), E(k, 1))

random.seed(4)
S = lambda: sp.Rational(random.randint(-4, 4), random.randint(1, 3))

# (i) B≠0, q=3>d'：找 good 点
found = False
for _ in range(60):
    sig = [S() for _ in range(3)]
    if gcddeg(H3, Z1, T, sig) == 0:
        found = True
        break
assert found, "B≠0 且 q>d' 时应当存在 good 纤维点"
print("(i) B≠0, q=3：找到 good 纤维点")

# (ii) B=0, q=3：全部 bad
for _ in range(40):
    sig = [S() for _ in range(3)]
    assert gcddeg(H3, Z0, T, sig) >= 1
print("(ii) B=0, q=3：40 组纤维点全部 bad")

# (iii) q=d'=2：全部 bad
for _ in range(40):
    sig = [S() for _ in range(2)]
    assert gcddeg(H2, Z1, T, sig) >= 1
print("(iii) q=d'=2：40 组纤维点全部 bad")
print("OK")
