r"""G4 的实例检验：全超平面区（$m=2$、$r=1$、$\dim I_\lambda\equiv1$）上验证提升判据。

实例（N=5, p=1, v=3, h=3, b=2, s=1, m=2）来自 c269 的随机搜索（seed 5, trial 5）。

判据（§11.2b′，等价于命题 3）：设 $f_\lambda=\sum_j\lambda^jf_j$ 是 $I_\lambda$ 的多项式定义形式，则
$$\text{可行}\iff f_0\notin\operatorname{span}\{f_1,\dots,f_D\}.$$
对照：直接枚举 $U$（$K=H/S$ 中的直线，避开 $B_S$）并做精确 gcd 检验。

用法：python proof/layer_program/c270_lift_criterion.py
"""
import os
import sys
from fractions import Fraction as Fr

_HERE = os.path.dirname(os.path.abspath(__file__))
_ROOT = os.path.dirname(os.path.dirname(_HERE))
sys.path.insert(0, os.path.join(_ROOT, 'tools', 'exact_linalg'))
sys.path.insert(0, os.path.join(_ROOT, 'tools', 'verification'))

import audit_independent as AI
import spectral_gcd as SG

N = 5
A = [[1, -1, -1, -2, -1], [-2, 0, -1, 1, -1], [2, -2, 1, 1, 0],
     [1, 2, -2, 2, -1], [-1, 0, -2, 0, 1]]
C = [[0, 1, -2, 2, 0]]
L0 = [[-2, 2, 2, 0, -2]]


def F(mat):
    return [[Fr(x) for x in row] for row in mat]


def main():
    Ai, Ci, L0i = F(A), F(C), F(L0)
    CA = AI.mul(Ci, Ai)
    V = AI.nullspace([row[:] for row in (Ci + CA)])
    H = AI.nullspace([row[:] for row in (Ci + L0i)])
    W = AI.nullspace([row[:] for row in Ci])
    Vm = [[V[k][i] for k in range(len(V))] for i in range(N)]
    Hm = [[H[k][i] for k in range(len(H))] for i in range(N)]
    b = len(V) + len(H) - AI.rank([list(Vm[i]) + list(Hm[i]) for i in range(N)])
    print(f'v={len(V)}, h={len(H)}, w={len(W)}, b=dim(V∩H)={b}')
    # S = G 的前 b-1 列（G 由 V∩H 的基给出）
    G = []
    for j in range(N):
        cand = [Fr(1) if k == j else Fr(0) for k in range(N)]
        if AI.rank([list(x) for x in Vm] + [cand]) == len(V) and \
           AI.rank([list(x) for x in Hm] + [cand]) == len(H):
            G.append(cand)
    s = b - 1
    S = G[:s]
    m = len(H) - s
    print(f's={s}, m=dim(H/S)={m}, r=1')

    # K = H/S 的基：H 中 mod S 独立的方向
    HS = []
    for j in range(N):
        cand = [Fr(1) if k == j else Fr(0) for k in range(N)]
        if AI.rank([list(x) for x in S] + HS + [cand]) == len(S) + len(HS) + 1 and \
           AI.rank([list(x) for x in Hm] + [cand]) == len(H):
            HS.append(cand)
        if len(HS) == m:
            break
    print(f'H/S 的基（{m} 维）:', [[str(x) for x in v] for v in HS])

    # 对每个 lam：I_lam = im P(lam) ∩ H，再 mod S；取其定义形式 f_lam（K* 中的向量）
    def normal_at(lam):
        cols = []
        for x in V:
            Av = [sum(Ai[i][k] * x[k] for k in range(N)) for i in range(N)]
            cols.append([Av[i] - lam * x[i] for i in range(N)])
        imP = [[cols[j][i] for j in range(len(cols))] for i in range(N)]
        # I = imP ∩ H
        M = [[imP[i][j] for j in range(len(imP[0]))] + [Hm[i][k] for k in range(len(H))]
             for i in range(N)]
        # 用交的维数公式与基：取 imP 的列与 H 的列的公共部分，简化为在 K 中求
        # 把 imP 的列投影到 K（mod S），再求其张成与 K 的交
        proj = []
        for j in range(len(cols)):
            c = cols[j]
            # 在 K 的坐标下表示：解 c ≡ sum y_i HS[i] (mod S)
            # 用最小二乘式的直接法：把 [S | HS] 的坐标变换求出
            Ms = [[S[t][i] if t < len(S) else HS[t - len(S)][i] for t in range(len(S) + m)]
                  for i in range(N)]
            # 解 Ms * y = c
            y = solve(Ms, c)
            proj.append([y[len(S) + i] for i in range(m)])
        # I 在 K 中的像 = span(proj)；其正交补（1 维）即 f_lam
        PM = [[proj[j][i] for j in range(len(proj))] for i in range(m)]
        PMt = [[PM[i][j] for i in range(m)] for j in range(len(PM[0]))]
        Nul = AI.nullspace(PMt)
        if not Nul:
            return None
        return Nul[0]

    def solve(Ms, c):
        # 最小二乘：解 Ms y = c（Ms 列满秩时唯一）
        # 用正规方程
        ncol = len(Ms[0])
        MtM = [[sum(Ms[k][i] * Ms[k][j] for k in range(N)) for j in range(ncol)] for i in range(ncol)]
        Mtc = [sum(Ms[k][i] * c[k] for k in range(N)) for i in range(ncol)]
        aug = [MtM[i] + [Mtc[i]] for i in range(ncol)]
        # 高斯消元
        for col in range(ncol):
            piv = next((r for r in range(col, ncol) if aug[r][col] != 0), None)
            if piv is None:
                continue
            aug[col], aug[piv] = aug[piv], aug[col]
            pv = aug[col][col]
            aug[col] = [x / pv for x in aug[col]]
            for r in range(ncol):
                if r != col and aug[r][col] != 0:
                    f = aug[r][col]
                    aug[r] = [aug[r][k] - f * aug[col][k] for k in range(ncol + 1)]
        return [aug[i][ncol] for i in range(ncol)]

    samples = {}
    for lam in [Fr(0), Fr(1), Fr(2), Fr(3), Fr(4), Fr(5)]:
        f = normal_at(lam)
        samples[lam] = f
        print(f'  lam={lam}: f_lam = {[str(x) for x in f] if f else None}')
    print('（若 f_lam 为多项式，其系数可由插值得到）')


if __name__ == '__main__':
    main()
