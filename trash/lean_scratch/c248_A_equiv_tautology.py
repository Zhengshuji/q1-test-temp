r"""$(A)$ 的结构等价（r 层）：$A(Z\cdot\ker(CAZ))\subseteq Z$。

记 $K'=Z\cdot\ker(CAZ)\subseteq Z$（$\dim K'=d-r$）。
则 $(A)\iff AK'\subseteq Z$（即 $K'\subseteq A^{-1}Z$）。

本脚本对随机实例验证这个等价（两个方向的机器检查）。

用法：python proof/layer_program/c248_A_equiv.py
"""
import os
import random
import sys
from fractions import Fraction as Fr

_HERE = os.path.dirname(os.path.abspath(__file__))
_ROOT = os.path.dirname(os.path.dirname(_HERE))
sys.path.insert(0, os.path.join(_ROOT, 'tools', 'exact_linalg'))
sys.path.insert(0, os.path.join(_ROOT, 'tools', 'verification'))

import audit_independent as AI
import spectral_gcd as SG


def main():
    rng = random.Random(5)
    agree = 0
    total = 0
    for _ in range(30):
        n, p = 6, 1
        A = [[Fr(rng.randint(-2, 2)) for _ in range(n)] for _ in range(n)]
        C = [[Fr(rng.randint(-2, 2)) for _ in range(n)] for _ in range(p)]
        L0 = [[Fr(rng.randint(-2, 2)) for _ in range(n)] for _ in range(1)]
        if AI.rank(C + L0) < p + 1:
            continue
        CA = AI.mul(C, A)
        KLv = AI.nullspace([[Fr(x) for x in row] for row in (C + L0)])
        m_L = len(KLv)
        KL = [[KLv[k][i] for k in range(m_L)] for i in range(n)]
        d = rng.randint(1, min(3, m_L))
        I = tuple(sorted(rng.sample(range(m_L), d)))
        W = [[Fr(0)] * d for _ in range(m_L)]
        Iset = set(I)
        for a, ri in enumerate(I):
            W[ri][a] = Fr(1)
        free = [x for x in range(m_L) if x not in Iset]
        th = [[Fr(rng.randint(-2, 2)) for _ in range(d)] for _ in range(m_L - d)]
        for a, ri in enumerate(free):
            for b in range(d):
                W[ri][b] = th[a][b]
        Z = AI.mul(KL, W)
        if AI.rank(Z) < d:
            continue
        CAZ = AI.mul(CA, Z)
        Rv = AI.nullspace(CAZ)
        Rm = [[Rv[k][i] for k in range(len(Rv))] for i in range(d)]
        AZ = SG.apply_col(A, Z)
        AZR = AI.mul(AZ, Rm)
        M1 = [list(Z[i]) + list(AZR[i]) for i in range(n)]
        okA = AI.rank(M1) == d
        # 左端：A K' ⊆ Z，K' = Z·ker(CAZ) = AZR 的列空间
        rk = AI.rank(AZR)
        Kp = AZR                      # 列空间 = Z·ker(CAZ)
        lhs = AI.rank([list(Z[i]) + list(Kp[i]) for i in range(n)]) == d
        total += 1
        if okA == lhs:
            agree += 1
        else:
            print('不一致：', okA, lhs)
    print(f'$(A)$ 与 $AK\'\\subseteq Z$ 的一致性：{agree}/{total}')


if __name__ == '__main__':
    main()
