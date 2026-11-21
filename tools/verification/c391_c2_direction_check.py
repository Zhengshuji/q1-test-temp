"""c391 — c>=2 的方向定理：ker H 必须是压缩 M 的不变子空间（精确核查）。

构造：A,C 取自 4242（n=8, p=2, k=4, rho=4）。对给定的 c 维子空间 D <= K0：
  U = D + A D,  V = U^perp（若 dim V = q）,  检查
    (i) (5a): 每行 x in V 使 x^T A v = 0 对所有 v in ker H 成立；
    (ii) ker H = K0 ∩ V^perp 的维数是否恰为 c；
    (iii) M(D) ⊆ D ?
预期：当 D 是 M-不变的、(ii) 取等号时 (iii) 成立；当 D 不不变时，
ker H 严格大于 D（即该设计落在**更高**的层），从而 c=2 的型不可能由非不变 D 实现。
"""

from __future__ import annotations

import itertools
import os
import sys
from fractions import Fraction as F

import sympy as sp

_HERE = os.path.dirname(os.path.abspath(__file__))
if _HERE not in sys.path:
    sys.path.insert(0, _HERE)

import c335_lambda_movement as m  # noqa: E402
import c352_number_field_decider as d  # noqa: E402


def setup():
    A, C = d.build_instance(4242)
    A = sp.Matrix(A)
    W = sp.Matrix.vstack(C, C * A)
    N = m.ker_basis(W)
    k = N.cols
    G = N.T * N
    M = sp.Matrix(G.inv() * (N.T * A * N))
    M = sp.simplify(M)
    return A, C, N, M, k


def analyse(A, N, M, k, D_K):
    """D_K: 列向量列表（K 坐标）。返回 (dim kerH, invariant?, notes)。"""
    n = A.rows
    D = sp.Matrix.hstack(*D_K)
    c = D.cols
    AD = A * (N * D)
    U = sp.Matrix.hstack(N * D, AD)
    dimU = U.rank()
    # V = U^perp（环境空间）
    V = U.T.nullspace()          # 返回列向量（长度 n）
    dimV = len(V)
    Vm = sp.Matrix.hstack(*V) if V else sp.zeros(n, 0)
    # ker H = K0 ∩ V^perp（K 坐标：系 c 使 Vm^T N c = 0）
    G = N.T * N
    Sys = (Vm.T * N) if dimV else sp.zeros(0, k)
    kerK = Sys.nullspace() if dimV else [sp.eye(k).col(i) for i in range(k)]
    dimKer = len(kerK)
    # (5a): V 的行是否消去 A v（v in ker H）—— 即 Vm^T A N kerK == 0
    if dimV and dimKer:
        M5a = Vm.T * A * N * sp.Matrix.hstack(*kerK)
        ok5a = M5a.is_zero_matrix
    else:
        ok5a = True
    # 不变性：M D 的每列是否落在 span(D)
    MD = M * D
    inv = True
    for j in range(c):
        col = MD.col(j)
        if sp.Matrix.hstack(D, col).rank() > c:
            inv = False
    return dimU, dimV, dimKer, ok5a, inv


def main() -> None:
    A, C, N, M, k = setup()
    print("n =", A.rows, " k =", k, " M =", M.tolist())
    # 特征结构：M = diag(1,1,2,3) 时 M 的 2 维不变子空间很多
    print()
    print("=== 情形 1：D = span{e1, e2}（M-不变，特征值 1 的特征空间）===")
    D1 = [sp.eye(k).col(0), sp.eye(k).col(1)]
    print("  dimU, dimV, dimKerH, (5a), M(D)<=D:", analyse(A, N, M, k, D1))
    print()
    print("=== 情形 2：D = span{e1, e3}（M-不变：对角块）===")
    D2 = [sp.eye(k).col(0), sp.eye(k).col(2)]
    print("  dimU, dimV, dimKerH, (5a), M(D)<=D:", analyse(A, N, M, k, D2))
    print()
    print("=== 情形 3：D = span{e1, e1+e3}（非 M-不变）===")
    D3 = [sp.eye(k).col(0), sp.eye(k).col(0) + sp.eye(k).col(2)]
    print("  dimU, dimV, dimKerH, (5a), M(D)<=D:", analyse(A, N, M, k, D3))
    print()
    print("=== 情形 4：D = span{e1, e4}（不变：特征值 1 与 3）===")
    D4 = [sp.eye(k).col(0), sp.eye(k).col(3)]
    print("  dimU, dimV, dimKerH, (5a), M(D)<=D:", analyse(A, N, M, k, D4))


if __name__ == "__main__":
    main()
