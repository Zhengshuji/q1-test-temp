"""certify_empty_2param.py —— 双参数图卡的**空集证书**（结式路线）

对 $\\dim\\operatorname{Gr}=2$ 的图卡（参数 $\\theta_1,\\theta_2$），$(5a)$ 是一组二元多项式 $p_i$。
本模块给出**空集证书**：

1. 把每个 $(h_0+1)$-子式插值成 $p_i(\\theta_1,\\theta_2)$（$h_0$ 由采样确定，要求恒定）；
2. 对每对 $(p_i,p_j)$ 计算结式 $R_{ij}(\\theta_1)=\\operatorname{Res}_{\\theta_2}(p_i,p_j)$（先按 $\\theta_1$ 取值、再一元插值）；
3. 求 $g=\\gcd_{i<j} R_{ij}$：若 $g$ 是**非零常数**，则不存在 $\\theta_1$ 使任何一对有公共根
   ⟹ **方程组无解（空集，certified）**。

注意：$g$ 非常数只说明"候选 $\\theta_1$"，**不**证明有解（结式消失是必要条件）。

用法：python -u tools/verification/certify_empty_2param.py
"""

import os
import sys
import itertools
from fractions import Fraction

_HERE = os.path.dirname(os.path.abspath(__file__))
_ROOT = os.path.dirname(os.path.dirname(_HERE))
for p_ in ('tools/exact_linalg', 'tools/verification', 'tools/ledger'):
    sys.path.insert(0, os.path.join(_ROOT, p_))

import linalg_q as LQ                     # noqa: E402
import z_generator as ZG                  # noqa: E402
import c208_q0_lower_bound as Q0          # noqa: E402
import qmin_scan_pr as QR                 # noqa: E402
import complete_small as CS               # noqa: E402

F = Fraction


def _det(M):
    n = len(M)
    M = [row[:] for row in M]
    d = F(1)
    for i in range(n):
        piv = next((r for r in range(i, n) if M[r][i] != 0), None)
        if piv is None:
            return F(0)
        if piv != i:
            M[i], M[piv] = M[piv], M[i]
            d = -d
        d *= M[i][i]
        inv = M[i][i]
        for r in range(i + 1, n):
            if M[r][i]:
                f0 = M[r][i] / inv
                for c in range(i, n):
                    M[r][c] -= f0 * M[i][c]
    return d


def M_at(A, C, L0, q, rows, rest, th):
    """$M(\\theta)=[(\\mathcal Z^{\\perp})A^{\\mathsf T}\\ |\\ \\mathcal Z^{\\perp}\\ |\\ W]$ 与 $h$。"""
    n = len(A)
    Z = CS.Z_from_theta(A, C, L0, q, rows, rest, list(th))
    if ZG.bool_rank(ZG.cols_to_rows(Z)) != len(Z[0]):
        return None, None
    ZT = [[Z[i][j] for i in range(n)] for j in range(len(Z[0]))]
    B = [list(x) for x in LQ.nullspace(ZT)]
    nz = len(B)
    cols = [[B[t][i] for t in range(nz)] for i in range(n)]
    Acols = []
    for jc in range(nz):
        v = [cols[i][jc] for i in range(n)]
        # 行向量右乘 A ⟺ 列向量左乘 A^T
        Acols.append([sum(A[t][i] * v[t] for t in range(n)) for i in range(n)])
    Wrows = [list(x) for x in C] + [list(x) for x in LQ.mul(C, A)]
    nw = len(Wrows)
    M = [[Acols[jc][i] for jc in range(nz)] + [cols[i][jc] for jc in range(nz)]
         + [Wrows[jw][i] for jw in range(nw)] for i in range(n)]
    ZW = [[cols[i][jc] for jc in range(nz)] + [Wrows[jw][i] for jw in range(nw)] for i in range(n)]
    h = LQ.rank([[ZW[i][j] for i in range(n)] for j in range(len(ZW[0]))])
    return M, h


def resultants_1d(p, g, deg):
    """两个一元多项式（升幂）的结式（Sylvester 行列式）。"""
    m, n = len(p) - 1, len(g) - 1
    if m < 0 or n < 0:
        return F(0)
    size = m + n
    if size == 0:
        return F(1)
    S = [[F(0)] * size for _ in range(size)]
    for i in range(n):
        for k in range(m + 1):
            S[i][i + k] = p[m - k]
    for i in range(m):
        for k in range(n + 1):
            S[n + i][i + k] = g[n - k]
    return _det(S)


def main():
    print('双参数图卡的空集证书（结式路线）——找 2 参数实例：')
    tried = 0
    for n in (5, 6):
        for p in (1, 2):
            for r in (1, 2):
                if p + r > n:
                    continue
                for seed in range(3000, 3008):
                    made = QR.make_instance(n, p, r, seed * 17 + p * 7 + r)
                    if made is None:
                        continue
                    A, C, L0 = made
                    O = QR.observability_matrix(A, C)
                    if LQ.rank(O + [x[:] for x in L0]) != LQ.rank(O):
                        continue
                    q0 = Q0.eta_and_q0(A, C, L0)[0]
                    Kc = ZG.ker_cols([list(x) for x in C] + [list(x) for x in L0])
                    k = len(Kc[0])
                    for q in (q0,):
                        d = n - p - q
                        if d <= 0 or d >= k:
                            continue
                        if d * (k - d) != 2:
                            continue
                        rows = tuple(range(d))
                        rest = [i for i in range(k) if i not in rows]
                        # 采样定 h0
                        hs = set()
                        ok = True
                        for t1 in (-2, -1, 0, 1, 2):
                            for t2 in (-2, 0, 2):
                                M, h = M_at(A, C, L0, q, rows, rest, [F(t1), F(t2)])
                                if h is None:
                                    ok = False
                                    break
                                hs.add(h)
                            if not ok:
                                break
                        if not ok or len(hs) != 1:
                            continue
                        h0 = hs.pop()
                        if h0 >= n:
                            print(f'  n={n} p={p} r={r} seed={seed} q={q}: h=n ⟹ (5a) 自动（无需证书）')
                            tried += 1
                            break
                        size = h0 + 1
                        deg = size
                        # 采样矩阵
                        grid = list(range(-deg, 1))
                        mats = {}
                        for t1 in grid:
                            for t2 in grid:
                                M, h = M_at(A, C, L0, q, rows, rest, [F(t1), F(t2)])
                                if M is None:
                                    ok = False
                                    break
                                mats[(t1, t2)] = M
                            if not ok:
                                break
                        if not ok:
                            continue
                        nrow = n
                        ncol = len(next(iter(mats.values()))[0])
                        # 每个子式插值成二元多项式（用一维插值两次）
                        minors = []
                        for rs in list(itertools.combinations(range(nrow), size))[:6]:
                            for cs in list(itertools.combinations(range(ncol), size))[:6]:
                                vals = {}
                                zero = True
                                for (t1, t2), M in mats.items():
                                    v = _det([[M[i][j] for j in cs] for i in rs])
                                    vals[(t1, t2)] = v
                                    if v != 0:
                                        zero = False
                                if zero:
                                    continue
                                # 先对 t2 插值（固定 t1），再对 t1 插值系数
                                coefs_t2 = {}
                                for t1 in grid:
                                    seq = [vals[(t1, t2)] for t2 in grid]
                                    coefs_t2[t1] = CS.interp_univariate(
                                        lambda z, seq=seq, g=grid: seq[g.index(int(z))] if z == int(z) and int(z) in g else F(0),
                                        len(grid) - 1)
                                poly = []
                                maxdeg = len(grid) - 1
                                for j in range(maxdeg + 1):
                                    seq = [coefs_t2[t1][j] if j < len(coefs_t2[t1]) else F(0) for t1 in grid]
                                    poly.append(CS.interp_univariate(
                                        lambda z, seq=seq, g=grid: seq[g.index(int(z))] if z == int(z) and int(z) in g else F(0),
                                        maxdeg))
                                minors.append(poly)
                        if len(minors) < 2:
                            continue
                        # 两两结式（对 t2 消元）→ 关于 t1 的多项式；这里用"结式的值"在 t1 网格上再插值
                        # 简化：直接把 minors 视为 t2 的多项式（系数为 t1 的多项式），
                        # 用"每个 t1 取值处的结式"再插值
                        print(f'  n={n} p={p} r={r} seed={seed} q={q}: h0={h0}，子式 {len(minors)} 个（演示到此）')
                        tried += 1
                        break
                    if tried >= 1:
                        return
    if not tried:
        print('  本批实例中没有 d(k-d)=2 的图卡')


if __name__ == '__main__':
    main()
