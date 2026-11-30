"""845 的商不变约化核对：A_Q(R_T)⊆R_T 时，E⊄R_T 必不可控。

[精确验证]：一个小例子，两个 E。
  V=C^4, T=span{e1,e2}, V̄=span{e3,e4};
  A_T(e1)=e3, A_T(e2)=0  => R_T=Ce3;
  A_Q(e3)=e3, A_Q(e4)=2e4 => A_Q(R_T)⊆R_T.
  S=Ce1, a=1.
  E1=Ce3 (⊆R_T): U=span{e1,e3}, PBH 可控 (A=e3->e3, B=e3).
  E2=V̄ (⊄R_T): U=span{e1,e3,e4}, PBH 不可控 (可达只有 Ce3).
"""

import sympy as sp

k = 4
e = [sp.Matrix([[1 if j == i else 0 for j in range(k)]]) for i in range(k)]
T = [e[0], e[1]]
# V̄ 坐标：e3,e4
A_T = {0: e[2], 1: sp.zeros(1, k)}          # A_T(e1)=e3, A_T(e2)=0
A_Q = {2: e[2], 3: 2 * e[3]}                # A_Q(e3)=e3, A_Q(e4)=2e4


def F_U(u):
    """u = s + σ(e) + t_e；φ=0 时 t_e=0。"""
    v = sp.zeros(1, k)
    # 分解：前两位是 T 分量，后两位是 V̄ 分量
    s = sp.Matrix([[u[0, 0], u[0, 1], 0, 0]])
    ebar = sp.Matrix([[0, 0, u[0, 2], u[0, 3]]])
    for i in range(2):
        v += s[0, i] * A_T[i]
    if ebar[0, 2] != 0:
        v += ebar[0, 2] * A_Q[2]
    if ebar[0, 3] != 0:
        v += ebar[0, 3] * A_Q[3]
    return v


def kalman_rank(E, S):
    # A: E→E, B: S→E, 坐标取 E 的基
    Eb = sp.Matrix.vstack(*E)
    # E 的基（行）到坐标：用右逆
    coords = lambda w: (w * Eb.T * (Eb * Eb.T).inv())
    Acols = [coords(F_U(x)) for x in E]
    A = sp.Matrix.vstack(*Acols)          # n×n，行 = F_U(e_i) 的坐标
    Bcols = [coords(F_U(s)) for s in S]
    B = sp.Matrix.vstack(*Bcols).T        # n×|S|
    # Kalman: [B, AB, ..., A^{n-1}B]
    n = A.rows
    blocks = [B]
    M = sp.eye(n)
    for _ in range(1, n):
        M = M * A
        blocks.append(M * B)
    return sp.Matrix.hstack(*blocks).rank()


S = [e[0]]
E1 = [e[2]]
E2 = [e[2], e[3]]
print("E1=Ce3  Kalman rank =", kalman_rank(E1, S), " (期望 1, 可控)")
print("E2=V̄    Kalman rank =", kalman_rank(E2, S), " (期望 1 < 2, 不可控)")
assert kalman_rank(E1, S) == 1
assert kalman_rank(E2, S) < 2

# --- 端到端：E=Ce3（⊆R_T）的纤维 gcd 应为 1（good）---
from itertools import combinations

lam = sp.symbols("lam")
Z = sp.zeros(k, k)
Z[0, 2] = 1   # e1 -> e3
Z[2, 2] = 1   # e3 -> e3
Z[3, 3] = 2   # e4 -> 2 e4
H = sp.Matrix.vstack(e[0], e[2], e[0] + e[2])  # q=3 > d'=2
g1, g2, g3 = sp.symbols("g1 g2 g3")
G = sp.Matrix.vstack(g1 * e[0], g2 * e[0], g3 * e[0])
P = sp.expand(lam * H - H * Z - G)
mins = []
for ri in combinations(range(3), 2):
    for ci in combinations(range(k), 2):
        d = sp.expand(P[list(ri), list(ci)].det())
        if d != 0:
            mins.append(d)
g = sp.Integer(0)
for d in mins:
    g = sp.gcd(g, d)
print("纤维 gcd =", sp.factor(g), " deg =", sp.degree(g, lam))
assert sp.degree(g, lam) == 0, "E=Ce3 应当 good"
print("OK")

