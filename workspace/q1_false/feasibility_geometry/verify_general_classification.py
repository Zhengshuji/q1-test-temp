"""836 的一般分类核对：good ⟺ (A,B) 可控 且 q>d'（任意 r）。

[精确验证]：一个 r=2 的可控实例（a=1,d'=3,q=4）与两个已知 bad 边界。
定理本身是纸面证明（见 836 §"固定 U 的完整分类"）。
"""

import random
from itertools import combinations

import sympy as sp

lam = sp.symbols("lam")
k = 4


def E(i):
    return sp.Matrix([[1 if j == i else 0 for j in range(k)]])


T = [E(0), E(1)]
Z = sp.zeros(k, k)
Z[0, 2] = 1  # e1 -> e3
Z[2, 3] = 1  # e3 -> e4
U = [E(0), E(2), E(3)]           # a=1, d'=3, r=2
H = sp.Matrix.vstack(E(0), E(2), E(3), E(0) + E(2))  # q=4 > d'


def gcddeg(Hm, Zm, sig):
    """sig: 每行的 σ_i∈S=Ce1。"""
    G = sp.Matrix.vstack(*[sig[i] * E(0) for i in range(Hm.rows)])
    P = sp.expand(lam * Hm - Hm * Zm - G)
    d0 = Hm.rank()
    mins = []
    for ri in combinations(range(Hm.rows), d0):
        for ci in combinations(range(k), d0):
            d = sp.expand(P[list(ri), list(ci)].det())
            if d != 0:
                mins.append(d)
    g = sp.Integer(0)
    for d in mins:
        g = sp.gcd(g, d)
    return sp.degree(sp.factor(g), lam) if g != 0 else None


# 可控性：L_λ=λπ_U−F_U 在若干 λ 上秩为 r=2
Pq = sp.Matrix.hstack(*sp.Matrix.vstack(*T).nullspace())
proj = lambda v: (v * Pq).T
Wcols = sp.Matrix.hstack(*[proj(u) for u in U])
Wm = sp.Matrix.hstack(*Wcols.columnspace())
Wpinv = (Wm.T * Wm).inv() * Wm.T
for lv in [0, 1, -1, sp.Rational(1, 2)]:
    Lcols = [Wpinv * proj(lv * u - u * Z) for u in U]
    assert sp.Matrix.hstack(*Lcols).rank() == 2, lv
print("可控性：L_λ 在 λ=0,1,-1,1/2 处秩均为 2")

random.seed(1)
good = 0
for _ in range(20):
    sig = [sp.Rational(random.randint(-3, 3), random.randint(1, 2)) for _ in range(4)]
    if gcddeg(H, Z, sig) == 0:
        good += 1
print(f"r=2 可控实例：{good}/20 个随机纤维点是 good")
assert good > 0

# 边界：q=d'=3（同一 U，去掉第四行）
H3 = sp.Matrix.vstack(E(0), E(2), E(3))
for _ in range(10):
    sig = [sp.Rational(random.randint(-3, 3), random.randint(1, 2)) for _ in range(3)]
    assert gcddeg(H3, Z, sig) >= 1
print("q=d'=3：10 组全 bad")

# 边界：B=0（e1 -> e1，且 e3,e4 仍到 U 内）
Z0 = sp.zeros(k, k)
Z0[0, 0] = 1
for _ in range(10):
    sig = [sp.Rational(random.randint(-3, 3), random.randint(1, 2)) for _ in range(4)]
    assert gcddeg(H, Z0, sig) >= 1
print("B=0：10 组全 bad")
print("OK")
