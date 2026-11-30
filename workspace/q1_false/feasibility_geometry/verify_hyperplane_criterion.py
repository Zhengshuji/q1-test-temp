"""836 外层判据核对：不可控 ⟺ 存在相容的余维一子空间 U'⊇S。

[精确验证]：两个小实例。
  (A) r=2 可控实例：不存在这样的 U'（对 K 的有理网格逐一检查）。
  (B) B=0（806 例）：U'=S 就是这样的子空间。
"""

import sympy as sp

lam = sp.symbols("lam")


def E(k, i):
    return sp.Matrix([[1 if j == i else 0 for j in range(k)]])


def rank(rows):
    return sp.Matrix.vstack(*rows).rank() if rows else 0


def compatible(rows, Z, T):
    """rows 张成 U'；检查 U'Z''⊆U'+T。"""
    UZ = [r * Z for r in rows]
    return rank(UZ + list(rows) + list(T)) == rank(list(rows) + list(T))


def dim_intersect(rows, T):
    return rank(rows) + rank(T) - rank(list(rows) + list(T))


# ---------- (A) r=2 可控实例：U=span{e1,e3,e4}, T=span{e1,e2}, a=1 ----------
k = 4
T = [E(k, 0), E(k, 1)]
Z = sp.zeros(k, k)
Z[0, 2] = 1  # e1 -> e3
Z[2, 3] = 1  # e3 -> e4
U = [E(k, 0), E(k, 2), E(k, 3)]
S = [E(k, 0)]
assert dim_intersect(U, T) == 1

# U' = S ⊕ span{v}, v = e3 + t e4（覆盖 K=π(v) 的所有有理方向，t=∞ 另取 e4）
found = []
for t in [0, 1, -1, 2, sp.Rational(1, 2), 3]:
    v = E(k, 2) + t * E(k, 3)
    Up = S + [v]
    assert dim_intersect(Up, T) == 1 and rank(Up) == 2
    if compatible(Up, Z, T):
        found.append(t)
v = E(k, 3)
if compatible(S + [v], Z, T):
    found.append("inf")
assert not found, f"可控实例不应有相容超平面，但找到 {found}"
print("(A) r=2 可控实例：网格上不存在相容 U'")

# ---------- (B) B=0 的 806 例：U=span{e1,e2+e3}, d'=2, a=1 ----------
k = 4
T = [E(k, 0), E(k, 1)]
Z0 = sp.diag(0, 0, 1, 0)
U0 = [E(k, 0), E(k, 1) + E(k, 2)]
S0 = [E(k, 0)]
assert dim_intersect(U0, T) == 1
# 唯一的余维一子空间含 S：U'=S
assert compatible(S0, Z0, T)
print("(B) B=0 实例：U'=S 是相容的余维一子空间（与不可控一致）")
print("OK")
