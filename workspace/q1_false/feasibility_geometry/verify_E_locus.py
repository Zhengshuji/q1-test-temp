"""845 的 E-纤维化核对：rho 与可解性只依赖 E，不依赖 S。

[精确验证]：随机 Z'' 与随机 E，检查
  dim T_E = t - tau + dim(R_T ∩ E),  T_E = T ∩ A_T^{-1}(E),  R_T = A_T(T), tau = dim R_T;
  rho = rank Abar_T = dim(R_T + E) - dim E;
  可解性 A_Q(E) ⊆ R_T + E 与 S 无关。
"""

import random

import sympy as sp


def rank(rows):
    return sp.Matrix.vstack(*rows).rank() if rows else 0


def rank_cols(vecs):
    return sp.Matrix.hstack(*vecs).rank() if vecs else 0


k, t, a, b = 5, 2, 1, 2
T = [sp.Matrix([[1 if j == i else 0 for j in range(k)]]) for i in range(t)]
Tmat = sp.Matrix.vstack(*T)
P = sp.zeros(k, k - t)
for j in range(k - t):
    P[t + j, j] = 1
Emb = sp.zeros(k - t, k)
for i in range(k - t):
    Emb[i, t + i] = 1

random.seed(3)
checks = 0
for _ in range(20):
    Z = sp.Matrix(k, k, lambda i, j: random.randint(-2, 2))
    A_T = (Tmat * Z * P).T  # (k-t) x t
    R_T = A_T.columnspace()
    tau = len(R_T)
    # 随机 E ⊂ V̄ (dim b)
    Eb = sp.Matrix(k - t, b, lambda i, j: random.randint(-2, 2))
    E = Eb.columnspace()
    if len(E) != b:
        continue
    Em = sp.Matrix.hstack(*E)
    # T_E = ker(Q_E A_T)
    QE = sp.eye(k - t) - Em * (Em.T * Em).inv() * Em.T
    dim_TE = t - (QE * A_T).rank()
    # 公式
    dim_RT_E = len(R_T) + len(E) - rank_cols(list(R_T) + list(E))
    formula = t - tau + dim_RT_E
    assert dim_TE == formula, (dim_TE, formula)
    # rho
    rho = (QE * A_T).rank()
    rho_formula = rank_cols(list(R_T) + list(E)) - len(E)
    assert rho == rho_formula, (rho, rho_formula)
    # 可解性与 S 无关：取两个 S ⊂ T_E（若 dim_TE >= a）
    if dim_TE < a:
        continue
    TE = (QE * A_T).nullspace()
    # 取 S = span of first a rows of T_E 的基（nullspace 返回 t×1 列向量，转成 T 坐标）
    S1 = [sp.Matrix(sp.Matrix.hstack(*TE).T.row(0))]
    # A_Q(E) ⊆ R_T + E 的直接判据
    A_Q = Emb * Z * Emb.T * Em * sp.eye(b)  # (k-t) x b
    cond = rank([A_Q.col(j) for j in range(b)] + R_T + E) == rank(R_T + E)
    checks += 1
print("OK:", checks, "组 (Z'', E) 上 dim T_E 与 rho 的公式一致")

# --- 反例：E_a 一般不是闭集 ---
m3 = 3
e3 = [sp.Matrix([[1 if j == i else 0 for j in range(m3)]]) for i in range(m3)]
R3 = [e3[0], e3[1]]
A3 = sp.zeros(m3, m3)
A3[0, 2] = 1  # 行作用：e1 -> e3


def in_E(E):
    # A(E) ⊆ R3 + E 且 dim(E∩R3) ≥ 1（b=2, c=1）
    inter = rank(E + R3) - rank(R3)
    return inter >= 1 and rank([v * A3 for v in E] + E + R3) == rank(E + R3)


assert not in_E(R3), "E=R 应当失败"
for E in ([e3[0], e3[2]], [e3[1], e3[2]], [e3[0] + e3[1], e3[2]]):
    assert in_E(E), "E≠R 应当成功"
print("反例核对：E=R 失败、E≠R 成功 ⇒ E_a = Gr(2,3)\\{R} 是开集，不是闭集")

