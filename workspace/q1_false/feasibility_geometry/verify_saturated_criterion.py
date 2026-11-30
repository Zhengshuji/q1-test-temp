#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
verify_saturated_criterion.py

Exact check (rational arithmetic only -- no floating point anywhere) of the
saturated-layer existence criterion stated in

    workspace/q1_false/feasibility_geometry/attempts/845_outer_parametrization.md
    section "饱和层的完整结构" (2026-11-30)

CLAIM UNDER TEST
----------------
  N = Q^n,  R <= N with dim R = r,  E <= N with dim E = b,  d = dim(E cap R).

  (C1)  dim(R+E) = r + b - d.
  (C2)  R+E = N   <=>   d = b + r - n        ("saturation"; d is then FORCED).
  (C3)  there exists a saturated E with d >= c
            <=>   b >= n - r + c   (and  b <= n).
  (C4)  the allowed-d range  [ max(c, b+r-n, 0), min(r, b-n+r) ]  is non-empty
        exactly under the same condition as (C3).

GROUND TRUTH USED BY THE SCRIPT (never read off the formula)
------------------------------------------------------------
  * dim(R+E) is rank([R;E]) from an exact Fraction RREF (sympy cross-checked);
  * d = dim(E cap R) is computed INDEPENDENTLY as the nullity of the
    n x (r+b) system   sum_i a_i R_i - sum_j c_j E_j = 0 ,
    and every null vector is mapped back to a genuine intersection vector that
    is tested to lie in span(R) and in span(E);
  * "exists a saturated E with d >= c" is decided
      - on the TRUE side  by an EXPLICIT construction (F <= R, dim F = d,
        plus the whole complement L of R), and
      - on the FALSE side by the rank bound (rank <= n  ==>  d >= r+b-n, while
        saturation forces d = r+b-n < c) plus, for small parameters, an
        EXHAUSTIVE enumeration of all b-subspaces over F_p (p = 2,3).

NEGATIVE CONTROLS (each must bite; predicted failure counts are asserted to
equal the enumerated ones)
-------------------------------------------------------------------------
  N1  criterion  b >= n - r          (drops c)
  N2  criterion  b >= n - r + c + 1  (off by one)
  N3  saturation equivalence with d written as b - n + r + 1
  N4  criterion  b >= n - r + c      (drops the b <= n clause; fires on b > n)
  N5  criterion  b >= n - r + c  used for "exists E with d >= c" WITHOUT
      requiring saturation (drops the saturation hypothesis; explicit
      non-saturated witnesses are constructed on every mismatch)

STATUS: [精确验证] per concrete instance (explicit integer matrices, exact
ranks); [初步验证] for the (n,r,b,c) family and for the F_p family.  This can
falsify the bookkeeping; it is NOT a proof.
"""

from __future__ import annotations

import itertools
import random
import sys
from fractions import Fraction

try:  # sympy is optional: the script is pure Python without it
    from sympy import Matrix as _SymMatrix
    from sympy import __version__ as _SYMPY_VERSION
except Exception:  # pragma: no cover
    _SymMatrix = None
    _SYMPY_VERSION = None

SEED = 20261201
ENTRY_LO, ENTRY_HI = -3, 3
INSTANCES_PER_COMBO = 4
N_MIN, N_MAX = 3, 6          # 2 <= r < n <= 6
MAX_FAILURES_PRINTED = 20


# ---------------------------------------------------------------------------
# exact linear algebra over Q (Fraction RREF, no floats)
# ---------------------------------------------------------------------------
def rref(rows):
    """Exact reduced row echelon form over Q.  Returns (R, pivot_columns)."""
    A = [[Fraction(x) for x in row] for row in rows]
    if not A:
        return [], []
    m, ncol = len(A), len(A[0])
    if ncol == 0:
        return A, []
    piv = []
    rr = 0
    for c in range(ncol):
        p = None
        for i in range(rr, m):
            if A[i][c] != 0:
                p = i
                break
        if p is None:
            continue
        A[rr], A[p] = A[p], A[rr]
        pv = A[rr][c]
        A[rr] = [x / pv for x in A[rr]]
        for i in range(m):
            if i != rr and A[i][c] != 0:
                f = A[i][c]
                A[i] = [a - f * b for a, b in zip(A[i], A[rr])]
        piv.append(c)
        rr += 1
        if rr == m:
            break
    return A, piv


def rank(rows):
    """Dimension of the span of the given row vectors."""
    if not rows:
        return 0
    return len(rref(rows)[1])


def nullspace_basis(rows, ncols):
    """Basis of {x in Q^ncols : rows * x = 0}, from the exact RREF."""
    R, piv = rref(rows)
    pivset = set(piv)
    free = [j for j in range(ncols) if j not in pivset]
    out = []
    for f in free:
        v = [Fraction(0)] * ncols
        v[f] = Fraction(1)
        for i, p in enumerate(piv):
            v[p] = -R[i][f]
        out.append(v)
    return out


def intersection_data(R, E, n):
    """dim(E cap R) computed independently of rank([R;E]).

    Solve  sum_i a_i R_i - sum_j c_j E_j = 0  (n equations, r+b unknowns).
    Nullity = dim(R cap E); each null vector maps to a vector of R cap E.
    Returns (d, vectors_in_the_intersection).
    """
    r, b = len(R), len(E)
    A = [[Fraction(0)] * (r + b) for _ in range(n)]
    for k in range(n):
        for i in range(r):
            A[k][i] = Fraction(R[i][k])
        for j in range(b):
            A[k][r + j] = -Fraction(E[j][k])
    sols = nullspace_basis(A, r + b)
    vecs = []
    for sol in sols:
        v = [Fraction(0)] * n
        for i in range(r):
            a = sol[i]
            if a:
                v = [x + a * y for x, y in zip(v, R[i])]
        vecs.append(v)
    return len(sols), vecs


def sympy_rank(rows):
    """Independent rank via sympy (None when sympy is unavailable)."""
    if _SymMatrix is None:
        return None
    if not rows:
        return 0
    return int(_SymMatrix([list(row) for row in rows]).rank())


# ---------------------------------------------------------------------------
# mod-p linear algebra (used only by the exhaustive F_p section)
# ---------------------------------------------------------------------------
def rref_mod(rows, p):
    A = [[x % p for x in row] for row in rows]
    if not A:
        return [], []
    m, ncol = len(A), len(A[0])
    piv = []
    rr = 0
    for c in range(ncol):
        pr = None
        for i in range(rr, m):
            if A[i][c] % p:
                pr = i
                break
        if pr is None:
            continue
        A[rr], A[pr] = A[pr], A[rr]
        inv = pow(A[rr][c], -1, p)
        A[rr] = [(x * inv) % p for x in A[rr]]
        for i in range(m):
            if i != rr and A[i][c] % p:
                f = A[i][c]
                A[i] = [(a - f * b) % p for a, b in zip(A[i], A[rr])]
        piv.append(c)
        rr += 1
        if rr == m:
            break
    return A, piv


def rank_mod(rows, p):
    if not rows:
        return 0
    return len(rref_mod(rows, p)[1])


def subspaces_mod(p, n, b):
    """All b-dimensional subspaces of F_p^n, as canonical RREF bases."""
    vecs = [list(v) for v in itertools.product(range(p), repeat=n)]
    seen = set()
    out = []
    for combo in itertools.product(vecs, repeat=b):
        rows = [list(v) for v in combo]
        R, piv = rref_mod(rows, p)
        if len(piv) != b:
            continue
        key = tuple(tuple(row) for row in R[:b])
        if key in seen:
            continue
        seen.add(key)
        out.append([list(row) for row in key])
    return out


# ---------------------------------------------------------------------------
# sampling helpers
# ---------------------------------------------------------------------------
def rand_mat(rng, rows, cols):
    return [[rng.randint(ENTRY_LO, ENTRY_HI) for _ in range(cols)] for _ in range(rows)]


def rand_subspace(rng, n, k):
    """k independent integer vectors in Q^n."""
    if k == 0:
        return []
    for _ in range(500):
        M = rand_mat(rng, k, n)
        if rank(M) == k:
            return M
    raise RuntimeError("rand_subspace: failed to sample an independent set")


def rand_complement(rng, base, n):
    """Vectors extending the independent set `base` to a basis of Q^n."""
    cur = [list(v) for v in base]
    out = []
    while len(cur) < n:
        v = [rng.randint(ENTRY_LO, ENTRY_HI) for _ in range(n)]
        if rank(cur + [v]) > len(cur):
            cur.append(v)
            out.append(v)
    return out


# ---------------------------------------------------------------------------
# the criterion and the allowed-d range
# ---------------------------------------------------------------------------
def criterion(n, r, b, c):
    """845: exists a saturated E with dim(E cap R) >= c."""
    return (b >= n - r + c) and (b <= n)


def interval(n, r, b, c, m=None):
    """Allowed d-range of 845; `m` is the doc's m (defaults to n)."""
    if m is None:
        m = n
    lo = max(c, b + r - m, 0)
    hi = min(r, b - n + r)
    return lo, hi


def interval_nonempty(n, r, b, c, m=None):
    lo, hi = interval(n, r, b, c, m)
    return lo <= hi


# ---------------------------------------------------------------------------
# assertion bookkeeping
# ---------------------------------------------------------------------------
class Checker:
    def __init__(self):
        self.total = 0
        self.failures = []

    def check(self, cond, label, detail=""):
        self.total += 1
        ok = bool(cond)
        if not ok:
            self.failures.append((label, detail))
        return ok


# ---------------------------------------------------------------------------
# constructions (the "exists" side must be explicit)
# ---------------------------------------------------------------------------
def construct_saturated(rng, R, n, r, b, F_rows=None):
    """E = F (+) L with F <= R, dim F = d = b+r-n, L a complement of R.

    Then dim E = d + (n-r) = b, E cap R = F, R + E = N.
    """
    d = b + r - n
    assert 0 <= d <= r, "construct_saturated: d out of range"
    F = [list(R[i]) for i in range(d)] if F_rows is None else [list(v) for v in F_rows]
    assert len(F) == d and rank(F) == d, "construct_saturated: F is not d-dimensional"
    L = rand_complement(rng, R, n)
    assert len(L) == n - r and rank(R + L) == n, "construct_saturated: L is not a complement"
    E = F + L
    return E, F, L


def construct_d_ge_c_without_saturation(rng, R, n, r, b, c):
    """An E with dim b and dim(E cap R) >= c -- saturation NOT required."""
    if b <= r:
        E = [list(R[i]) for i in range(b)]
        d = b
    else:
        L = rand_complement(rng, R, n)
        E = [list(v) for v in R] + [list(v) for v in L[: b - r]]
        d = r
    assert len(E) == b and rank(E) == b, "construct: E is not b-dimensional"
    assert d >= c, "construct: d < c"
    return E, d


# ---------------------------------------------------------------------------
# main
# ---------------------------------------------------------------------------
def main():
    rng = random.Random(SEED)
    chk = Checker()

    combos = [(n, r, b, c)
              for n in range(N_MIN, N_MAX + 1)
              for r in range(2, n)
              for b in range(0, n + 1)
              for c in range(0, r + 1)]

    records = []          # (n, r, b, c, truth, d_target)
    inst_records = []     # (n, r, b, c, saturated, d)
    edge_records = []     # (n, r, b, c) with b > n
    constructed = 0
    witness_shown = 0
    sympy_checked = 0
    sympy_disagreed = 0

    for (n, r, b, c) in combos:
        R = rand_subspace(rng, n, r)
        # -- basic invariants of the object under test (CLAUDE.md sec.21) --
        chk.check(len(R) == r and rank(R) == r, "R has the prescribed dimension", (n, r, b, c))
        chk.check(rank(R) == rank([list(v) for v in R]), "rank(R) is stable", (n, r, b, c))

        d_target = b + r - n
        truth = criterion(n, r, b, c)
        records.append((n, r, b, c, truth, d_target))

        # ------------------------- random instances -------------------------
        for _ in range(INSTANCES_PER_COMBO):
            E = rand_subspace(rng, n, b)
            chk.check(len(E) == b and rank(E) == b, "E has the prescribed dimension", (n, r, b, c))

            d, ivec = intersection_data(R, E, n)
            union = R + E
            rank_union = rank(union)

            # (C1) dim(R+E) = r + b - dim(E cap R), dim(E cap R) from the
            #      (r+b)-column intersection system, dim(R+E) from rank([R;E]).
            chk.check(r + b - d == rank_union,
                      "(C1) dim(R+E) = r+b-dim(E cap R)", (n, r, b, c, d, rank_union))
            chk.check(len(ivec) == d, "intersection basis has d vectors", (n, r, b, c, d))
            chk.check(rank(ivec) == d, "intersection vectors are independent", (n, r, b, c, d))
            for v in ivec:
                chk.check(rank(R + [v]) == r, "intersection vector lies in R", (n, r, b, c))
                chk.check(rank(E + [v]) == b, "intersection vector lies in E", (n, r, b, c))

            # sympy cross-check of the headline rank
            sr = sympy_rank(union)
            if sr is not None:
                sympy_checked += 1
                if sr != rank_union:
                    sympy_disagreed += 1
                chk.check(sr == rank_union, "sympy agrees with Fraction rank([R;E])", (n, r, b, c))

            sat = (rank_union == n)
            # (C2) saturation <=> d = b+r-n, both directions, per instance
            chk.check(sat == (d == b + r - n),
                      "(C2) R+E=N <=> dim(E cap R) = b+r-n", (n, r, b, c, d, rank_union))
            if sat:
                chk.check(d == d_target, "saturated instance has d = b+r-n", (n, r, b, c, d))

            inst_records.append((n, r, b, c, sat, d))

            # soundness of the criterion on this instance:
            # (sat and d >= c) ==> b >= n-r+c  (and b <= n)
            chk.check((not (sat and d >= c)) or truth,
                      "criterion is sound: no counterexample instance", (n, r, b, c, d, sat))

        # --------------------- (C3) existence, TRUE side ---------------------
        if truth:
            chk.check(d_target >= c, "TRUE side: d_target >= c", (n, r, b, c, d_target))
            E, F, L = construct_saturated(rng, R, n, r, b)
            constructed += 1
            d2, ivec2 = intersection_data(R, E, n)
            rank2 = rank(R + E)
            chk.check(len(E) == b and rank(E) == b, "construction: dim E = b", (n, r, b, c))
            chk.check(rank2 == n, "construction: R+E = N", (n, r, b, c, rank2))
            chk.check(d2 == d_target, "construction: dim(E cap R) = b+r-n", (n, r, b, c, d2))
            chk.check(d2 >= c, "construction: dim(E cap R) >= c", (n, r, b, c, d2))
            chk.check(rank(F) == d_target and all(rank(R[: d_target] + [v]) == d_target
                                                  for v in F), "construction: F <= R", (n, r, b, c))
            # every vector of F really lies in R
            for v in F:
                chk.check(rank(R + [v]) == r, "construction: F vector lies in R", (n, r, b, c))
            # the construction is saturated exactly because d is pinned
            lo, hi = interval(n, r, b, c)
            chk.check(lo <= d_target <= hi, "construction: d_target inside allowed range",
                      (n, r, b, c, lo, hi, d_target))
            if witness_shown < 6:
                witness_shown += 1
                print("  witness n=%d r=%d b=%d c=%d : d=%d, rank(R+E)=%d, dim(E cap R)=%d"
                      % (n, r, b, c, d_target, rank2, d2))
        else:
            # FALSE side: saturation forces d = b+r-n < c, so no such E exists.
            chk.check(d_target < c, "FALSE side: b+r-n < c", (n, r, b, c, d_target))

        # ----------------------- (C4) allowed-d range -----------------------
        lo, hi = interval(n, r, b, c)
        nonempty = lo <= hi
        chk.check(nonempty == truth, "(C4) allowed range non-empty <=> criterion", (n, r, b, c))
        if nonempty:
            # with m = n the range degenerates to the single point b+r-n
            chk.check(lo == d_target and hi == d_target,
                      "(C4) range collapses to {b+r-n}", (n, r, b, c, lo, hi, d_target))
        # the doc's lower bound uses m; test m = n, n+1, n+2
        for m in (n, n + 1, n + 2):
            chk.check(interval_nonempty(n, r, b, c, m) == truth,
                      "(C4) non-emptiness with m=%d" % m, (n, r, b, c))

    # ----------------------------- b > n edge ------------------------------
    for n in range(N_MIN, N_MAX):
        for r in range(2, n):
            for b in (n + 1, n + 2):
                for c in range(0, r + 1):
                    edge_records.append((n, r, b, c))
                    d_target = b + r - n
                    chk.check(b > n, "edge: b > n", (n, r, b, c))
                    chk.check(rank(rand_mat(rng, b, n)) <= n < b,
                              "edge: no b-dim subspace of Q^n", (n, r, b, c))
                    chk.check(d_target > r,
                              "edge: b+r-n > r, impossible for d = dim(E cap R)",
                              (n, r, b, c, d_target))
                    chk.check(criterion(n, r, b, c) is False,
                              "edge: criterion false for b > n", (n, r, b, c))
                    chk.check(interval_nonempty(n, r, b, c) is False,
                              "edge: allowed range empty for b > n", (n, r, b, c))

    # ------------------------- negative controls ---------------------------
    neg = []

    # N1: b >= n-r  (drops c)
    act_n1 = sum(1 for (n, r, b, c, t, d_t) in records if (b >= n - r) != t)
    ana_n1 = sum(1 for (n, r, b, c, t, d_t) in records if n - r <= b < n - r + c)
    chk.check(act_n1 == ana_n1, "N1: predicted failure count matches", (ana_n1, act_n1))
    chk.check(act_n1 > 0, "N1 bites", act_n1)
    neg.append(("N1  b >= n-r           (drops c)", ana_n1, act_n1))

    # N2: b >= n-r+c+1  (off by one)
    act_n2 = sum(1 for (n, r, b, c, t, d_t) in records if (b >= n - r + c + 1) != t)
    ana_n2 = sum(1 for (n, r, b, c, t, d_t) in records if b == n - r + c)
    chk.check(act_n2 == ana_n2, "N2: predicted failure count matches", (ana_n2, act_n2))
    chk.check(act_n2 > 0, "N2 bites", act_n2)
    neg.append(("N2  b >= n-r+c+1       (off by one)", ana_n2, act_n2))

    # N3: saturation equivalence with d written as b-n+r+1
    act_n3 = sum(1 for (n, r, b, c, s, d) in inst_records
                 if s != (d == b - n + r + 1))
    ana_n3 = (sum(1 for rec in inst_records if rec[4])
              + sum(1 for (n, r, b, c, s, d) in inst_records
                    if (not s) and d == b - n + r + 1))
    chk.check(act_n3 == ana_n3, "N3: predicted failure count matches", (ana_n3, act_n3))
    chk.check(act_n3 > 0, "N3 bites", act_n3)
    neg.append(("N3  d = b-n+r+1         (off by one)", ana_n3, act_n3))

    # N4: b >= n-r+c (drops b <= n); on the main grid it equals the truth,
    #     it fires on the b > n edge cases.
    pred_n4 = lambda n, r, b, c: b >= n - r + c
    act_n4 = sum(1 for e in edge_records if pred_n4(*e))
    ana_n4 = sum(1 for e in edge_records if e[2] >= e[0] - e[1] + e[3])
    chk.check(act_n4 == ana_n4, "N4: predicted failure count matches", (ana_n4, act_n4))
    chk.check(act_n4 > 0, "N4 bites", act_n4)
    chk.check(all(pred_n4(*e) for e in edge_records),
              "N4 fires on every b > n edge case", len(edge_records))
    neg.append(("N4  b >= n-r+c         (drops b <= n)", ana_n4, act_n4))

    # N5: b >= n-r+c used for "exists E with d >= c" without saturation.
    #     Truth without saturation is (b <= n and b >= c).
    def truth_arb(n, r, b, c):
        return (b <= n) and (b >= c)

    act_n5 = sum(1 for (n, r, b, c, t, d_t) in records if pred_n4(n, r, b, c) != truth_arb(n, r, b, c))
    ana_n5 = sum(1 for (n, r, b, c, t, d_t) in records if c <= b < n - r + c)
    chk.check(act_n5 == ana_n5, "N5: predicted failure count matches", (ana_n5, act_n5))
    chk.check(act_n5 > 0, "N5 bites", act_n5)
    neg.append(("N5  b >= n-r+c         (forgets saturation)", ana_n5, act_n5))

    # N5 witnesses: on every mismatch combo there is a NON-saturated E with
    # d >= c, so the dropped-saturation criterion is genuinely false there.
    w5 = 0
    for (n, r, b, c, t, d_t) in records:
        if not (c <= b < n - r + c):
            continue
        R = rand_subspace(rng, n, r)
        E, d_guess = construct_d_ge_c_without_saturation(rng, R, n, r, b, c)
        d, _ = intersection_data(R, E, n)
        rank_u = rank(R + E)
        w5 += 1
        chk.check(len(E) == b and rank(E) == b, "N5 witness: dim E = b", (n, r, b, c))
        chk.check(d == d_guess and d >= c, "N5 witness: dim(E cap R) >= c", (n, r, b, c, d))
        chk.check(rank_u < n, "N5 witness: witness is NOT saturated", (n, r, b, c, rank_u))
    chk.check(w5 == ana_n5, "N5: one witness per predicted mismatch", (w5, ana_n5))

    # ---------------- mutation self-test (the assertions must bite) --------
    # A checker that cannot fail is worthless: corrupt a valid witness and
    # require that at least one of the verified invariants is violated.
    mutations = 0
    for (n, r, b, c, t, d_t) in records:
        if not t or mutations >= 8:
            continue
        R = rand_subspace(rng, n, r)
        E, F, L = construct_saturated(rng, R, n, r, b)
        # mutation 1: drop a row -> dim E = b-1
        E1 = [list(v) for v in E[:-1]]
        d1, _ = intersection_data(R, E1, n)
        bad1 = (rank(E1) != b) or (rank(R + E1) != n) or (d1 != d_t)
        chk.check(bad1, "mutation 1 (drop a row) is detected", (n, r, b, c))
        # mutation 2: replace a complement row by a vector of R outside F
        if d_t < r:
            E2 = [list(v) for v in E]
            E2[-1] = list(R[d_t])
            d2, _ = intersection_data(R, E2, n)
            bad2 = (rank(E2) != b) or (rank(R + E2) != n) or (d2 != d_t)
            chk.check(bad2, "mutation 2 (hit R) is detected", (n, r, b, c))
            mutations += 1
        mutations += 1

    # --------------------- exhaustive F_p sanity section -------------------
    fp_pairs = 0
    fp_combos = 0
    fp_ok = True
    fp_cases = [(2, 3, 3), (2, 4, 4), (3, 3, 3), (3, 4, 2)]
    for (p, n, bmax) in fp_cases:
        Es = {b: subspaces_mod(p, n, b) for b in range(0, bmax + 1)}
        Rs = {r: subspaces_mod(p, n, r) for r in range(2, n)}
        for r in range(2, n):
            for b in range(0, bmax + 1):
                Es_b = Es[b]
                Rs_r = Rs[r]
                dtab = []
                for Rm in Rs_r:
                    for Em in Es_b:
                        rank_u = rank_mod(Rm + Em, p)
                        d = r + b - rank_u
                        sat = (rank_u == n)
                        fp_pairs += 1
                        dtab.append((d, sat))
                        if sat != (d == b + r - n):
                            fp_ok = False
                            chk.check(False, "F_p: saturation <=> d = b+r-n",
                                      (p, n, r, b, d, rank_u))
                        else:
                            chk.check(True, "F_p: saturation <=> d = b+r-n", (p, n, r, b))
                        if r + b - d != rank_u:
                            fp_ok = False
                            chk.check(False, "F_p: dim(R+E) = r+b-d", (p, n, r, b, d, rank_u))
                        else:
                            chk.check(True, "F_p: dim(R+E) = r+b-d", (p, n, r, b))
                for c in range(0, r + 1):
                    exists = any(sat and d >= c for (d, sat) in dtab)
                    pred = (b >= n - r + c) and (b <= n)
                    fp_combos += 1
                    chk.check(exists == pred, "F_p: criterion (exhaustive)", (p, n, r, b, c, exists, pred))
                    if exists != pred:
                        fp_ok = False

    # ------------------------------- report --------------------------------
    n_combos = len(combos)
    n_true = sum(1 for rec in records if rec[4])
    n_false = n_combos - n_true
    n_inst = len(inst_records)
    n_sat = sum(1 for rec in inst_records if rec[4])
    n_nonsat = n_inst - n_sat

    chk.check(n_true > 0 and n_false > 0, "both polarities of the criterion occur",
              (n_true, n_false))
    chk.check(n_sat > 0 and n_nonsat > 0, "both saturated and non-saturated instances occur",
              (n_sat, n_nonsat))
    chk.check(sympy_disagreed == 0, "sympy never disagrees with Fraction rank", sympy_disagreed)
    chk.check(len(edge_records) > 0, "edge cases exercised", len(edge_records))
    chk.check(mutations > 0, "mutation self-tests exercised", mutations)
    chk.check(fp_combos > 0 and fp_ok, "F_p exhaustive section ran", (fp_combos, fp_pairs))

    print()
    print("=" * 78)
    print("SUMMARY  (exact rational arithmetic; seed = %d)" % SEED)
    print("  sympy                      : %s" % (_SYMPY_VERSION or "not available (skipped)"))
    print("  parameter combos (n,r,b,c) : %d   (true %d / false %d)"
          % (n_combos, n_true, n_false))
    print("  random instances           : %d   (saturated %d / non-saturated %d)"
          % (n_inst, n_sat, n_nonsat))
    print("  explicit saturated witnesses: %d" % constructed)
    print("  b > n edge combos          : %d" % len(edge_records))
    print("  mutation self-tests        : %d" % mutations)
    print("  sympy rank cross-checks    : %d  (disagreements %d)" % (sympy_checked, sympy_disagreed))
    print("  F_p exhaustive             : %d subspace pairs, %d combos, %d cases"
          % (fp_pairs, fp_combos, len(fp_cases)))
    print("  exact checks (assertions)  : %d" % chk.total)
    print("  failed assertions          : %d" % len(chk.failures))
    print()
    print("NEGATIVE CONTROLS   (predicted failure count vs enumerated count)")
    for label, pred, act in neg:
        print("  %-40s predicted %6d   actual %6d   %s"
              % (label, pred, act, "OK" if pred == act else "MISMATCH"))
    print()
    if chk.failures:
        print("FAIL: first %d failed assertions" % min(len(chk.failures), MAX_FAILURES_PRINTED))
        for label, detail in chk.failures[:MAX_FAILURES_PRINTED]:
            print("  %s   %r" % (label, detail))
        print("RESULT: FAIL")
        return 1
    print("RESULT: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
