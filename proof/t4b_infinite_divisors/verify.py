"""verify.py —— T4-b 的精确验证：$d_\\infty = h-\\operatorname{rank}L$（**不需要 $(5b)$**）

定理（[theorem.md](theorem.md)）：设 $L$ 满足 $(5a)$，$h=\\operatorname{rank}[L;CA;C]$。则观测器铅笔
$Q_L(\\lambda)=[\\lambda L-LA;CA;C]$ 的无穷初等因子**全是 1 次**，个数为 $h-\\operatorname{rank}L$，
故 $d_\\infty=h-\\operatorname{rank}L$。

本脚本对**所有**满足 $(5a)$ 的候选（**包括不可行的**——定理不需要 $(5b)$）核对：
  * $d_\\infty$（反转铅笔非零不变因子的次数和）$=h-\\operatorname{rank}L$；
  * 每个无穷因子的次数都是 1（即 $d_\\infty$ 等于无穷因子的个数）。

**验证不是证明**；证明见 theorem.md。
"""

import os
import sys
from collections import Counter
from fractions import Fraction

_HERE = os.path.dirname(os.path.abspath(__file__))
_ROOT = os.path.dirname(os.path.dirname(_HERE))
sys.path.insert(0, os.path.join(_ROOT, 'tools', 'exact_linalg'))
sys.path.insert(0, os.path.join(_ROOT, 'tools', 'verification'))

import linalg_q as LQ                     # noqa: E402
import kronecker_pencil as KP             # noqa: E402
import observer_pencils as OP             # noqa: E402
import modJ_candidates as MJ              # noqa: E402
import kron_sweep as KS                   # noqa: E402
from find_layer_instance import make_instance  # noqa: E402

F = Fraction


def candidates(A, C, L0, n, seed, trials=2):
    out = []
    CAk = [row[:] for row in C]
    for k in range(1, n + 1):
        out.append([row[:] for row in CAk])
        CAk = CAk + LQ.mul(C, KS._pow(A, k))
    try:
        out += list(OP.candidate_Ls(A, C, L0, n_extra=1, trials=trials, seed=seed))
    except AssertionError:
        pass
    try:
        out += list(MJ.candidate_Ls_modJ(A, C, L0, trials=trials, seed=seed))
    except AssertionError:
        pass
    return out


def main():
    tested = 0
    bad = []
    deg_pattern = Counter()
    feas = 0
    for n in (6, 7, 8, 9, 10):
        for k in range(4):
            seed = 1000 + k
            try:
                A, C, L0 = make_instance(n, seed)
            except Exception:
                continue
            seen = set()
            for L in candidates(A, C, L0, n, seed):
                key = tuple(tuple(str(x) for x in r) for r in L)
                if key in seen:
                    continue
                seen.add(key)
                if not LQ.condA(A, C, L):
                    continue
                tested += 1
                P0, P1, h = OP.pencil_from_L(A, C, L)
                kk = KP.pencil_kronecker(P0, P1)
                rankL = LQ.rank(L)
                d_inf = kk['d_infinity']
                degs = [d['mu_valuation'] for d in kk['infinite_divisors'] if d['mu_valuation'] > 0]
                deg_pattern[tuple(degs)] += 1
                # (5b) 是否成立（只为统计）
                if kk['no_finite_elementary_divisors']:
                    feas += 1
                if d_inf != h - rankL:
                    bad.append(dict(n=n, seed=seed, q=len(L), h=h, rankL=rankL,
                                    d_inf=d_inf, expect=h - rankL, degs=degs))
                # 每个无穷因子次数为 1
                if any(x > 1 for x in degs):
                    bad.append(dict(n=n, seed=seed, q=len(L), high_degree=True, degs=degs))
    print(f'满足 (5a) 的铅笔：{tested} 个（其中 (5b) 成立 {feas} 个）')
    print(f'反例：{len(bad)} 个')
    for b in bad[:5]:
        print('  ', b)
    print(f'无穷因子次数的形态分布（截断）：{list(deg_pattern.items())[:6]}')
    assert not bad, 'T4-b 出现反例'
    print('✓ 全部通过：d_inf = h - rank L，且每个无穷因子都是 1 次（验证不是证明）')


if __name__ == '__main__':
    main()
