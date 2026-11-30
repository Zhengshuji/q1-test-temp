"""836 的 r=1 化简核对：rank P(λ) 等于"对标量对 (ℓ_i,S_i)"的秩。

[精确验证]：对审读例 2 的数据与随机纤维参数。
"""

import random

import sympy as sp

lam = sp.symbols("lam")


def E(k, i):
    return sp.Matrix([[1 if j == i else 0 for j in range(k)]])


k = 3
T = [E(k, 0)]                 # S = Ce1
Z = sp.zeros(k, k)
Z[0, 1] = 1                   # e1 -> e2 = u0
H = sp.Matrix.vstack(E(k, 0), E(k, 1), E(k, 0) + E(k, 1))
U = [E(k, 0), E(k, 1)]

random.seed(2)
checked = 0
for trial in range(30):
    sig = [sp.Rational(random.randint(-3, 3), random.randint(1, 3)) for _ in range(3)]
    G = sp.Matrix.vstack(sig[0] * E(k, 0), sig[1] * E(k, 0), sig[2] * E(k, 0))
    P = sp.expand(lam * H - H * Z - G)
    for lv in [0, 1, -1, sp.Rational(1, 2), 2]:
        Pl = P.subs(lam, lv)
        # 坐标：e1=S 方向，e2=u0 方向
        pairs = sp.Matrix([[Pl[i, 1], Pl[i, 0]] for i in range(3)])  # (ℓ_i, S_i)
        assert Pl[:, [0, 1]].rank() == pairs.rank() == Pl.rank(), (trial, lv)
        checked += 1
print(f"OK: {checked} 个 (σ, λ) 上 rank P = rank(对 (ℓ_i,S_i))")
