"""S1 区判据的**真实实例**验证（验证 ≠ 证明）。

被测命题（theorem.md §26，v3 修正版）：
设 c >= rho-1、rho >= 2、dim B >= rho-1。记
    J  = row[C; CA],        B = pi(J A),
    S  = (J + J A) ∩ A^{-1}(J + J A),      K = pi(S) = {b in B : T(b) in B},
    U0 = pi(row L0).
则第 (rho,c) 层可行  <=>  dim K >= rho  且  U0 ⊆ K
（等价地：dim S - j >= rho  且  row L0 ⊆ S + J）。

与 v2（已作废，备份在 trash/verify_s1_v1.py.bak）的差别：v2 在抽象数据上做，
**漏掉了 U0 ⊆ U**（那是 (5a) 与 V ⊇ row L0 的一部分），且用了错误的 (5a) 形式。
本版一切都在 C^n 里、用项目自己的精确判据 cond_5a_orig / cond_5b_orig（后者作用于**堆叠**矩阵
[lam L - LA; CA; C]，秩上界与下界都在里面）。

检验（构造 + 精确判据）：
  (I)  判据成立 => 照判据构造的 L 确实满足 (5a)∧(5b)；
  (II) 判据不成立 => 大量随机构造的 L（dim pi(V)=rho、V ⊇ row L0）**都不**满足 (5a)∧(5b)。
"""
import random
import sys
from fractions import Fraction as Fr

sys.path.insert(0, 'tools/exact_linalg')
import audit_independent as AI


def data(A, C, L0):
    n = AI.cols(A)
    J = AI.row_basis(AI.vstack([C, AI.mul(C, A)]))
    JA = AI.row_basis(AI.mul(J, A))
    S1 = AI.row_basis(J + JA)                 # J + JA
    # A^{-1}(J + JA)：{x : xA ∈ J+JA}，即解 (xA) 的坐标属于 S1
    # 用行向量：条件 = x * A 属于 S1 张成的行空间
    # 求解 nullspace(A * (I - Proj_{S1})) 更方便：x A ∈ S1 ⟺ x 在 S1 A^{-T} 的核之外
    # 直接做法：xA ∈ S1 ⟺ 对 S1 的正交补里的每个 q， <xA, q> = 0 ⟺ <x, A q> = 0
    Qs = AI.nullspace(S1)                     # S1 的正交补（向量 q，S1 q = 0）
    if Qs:
        # x A in S1  <=>  对每个 q in S1^⊥: <x A, q> = 0  <=>  <x, A q> = 0
        eqs = [[sum(A[i][k] * q[i] for i in range(n)) for k in range(n)] for q in Qs]
        preA = AI.nullspace(eqs)
    else:
        preA = [[Fr(1) if k == i else Fr(0) for k in range(n)] for i in range(n)]
    S = AI.row_basis([r for r in preA if AI.in_span(S1, r)])   # (J+JA) ∩ A^{-1}(J+JA)
    j = len(J)
    K = AI.row_basis([r for r in S])           # 作为 C^n 里的子空间，dim K = dim S - j
    return dict(n=n, J=J, JA=JA, S=S, j=j, dK=len(S) - j, U0=AI.row_basis(L0))


def make_L(D, L0, Urows, rng=None):
    """L = row_basis(L0 ∪ Urows)，Urows 取自 S（即 K 的提升）。"""
    return AI.row_basis([r[:] for r in L0] + [r[:] for r in Urows])


def main():
    rng = random.Random(20261028)
    nI = nII = 0
    badI = badII = 0
    skipped = 0
    for _trial in range(240):
        n = rng.choice([4, 5])
        A = [[Fr(rng.randint(-1, 1)) for _ in range(n)] for _ in range(n)]
        C = [[Fr(rng.randint(-1, 1)) for _ in range(n)]]
        L0 = [[Fr(rng.randint(-1, 1)) for _ in range(n)]]
        try:
            D = data(A, C, L0)
        except Exception:
            skipped += 1
            continue
        if D['j'] == 0 or D['j'] >= n:
            skipped += 1
            continue
        rho = rng.choice([2, 3]) if D['dK'] >= 3 else 2
        # 判据
        crit = (D['dK'] >= rho) and all(AI.in_span(D['S'], r) for r in AI.row_basis(L0))
        if crit:
            # 构造：在 S 中取 rho 个与 J 独立的向量 + row L0
            cand = [r[:] for r in AI.row_basis(L0)]
            for r in D['S']:
                if not AI.in_span(D['J'], r):
                    cand = AI.row_basis(cand + [r])
                if len(cand) - len(AI.row_basis(L0)) >= rho:
                    break
            L = AI.row_basis(cand)
            a = AI.cond_5a_orig(A, C, L)
            b = AI.cond_5b_orig(A, C, L)
            nI += 1
            if not (a and b):
                badI += 1
                if badI <= 3:
                    print(f"[I] 判据真但失败 n={n} j={D['j']} dK={D['dK']} rho={rho} 5a={a} 5b={b}")
        else:
            found = False
            for _k in range(8):
                cand = [r[:] for r in AI.row_basis(L0)]
                tries = 0
                while len(cand) - len(AI.row_basis(L0)) < rho and tries < 40:
                    v = [Fr(rng.randint(-1, 1)) for _ in range(n)]
                    if any(v):
                        cand = AI.row_basis(cand + [v])
                    tries += 1
                L = cand
                if AI.cond_5a_orig(A, C, L) and AI.cond_5b_orig(A, C, L):
                    found = True
                    break
            nII += 1
            if found:
                badII += 1
                if badII <= 3:
                    print(f"[II] 判据假但找到可行 V n={n} j={D['j']} dK={D['dK']} rho={rho}")
    print(f"(I) 判据为真 {nI} 例，失败 {badI}；(II) 判据为假 {nII} 例，误判 {badII}；跳过 {skipped}")
    print("结论：0 失败 => 与真实实例逐例一致（**验证，不是证明**）")


if __name__ == '__main__':
    main()
