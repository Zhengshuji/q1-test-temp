"""845：R_T-相对参数化的核对（[初步验证]）。

样本：N=C^3, R_T=Ce1, A_Q=J_3（e1->e2->e3->0），b=2。
比较
  (原) A_Q(E) ⊆ R_T + E
与
  (新) C_R(K)⊆H 且 \bar C ψ = -\bar D|_H,  K=E∩R_T, H=ρ(E), ρ:N→N/R_T.
覆盖范围仅此一组 (N,R_T,A_Q) 的随机 E；不是证明。
"""

import random

import sympy as sp


def rk(M):
    return sp.Matrix(M).rank()


A = sp.Matrix([[0, 0, 0], [1, 0, 0], [0, 1, 0]])   # 列作用 J3
R = [sp.Matrix([1, 0, 0])]
rho = lambda v: sp.Matrix([v[1], v[2]])             # N/R_T 坐标
sig = lambda h: sp.Matrix([0, h[0], h[1]])
C = lambda r: rho(A * r)
D = lambda h: rho(A * sig(h))

random.seed(1)
agree = 0
total = 0
for _ in range(300):
    E = [sp.Matrix([random.randint(-2, 2) for _ in range(3)]) for _ in range(2)]
    if rk(sp.Matrix.hstack(*E)) < 2:
        continue
    total += 1
    compat = rk(sp.Matrix.hstack(*[A * e for e in E], *E, *R)) == rk(sp.Matrix.hstack(*E, *R))
    e1 = R[0]
    K = [e1] if rk(sp.Matrix.hstack(*E, e1)) == 2 else []
    Hm = sp.Matrix.hstack(*[rho(e) for e in E])
    H = sp.Matrix.hstack(*Hm.columnspace())
    cond1 = all(rk(sp.Matrix.hstack(H, C(k))) == H.rank() for k in K)
    EH = sp.Matrix.hstack(*[rho(e) for e in E])
    cond2 = True
    for i in range(H.cols):
        h = H[:, i]
        try:
            c = EH.gauss_jordan_solve(h)[0]
        except Exception:
            cond2 = False
            break
        e = sum((c[j] * E[j] for j in range(len(E))), sp.zeros(3, 1))
        r = e - sig(h)
        if rk(sp.Matrix.hstack(H, C(r) + D(h))) != H.rank():
            cond2 = False
            break
    if (cond1 and cond2) == compat:
        agree += 1

print("agree:", agree, "/", total)
assert agree == total
print("OK（[初步验证]）")
