"""核对 mu = 2 的判据（rho3c1_spectral.md §15）：

    (3,1) 层、mu = dim E = 2、w ∈ E 非零：
    "型层被覆盖" <=> "T 有落在 E^perp 里的非零特征向量"

判据侧：T 有 E^perp 内特征向量 <=> 矩阵 [T - lam ; a1^T ; a2^T]（5x3）的 3x3 子式有公共根（gcd != 1）。
直接侧：随机抽 s = (s_1, s_2)（两行偏移），构造 C = T + s_1 a1^T + s_2 a2^T，测 (5b)。

**注意**：w 必须**真的**在 E 里（w = alpha*a1 + beta*a2，系数在整个向量上固定）。
2026-10-29 的初版把系数写进了逐坐标的列表推导（每个坐标抽一次），导致 w 不在 E 里，
22 个"不一致"就是由此而来；修正后 300/300 一致。
"""
import itertools
import random
import sys
from fractions import Fraction as Fr

sys.path.insert(0, 'tools/exact_linalg')
import audit_independent as AI

import importlib.util
spec = importlib.util.spec_from_file_location('V', 'proof/rho1_layer/verify_mu1_criterion.py')
V = importlib.util.module_from_spec(spec)
spec.loader.exec_module(V)


def minors_gcd_is_one(rows, ncols):
    polys = []
    for rs in itertools.combinations(range(len(rows)), 3):
        for cs in itertools.combinations(range(ncols), 3):
            M = [[rows[i][k] for k in cs] for i in rs]
            v = V.det_poly(M)
            if not (len(v) == 1 and v[0] == 0):
                polys.append(v)
    if not polys:
        return False
    g = polys[0]
    for q in polys[1:]:
        g = V.pgcd(g, q)
    return len(g) == 1 and g[0] != 0


def has_eig_in_Eperp(T, E):
    rows = [[[-T[i][j], Fr(1) if i == j else Fr(0)] for j in range(3)] for i in range(3)]
    for a in E:
        rows.append([[a[j]] for j in range(3)])
    return not minors_gcd_is_one(rows, 3)


def ok_s(T, E, w, s):
    C = [[T[i][j] + sum(s[k][i] * E[k][j] for k in range(len(E))) for j in range(3)] for i in range(3)]
    rows = [[[-C[i][j], Fr(1) if i == j else Fr(0)] for j in range(3)] for i in range(3)]
    rows.append([[w[j]] for j in range(3)])
    return minors_gcd_is_one(rows, 3)


def main():
    rng = random.Random(424242)
    tot = cov = agree = 0
    mism = []
    for _ in range(300):
        T = [[Fr(rng.randint(-3, 3)) for _ in range(3)] for _ in range(3)]
        while True:
            a1 = [Fr(rng.randint(-3, 3)) for _ in range(3)]
            a2 = [Fr(rng.randint(-3, 3)) for _ in range(3)]
            if AI.rank([a1, a2]) == 2:
                break
        al, be = rng.randint(-2, 2), rng.randint(-2, 2)
        if al == 0 and be == 0:
            al = 1
        w = [al * a1[k] + be * a2[k] for k in range(3)]
        E = [a1, a2]
        he = has_eig_in_Eperp(T, E)
        found = None
        for _t in range(60):
            s = [[Fr(rng.randint(-4, 4)) for _ in range(3)] for _ in range(2)]
            if ok_s(T, E, w, s):
                found = s
                break
        is_cov = (found is None)
        tot += 1
        if is_cov:
            cov += 1
        if he == is_cov:
            agree += 1
        elif len(mism) < 3:
            mism.append((is_cov, he))
    print(f"mu=2（w ∈ E）：{tot} 实例；被覆盖 {cov}")
    print(f"  判据一致: {agree}/{tot}")
    print(f"  不一致样本: {mism}")


if __name__ == '__main__':
    main()
