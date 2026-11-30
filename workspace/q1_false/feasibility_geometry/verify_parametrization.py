"""845 核对：U ↔ (S,E,phi) 参数化与相容性线性方程。

[精确验证]：对若干随机 Z'' 与固定的 (S,E) 检查
  (1) 由 (S,E,phi) 构造的 U 满足 dim U=d'、dim(U∩T)=a、dim pi(U)=b；
  (2) UZ''⊆U+T 等价于 A_T(S)⊆E 且 Abar_T∘phi = -Abar_Q|_E；
  (3) 纤维维数 = b(t-a-rho)，rho=rank Abar_T。
"""

import random

import sympy as sp


def rank(rows):
    return sp.Matrix.vstack(*rows).rank() if rows else 0


k, t, a, b = 5, 2, 1, 2
d = a + b
T = [sp.Matrix([[1 if j == i else 0 for j in range(k)]]) for i in range(t)]
P = sp.zeros(k, k - t)
for j in range(k - t):
    P[t + j, j] = 1
proj = lambda v: v * P

S = [T[0]]
E = [sp.Matrix([[1, 0, 0]]), sp.Matrix([[0, 1, 0]])]
lifts = [sp.zeros(1, t), sp.Matrix([[0, 1]])]


def lift_to_V(e):
    v = sp.zeros(1, k)
    for j in range(k - t):
        v[0, t + j] = e[0, j]
    return v


Tmat = sp.Matrix.vstack(*T)
U = list(S) + [lift_to_V(E[i]) + lifts[i] * Tmat for i in range(b)]
assert rank(U) == d
assert rank(U) + rank(T) - rank(U + T) == a
assert rank([proj(u) for u in U]) == b


def compat(U, Z):
    return rank([u * Z for u in U] + U + T) == rank(U + T)


Emb = sp.zeros(k - t, k)
for i in range(k - t):
    Emb[i, t + i] = 1
Emat = sp.Matrix.vstack(*E)

random.seed(0)
checked = 0
for _ in range(15):
    Z = sp.Matrix(k, k, lambda i, j: random.randint(-2, 2))
    A_T = (Tmat * Z * P).T          # (k-t) x t
    Elift = Emat * Emb              # b x k
    A_Q = (Elift * Z * P).T         # (k-t) x b
    QE = sp.eye(k - t) - Emat.T * (Emat * Emat.T).inv() * Emat
    Abar_T = QE * A_T
    Abar_Q = QE * A_Q

    cond1 = rank([s * Z * P for s in S] + E) == rank(E)
    cond2 = all(sp.simplify(Abar_T * sp.Matrix(lifts[i]).T + Abar_Q * sp.eye(b).col(i)) == sp.zeros(k - t, 1)
                for i in range(b))
    assert (cond1 and cond2) == compat(U, Z)
    checked += 1
print("OK:", checked, "random Z checks passed")

Z = sp.Matrix(k, k, lambda i, j: random.randint(-2, 2))
A_T = (Tmat * Z * P).T
QE = sp.eye(k - t) - Emat.T * (Emat * Emat.T).inv() * Emat
rho = (QE * A_T).rank()
print("fiber dim:", b, "*", t - a, "-", rho, "=", b * (t - a - rho))
