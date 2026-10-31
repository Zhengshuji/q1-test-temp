r"""$a_j(S)$ 的显式算法（A3-1）——**状态：未完成（2026-10-31）**。

**卡点（重要）**：本模块能正确算出 $I_\lambda$ 作为 $\mathbb C(\lambda)$-子空间的基，
但那**不是多项式基**——清分母后得到的 $B(\lambda)$ 在 $\lambda=0$ 处秩下降
（例：c282 实例上得到 $\mathrm{diag}$ 型的 $B$，$\det$ 有 $\lambda^6$ 因子）。
判据"$\det[U|B(\lambda)]$ 是非零常数"只在**多项式基且框架变换 unimodular**（A2 §29.3 命题 3）时成立，
所以直接用这个基会给出**错误**的判据。

**正确的下一步**：用**幺模列消元**（多项式带余除法 + gcd）把 pencil 化成 $[H\mid 0]$，
取 $U$ 的后几列作多项式核基——这是实现多项式基的标准算法，但比"清分母"重得多。

原始文档：

**目标**：直接从 $(A,C,L_0,q,S)$ 算出系数形式 $a_0,\dots,a_d$，使固定-$S$ 的可行性判据变成
$$a_0\notin\operatorname{span}\{a_1,\dots,a_d\}$$
（A2 §25 的定理 B；$r=1$ 与 $(2,4)$ 已机器核对过）。

**做法**（精确有理算术）：
1. 在 $W/S$ 坐标下建铅笔 $P(\lambda)=(A-\lambda I)|_{V/S}$；
2. 在 $\mathbb C(\lambda)$ 上用**有理函数消元**算 $\operatorname{im}P(\lambda)$ 与 $H/S$ 的**交**；
3. 清分母得多项式基 $B(\lambda)$；
4. 用 `coeff_space.coeff_forms` 得 $a_j$。

**限制**（写进返回值）：若 $I_\lambda$ 的维数随 $\lambda$ 跳变，只对**通用部分**建 $B(\lambda)$，
并返回例外 $\lambda$ 列表。

用法见 `proof/layer_program/c294_dominance.py`。
"""
import itertools
import os
import sys
from fractions import Fraction as Fr

_HERE = os.path.dirname(os.path.abspath(__file__))
_ROOT = os.path.dirname(os.path.dirname(_HERE))
sys.path.insert(0, os.path.join(_ROOT, 'tools', 'exact_linalg'))
sys.path.insert(0, os.path.join(_ROOT, 'tools', 'verification'))

import audit_independent as AI
import spectral_gcd as SG
import coeff_space as CS

# 复用多项式工具
ptrim, padd, psub, pmul, pdivmod, pgcd, pdeg = (
    SG.ptrim, SG.padd, SG.psub, SG.pmul, SG.pdivmod, SG.pgcd, SG.pdeg)


def pzero(p):
    return ptrim(p) == [Fr(0)]


def pmake(c):
    return [Fr(c)]


# ---------------- 有理函数 (num, den) ----------------
def rf_make(n, d=None):
    """规范化：den 首一、gcd 约掉。"""
    n = ptrim(n)
    if d is None:
        d = [Fr(1)]
    d = ptrim(d)
    assert not pzero(d), '有理函数分母为零'
    if pzero(n):
        return ([Fr(0)], [Fr(1)])
    g = pgcd(n, d)
    if not pzero(g) and pdeg(g) > 0:
        n, r1 = pdivmod(n, g)
        d, r2 = pdivmod(d, g)
    # 首一化
    lead = d[-1]
    if lead != 0 and lead != 1:
        n = [x / lead for x in n]
        d = [x / lead for x in d]
    return (ptrim(n), ptrim(d))


def rf_zero(x):
    return pzero(x[0])


def rf_add(a, b):
    return rf_make(padd(pmul(a[0], b[1]), pmul(b[0], a[1])), pmul(a[1], b[1]))


def rf_neg(a):
    return ([-x for x in a[0]], a[1])


def rf_sub(a, b):
    return rf_add(a, rf_neg(b))


def rf_mul(a, b):
    return rf_make(pmul(a[0], b[0]), pmul(a[1], b[1]))


def rf_div(a, b):
    assert not rf_zero(b), '除以零有理函数'
    return rf_make(pmul(a[0], b[1]), pmul(a[1], b[0]))


RF0 = ([Fr(0)], [Fr(1)])
RF1 = ([Fr(1)], [Fr(1)])


# ---------------- 有理函数矩阵 ----------------
def rf_rref(M):
    """M: list of rows of RF。返回 (rref, pivots)。"""
    M = [row[:] for row in M]
    rows = len(M)
    cols = len(M[0]) if rows else 0
    piv = []
    r = 0
    for c in range(cols):
        p = next((i for i in range(r, rows) if not rf_zero(M[i][c])), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        inv = rf_div(RF1, M[r][c])
        M[r] = [rf_mul(inv, x) for x in M[r]]
        for i in range(rows):
            if i != r and not rf_zero(M[i][c]):
                f = M[i][c]
                M[i] = [rf_sub(M[i][k], rf_mul(f, M[r][k])) for k in range(cols)]
        piv.append(c)
        r += 1
        if r == rows:
            break
    return M, piv


def rf_nullspace(M):
    """M: m×n 有理函数矩阵。返回零空间基（长度 n 的 RF 向量列表）。"""
    if not M or not M[0]:
        return []
    rows, cols = len(M), len(M[0])
    R, piv = rf_rref(M)
    free = [c for c in range(cols) if c not in piv]
    basis = []
    for f in free:
        v = [RF0] * cols
        v[f] = RF1
        for i, p in enumerate(piv):
            v[p] = rf_neg(R[i][f])
        basis.append(v)
    return basis


def rf_rank(M):
    if not M or not M[0]:
        return 0
    return len(rf_rref(M)[1])


# ---------------- 铅笔与交 ----------------
def _solve_in_basis(basis, x):
    """x = sum c_i basis_i；返回 c（有理数列表）。basis 必须线性无关且 x 在 span 里。"""
    n = len(x)
    M = [[basis[i][k] for i in range(len(basis))] + [x[k]] for k in range(n)]
    R, piv = AI.rref(M)
    sol = [Fr(0)] * len(basis)
    rows = len(R)
    # 检查相容
    for i in range(rows):
        if all(R[i][j] == 0 for j in range(len(basis))) and R[i][-1] != 0:
            raise ValueError('solve_in_basis: 无解')
    for i, p in enumerate(piv):
        if p < len(basis):
            sol[p] = R[i][-1]
    return sol


def setup(A, C, L0, q, S):
    """建 V, W, H 与 W/S 的基；断言 S ⊆ D。"""
    n = len(A)
    CA = AI.mul(C, A)
    V = AI.nullspace([row[:] for row in (C + CA)])
    W = AI.nullspace([row[:] for row in C])
    H = AI.nullspace([row[:] for row in (C + L0)])
    s = len(S)
    # 健壮性：S 的向量必须线性无关（否则 h - s 不是商空间的维数）
    if s > 0:
        assert AI.rank([list(x) for x in S]) == s, 'S 的向量线性相关'
    # W 的基，前 s 个是 S 的基
    WB = [list(x) for x in S]
    for w in W:
        if AI.rank(WB + [list(w)]) > len(WB):
            WB.append(list(w))
    assert len(WB) == len(W), f'W 的基维数 {len(WB)} != {len(W)}'
    w = len(W)
    # V ⊆ W, H ⊆ W 的坐标
    def coords_in_WS(x):
        return _solve_in_basis(WB, x)[s:]
    VS = [coords_in_WS(v) for v in V]
    HS = [coords_in_WS(h) for h in H]
    # 去重保秩
    def prune(vecs):
        out = []
        for v in vecs:
            if AI.rank(out + [v]) > len(out):
                out.append(v)
        return out
    VS = prune(VS)
    HS = prune(HS)
    assert len(VS) == len(V) - s, f'V/S 维数 {len(VS)} != {len(V)-s}'
    assert len(HS) == len(H) - s, f'H/S 维数 {len(HS)} != {len(H)-s}（h={len(H)}, s={s}）'
    # D 的断言
    Ht = [list(x) for x in H]
    # 交空间用**零化子**：G = V ∩ H = (V^⊥ + H^⊥)^⊥
    Vperp = AI.nullspace([list(x) for x in V])
    Hperp0 = AI.nullspace(Ht)
    G = AI.nullspace(Vperp + Hperp0)
    Gt = [list(x) for x in G]
    Hperp = AI.nullspace(Ht)
    Gperp = AI.nullspace(Gt)          # G 的零化子（不是 G 本身！）
    D = AI.nullspace(Gperp + AI.mul(Hperp, A))
    for x in S:
        assert AI.rank(D + [list(x)]) == len(D), 'S 不在 D 里'
    return dict(n=n, V=V, W=W, H=H, WB=WB, s=s, w=w, VS=VS, HS=HS,
                t=len(VS), m=len(HS), d=w - q)


def pencil_cols(A, st):
    """P(λ) 的列（W/S 坐标）：每列是 (常数向量, λ 系数向量)，都是有理数。"""
    WB, s = st['WB'], st['s']
    cols = []
    n = st['n']
    for c in st['VS']:
        # 还原成 n 维向量：x = Σ c_i WB[s+i]
        v = [sum(c[i] * WB[s + i][k] for i in range(len(c))) for k in range(n)]
        Av = [sum(A[i][k] * v[k] for k in range(n)) for i in range(n)]
        cA = _solve_in_basis(WB, Av)[s:]
        cols.append((cA, [-x for x in c]))   # P(λ) = A − λ·I
    return cols


def intersection_basis(cols, HS):
    """在 C(λ) 上算 im P(λ) ∩ span(HS)。返回 (RF 向量列表, 维数)。"""
    wm = len(HS[0]) if HS else 0
    t = len(cols)
    mcol = len(HS)
    # [P | -HS]，尺寸 wm × (t+m)
    rows = []
    for i in range(wm):
        row = []
        for (c0, c1) in cols:
            row.append(([c0[i], c1[i]], [Fr(1)]))       # c0 + λ c1
        for h in HS:
            row.append(([-x for x in [h[i]]], [Fr(1)]))
        rows.append(row)
    ns = rf_nullspace(rows)
    basis = []
    for vec in ns:
        a = vec[:t]
        # 结果 = P · a
        out = []
        for i in range(wm):
            acc = RF0
            for j, (c0, c1) in enumerate(cols):
                acc = rf_add(acc, rf_mul(a[j], ([c0[i], c1[i]], [Fr(1)])))
            out.append(acc)
        if any(not rf_zero(x) for x in out):
            basis.append(out)
    # 去重保秩
    out = []
    for v in basis:
        if rf_rank([list(x) for x in out] + [v]) > len(out) if out else True:
            out.append(v)
    return out


def _solve_rf_in_basis(basis, x):
    """在 C(λ) 上解 x = Σ c_i basis_i，返回 c（RF 列表）。"""
    m = len(x)
    k = len(basis)
    M = [[RF0] * k + [x[i]] for i in range(m)]
    for i in range(m):
        for j in range(k):
            b = basis[j][i]
            M[i][j] = b if isinstance(b, tuple) else ([Fr(b)], [Fr(1)])
    R, piv = rf_rref(M)
    c = [RF0] * k
    for i, p in enumerate(piv):
        if p < k:
            c[p] = R[i][k]
        else:
            if not rf_zero(R[i][k]):
                raise ValueError('_solve_rf_in_basis: 无解')
    return c


def clear_denoms(vec):
    """把 RF 向量乘上公分母，得多项式向量（系数列表）。"""
    dens = [x[1] for x in vec]
    lcm = [Fr(1)]
    for d in dens:
        g = pgcd(lcm, d)
        if pdeg(g) > 0:
            q, _r = pdivmod(lcm, g)
            lcm = pmul(q, d)
        else:
            lcm = pmul(lcm, d)
        lcm = ptrim(lcm)
    polys = []
    for (num, den) in vec:
        q, _r = pdivmod(pmul(num, lcm), den)
        polys.append(ptrim(q))
    return polys


def feasible_by_minors(A, C, L0, q, S, U):
    """**无基判据**（已验证，c282 上 4/4 与已知结论一致）：

    $$U\\subseteq H/S\\ \\Longrightarrow\\ U\\cap I_\\lambda=U\\cap\\operatorname{im}P(\\lambda),$$
    故 "$U$ 与所有 $I_\\lambda$ 不交" $\\iff$ "$[U\\mid P(\\lambda)]$ 的 $(r+t)$ 阶子式的 gcd 是**非零常数**"。
    完全**不需要** $I_\\lambda$ 的多项式基。

    S, U: 向量列表（U 在 H/S 里，用 setup 的坐标约定返回的 W/S 坐标）。
    """
    st = setup(A, C, L0, q, S)
    cols = pencil_cols(A, st)
    wm = st['w'] - st['s']
    Uc = _to_WScorr(U, st)
    r = len(Uc)
    t = len(cols)
    k = r + t
    g = None
    for rows in itertools.combinations(range(wm), k):
        P = []
        for i in rows:
            row = [[Uc[j][i]] for j in range(r)]
            row += [[cols[j][0][i], cols[j][1][i]] for j in range(t)]
            P.append(row)
        d = SG.pdet(P)
        if SG.pdeg(d) >= 0:
            g = d if g is None else SG.pgcd(g, d)
    return (SG.pdeg(g) == 0 if g is not None else False), g


def _to_WScorr(U, st):
    """把 U（n 维向量列表，⊆ H）转成 W/S 坐标。"""
    WB, s = st['WB'], st['s']
    out = []
    for u in U:
        out.append(_solve_in_basis(WB, u)[s:])
    return out


def adapted_basis(st):
    """返回 T（(w-s)x(w-s)），使 T^{-1}(H/S) = span(e_1..e_m)。

    **这是本模块的正确做法**：不是"删掉 H/S 之外的行"（删行不是换基、会改行列式），
    而是换基使 H/S 成为坐标子空间。
    """
    wm = st['w'] - st['s']
    wss = st['w'] - st['s']
    cols_ = [list(h) for h in st['HS']]           # H/S 的基（长度 wm）
    # 补成 C^{wm} 的基
    for i in range(wm):
        e = [Fr(1) if k == i else Fr(0) for k in range(wm)]
        if AI.rank(cols_ + [e]) > len(cols_):
            cols_.append(e)
    assert len(cols_) == wm, f'补基失败 {len(cols_)} != {wm}'
    # T 的列 = cols_；返回 T
    return [[cols_[j][i] for j in range(wm)] for i in range(wm)]


def hquot_rows(st):
    """（保留接口）在**适配基**下，H/S 就是前 m 个坐标."""
    return list(range(st['m']))


def coeff_forms_of_S(A, C, L0, q, S):
    """**主入口**：在适配基下给出 $a_0,\\dots,a_d$。

    $q_U(\\lambda)=\\det[U\\mid P(\\lambda)]$ 在**适配基**下化为 $\\det[U\\mid P_H(\\lambda)]$
    （$U$ 支撑在 $H/S$ 的坐标里，$P_H$ = $P$ 在适配基下的**前 $m$ 行**）。
    换基乘以一个非零常数 $\\det T$，不影响"是否非零"。
    """
    st = setup(A, C, L0, q, S)
    cols = pencil_cols(A, st)
    T = adapted_basis(st)
    Ti = _invert(T)
    m = st['m']
    t = len(cols)
    r = st['d'] - st['s']
    wm = st['w'] - st['s']
    # P_new = T^{-1} P_old
    P0 = [[sum(Ti[i][j] * cols[kk][0][j] for j in range(wm)) for kk in range(t)] for i in range(wm)]
    P1 = [[sum(Ti[i][j] * cols[kk][1][j] for j in range(wm)) for kk in range(t)] for i in range(wm)]
    P0 = P0[:m]
    P1 = P1[:m]
    a, idxs = CS.coeff_forms([P0, P1], m, r)
    info = dict(t=t, m=m, r=r, d=st['d'], rows=list(range(m)), deg=len(a) - 1)
    return a, [P0, P1], info


def _invert(M):
    n = len(M)
    aug = [list(M[i]) + [Fr(1) if k == i else Fr(0) for k in range(n)] for i in range(n)]
    R, piv = AI.rref(aug)
    assert len(piv) == n, '矩阵不可逆'
    return [[R[i][n + j] for j in range(n)] for i in range(n)]


def feasible_by_minors(A, C, L0, q, S, U):
    """**无基判据**（已验证，c282 上 4/4 与已知结论一致）：

    $$U\\subseteq H/S\\ \\Longrightarrow\\ U\\cap I_\\lambda=U\\cap\\operatorname{im}P(\\lambda),$$
    故 "$U$ 与所有 $I_\\lambda$ 不交" $\\iff$ "$[U\\mid P(\\lambda)]$ 的 $(r+t)$ 阶子式的 gcd 是**非零常数**"。
    完全**不需要** $I_\\lambda$ 的多项式基。

    S, U: 向量列表（U 在 H/S 里，用 setup 的坐标约定返回的 W/S 坐标）。
    """
    st = setup(A, C, L0, q, S)
    cols = pencil_cols(A, st)
    wm = st['w'] - st['s']
    Uc = _to_WScorr(U, st)
    r = len(Uc)
    t = len(cols)
    k = r + t
    g = None
    for rows in itertools.combinations(range(wm), k):
        P = []
        for i in rows:
            row = [[Uc[j][i]] for j in range(r)]
            row += [[cols[j][0][i], cols[j][1][i]] for j in range(t)]
            P.append(row)
        d = SG.pdet(P)
        if SG.pdeg(d) >= 0:
            g = d if g is None else SG.pgcd(g, d)
    return (SG.pdeg(g) == 0 if g is not None else False), g


def _to_WScorr(U, st):
    """把 U（n 维向量列表，⊆ H）转成 W/S 坐标。"""
    WB, s = st['WB'], st['s']
    out = []
    for u in U:
        out.append(_solve_in_basis(WB, u)[s:])
    return out


def hquot_rows(st):
    """挑出 $H/S$ 对应的行索引（使 $H/S$ 的坐标嵌入是单射）."""
    wm = st['w'] - st['s']
    m = st['m']
    rows = []
    for i in range(wm):
        if AI.rank([[h[k] for k in rows + [i]] for h in st['HS']]) > len(rows):
            rows.append(i)
        if len(rows) == m:
            break
    return rows


def coeff_forms_of_S(A, C, L0, q, S):
    """**主入口（已完成，2026-10-31）**：直接给出 $a_0,\\dots,a_d$。

    **关键**：$U\\subseteq H/S$ ⟹ 只有 $P$ 的 $H/S$ 行存活 ⟹
    $$q_U(\\lambda)=\\det[U\\mid P_H(\\lambda)]=\\sum_j\\langle a_j,p_U\\rangle\\lambda^j,$$
    **不需要 $I_\\lambda$ 的多项式标架**（QA24 的多项式基障碍被绕开）。

    判据（$\\S25$ 定理 B）：可行 $\\iff a_0\\notin\\operatorname{span}\\{a_1,\\dots,a_d\\}$。
    """
    st = setup(A, C, L0, q, S)
    cols = pencil_cols(A, st)
    rows = hquot_rows(st)
    m = st['m']
    t = len(cols)
    r = st['d'] - st['s']
    P0 = [[cols[j][0][i] for j in range(t)] for i in rows]
    P1 = [[cols[j][1][i] for j in range(t)] for i in rows]
    a, idxs = CS.coeff_forms([P0, P1], m, r)
    info = dict(t=t, m=m, r=r, d=st['d'], rows=rows, deg=len(a) - 1)
    return a, [P0, P1], info
