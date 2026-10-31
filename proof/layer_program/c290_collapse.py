r"""c290：坍缩问题——$\operatorname{span}(X)=L$ 何时成立？（新方向 C）

**问题**：$X=\operatorname{Gr}(r,m)\cap\mathbb P(K)$，$K$ 由 $D$ 条线性条件切出（$\dim K=\binom mr-D$）。
问：$\operatorname{span}(X)=\mathbb P(K)$（等价地，$\dim\operatorname{span}= \binom mr-D$）何时成立？

**已知**：
- $r=1$：$\operatorname{Gr}(1,m)=\mathbb P^{m-1}$ 是整空间 ⟹ 恒有 $X=\mathbb P(K)$ ⟹ **恒坍缩**；
- $(r,m)=(2,4)$：$\operatorname{rank}(Q|_K)\ge2$（A2 §29.2c）⟹ 二次型张成整空间 ⟹ **恒坍缩**；
- 一般 $(r,m)$：**空白**（本脚本的第一步）。

**做法**（对 $(2,m)$，$m=4,5,6$）：
1. 取 $D$ 个随机整数反对称矩阵 $\omega_1,\dots,\omega_D$；$K=\bigcap_i\ker(\omega_i\text{-作用})$；
2. **采样点**：随机 $u$，解线性方程组 $\omega_i(u,v)=0$ 得 $v$ ⟹ $U=\operatorname{span}(u,v)$ 是 $X$ 的点；
3. 累积 Plücker 向量，算秩 ⟹ $\operatorname{span}(X)$ 维数的**下界**；
4. 与 $\dim L=\binom m2-D$ 比较。

**警告**：采样只给下界；若达到满维则 $\operatorname{span}(X)=L$ ✓（确定）；若未达到，可能是退化，也可能是采样遗漏。

用法：python proof/layer_program/c290_collapse.py
"""
import os
import random
import sys
from fractions import Fraction as Fr

_HERE = os.path.dirname(os.path.abspath(__file__))
_ROOT = os.path.dirname(os.path.dirname(_HERE))
sys.path.insert(0, os.path.join(_ROOT, 'tools', 'exact_linalg'))

import audit_independent as AI


def pairs(m):
    return [(i, j) for i in range(m) for j in range(i + 1, m)]


def plucker(u, v, m):
    out = []
    for (i, j) in pairs(m):
        out.append(u[i] * v[j] - u[j] * v[i])
    return out


def random_skew(m, rng):
    M = [[Fr(0)] * m for _ in range(m)]
    for (i, j) in pairs(m):
        x = Fr(rng.randint(-2, 2))
        M[i][j] = x
        M[j][i] = -x
    return M


def sample_points(forms, m, rng, nsamp=400):
    """采样 X 的点（Plücker 向量）。"""
    pts = []
    for _ in range(nsamp):
        u = [Fr(rng.randint(-3, 3)) for _ in range(m)]
        if all(x == 0 for x in u):
            continue
        # 方程：对每个 form，sum_j form[i][j] u[j] v[i] 的反对称配对 -> 线性方程 in v
        eqs = []
        for F in forms:
            row = [sum(F[i][j] * u[j] for j in range(m)) for i in range(m)]  # (F u)_i
            # ω(u,v) = sum_i row_i v_i
            eqs.append(row)
        ker = AI.nullspace(eqs) if eqs else [[Fr(1) if i == k else Fr(0) for k in range(m)] for k in range(m)]
        if len(ker) < 1:
            continue
        v = [sum(Fr(rng.randint(-2, 2)) * ker[t][i] for t in range(len(ker))) for i in range(m)]
        if all(x == 0 for x in v):
            continue
        p = plucker(u, v, m)
        if all(x == 0 for x in p):
            continue
        pts.append(p)
    return pts


def main():
    rng = random.Random(20261031)
    print("坍缩问题：span(X) 的下界 vs dim L = C(m,2) − D\n")
    print(f"{'m':<4}{'D':<4}{'dim L':<8}{'样本点':<7}{'span 下界':<10}结论")
    for m in (4, 5, 6):
        for D in (1, 2, 3):
            forms = [random_skew(m, rng) for _ in range(D)]
            pts = sample_points(forms, m, rng, nsamp=300)
            if not pts:
                print(f"{m:<4}{D:<4}{'?':<8}{0:<7}{'-':<10}无样本")
                continue
            dimL = len(pairs(m)) - D
            rk = AI.rank(pts)
            verdict = "span=L ✓（非退化）" if rk >= dimL else f"下界 {rk} < {dimL}（可能退化 or 采样不足）"
            print(f"{m:<4}{D:<4}{dimL:<8}{len(pts):<7}{rk:<10}{verdict}")
    print("\n已知的确定性结论：r=1 恒坍缩；m=4 恒坍缩（A2 §29.2c）。")
    print("本表是 (2,m) 的**下界**数据；若某行达到满维，则该情形确定非退化。")


if __name__ == '__main__':
    main()
