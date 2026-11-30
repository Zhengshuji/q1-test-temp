#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
verify_linear_lift_dim.py -- exact (rational/integer, no floats) check of the
affine-fibre dimension formula in
  workspace/q1_false/feasibility_geometry/attempts/845_outer_parametrization.md
  ("R_T-relative parametrization", proposition + corollary, lines 279-295).

Statement under test
--------------------
C : R -> Q  (q x r),   D : H -> Q  (q x h),   unknown  psi : H -> R  (r x h),
equation
        C psi = -D          (h right-hand sides, one per column of psi)
on Hom(H, R) = Q^{h x r}.

  (A) solvable  <=>  im D subset im C      [rank C == rank [C | -D]]
  (B) if solvable, the solution set is the affine translate
          psi_p + Hom(H, ker C)
      and  dim = h * r - rank( blockdiag_h C ) = h * (r - rank C)
               = h * dim ker C                (NOT dim ker C).

Everything is computed over Q with exact integer arithmetic:
  * sympy Matrix.rank / nullspace / gauss_jordan_solve  (sympy 1.13.2),
  * plus an independent Fraction-RREF solver implemented in this file, so the
    rank / consistency / dimension numbers are cross-checked by two engines.

Scope / status
--------------
This is a *sampled exact* check: [精确验证] for each concrete instance,
[初步验证 n/N] for the (h,r,q) family.  It can falsify the formula but is not a
proof; the proof is the paper argument in 845 lines 279-295.  The script prints
every per-case assertion it makes, plus non-vacuity counters and negative
controls so that a broken checker cannot silently pass.
"""

from __future__ import annotations

import random
import sys
from fractions import Fraction

from sympy import Matrix
from sympy import __version__ as SYMPY_VERSION

SEED = 20261130
DIMS = (1, 2, 3, 4)          # h, r, q in 1..4
N_RANDOM = 20                # random (C, D) per triple (h, r, q)
N_CONSTRUCTED = 5            # constructed solvable (D = -C psi0) per triple
ENTRY_LO, ENTRY_HI = -2, 2   # entries of random matrices


# ---------------------------------------------------------------------------
# exact linear algebra helpers
# ---------------------------------------------------------------------------
def rand_mat(rows, cols, rng):
    return Matrix(rows, cols, lambda i, j: rng.randint(ENTRY_LO, ENTRY_HI))


def vec(M):
    """Column-major flattening: columns stacked on top of each other."""
    return [M[i, j] for j in range(M.cols) for i in range(M.rows)]


def col_major_matrix(entries, rows, cols):
    return Matrix(rows, cols, lambda i, j: entries[rows * j + i])


def is_zero(M):
    return all(e == 0 for e in M)


def frac_rref(rows):
    """Exact RREF over Q.  rows: list of lists of numbers.  Returns (R, pivots)."""
    R = [[Fraction(x) for x in row] for row in rows]
    m = len(R)
    n = len(R[0]) if m else 0
    piv = []
    r = 0
    for c in range(n):
        p = next((i for i in range(r, m) if R[i][c] != 0), None)
        if p is None:
            continue
        R[r], R[p] = R[p], R[r]
        pv = R[r][c]
        R[r] = [x / pv for x in R[r]]
        for i in range(m):
            if i != r and R[i][c] != 0:
                f = R[i][c]
                R[i] = [a - f * b for a, b in zip(R[i], R[r])]
        piv.append(c)
        r += 1
        if r == m:
            break
    return R, piv


def frac_solve(A_rows, b_list):
    """Exact solve of A x = b over Q.  Returns dict(rank, consistent, dim, x)."""
    m = len(A_rows)
    n = len(A_rows[0]) if m else 0
    aug = [list(A_rows[i]) + [b_list[i]] for i in range(m)]
    R, piv = frac_rref(aug)
    if n in piv:                      # pivot in the augmented column -> 0 = 1
        rank = len([c for c in piv if c < n])
        return {"consistent": False, "rank": rank, "dim": None, "x": None}
    rank = len(piv)
    x = [Fraction(0)] * n
    for k, c in enumerate(piv):
        x[c] = R[k][n]
    return {"consistent": True, "rank": rank, "dim": n - rank, "x": x}


def new_stats():
    return {"cases": 0, "solvable": 0, "inconsistent": 0,
            "dim_pos": 0, "max_dim": 0, "distinct": 0}


def merge(dst, src):
    for k in dst:
        if k == "max_dim":
            dst[k] = max(dst[k], src[k])
        else:
            dst[k] += src[k]


# ---------------------------------------------------------------------------
# the one per-instance check
# ---------------------------------------------------------------------------
def run_case(C, D, tag, st, rng):
    """Assert (A) and (B) on one instance (C, D).  Returns a small dict."""
    q, r = int(C.rows), int(C.cols)
    h = int(D.cols)
    assert int(D.rows) == q, (tag, "shape mismatch: D must be q x h")
    st["cases"] += 1

    # -- basic invariants (printed / asserted, never silently assumed) ------
    rank_C = int(C.rank())
    assert 0 <= rank_C <= min(q, r), (tag, rank_C)
    dim_ker_C = r - rank_C
    assert len(C.nullspace()) == dim_ker_C, (tag, "r - rank C != len(C.nullspace())")

    # -- (A) solvability by rank: rank C == rank [C | -D] -------------------
    aug = C.row_join(-D)
    assert aug.shape == (q, r + h), (tag, "augmented shape")
    rank_aug = int(aug.rank())
    assert rank_aug >= rank_C, (tag, "adding columns lowered the rank")
    solvable = (rank_aug == rank_C)

    # im D subset im C  <=>  rank C == rank [C | D]
    imD_in_imC = (int(C.row_join(D).rank()) == rank_C)
    assert solvable == imD_in_imC, (tag, "solvability != 'im D subset im C'")

    # -- block-diagonal operator  psi |-> C psi  (h copies of C) ------------
    A = Matrix.diag(*([C] * h))
    assert A.shape == (q * h, r * h), (tag, "blockdiag shape")
    rank_A = int(A.rank())
    assert rank_A == h * rank_C, (tag, "rank(blockdiag_h C) != h*rank(C)")
    b_list = vec(-D)
    dim_block = r * h - rank_A

    # -- independent exact solver (Fractions) ------------------------------
    fr = frac_solve(A.tolist(), b_list)
    assert fr["rank"] == rank_A, (tag, "Fraction rank != sympy rank")
    assert fr["consistent"] == solvable, (tag, "Fraction consistency != rank test")

    if not solvable:
        assert fr["dim"] is None
        raised = False
        try:
            A.gauss_jordan_solve(Matrix(b_list))
        except ValueError:
            raised = True
        assert raised, (tag, "gauss_jordan_solve accepted an inconsistent system")
        st["inconsistent"] += 1
        return {"rank_C": rank_C, "dim_ker_C": dim_ker_C,
                "solvable": False, "dim": None}

    # -- (B) solvable branch: dimension and affine-translate structure -----
    assert dim_block == h * dim_ker_C, (tag, "dim != h*(r-rank C)")
    assert dim_block >= 0

    sol, params = A.gauss_jordan_solve(Matrix(b_list))
    assert len(params) == dim_block, (tag, "free params != nullity")

    # particular solution: kill the free parameters (still exact rational)
    sol_num = sol.subs({p: 0 for p in params}) if len(params) else sol
    Psi_p = col_major_matrix(list(sol_num), r, h)
    assert is_zero(C * Psi_p + D), (tag, "particular solution does not solve it")

    # nullspace of psi -> C psi  must be exactly Hom(H, ker C)
    N = A.nullspace()
    assert len(N) == dim_block, (tag, "nullspace dimension")
    zero_qh = Matrix.zeros(q, h)
    for v in N:
        assert is_zero(A * v), (tag, "nullspace vector is not in ker(A)")
        assert C * col_major_matrix(list(v), r, h) == zero_qh, (
            tag, "a nullspace direction does not have all columns in ker C")

    # psi_p + span(N)  stays in the solution set (affine translate)
    bvec = Matrix(b_list)
    for _ in range(3):
        coeffs = [rng.randint(-2, 2) for _ in N]
        x = sol_num + sum((a * v for a, v in zip(coeffs, N)), Matrix.zeros(r * h, 1))
        assert is_zero(A * x - bvec), (tag, "affine translate left the solution set")

    # conversely: a random element of Hom(H, ker C) lies in ker(A)
    KB = C.nullspace()
    assert len(KB) == dim_ker_C
    for _ in range(3):
        cols = []
        for _j in range(h):
            col = Matrix.zeros(r, 1)
            for kb in KB:
                col = col + rng.randint(-2, 2) * kb
            cols.append(col)
        Psi = Matrix(r, h, lambda i, j: cols[j][i])
        assert is_zero(C * Psi), (tag, "Hom(H,ker C) element leaves ker C")
        assert is_zero(A * Matrix(vec(Psi))), (tag, "Hom(H,ker C) element not in ker(A)")

    if dim_block > 0:
        st["dim_pos"] += 1
    if dim_block != dim_ker_C:
        st["distinct"] += 1
    st["max_dim"] = max(st["max_dim"], dim_block)
    st["solvable"] += 1
    return {"rank_C": rank_C, "dim_ker_C": dim_ker_C,
            "solvable": True, "dim": dim_block}


# ---------------------------------------------------------------------------
# negative controls: the checker itself must be killable
# ---------------------------------------------------------------------------
def self_tests():
    print("\n[self-tests of the checker -- negative controls]")

    # 1) a plainly inconsistent system must be flagged by both engines
    C = Matrix([[1], [0]])
    D = Matrix([[0], [1]])
    assert int(C.rank()) == 1 and int(C.row_join(-D).rank()) == 2
    raised = False
    try:
        C.gauss_jordan_solve(Matrix(vec(-D)))
    except ValueError:
        raised = True
    assert raised
    print("  [ok] C=[[1],[0]], D=[[0],[1]]: inconsistent (rank 1 -> 2), solver raises")

    # 2) the naive dimension formula 'dim = dim ker C' is refuted explicitly
    C = Matrix([[1, 0]])
    D = Matrix.zeros(1, 3)
    st = new_stats()
    res = run_case(C, D, "selftest-naive", st, random.Random(0))
    assert res["solvable"] and res["dim"] == 3 and res["dim_ker_C"] == 1
    assert res["dim"] != res["dim_ker_C"]
    print("  [ok] C=[[1,0]], h=3, D=0: dim = %d, dim ker C = %d  (naive formula dead)"
          % (res["dim"], res["dim_ker_C"]))

    # 3) tampering a solvable instance must break solvability
    C = Matrix([[1, 0], [0, 1], [0, 0]])
    psi0 = Matrix([[1, 2], [3, 4]])
    D0 = -(C * psi0)
    st = new_stats()
    res0 = run_case(C, D0, "selftest-tamper-before", st, random.Random(1))
    assert res0["solvable"]
    D1 = D0.copy()
    D1[2, 0] = 1                        # push the first column out of im C
    st = new_stats()
    res1 = run_case(C, D1, "selftest-tamper-after", st, random.Random(2))
    assert not res1["solvable"]
    print("  [ok] tampering D outside im C changes solvable %s -> %s"
          % (res0["solvable"], res1["solvable"]))


# ---------------------------------------------------------------------------
# phases
# ---------------------------------------------------------------------------
def phase_a(rng):
    print("\n[phase A] random instances: C (q x r), D (q x h), entries in [%d,%d]"
          % (ENTRY_LO, ENTRY_HI))
    print("          %d instances for each of the %d triples (h,r,q) in 1..4^3"
          % (N_RANDOM, len(DIMS) ** 3))
    print("  h  r | cases  solv  incons  dim>0  maxdim")
    total = new_stats()
    for h in DIMS:
        for r in DIMS:
            st = new_stats()
            for q in DIMS:
                for _ in range(N_RANDOM):
                    C = rand_mat(q, r, rng)
                    D = rand_mat(q, h, rng)
                    run_case(C, D, "A", st, rng)
            print("  %d  %d | %5d %5d %7d %6d %7d"
                  % (h, r, st["cases"], st["solvable"], st["inconsistent"],
                     st["dim_pos"], st["max_dim"]))
            merge(total, st)
    return total


def phase_b(rng):
    print("\n[phase B] constructed solvable instances: D = -C psi0 (psi0 random)")
    print("          %d instances for each triple (h,r,q) in 1..4^3"
          % N_CONSTRUCTED)
    total = new_stats()
    for h in DIMS:
        for r in DIMS:
            st = new_stats()
            for q in DIMS:
                for _ in range(N_CONSTRUCTED):
                    C = rand_mat(q, r, rng)
                    psi0 = rand_mat(r, h, rng)
                    D = -(C * psi0)
                    run_case(C, D, "B", st, rng)
            print("  h=%d r=%d | cases %3d  solvable %3d  dim>0 %3d  maxdim %2d"
                  % (h, r, st["cases"], st["solvable"], st["dim_pos"], st["max_dim"]))
            merge(total, st)
    return total


def phase_c(rng):
    print("\n[phase C] deterministic edge cases (expected values asserted)")
    specs = [
        # name, C, D, expected solvable, expected dim
        ("C = 0_(2x3), D = 0: every psi solves",
         Matrix.zeros(2, 3), Matrix.zeros(2, 2), True, 6),
        ("C = 0_(2x2), D != 0: nothing solves",
         Matrix.zeros(2, 2), Matrix([[1, 0], [0, 0]]), False, None),
        ("C = I_3: unique solution, dim 0",
         Matrix.eye(3), Matrix([[1, 2, 3], [4, 5, 6], [7, 8, 9]]), True, 0),
        ("C = [[1,0],[0,0]], h=2: dim = 2*1 = 2",
         Matrix([[1, 0], [0, 0]]), Matrix([[1, 0], [0, 0]]), True, 2),
        ("C = [[1,0,0],[0,1,0]], h=1: dim = dim ker C = 1",
         Matrix([[1, 0, 0], [0, 1, 0]]), Matrix([[1], [2]]), True, 1),
        ("C injective (q=2,r=1), h=2: dim = 0",
         Matrix([[1], [0]]), Matrix([[-5, 0], [0, 0]]), True, 0),
        ("C = [[1,2],[2,4]] rank 1, h=2: dim = 2",
         Matrix([[1, 2], [2, 4]]), Matrix([[1, 0], [2, 0]]), True, 2),
    ]
    total = new_stats()
    for name, C, D, exp_solv, exp_dim in specs:
        st = new_stats()
        res = run_case(C, D, "C", st, rng)
        assert res["solvable"] == exp_solv, (name, "wrong solvability")
        if exp_solv:
            assert res["dim"] == exp_dim, (name, res["dim"], exp_dim)
        print("  [ok] %-58s solvable=%-5s dim=%s"
              % (name, res["solvable"], res["dim"]))
        merge(total, st)
    return total


# ---------------------------------------------------------------------------
def main():
    print("=" * 80)
    print("verify_linear_lift_dim.py -- exact check of the 845 R_T-relative fibre dimension")
    print("=" * 80)
    print("  equation : C psi = -D,  C: q x r,  D: q x h,  psi: r x h (unknown)")
    print("  claim (A): solvable  <=>  im D subset im C        [rank C == rank [C|-D]]")
    print("  claim (B): if solvable, solutions = psi_p + Hom(H, ker C) (affine),")
    print("             dim = h*(r - rank C) = h*dim ker C    (NOT dim ker C)")
    print("  field    : Q; sympy %s + independent Fraction RREF; no floats"
          % SYMPY_VERSION)
    print("  seed     : %d ; entries in [%d,%d]" % (SEED, ENTRY_LO, ENTRY_HI))

    print("\n[asserted for every case]")
    print("  (1) rank C == rank [C|-D] and its negation on inconsistent cases")
    print("  (2) rank [C|-D] == rank [C|D]        (sign of D is irrelevant)")
    print("  (3) solvable  <->  im D subset im C  (rank C == rank [C|D])")
    print("  (4) rank(blockdiag_h C) == h*rank C")
    print("  (5) dim = h*r - rank(blockdiag_h C) == h*(r-rank C) == h*dim ker C")
    print("  (6) gauss_jordan_solve: #free params == dim; exact residual == 0")
    print("  (7) nullspace basis: dim basis vectors, each with all columns in ker C")
    print("  (8) psi_p + span(nullspace) stays in the solution set (affine)")
    print("  (9) independent Fraction-RREF solver: same rank/consistency/dim")

    rng = random.Random(SEED)
    self_tests()
    a = phase_a(rng)
    b = phase_b(rng)
    c = phase_c(rng)

    assert a["solvable"] > 0 and a["inconsistent"] > 0, "phase A must hit both branches"
    assert b["solvable"] == b["cases"], "phase B must be entirely solvable"
    assert a["distinct"] + b["distinct"] > 0, "formula never differed from dim ker C"

    total = new_stats()
    for st in (a, b, c):
        merge(total, st)
    n = total["cases"]

    print("\n[summary]")
    print("  phase A (random D)             : %4d cases, solvable %4d, inconsistent %4d,"
          " dim>0 %4d, max dim %2d"
          % (a["cases"], a["solvable"], a["inconsistent"], a["dim_pos"], a["max_dim"]))
    print("  phase B (constructed solvable) : %4d cases, solvable %4d, dim>0 %4d, max dim %2d"
          % (b["cases"], b["solvable"], b["dim_pos"], b["max_dim"]))
    print("  phase C (deterministic edges)  : %4d cases" % c["cases"])
    print("  non-vacuity: dim formula differs from dim ker C on %d solvable cases"
          % total["distinct"])
    print("  non-vacuity: %d solvable cases with dim > 0" % total["dim_pos"])
    print()
    print("PASS: %d cases, dim = h * dim ker C, solvability = im D subset im C" % n)
    return 0


if __name__ == "__main__":
    sys.exit(main())
