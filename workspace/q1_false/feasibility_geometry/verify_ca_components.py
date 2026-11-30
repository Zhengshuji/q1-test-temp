"""835 / Q1 的精确算例：Z''(T)⊆T 时 C_a 的分量计数。

[精确验证]（只对下面列出的矩阵），不是对参数族的证明。
检查三件事：
  1. 相容 UZ''⊆U+T  ⟺  W'=q(U) 在 δ=Z''|_{V/T} 下不变；
  2. W' 不变时每个 W' 给出一族（不可约）U；不同 W' 给出不交的族；
  3. δ 特征值互异时，分量数 = binom(k-t, d'-a)。

记号：T=span{e1,...,et}，q 取后 k-t 个坐标。
"""

import random
from itertools import combinations

import sympy as sp


def stack(rows):
    return sp.Matrix.vstack(*rows)


def rk(rows):
    return stack(rows).rank()


def row(*entries):
    return sp.Matrix([[e for e in entries]])


def intersect_dim(U, T):
    return rk(U) + rk(T) - rk(list(U) + list(T))


def compat(U, Z, T):
    rows = [u * Z for u in U] + list(U) + list(T)
    return rk(rows) == rk(list(U) + list(T))


def quotient_rows(U, t):
    return [sp.Matrix([[u[0, i] for i in range(t, u.cols)]]) for u in U]


def invariant(W, delta):
    return rk(list(W) + [w * delta for w in W]) == rk(W)


def run(k, t, d, a, diag):
    e = [row(*[1 if i == j else 0 for j in range(k)]) for i in range(k)]
    T = [e[i] for i in range(t)]
    Z = sp.diag(*diag)
    delta = sp.diag(*diag[t:])
    print(f"\n=== k={k}, t={t}, d'={d}, a={a}, diag={diag} ===")

    # 1. 等价性：随机 U（有理整数）逐点核对
    random.seed(7)
    checked = 0
    for _ in range(600):
        # 构造型样本：固定 a 维 S=e1，其余行随机（保证 dim(U∩T)=a）
        U = [e[i] for i in range(a)]
        U += [row(*[random.randint(-3, 3) for _ in range(k)]) for _ in range(d - a)]
        if rk(U) < d or intersect_dim(U, T) != a:
            continue
        W = quotient_rows(U, t)
        if rk(W) < d - a:
            continue
        assert compat(U, Z, T) == invariant(W, delta), (U, W)
        checked += 1
    assert checked > 20, "样本太少"
    print(f"  等价性：{checked} 个随机 U 上一致")

    # 2. 预测的分量：δ 的不变 (d-a) 维子空间（特征值互异 ⇒ 坐标子空间）
    r = d - a
    assert len(set(diag)) == k, "本脚本只测特征值互异"
    bases = []
    for J in combinations(range(k - t), r):
        bases.append((J, [e[t + j] for j in J]))
    print(f"  预测分量数 = binom({k - t},{r}) = {len(bases)}")

    # 3. 每个分量给一个 U，并核对相容
    reps = []
    for J, W in bases:
        S = [e[t - 1]]
        U = S + [w + e[t - 1] for w in W]
        assert rk(U) == d and intersect_dim(U, T) == a
        assert compat(U, Z, T)
        reps.append((J, U))
    print("  每个预测分量都有相容代表：", [J for J, _ in reps])

    # 4. 非不变的 W' 必须失败
    for J in combinations(range(k - t), r):
        Wq = [row(*[1 if i == j else 0 for i in range(k - t)]) for j in J]
        if invariant(Wq, delta):
            continue
        Wfull = [e[t + j] for j in J]
        S = [e[t - 1]]
        U = S + [w + e[t - 1] for w in Wfull]
        assert not compat(U, Z, T)
        print(f"  非不变 W'={J} 的同类 U 确实不相容")

    # 5. 不同分量不交：q(U) 不同
    Ws = [quotient_rows(U, t) for _, U in reps]
    for i in range(len(Ws)):
        for j in range(i):
            assert rk(Ws[i] + Ws[j]) > rk(Ws[i]), "不同分量的 q(U) 应不同"
    print("  不同分量的 q(U) 互不相同（因此不交）")


run(4, 2, 2, 1, [1, 2, 3, 4])
run(5, 2, 3, 1, [1, 2, 3, 4, 5])
print("\nOK")
