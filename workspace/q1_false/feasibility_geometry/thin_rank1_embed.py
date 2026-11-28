"""813 的精确验证：pencil 坏性 != 仿射族含秩 1 矩阵。

模型：H0 = [[1,0,0],[0,1,0]]，K(x) = [[1,x,0],[0,1,x]]。
对每个 x 计算 P_x(λ)=λH0-K(x) 的全部 2x2 子式，取 gcd，判断是否有公共根。
断言：K(x) 对所有测试 x 秩 2；x=0 有公共根 1；x=1,2 无公共根。

运行：python thin_rank1_embed.py
"""

import sympy as sp

lam, x = sp.symbols("lam x")


def minors(xv):
    H0 = sp.Matrix([[1, 0, 0], [0, 1, 0]])
    K = sp.Matrix([[1, xv, 0], [0, 1, xv]])
    P = lam * H0 - K
    out = []
    for j in range(3):
        for k in range(j + 1, 3):
            out.append(sp.expand(P[:, [j, k]].det()))
    return K, out


def common_roots(xv):
    K, ms = minors(xv)
    g = ms[0]
    for m in ms[1:]:
        g = sp.gcd(g, m)
    g = sp.Poly(g, lam)
    return K, ms, g


for xv in [0, 1, 2]:
    K, ms, g = common_roots(xv)
    print("x =", xv)
    print("  K =", K.tolist(), " rank =", K.rank())
    print("  minors =", [sp.factor(m) for m in ms])
    print("  gcd =", sp.factor(g.as_expr()), " degree =", g.degree())
    assert K.rank() == 2, "K(x) 应恒为秩 2"
    if xv == 0:
        assert g.degree() >= 1, "x=0 应有公共根"
        assert g.eval(1) == 0, "x=0 的公共根应为 1"
    else:
        assert g.degree() == 0, f"x={xv} 不应有公共根"

print("OK: rank-2 affine family has no rank-1 matrix, but x=0 is a bad pencil point.")
