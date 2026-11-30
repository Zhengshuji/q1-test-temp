"""836 补：a=0 时整层坏（定理的算例核对）。

[精确验证]：只对下列矩阵；命题本身是纸面证明（见 836 §"a=0 时整层坏"）。

命题：若 a=dim(U∩T)=0，则任何相容 U 都 bad（对任意 q,d',Z''）。
证明：U∩T=0 ⇒ U⊕T 直和。相容 ⇒ hZ''=φ(h)+τ(h)，φ(h)∈U, τ(h)∈T；
纤维点唯一且 G_i=-τ(h_i)；故 P(λ)=(λI-φ)H，φ:U→U 有复特征值 λ*，
rank P(λ*)=rank(λ*I-φ)<d'。
"""

import sympy as sp
from itertools import combinations

lam = sp.symbols("lam")


def analyse(H, U, T, Z):
    G = []
    for i in range(H.rows):
        hz = H.row(i) * Z
        gs = sp.symbols(f"g{i}_0:{len(T)}")
        cs = sp.symbols(f"c{i}_0:{len(U)}")
        Gv = sum((g * T[j] for j, g in enumerate(gs)), sp.zeros(1, H.cols))
        X = sum((c * sp.Matrix([u]) for c, u in zip(cs, U)), sp.zeros(1, H.cols))
        eqs = [sp.expand((hz + Gv - X)[0, j]) for j in range(H.cols)]
        sol = sp.solve(eqs, list(gs) + list(cs), dict=True)
        if not sol:
            return "nofiber"
        G.append(sp.expand(Gv.subs(sol[0])))
    G = sp.Matrix.vstack(*G)
    P = sp.expand(lam * H - H * Z - G)
    m = H.cols
    d = H.rank()
    mins = []
    for ri in combinations(range(H.rows), d):
        for ci in combinations(range(m), d):
            det = sp.expand(P[list(ri), list(ci)].det())
            if det != 0:
                mins.append(det)
    g = sp.Integer(0)
    for det in mins:
        g = sp.gcd(g, det)
    return sp.degree(sp.factor(g), lam) if g != 0 else None


# --- 例 1：q=d'=2, a=0 ---
k = 4
T = [sp.Matrix([[1, 0, 0, 0]])]
Z = sp.diag(1, 2, 3, 4)
for rows in ([[0, 0, 1, 0], [0, 0, 0, 1]],
             [[2, 0, 1, 0], [-1, 0, 0, 1]]):
    H = sp.Matrix(rows)
    d = analyse(H, rows, T, Z)
    print(f"q=d'=2  H={rows}  gcddeg={d}")
    assert d is not None and d >= 1

# --- 例 2：q=3 > d'=2, a=0 ---
rows = [[0, 0, 1, 0], [0, 0, 0, 1], [0, 0, 1, 1]]
H = sp.Matrix(rows)
d = analyse(H, [rows[0], rows[1]], T, Z)
print(f"q=3,d'=2 H={rows}  gcddeg={d}")
assert d is not None and d >= 1

# --- 例 3：q=2, d'=1, a=0（715 的特例）---
rows = [[0, 0, 1, 0], [0, 0, 2, 0]]
H = sp.Matrix(rows)
d = analyse(H, [rows[0]], T, Z)
print(f"q=2,d'=1 H={rows}  gcddeg={d}")
assert d is not None and d >= 1
print("OK: a=0 的三个例子都 bad。")
