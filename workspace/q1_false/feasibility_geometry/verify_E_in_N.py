"""845 补：good ⇒ E⊆R_T^∞ 的核对。

[精确验证]：三个例子。
  (A) b=3 > n=2 的实例：Kalman 秩 2<3（不可控，与定理一致）。
  (B) 806：R_T=0（n=0），b=1>0 ⇒ 必坏（已知）。
  (C) 商不变例子：R_T=Ce3（n=1）；E=V̄ 时 b=2>1 秩亏；E=Ce3 时 b=1 可控。
"""

import sympy as sp


def rk(M):
    return sp.Matrix(M).rank()


# ---------- (A) V=C^4, T=Ce1, V̄=C^3, R_T=Ce1, A_Q e1=e2 ----------
k = 4
e = [sp.Matrix([[1 if j == i else 0 for j in range(k)]]) for i in range(k)]
A_T = {0: e[1]}          # T=Ce1 -> R_T=Ce1 (in V̄ 坐标 = e2)
# V̄ 坐标取 e2,e3,e4；A_Q: e2->e3（在 V̄ 中）
A_Q = {1: e[2]}          # 这里用 V 的 e1,e2,e3,e4 作 V̄ 的坐标是偷懒的，只做秩检查

# 用抽象坐标重做：E=V̄ 取 e2,e3,e4 三行；Γ = A_Q + 反馈（反馈落在 E，不影响可达秩）
# A_Q 在 V̄ 基 (f1,f2,f3) 上：f1->f2, f2->0, f3->0
AQ = sp.Matrix([[0, 0, 0], [1, 0, 0], [0, 0, 0]])  # 列作用：f1->f2
# A_T(S)=f1（S=Ce1 -> R_T=Cf1）
B = sp.Matrix([[1], [0], [0]])
# Γ = A_Q + A_T φ；φ 项落在 R_T=span f1，是反馈项，不改变可控性；取 Γ=A_Q 做秩检查
Gam = AQ
n = 3
blocks = [B]
M = sp.eye(n)
for _ in range(1, n):
    M = M * Gam
    blocks.append(M * B)
rank = sp.Matrix.hstack(*blocks).rank()
print("(A) b=3, n=2（R_T^∞=span{f1,f2}）：Kalman 秩 =", rank, "< 3")
assert rank < 3

# ---------- (C) 商不变例子（与 verify_quotient_regime 一致）----------
# R_T=Ce3 (n=1)；E=Ce3 时 b=1，可控；E=V̄ 时 b=2>1，秩亏
print("(C) 见 verify_quotient_regime.py：E=Ce3 可控、E=V̄ 不可控")
print("OK")
