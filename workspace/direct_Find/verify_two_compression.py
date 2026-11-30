"""direct_Find 的两条固定纤维判据：小型精确算例。

[精确验证]（对下面这组指定矩阵，用有理/整数算术判定），不是证明。
  · 双压缩判据 P(y,D) = gamma(D) * Res_lambda(f0, f_D)
  · Gram--Sylvester 判据 rank R_m(Q) = 2m - deg gcd(全部 m 阶子式)

模型：m=2, q=3，X 取 rank 2，M(λ)=λX-B。
  y_feas: B=[[1,0],[0,1],[0,0]] -> M 处处满列秩（2 阶子式 det[[-1,0],[λ,-1]]=1）。
  y_bad : B=0                     -> M(0)=0，秩 0。
"""

from fractions import Fraction

import sympy as sp

lam = sp.symbols("lam")


def build(B):
    X = sp.Matrix([[0, 0], [1, 0], [0, 1]])
    B = sp.Matrix(B)
    return X, lam * X - B


def minors_gcd(M, m=2):
    rows = M.rows
    g = sp.Integer(0)
    for i in range(rows):
        for j in range(i + 1, rows):
            sub = M[[i, j], :]
            if sub.rows == m:
                g = sp.gcd(g, sp.expand(sub.det()))
    return sp.factor(g)


def gram_sylvester(Q, m):
    """Q 是 m x q；返回 R_m(Q) 与 rank。"""
    q = Q.cols
    ts = list(range(m + 1))
    S = sp.Matrix(m + 1, m + 1, lambda i, j: sp.expand((Q.subs(lam, ts[i]) * Q.subs(lam, ts[j]).T).det()))
    V = sp.Matrix(m + 1, m + 1, lambda i, a: ts[i] ** a)
    G = V.inv() * S * V.inv().T
    # 系数向量 c_J 是 m+1 维；移位嵌入 J_j: e_a -> lambda^(a+j) 在 2m 维空间
    R = sp.zeros(2 * m, 2 * m)
    for j in range(m):
        for a in range(m + 1):
            for b in range(m + 1):
                R[a + j, b + j] += G[a, b]
    return sp.expand(R)


def two_compression(M):
    m = M.cols
    q = M.rows
    X = sp.Matrix([[0, 0], [1, 0], [0, 1]])
    S = sp.Matrix([[0, 1, 0], [0, 0, 1]])
    assert S * X == sp.eye(2), "S 必须是 X 的左逆"
    f0 = sp.expand((S * M).det())
    out = []
    for D in [sp.Matrix([[1, 0], [0, 1], [1, 1]]),
              sp.Matrix([[2, 1], [1, 3], [0, 1]]),
              sp.Matrix([[1, 1], [2, 1], [1, 0]])]:
        gamma = sp.expand((D.T * X).det())
        fD = sp.expand((D.T * M).det())
        P = sp.expand(gamma * sp.resultant(f0, fD, lam))
        out.append((D, gamma, f0, fD, P))
    return out


feas = [[1, 0], [0, 1], [0, 0]]
bad = [[0, 0], [0, 0], [0, 0]]

for name, B in [("feasible", feas), ("bad", bad)]:
    X, M = build(B)
    assert X.rank() == 2, "X 必须满列秩"
    g = minors_gcd(M)
    Q = M.T
    R = gram_sylvester(Q, 2)
    rk = R.rank()
    print(f"[{name}] gcd={g} deg={sp.degree(g, lam)} rankR={rk} (expect {4 - sp.degree(g, lam)})")
    assert rk == 4 - sp.degree(g, lam)
    for D, gamma, f0, fD, P in two_compression(M):
        print(f"   D={D.tolist()} gamma={gamma} f0={sp.factor(f0)} fD={sp.factor(fD)} P={sp.factor(P)}")
        if name == "feasible":
            assert gamma != 0 and P != 0, "可行点 + 一般 D 应有 P≠0"
        else:
            assert P == 0, "坏点必须 P=0（对所有 D）"

print("OK: 两判据在这组算例上与预期一致。")
