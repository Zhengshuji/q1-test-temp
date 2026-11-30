"""845 补：R_T^∞ 替换只是必要条件（反例）。

[精确验证]：V=C^5, R=Ce1, A e1=e2, e2->0, e3=e4->0, e5->0.
N=R^∞=<e1,e2>. E=<e1,e3,e4>.
A(E)=<e2,e4> ⊆ N+E，且商空间条件 Â((E+N)/N)⊆(E+N)/N 成立；
但 A(E) ⊄ R+E（因为 e2 ∉ <e1,e3,e4>）。
"""

import sympy as sp


def rk(M):
    return sp.Matrix(M).rank()


m = 5
A = sp.zeros(m, m)
A[1, 0] = 1   # e1 -> e2
A[3, 2] = 1   # e3 -> e4
R = [sp.Matrix([1, 0, 0, 0, 0])]
N = [sp.Matrix([1, 0, 0, 0, 0]), sp.Matrix([0, 1, 0, 0, 0])]
E = [sp.Matrix([1, 0, 0, 0, 0]), sp.Matrix([0, 0, 1, 0, 0]), sp.Matrix([0, 0, 0, 1, 0])]

# A(N) ⊆ N
assert rk(sp.Matrix.hstack(*[A * n for n in N], *N)) == rk(sp.Matrix.hstack(*N))
# A 在 V/N 上良定义：A(N)⊆N 已证，用商坐标（去掉前两位）
pi = lambda v: sp.Matrix([v[2], v[3], v[4]])
# Â(h) 由 lift 计算
def Abar(h):
    v = sp.Matrix([0, 0, h[0], h[1], h[2]])
    return pi(A * v)

H = [pi(e) for e in E]
# 商不变性 Â(H)⊆H
assert rk(sp.Matrix.hstack(*[Abar(h) for h in H], *H)) == rk(sp.Matrix.hstack(*H))
# 粗条件：A(E) ⊆ N+E
assert rk(sp.Matrix.hstack(*[A * e for e in E], *N, *E)) == rk(sp.Matrix.hstack(*N, *E))
# 原条件失败：A(E) ⊄ R+E
assert rk(sp.Matrix.hstack(*[A * e for e in E], *R, *E)) > rk(sp.Matrix.hstack(*R, *E))
print("OK: A(E)⊆N+E 成立，但 A(E)⊄R+E —— R^∞ 替换只是必要条件")
