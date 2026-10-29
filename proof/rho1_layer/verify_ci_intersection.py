"""条件不变子空间（c.i.）对**交**是否封闭？见 RESTRICTED_COMPLETION_MODEL §26.2。

若是，则含 W0 的 c.i. 子空间有最小元（所有成员的**交**），配合"对和封闭"可放大到任意中间维数。
"""
import random, sys
from fractions import Fraction as Fr
sys.path.insert(0, 'tools/exact_linalg')
import audit_independent as AI
import importlib.util
spec = importlib.util.spec_from_file_location('Q', 'proof/rho1_layer/quotient_selfcheck.py')
Qm = importlib.util.module_from_spec(spec); spec.loader.exec_module(Qm)
mm, rank, rb = Qm.mm, Qm.rank, Qm.rb


def is_ci(U, A, K):
    return rank(mm(U, A) + U + K) == rank(U + K)


def main():
    rng = random.Random(24680)
    agree = tot = 0
    for _ in range(80):
        n = rng.choice([5, 6, 7]); p = rng.choice([1, 2])
        A = [[Fr(rng.randint(-2, 2)) for _ in range(n)] for _ in range(n)]
        C = [[Fr(rng.randint(-2, 2)) for _ in range(n)] for _ in range(p)]
        Q = Qm.Quotient(A, C)
        if Q.d < 3:
            continue
        K = rb([r[:] for r in Q.J] + mm(Q.J, A))

        def close(U):
            for _ in range(20):
                new = rb(U + mm(U, A))
                if len(new) == len(U):
                    return U
                U = new
            return U

        U1 = close(rb([[Fr(rng.randint(-2, 2)) for _ in range(n)] for _ in range(2)]))
        U2 = close(rb([[Fr(rng.randint(-2, 2)) for _ in range(n)] for _ in range(2)]))
        if not (is_ci(U1, A, K) and is_ci(U2, A, K)):
            continue
        rows = [[U1[i][k] for i in range(len(U1))] + [-U2[j][k] for j in range(len(U2))]
                for k in range(n)]
        ker = AI.nullspace(rows)
        inter = []
        for sol in ker:
            v = [sum(sol[i] * U1[i][k] for i in range(len(U1))) for k in range(n)]
            if any(v):
                inter.append(v)
        if not inter:
            continue
        I = rb(inter)
        tot += 1
        if is_ci(I, A, K):
            agree += 1
    print(f"两个 c.i. 子空间的交仍是 c.i.：{agree}/{tot}")


if __name__ == '__main__':
    main()
