"""S1 区判据的精确验证（验证 ≠ 证明）。

被测命题（theorem.md §24.3 / §25.3）：
对 c >= rho-1、rho >= 2 的层，
    可行  <=>  dim{ b in B : T(b) in B } >= rho .

做法：在抽象数据 (X, B, T, beta) 上直接检验。
  - X = Q^d，B = Q^m（给定基），T 是 X -> X 的线性映射（mod B 有定义即可），beta: Q^j -> B。
  - 固定 (U, H) 后，铅笔 Q(lam) 的行是  lam*u_i - (T(u_i) + beta(tau_i))   和   -beta(h_s)。
  - (5b) <=> 全部 rho x rho 子式的 gcd 是非零常数。
  - A = { tau : T(u_i) + beta(tau_i) in U + B }（仿射集）。
验证两件事：
  (I) 若 dim{b in B : T(b) in B} >= rho：存在 U ⊆ B（dim rho）与 H（beta(H)=U）使 A 中随机 tau 全部满足 (5b)；
  (II) 若 dim{b in B : T(b) in B} < rho：任何 U（dim rho, dim(B∩U)=rho-1, T(U)⊆U+B）与 H 都让 A 中随机 tau 全部失败。
所有算术用 Fraction，精确。
"""
import random
import sys
import itertools
from fractions import Fraction as F

sys.path.insert(0, 'tools/exact_linalg')
import audit_independent as AI          # rank / nullspace / basis helpers


# ---------- 多项式（系数从低到高，Fraction） ----------
def ptrim(p):
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def pdivmod(a, b):
    a, b = ptrim(list(a)), ptrim(list(b))
    if len(b) == 1 and b[0] == 0:
        raise ZeroDivisionError
    q = [F(0)] * max(1, len(a) - len(b) + 1)
    r = list(a)
    while len(r) >= len(b) and not (len(r) == 1 and r[0] == 0):
        c = r[-1] / b[-1]
        d = len(r) - len(b)
        q[d] = c
        for i, bi in enumerate(b):
            r[i + d] -= c * bi
        r = ptrim(r)
        if len(r) == 1 and r[0] == 0:
            break
    return ptrim(q), ptrim(r)


def pgcd(a, b):
    a, b = ptrim(list(a)), ptrim(list(b))
    while not (len(b) == 1 and b[0] == 0):
        _, r = pdivmod(a, b)
        a, b = b, r
    return a


def minors_pencil(rows, rho, cols):
    """rows: list of (a, b) 表示 a*lam - b（a,b 为向量）；返回所有 rho x rho 子式的多项式。"""
    out = []
    for rs in itertools.combinations(range(len(rows)), rho):
        for cs in itertools.combinations(range(len(cols)), rho):
            # 每个元素是 deg<=1 的多项式：[-b[j], a[j]]
            M = [[[-rows[i][1][j], rows[i][0][j]] for j in cs] for i in rs]
            # 精确行列式（小尺寸，按第一行展开）
            out.append(_det(M))
    return out


def _det(M):
    n = len(M)
    if n == 1:
        return ptrim(list(M[0][0]))
    acc = [F(0)]
    for j in range(n):
        sub = [row[:j] + row[j + 1:] for row in M[1:]]
        term = _pmul(M[0][j], _det(sub))
        if j % 2 == 1:
            term = [-c for c in term]
        acc = _padd(acc, term)
    return ptrim(acc)


def _pmul(a, b):
    o = [F(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            o[i + j] += x * y
    return ptrim(o)


def _padd(a, b):
    n = max(len(a), len(b))
    o = [F(0)] * n
    for i, x in enumerate(a):
        o[i] += x
    for i, y in enumerate(b):
        o[i] += y
    return ptrim(o)


def cond_5b(rows, rho, d):
    """(5b): rank Q(lam) = rho 对一切 lam。

    必须**两个方向都查**（这是本项目记录过的经典 bug：只查下界会假阳性）：
      上界：全部 (rho+1)x(rho+1) 子式恒为零（等价 rank <= rho）；
      下界：全部 rho x rho 子式的 gcd 是非零常数（等价 rank >= rho）。
    在**真实**几何里上界由 (5a) 自动给出（proof/5b_upper_bound），但本抽象模型不保证，故必须显式检查。
    """
    if rho + 1 <= min(len(rows), d):
        for m in minors_pencil(rows, rho + 1, range(d)):
            if not (len(m) == 1 and m[0] == 0):
                return False
    mins = [m for m in minors_pencil(rows, rho, range(d)) if not (len(m) == 1 and m[0] == 0)]
    if not mins:
        return False
    g = mins[0]
    for m in mins[1:]:
        g = pgcd(g, m)
    return len(g) == 1 and g[0] != 0


# ---------- 线性代数小工具 ----------
def rand_vec(d, rng):
    while True:
        v = [F(rng.randint(-2, 2)) for _ in range(d)]
        if any(v):
            return v


def span_dim(vecs):
    return AI.rank(vecs) if vecs else 0


def mat_vec(M, v):
    return [sum(M[i][j] * v[j] for j in range(len(v))) for i in range(len(M))]


def in_span(vecs, v):
    return span_dim(vecs + [v]) == span_dim(vecs)


def extend_to_basis(vecs, d):
    out = list(vecs)
    cur = span_dim(out)
    e = 0
    while cur < d:
        cand = [F(1) if i == e else F(0) for i in range(d)]
        if not in_span(out, cand):
            out.append(cand)
            cur += 1
        e += 1
        if e > 3 * d:
            break
    return out


def make_case(d, m, rho, c, rng):
    """随机造 X=Q^d、B=<e_1..e_m>、T（任意 d x d）、beta = 恒等（把 Q^m 映到 B 的基）。"""
    B = [[F(1) if i == k else F(0) for i in range(d)] for k in range(m)]      # B 的基
    T = [[F(rng.randint(-2, 2)) for _ in range(d)] for _ in range(d)]
    # beta: Q^m -> B, 基向量 e_k -> B[k]
    def beta(tau):
        v = [F(0)] * d
        for k in range(m):
            for i in range(d):
                v[i] += tau[k] * B[k][i]
        return v
    return B, T, beta


def B_cap_B(T, B, d):
    """返回 {b in B : T(b) in B} 的基。"""
    return [b for b in B if in_span(B, mat_vec(T, b))]


def basis_of_subspace(vecs, d):
    """取 vecs 张成的空间的一组基（用 AI 的行化简）。"""
    if not vecs:
        return []
    r, piv = AI.rref_rows(vecs) if hasattr(AI, 'rref_rows') else AI.row_reduce(vecs)
    return [row for row in r if any(row)]


def main():
    rng = random.Random(20261028)
    nI = nII = 0
    bad = 0
    for trial in range(300):
        d = rng.choice([3, 4])
        m = rng.choice([2, 3])
        if m >= d:
            continue
        rho = 2 if d == 3 else rng.choice([2, 3])
        if rho > d:
            continue
        c = rho - 1                      # 取最小 c，落在 S1 区
        B, T, beta = make_case(d, m, rho, c, rng)
        K = B_cap_B(T, B, d)
        crit = span_dim(K) >= rho
        # 构造 U：rho 维，含 rho-1 维的 B 子空间，且 T(U) ⊆ U+B
        if crit:
            U = (K)[:rho]
            if span_dim(U) < rho:
                U = extend_to_basis(U, d)[:rho]
            if span_dim(U) < rho:
                continue
            # 检查 T(U) ⊆ U+B
            ok = all(in_span(U + B, mat_vec(T, u)) for u in U)
            if not ok:
                continue
            # H：beta(H) = B∩U，取 h_s 使 beta(h_s) 支撑出 B∩U
            H_in = [e for e in ([F(1) if i == k else F(0) for i in range(m)] for k in range(m))]
            rows_H = [beta(h) for h in H_in[:c]]
            # tau 的可行集：先全部取 0（若 T(u_i) in U+B 则 A ∋ 0）
            feas = []
            for _ in range(4):
                tau = [[F(rng.randint(-1, 1)) for _ in range(m)] for _ in range(rho)]
                rows = [(u, [mat_vec(T, u)[i] + beta(tau[k])[i] for i in range(d)])
                        for k, u in enumerate(U)]
                rows += [([F(0)] * d, beta(h)) for h in rows_H]
                feas.append(cond_5b(rows, rho, d))
            nI += 1
            if not all(feas):
                bad += 1
                print(f"[I] FAIL d={d} m={m} rho={rho} c={c} crit={crit} feas={feas}")
        else:
            # 取 U：rho 维，dim(B∩U)=rho-1，T(U) ⊆ U+B
            if m < rho - 1:
                continue
            W0 = B[:rho - 1]
            u = rand_vec(d, rng)
            if in_span(W0, u):
                continue
            U = W0 + [u]
            if not all(in_span(U + B, mat_vec(T, x)) for x in U):
                continue
            H_in = ([F(1) if i == k else F(0) for i in range(m)] for k in range(m))
            rows_H = [beta(h) for h in list(H_in)[:c]]
            anyfeas = []
            for _ in range(4):
                tau = [[F(rng.randint(-1, 1)) for _ in range(m)] for _ in range(rho)]
                rows = [(x, [mat_vec(T, x)[i] + beta(tau[k])[i] for i in range(d)])
                        for k, x in enumerate(U)]
                rows += [([F(0)] * d, beta(h)) for h in rows_H]
                anyfeas.append(cond_5b(rows, rho, d))
            nII += 1
            if any(anyfeas):
                bad += 1
                print(f"[II] FAIL d={d} m={m} rho={rho} c={c} feas={anyfeas}")
    print(f"(I) 判据成立侧的样本: {nI}     (II) 判据不成立侧的样本: {nII}     违反: {bad}")
    print("结论：0 违反 => 判据与抽象数据上的逐例检验一致（**验证，不是证明**）")


if __name__ == '__main__':
    main()
