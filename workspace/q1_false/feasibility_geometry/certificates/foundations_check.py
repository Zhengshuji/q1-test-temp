"""foundations_check.py

回归检查 FOUNDATIONS.md：
  F1  LW = H W_top + M W_bot,  LN = H  （随机小例）
  F3  在 764 实例上：F_i 非空 ⇔ H_iZ'' ∈ U+T，且 dim F_i = dim(U∩T)

精确有理算术；不通过则 assert 失败。
用法：python foundations_check.py
"""

import random

import sympy as sp

random.seed(20261128)


def rand_mat(rows, cols, lo=-2, hi=2):
    return sp.Matrix(rows, cols, [random.randint(lo, hi) for _ in range(rows * cols)])


def check_fiber(trials=60):
    ok = 0
    for _ in range(trials):
        k = random.randint(1, 3)
        n = k + random.randint(1, 2)
        q = random.randint(k, k + 2)
        N = sp.zeros(n, k)
        for i in range(k):
            N[i, i] = 1
        W = rand_mat(n, k)
        H = rand_mat(q, k)
        if H.rank() < k:
            continue
        M = rand_mat(q, n - k)
        L = sp.Matrix.hstack(H, M)
        assert (L * N - H).is_zero_matrix, "LN != H"
        lhs = L * W
        rhs = H * W[:k, :] + M * W[k:, :]
        assert (lhs - rhs).is_zero_matrix, "fiber formula fails"
        ok += 1
    return ok


def dim_F_i(H, Zpp, W_bot, v):
    """dim F_i for F_i = {t in row(W_bot): t+v in row(H)}；返回 None 若为空。"""
    k = H.cols
    nT = W_bot.rows
    q = H.rows
    # 未知 x = (c_1..c_nT, d_1..d_q)，方程 c W_bot - d H = -v
    B = sp.zeros(k, nT + q)
    for j in range(nT):
        for r in range(k):
            B[r, j] = W_bot[j, r]
    for j in range(q):
        for r in range(k):
            B[r, nT + j] = -H[j, r]
    b = -v.T
    aug = B.row_join(b)
    if B.rank() != aug.rank():
        return None
    # 解空间维数 = 变量数 - rank(B)；t=cW_bot 的像维数需减去核
    x = sp.symbols('x0:%d' % (nT + q))
    sol = sp.linsolve((B, b), x)
    if sol == sp.EmptySet:
        return None
    # 参数化后计算 t 的仿射维数
    tup = list(sol)[0]
    free = sorted({s for t in tup for s in t.free_symbols}, key=str)
    tvecs = []
    base = []
    for j in range(nT):
        base.append(tup[j])
    for f in free:
        vec = [sp.diff(tup[j], f) for j in range(nT)]
        t = sp.Matrix([[vec[j] for j in range(nT)]]) * W_bot
        tvecs.append(t)
    if not tvecs:
        return 0
    return sp.Matrix.vstack(*tvecs).rank()


def check_764():
    n, k, q = 6, 2, 2
    N = sp.zeros(n, k)
    for i in range(k):
        N[i, i] = 1
    W = sp.Matrix([[1, 0], [0, 0], [0, 0], [0, 0], [1, 0], [0, 1]])
    Zp = sp.Matrix([[0, 1], [1, 0]])
    H = sp.Matrix([[1, 0], [1, 0]])
    W_top, W_bot = W[:k, :], W[k:, :]
    Zpp = Zp + W_top
    T = W_bot.rowspace()
    U = H.rowspace()
    a = len(U) + len(T) - sp.Matrix.vstack(*([r for r in U] + [r for r in T])).rank()
    HZ = H * Zpp
    UT = sp.Matrix.vstack(*([r for r in U] + [r for r in T]))
    checked = 0
    for i in range(q):
        v = HZ.row(i)
        nonempty = sp.Matrix.vstack(UT, v).rank() == UT.rank()
        d = dim_F_i(H, Zpp, W_bot, v)
        if not nonempty:
            assert d is None, "empty F_i but solver found solutions"
            continue
        assert d is not None, "nonempty F_i but solver found none"
        assert d == a, f"dim F_i = {d} but a = {a}"
        checked += 1
    return a, checked


if __name__ == '__main__':
    a = check_fiber()
    b, c = check_764()
    print(f'PASS: fiber trials={a}; 764: a={b}, F_i checked={c}')
