"""836 的负对照：a=0 的"badness 在同一分支上变化"尝试**失败**。

[精确验证]（只对这一组矩阵）。设置：
  k=4, T=Ce1 (t=1), d'=1, a=0, Z''=diag(1,2,3,4).
  W'=Ce3, E=q^{-1}(W')=span{e1,e3}, X_{W'}=Gr(1,E)\\{Ce1}（连通）。
两个点 U=Ce3 与 U=span{e3+e1} 都 bad（gcd = λ-3）。

要点（也是上一版的错误）：a=0 的纤维点 G 必须同时满足
  G ∈ T  且  hZ'' + G ∈ U，
不能只取 G = -(hZ'') 的 T-分量。对 U=span{e3+e1}，正确解是 G=2e1；
用错解 G=-e1 会得到看似 good 的 P=λe3+λe1-3e3，从而误报反例。
"""

from itertools import combinations

import sympy as sp

lam = sp.symbols("lam")
Z = sp.diag(1, 2, 3, 4)
T = [sp.Matrix([[1, 0, 0, 0]])]  # Ce1


def fibre_rows(H, U):
    """解 h_i Z'' + G_i ∈ U, G_i ∈ T（对所有 i）。"""
    out = []
    for i in range(H.rows):
        hz = H.row(i) * Z
        gs = sp.symbols(f"g{i}_0:{len(T)}")
        cs = sp.symbols(f"c{i}_0:{len(U)}")
        G = sum((g * T[j] for j, g in enumerate(gs)), sp.zeros(1, 4))
        X = sum((c * sp.Matrix([u]) for c, u in zip(cs, U)), sp.zeros(1, 4))
        eqs = [sp.expand((hz + G - X)[0, j]) for j in range(4)]
        sol = sp.solve(eqs, list(gs) + list(cs), dict=True)
        assert sol, ("empty fibre", H.row(i), U)
        out.append(sp.expand(G.subs(sol[0])))
    return sp.Matrix.vstack(*out)


def gcd_minors(H, U):
    m = H.rows
    G = fibre_rows(H, U)
    P = sp.expand(lam * H - H * Z - G)
    minors = []
    for ri in combinations(range(m), m):
        for ci in combinations(range(4), m):
            d = sp.expand(P[list(ri), list(ci)].det())
            if d != 0:
                minors.append(d)
    g = sp.Integer(0)
    for d in minors:
        g = sp.gcd(g, d)
    return sp.factor(g), P


for name, rows in [("U=Ce3", [[0, 0, 1, 0]]), ("U=span(e3+e1)", [[1, 0, 1, 0]])]:
    H = sp.Matrix(rows)
    U = [r for r in rows]
    g, P = gcd_minors(H, U)
    print(f"{name}: P={P.tolist()}  gcd={g}  deg={sp.degree(g, lam)}")
    assert sp.degree(g, lam) == 1, "两个点都应当是 bad"

# 负对照：错误纤维 G=-e1 不满足 hZ''+G ∈ U
h = sp.Matrix([[1, 0, 1, 0]])
bad_G = sp.Matrix([[-1, 0, 0, 0]])
x = h * Z + bad_G  # 3e3
U2 = [sp.Matrix([[1, 0, 1, 0]])]
assert sp.Matrix.vstack(sp.Matrix([U2[0]]), x).rank() > 1, "3e3 不在 span{e3+e1} 中"
print("负对照通过：G=-e1 不是 U=span{e3+e1} 的纤维点。")
print("OK: 两个点在正确的纤维计算下都 bad，'同一分支上变化'不成立。")
