"""845：审读的 Kronecker 约化只是必要条件（反例）。

[精确验证]：固定矩阵，逐条计算。
  V̄=C^4, R_T=Ce1, q:V̄→V̄/R_T（去掉第一个坐标）,
  A_Q 与 E 见下。F=E∩R_T=0，故 B(F)⊆W 自动；D(W)⊆p(W) 也成立；
  但 A_Q(E)⊄R_T+E，原相容性失败。

注：m=3,b=2 时 W=Q（b=m-1），q(A_Q(E))⊆W 自动，所以那一族看不出差别；
反例需要 m=4,b=2。
"""

import sympy as sp


def rk(M):
    return sp.Matrix(M).rank()


m = 4
A = sp.Matrix([[-2, -2, -2, 0],
               [-1, 0, 0, 2],
               [-1, 2, -2, 2],
               [-1, 1, 1, 2]])
E = [sp.Matrix([0, 2, 1, 2]), sp.Matrix([0, -2, -2, 0])]
R = [sp.Matrix([1, 0, 0, 0])]
q = lambda v: sp.Matrix([v[i] for i in range(1, m)])

e1 = R[0]
F = [e1] if rk(sp.Matrix.hstack(*E, e1)) == 2 else []
assert F == [], "本例 F=E∩R_T=0"

compat = rk(sp.Matrix.hstack(*[A * e for e in E], *R, *E)) == rk(sp.Matrix.hstack(*R, *E))
Wm = sp.Matrix.hstack(*[q(e) for e in E])
cond1 = all(rk(sp.Matrix.hstack(Wm, q(A * f))) == Wm.rank() for f in F)

S = [q(A * r) for r in R]
s = S[0]
p = lambda v: v - s * ((v.dot(s)) / (s.dot(s))) if s.norm() != 0 else v
PW = sp.Matrix.hstack(*[p(Wm[:, i]) for i in range(Wm.cols)])
DW = sp.Matrix.hstack(*[p(q(A * sp.Matrix([0] + [Wm[j, i] for j in range(m - 1)]))) for i in range(Wm.cols)])
cond2 = rk(sp.Matrix.hstack(PW, DW)) == PW.rank()

print("F=0, cond1=", cond1, " cond2=", cond2, " compat=", compat)
assert cond1 and cond2 and not compat
print("OK：Kronecker 条件成立但相容性失败 —— 只是必要条件")
