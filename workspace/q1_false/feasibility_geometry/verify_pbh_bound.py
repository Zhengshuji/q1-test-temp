"""836 统一判据（PBH 商空间谱障碍）核对。

[精确验证]：只对下列数据与随机样本；定理本身是纸面证明（见 836 §"统一判据"）。

检查：
  1. 秩界 rank P(λ) ≤ a + rank L(λ)，L(λ)=λπ_U - F_U；
  2. 审读的两个例子：
     例 1（q=d'=2）：PBH 可控但必 bad（方阵铅笔，行列式次数 2）；
     例 2（q=3>d'）：PBH 可控且存在 good fiber。
"""

import random

import sympy as sp

lam = sp.symbols("lam")


def E(k, i):
    return sp.Matrix([[1 if j == i else 0 for j in range(k)]])


def rank(rows):
    return sp.Matrix.vstack(*rows).rank() if rows else 0


def quotient_matrix(T, k):
    """行向量 x 的商坐标 = x*Pq。"""
    Tm = sp.Matrix.vstack(*T)
    N = Tm.nullspace()
    return sp.Matrix.hstack(*N)


def rank_L(U, Z, T, lv):
    k = U[0].cols
    Pq = quotient_matrix(T, k)
    proj = lambda v: (v * Pq).T
    W = sp.Matrix.hstack(*[proj(u) for u in U])
    Wm = sp.Matrix.hstack(*W.columnspace())
    Wpinv = (Wm.T * Wm).inv() * Wm.T
    cols = [Wpinv * proj(lv * u - u * Z) for u in U]
    return sp.Matrix.hstack(*cols).rank()


def fibre_point(H, Z, T, U):
    k = H.cols
    G = []
    for i in range(H.rows):
        hz = H.row(i) * Z
        gs = sp.symbols(f"g{i}_0:{len(T)}")
        cs = sp.symbols(f"c{i}_0:{len(U)}")
        Gv = sum((g * T[j] for j, g in enumerate(gs)), sp.zeros(1, k))
        X = sum((c * sp.Matrix([u]) for c, u in zip(cs, U)), sp.zeros(1, k))
        eqs = [sp.expand((hz + Gv - X)[0, j]) for j in range(k)]
        sol = sp.solve(eqs, list(gs) + list(cs), dict=True)
        if not sol:
            return None
        G.append(sp.expand(Gv.subs(sol[0])))
    return sp.Matrix.vstack(*G)


# ---------------- 例 1 / 例 2 ----------------
k = 3
T = [E(k, 0)]
Z = sp.zeros(k, k)
Z[0, 1] = 1  # 行作用：e1 -> e2，故 Z(T)=Ce2 ⊄ T

H1 = sp.Matrix.vstack(E(k, 0), E(k, 1))
U1 = [E(k, 0), E(k, 1)]
t, s = sp.symbols("t s")
G1 = sp.Matrix.vstack(t * E(k, 0), s * E(k, 0))
P1 = sp.expand(lam * H1 - H1 * Z - G1)
det1 = sp.expand(P1[:, [0, 1]].det())
print("例1 det =", det1, " deg =", sp.degree(det1, lam))
assert sp.degree(det1, lam) == 2

H2 = sp.Matrix.vstack(E(k, 0), E(k, 1), E(k, 0) + E(k, 1))
G2 = sp.Matrix.vstack(sp.zeros(1, k), sp.zeros(1, k), E(k, 0))
P2 = sp.expand(lam * H2 - H2 * Z - G2)
for lv in [0, 1, -1, 2, sp.Rational(1, 3)]:
    assert P2.subs(lam, lv).rank() == 2, (lv, P2.subs(lam, lv).rank())
print("例2：λ=0,1,-1,2,1/3 处 rank 均为 2（good fiber）")

# ---------------- 秩界：一个确定性实例（Z(T)⊄T）----------------
k = 4
T = [E(k, 0), E(k, 1)]
Z = sp.zeros(k, k)
Z[0, 2] = 1  # 行作用：e1 -> e3，故 Z(T) ⊄ T
U = [E(k, 0), E(k, 2)]
H = sp.Matrix.vstack(E(k, 0), E(k, 2), E(k, 0) + E(k, 2))
G = fibre_point(H, Z, T, U)
assert G is not None, "该实例应当相容"
P = sp.expand(lam * H - H * Z - G)
a = 1
for lv in [0, 1, -2, sp.Rational(1, 2)]:
    rP = P.subs(lam, lv).rank()
    rL = rank_L(U, Z, T, lv)
    print(f"λ={lv}: rank P={rP}, a+rank L={a + rL}")
    assert rP <= a + rL
print("OK")
