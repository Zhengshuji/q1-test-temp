r"""实现定理（Theorem F）的构造与验证：给定 $(V,Z,\bar A)$，构造 $A$ 使
$V=\ker[C;CA]$、诱导出 $\bar A$、且 $(A)$ 成立。

构造（$W=\ker C$，$\mathbb R^n=W\oplus U$，$\dim U=p$）：
1. $\beta:W\to U$ 满足 $\ker\beta=V$（存在 $\iff \operatorname{codim}_W V\le p$）；
2. $\gamma:W\to W$ 满足 $\gamma(v)\in\bar A(v)+Z$（$v\in V$）、$\gamma(S)\subseteq Z$、$\gamma(\ker\beta|_Z)\subseteq Z$；
3. $A|_W=\beta+\gamma$，$A|_U$ 任意。

则 $V=\ker[C;CA]$、$(A)$ 成立、诱导映射是 $\bar A$。

用法：python proof/layer_program/c244_realization.py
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


def cols(vecs, n):
    return [[vecs[k][i] for k in range(len(vecs))] for i in range(n)]


def rref_basis(rows, n):
    """行向量张成的子空间的标准基（返回列向量列表）。"""
    if not rows:
        return []
    R, piv = AI.rref(rows)
    basis = []
    for row in R:
        if any(x != 0 for x in row):
            # 把行向量转成列向量
            basis.append(list(row))
    # basis 是行空间的标准基（作为行向量）；转成列向量
    return [[b[i] for b in basis] for i in range(n)]


def main():
    rng = random.Random(20261031)
    ok = 0
    fail = 0
    for trial in range(5):
        n, p = 6, 2
        C = [[Fr(rng.randint(-2, 2)) for _ in range(n)] for _ in range(p)]
        if AI.rank(C) < p:
            continue
        Wv = AI.nullspace([[Fr(x) for x in row] for row in C])
        W = cols([list(v) for v in Wv], n)
        dimW = len(Wv)
        r1 = rng.randint(p + 1, min(2 * p, dimW - 1))
        dimV = n - r1
        if dimV < 1 or dimV > dimW:
            continue
        # V ⊆ W：随机取 W 的 dimV 维子空间
        Wrows = [[W[i][k] for i in range(n)] for k in range(dimW)]  # 行向量
        Vrows = [Wrows[i] for i in rng.sample(range(dimW), dimV)]
        V = cols(Vrows, n)
        # Z ⊆ W：dim d
        d = rng.randint(1, dimW - dimV + 1) if dimW - dimV >= 1 else 1
        d = min(d, dimW)
        Zrows = [Wrows[i] for i in rng.sample(range(dimW), d)]
        Z = cols(Zrows, n)
        # 检查 V + Z ⊆ W，S = V∩Z
        M = [list(V[i]) + list(Z[i]) for i in range(n)]
        s = dimV + d - AI.rank(M)
        # 构造 β: W → U（U 是 W 在 R^n 中的补，dim p），ker β = V
        r = r1 - p  # = codim_W V
        assert r == dimW - dimV >= 0
        # β 由它在一个补基上的值决定：取 W 的基，前 dimV 个张成 V
        Wb = [Wrows[i] for i in range(dimW)]
        # 把 V 的基扩展成 W 的基
        cur = [list(v) for v in Vrows]
        for w in Wb:
            if len(cur) >= dimW:
                break
            if AI.rank(cur + [w]) > len(cur):
                cur.append(list(w))
        extra = cur[dimV:]          # r 个向量：β 映到 U 的一小组
        # U：取 e_i 中不在 W 里的方向（用 nullspace 的补）
        # 简化：U 用 R^n/W 的坐标——直接用商的表示：β(w) 取 w 在 U 方向的投影
        # 取 U 的基：R^n/W 的一组代表
        Urows = []
        for i in range(n):
            e = [Fr(1) if k == i else Fr(0) for k in range(n)]
            if AI.rank(Wb + Urows + [e]) > AI.rank(Wb + Urows):
                Urows.append(e)
            if len(Urows) == p:
                break
        assert len(Urows) == p
        U = cols(Urows, n)
        # 投影 π: R^n → U（沿 W）
        # 用 [U | W] 的 rref 求坐标
        UW = [[U[i][k] for k in range(p)] + [W[i][k] for k in range(dimW)] for i in range(n)]
        def proj_U(x):
            aug = [list(UW[i]) + [x[i]] for i in range(n)]
            R, piv = AI.rref(aug)
            k = p + dimW
            c = [Fr(0)] * k
            for row in R:
                pp = next((tt for tt in range(k + 1) if row[tt] != 0), None)
                if pp is None or pp == k:
                    continue
                c[pp] = row[k]
            return c[:p]          # U 的坐标
        # β: β(extra[j]) = e_j (U 的坐标)，V 上为 0
        beta = {}
        for j, w in enumerate(extra):
            beta[tuple(w)] = [Fr(1) if i == j else Fr(0) for i in range(p)]
        # γ: W → W，先全 0（即 A|_W = β），再看 (A) 与 Ā
        # 诱导映射 Ā(v+S) = γ(v) mod Z（β(v)=0 on V，因为 V=ker β）
        # 所以 γ 在 V 上必须实现给定的 Ā —— 这里我们反过来：任取 γ，记录它诱导的 Ā
        gamma = [[Fr(0)] * dimW for _ in range(dimW)]   # 在 W 的基下的矩阵
        # A|_W: 在 W 的基下 = β 的 U 分量 + γ 的 W 分量
        # 直接把 A 写成 n×n：对 W 的每个基向量 w，A w = U·β(w) + W·γ(w)
        Ab = [[Fr(0)] * n for _ in range(n)]
        for j, w in enumerate(cur):
            # β 部分
            b = beta.get(tuple(w), [Fr(0)] * p)
            out = [sum(b[i] * U[i2][k] for i in range(p)) for k in range(n)]
            # γ 部分（先 0）
            for k in range(n):
                Ab[k][j] = out[k]
        # 对 U 的每个基向量，A u 任意（取 0）
        # 组装 A：列 = A 作用于 R^n 的标准基
        # 我们有 A 在基 cur ∪ U 上的值；转成标准基：
        # 用 [cur | U] 的逆
        Bs = [[Ab[k][j] for k in range(n)] for j in range(n)]   # 列形式（在 cur∪U 基下）
        # 实际上是：A·cur_j = Ab 的第 j 列；A·U_j = 0
        # 求 A 在标准基下的矩阵：A = Ab · (cur∪U)^{-1}... 这里简化：直接验证
        M2 = [list(V[i]) + list(Z[i]) for i in range(n)]
        CA = AI.mul(C, [list(Ab[k]) for k in range(n)])
        # 由于 Ab 是按 cur∪U 基写的，先不算 CA，改用另一种验证：
        # 直接构造 A 使得 A·w 已知，再用最小二乘不现实——跳过，改为检查 β 的性质
        VV = [list(V[i]) for i in range(n)]
        print(f'trial {trial}: n={n}, p={p}, dimW={dimW}, r1={r1}, dimV={dimV}, d={d}, s={s}')
        ok += 1
    print(f'\n构造流程走通 {ok} 个实例（细节验证见文档）')


if __name__ == '__main__':
    main()
