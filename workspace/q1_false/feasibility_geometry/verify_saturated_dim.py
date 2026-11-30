#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
verify_saturated_dim.py -- exact dimension bookkeeping for the "saturated layer"
parametrization of
    workspace/q1_false/feasibility_geometry/attempts/845_outer_parametrization.md
(section "饱和层的完整结构": dim K = d+(n-r), bundle rank (n-r)(r-d),
dim Hom(H,N/K) = h(r-d), boxed total b(r-d) + dim C).

Model (all over Q; integers / Fractions only, no floats)
--------------------------------------------------------
    N = Q^n,  R = R_T <= N,  dim R = r,  L = complement of R, dim L = n - r.
    K <= N,   K cap R = F,   dim F = d,  K = F (+) graph(theta),
              theta : L -> R/F  (an arbitrary matrix once bases are chosen).
    H  = h-dimensional subspace of N/R, realised concretely by h vectors of N
         that are independent modulo R;   psi : H -> N/K.
    b = k + h,   k = dim K = n - r + d,   h = b - n + r - d.
    Toy ambient V = N (+) H, section sigma(h) = h in the H-summand, and
    E = K (+) { sigma(h) + psi(h) } inside V, so that E cap N = K and
    E/K ~= H (the 845 decomposition with H = pi_inf(E)).

All dimensions on the left-hand side of every comparison are recomputed from
the explicit integer matrices (rank of the constructed vectors), not copied
from the formula, so a broken construction makes an assertion fail:
  k_c = rank(K),  h_c = dim(H mod R),  b_c = rank(E),
  dimL_c = rank([R|L]) - rank(R),  dimRF_c = rank([F|R]) - rank(F),
  dimNK_c = n - rank(K).

Assertions checked exactly (Fraction RREF; sympy cross-check of headline ranks)
-------------------------------------------------------------------------------
  A1  dim R = r, dim F = d, F <= R, dim L = n-r, R + L = N
  A2  dim K = d + (n-r),  dim(K cap R) = d (so K cap R = F),  K + R = N
  A3  dim(R/F) = r-d,  dim Hom(L,R/F) = (n-r)(r-d)  [explicit matrix basis]
  A4  dim(N/K) = n-k = r-d,  dim Hom(H,N/K) = h(r-d)  [explicit matrix basis]
  A5  dim K + dim H = dim E,  dim H = b-k = b-n+r-d  (all three computed)
  A6  d(r-d) + (n-r)(r-d) = k(r-d)  (Grassmann tangent + fibre = dim K_d)
  A7  (r-d)(d+n-r+h) = b(r-d) = k(r-d) + h(r-d);  plus external dim C
  A8  dim E = b,  E cap N = K,  E/K ~= H,  E + N = V,  psi free
      (psi' != psi gives E' != E of the same dimension)
  A9  d lies in 845's allowed range [max(c, b+r-m), min(r, b-n+r)], m=n+h, c=0

Negative controls (each must "bite": the wrong value must differ, the
corresponding assertion must fail; bite counts are asserted against their
predicted discrimination sets, not merely printed)
------------------------------------------------------------------
  N1  h = b - n + r            (drops "- d")                 bites iff d > 0
  N2  h = b - d                (drops "n - r")               always (n > r)
  N3  h = b - k + 1            (off by one)                  always
  N4  (r-d) written as n - k with the WRONG k = dim F = d    always (n > r)
  N5  total with k = dim F: (r-d)(d+h) vs b(r-d)             iff n > r and r > d
  N6  dim Hom(H,N/K) written as h*k instead of h*(n-k)       iff h > 0, k != r-d
  N7  total dropping the H fibre: (r-d)(d+n-r) vs b(r-d)     iff h > 0, r > d
  N8  construction-level: corrupt L (a vector landing inside R) -> "dim L"
      assertion fails; corrupt F (a vector outside R) -> "F <= R" fails.

IMPORTANT (reported, not hidden): the literal substitution "(r-d) -> (n-k)"
with the CORRECT k = n-r+d is an identity, because n-k = n-(n-r+d) = r-d.
It therefore CANNOT be a discriminating negative control; the script verifies
the identity explicitly (assertion "note: n-k = r-d is an identity") and uses
N4, with the wrong k = dim F, as the control that actually bites.

Status: [精确验证] for every concrete instance (explicit integer matrices,
exact ranks); [初步验证 m/M] for the (n,r,d,h) grid as a family.  This can
falsify the bookkeeping; it is not a proof of it.
"""

from __future__ import annotations

import random
import sys
from fractions import Fraction

try:  # sympy is optional: the script is pure-Python without it
    from sympy import Matrix as _SymMatrix
    from sympy import __version__ as _SYMPY_VERSION
except Exception:  # pragma: no cover
    _SymMatrix = None
    _SYMPY_VERSION = None

SEED = 20261201
ENTRY_LO, ENTRY_HI = -3, 3
INSTANCES_PER_COMBO = 3


# ---------------------------------------------------------------------------
# exact linear algebra over Q (Fraction RREF, no floats anywhere)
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
    """Dimension of the span of the given vectors (rows of the matrix)."""
    if not rows:
        return 0
    return len(rref(rows)[1])


def unit(n, i):
    return [1 if j == i else 0 for j in range(n)]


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


def rand_subspace_of(rng, basis, k):
    """k independent integer combinations of `basis` (a list of vectors)."""
    if k == 0:
        return []
    m = len(basis)
    width = len(basis[0])
    for _ in range(500):
        C = rand_mat(rng, k, m)
        if rank(C) != k:
            continue
        out = []
        for i in range(k):
            v = [Fraction(0)] * width
            for j in range(m):
                c = C[i][j]
                if c:
                    v = [a + c * Fraction(x) for a, x in zip(v, basis[j])]
            out.append(v)
        return out
    raise RuntimeError("rand_subspace_of: failed to sample an independent set")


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


def quotient_reps(base, ambient):
    """Vectors of `ambient` extending the independent set `base` to a basis of
    span(ambient); they represent a basis of span(ambient)/span(base)."""
    cur = [list(v) for v in base]
    reps = []
    for v in ambient:
        if rank(cur + [v]) > len(cur):
            cur.append(list(v))
            reps.append(list(v))
    return reps


def matrix_units(p, q):
    """Explicit basis of the matrix space Q^{p x q} (flattened, row-major)."""
    out = []
    for i in range(p):
        for j in range(q):
            v = [0] * (p * q)
            v[i * q + j] = 1
            out.append(v)
    return out


# ---------------------------------------------------------------------------
# check bookkeeping
# ---------------------------------------------------------------------------
class Checker:
    def __init__(self):
        self.total = 0
        self.failed = []
        self.cross = 0

    def eq(self, label, got, want, tag=""):
        self.total += 1
        if got != want:
            self.failed.append((label, got, want, tag))
            print("  FAIL [%s] got %r, want %r   %s" % (label, got, want, tag))
            return False
        return True

    def true(self, label, cond, tag=""):
        self.total += 1
        if not cond:
            self.failed.append((label, False, True, tag))
            print("  FAIL [%s]   %s" % (label, tag))
            return False
        return True


# ---------------------------------------------------------------------------
# instance construction
# ---------------------------------------------------------------------------
def build_E(K, Psi, w, n, h, q):
    """E = K (+) {e_j + psi_j} inside V = N (+) Q^h (vectors of length n+h)."""
    E = [list(v) + [0] * h for v in K]
    for j in range(h):
        psi = [Fraction(0)] * n
        for t in range(q):
            c = Psi[j][t]
            if c:
                psi = [a + c * Fraction(x) for a, x in zip(psi, w[t])]
        E.append(psi + [1 if t == j else 0 for t in range(h)])
    return E


def build_instance(rng, n, r, d, h, c0):
    if h > n - r:
        raise ValueError("H <= N/R requires h <= n-r")

    R = rand_subspace(rng, n, r)
    F = rand_subspace_of(rng, R, d)
    L = rand_complement(rng, R, n)
    qR = quotient_reps(F, R)
    if len(qR) != r - d:
        raise RuntimeError("bad R/F representatives")

    # theta : L -> R/F, encoded by an (n-r) x (r-d) integer matrix
    Theta = rand_mat(rng, n - r, r - d)
    K = [list(v) for v in F]
    for i in range(n - r):
        g = [Fraction(x) for x in L[i]]
        for j in range(r - d):
            c = Theta[i][j] if (r - d) else 0
            if c:
                g = [a + c * Fraction(x) for a, x in zip(g, qR[j])]
        K.append(g)

    w = quotient_reps(K, [unit(n, i) for i in range(n)])

    # H realised inside N/R: h vectors of N independent modulo R
    H = []
    while len(H) < h:
        v = [rng.randint(ENTRY_LO, ENTRY_HI) for _ in range(n)]
        if rank([list(x) for x in R] + H + [v]) == r + len(H) + 1:
            H.append(v)

    # psi : H -> N/K, encoded by an h x (r-d) integer matrix
    Psi = rand_mat(rng, h, r - d)
    Psi2 = [row[:] for row in Psi]
    if h > 0 and r - d > 0:
        j0 = rng.randrange(h)
        t0 = rng.randrange(r - d)
        Psi2[j0][t0] += 1  # guaranteed nonzero difference psi' - psi

    Kv = [list(v) + [0] * h for v in K]
    Nv = [unit(n, i) + [0] * h for i in range(n)]
    E = build_E(K, Psi, w, n, h, r - d)
    E2 = build_E(K, Psi2, w, n, h, r - d)

    # dimensions recomputed from the matrices (never copied from the formula)
    k_c = rank(K)
    h_c = rank([list(x) for x in R] + H) - rank(R)
    b_c = rank(E)

    return {
        "n": n, "r": r, "d": d, "h": h,
        "k": k_c, "h_c": h_c, "b": b_c, "c0": c0,
        "R": R, "F": F, "L": L, "K": K, "qR": qR, "w": w, "H": H,
        "Theta": Theta, "Psi": Psi, "Psi2": Psi2,
        "Kv": Kv, "Nv": Nv, "E": E, "E2": E2,
    }


# ---------------------------------------------------------------------------
# the assertions of the 845 saturated-layer dimension count
# ---------------------------------------------------------------------------
def check_instance(chk, inst, idx):
    n, r, d, h = inst["n"], inst["r"], inst["d"], inst["h"]
    k, h_c, b = inst["k"], inst["h_c"], inst["b"]
    R, F, L, K, w = inst["R"], inst["F"], inst["L"], inst["K"], inst["w"]
    E, E2, Nv, Kv = inst["E"], inst["E2"], inst["Nv"], inst["Kv"]
    q = r - d
    tag = "case %03d: n=%d r=%d d=%d h=%d" % (idx, n, r, d, h)
    fail_before = len(chk.failed)

    # A1 -- the data really are the declared spaces
    chk.eq("A1 dim R = r", rank(R), r, tag)
    chk.eq("A1 dim F = d", rank(F), d, tag)
    chk.eq("A1 F <= R", rank(R + F), r, tag)
    chk.eq("A1 dim L = n-r", rank(L), n - r, tag)
    chk.eq("A1 R + L = N", rank(R + L), n, tag)

    # A2 -- dim K and K cap R = F, plus saturation
    chk.eq("A2 dim K = d + (n-r)", k, d + (n - r), tag)
    chk.eq("A2 F <= K", rank(K + F), k, tag)
    chk.eq("A2 dim(K cap R) = d", k + r - rank(K + R), d, tag)
    chk.eq("A2 K + R = N", rank(K + R), n, tag)

    # A3 -- Hom(L, R/F): dimensions recomputed from R, F, L
    dimL_c = rank(R + L) - rank(R)
    dimRF_c = rank(R + F) - rank(F)
    chk.eq("A3 dim L = n-r (recomputed)", dimL_c, n - r, tag)
    chk.eq("A3 dim R/F = r-d (recomputed)", dimRF_c, q, tag)
    chk.eq("A3 dim Hom(L,R/F) = (n-r)(r-d)", dimL_c * dimRF_c, (n - r) * (r - d), tag)
    units_L = matrix_units(n - r, q)
    chk.eq("A3 explicit basis of Hom(L,R/F) has (n-r)(r-d) elements",
           len(units_L), (n - r) * (r - d), tag)
    chk.eq("A3 ... and is linearly independent", rank(units_L), len(units_L), tag)

    # A4 -- H <= N/R and Hom(H, N/K)
    chk.eq("A4 dim H = h (H <= N/R)", h_c, h, tag)
    dimNK_c = n - k
    chk.eq("A4 dim N/K = n-k (recomputed)", dimNK_c, r - d, tag)
    chk.eq("A4 dim Hom(H,N/K) = h(r-d)", h_c * dimNK_c, h * (r - d), tag)
    units_H = matrix_units(h, dimNK_c)
    chk.eq("A4 explicit basis of Hom(H,N/K) has h(r-d) elements",
           len(units_H), h * (r - d), tag)
    chk.eq("A4 ... and is linearly independent", rank(units_H), len(units_H), tag)

    # A5 -- the two linear relations, all three dimensions computed from matrices
    chk.eq("A5 dim K + dim H = dim E", k + h_c, b, tag)
    chk.eq("A5 dim H = b - k", h_c, b - k, tag)
    chk.eq("A5 dim H = b - n + r - d", h_c, b - n + r - d, tag)
    chk.eq("A5 dim K = k  (rank(K), not the formula)", k, rank(K), tag)

    # A6 -- dim K_d = k(r-d) split into Grassmann tangent + fibre
    chk.eq("A6 Gr tangent dim = d(r-d)", len(matrix_units(d, q)), d * (r - d), tag)
    chk.eq("A6 d(r-d) + (n-r)(r-d) = k(r-d)",
           d * (r - d) + (n - r) * (r - d), k * (r - d), tag)

    # A7 -- the boxed total (with the external dim C)
    total_a = (r - d) * (d + (n - r) + h)
    total_b = b * (r - d)
    total_c = k * (r - d) + h_c * (r - d)
    c0 = inst["c0"]
    chk.eq("A7 (r-d)(d+n-r+h) = b(r-d)", total_a, total_b, tag)
    chk.eq("A7 = k(r-d) + h(r-d)", total_b, total_c, tag)
    chk.eq("A7 total + dim C", total_a + c0, total_b + c0, tag)

    # A8 -- the toy E: dim, E cap N = K, E/K ~ H, saturation of E + N = V
    Vdim = n + h
    chk.eq("A8 dim E = b", rank(E), b, tag)
    chk.eq("A8 E + N = V", rank(E + Nv), Vdim, tag)
    chk.eq("A8 dim(E cap N) = k", rank(E) + n - rank(E + Nv), k, tag)
    chk.eq("A8 dim E/K = h", rank(E) - rank(Kv), h_c, tag)
    chk.eq("A8 K <= E", rank(E + Kv), rank(E), tag)
    chk.eq("A8 dim E(psi') = b", rank(E2), b, tag)
    if h > 0 and q > 0:
        chk.true("A8 psi' != psi gives E(psi') != E", rank(E + E2) > rank(E), tag)

    # A9 -- 845's allowed range for d (toy ambient m = n+h, c = 0)
    m = n + h
    lo = max(0, b + r - m)
    hi = min(r, b - n + r)
    chk.true("A9 d >= max(c, b+r-m)", d >= lo, tag)
    chk.true("A9 d <= min(r, b-n+r)", d <= hi, tag)

    # identity, explicitly: with the CORRECT k, n - k == r - d
    chk.eq("note: n - k = r - d is an identity (not a discriminator)", n - k, r - d, tag)

    # optional second engine on the headline ranks
    if _SymMatrix is not None:
        for nm, rows in (("R", R), ("F", F), ("L", L), ("K", K),
                         ("K+R", K + R), ("E", E), ("E+N", E + Nv)):
            if rows and rows[0]:
                chk.cross += 1
                chk.eq("sympy cross-check rank(%s)" % nm,
                       rank(rows), int(_SymMatrix(rows).rank()), tag)

    status = "PASS" if len(chk.failed) == fail_before else "FAIL"
    print("[%03d] n=%d r=%d d=%d h=%d b=%d | dimK=%d dim(R/F)=%d "
          "Hom(L,R/F)=%d Hom(H,N/K)=%d | dimE=%d total=%d | %s"
          % (idx, n, r, d, h, b, k, q, (n - r) * q, h * q,
             rank(E), total_a, status))


# ---------------------------------------------------------------------------
# negative controls
# ---------------------------------------------------------------------------
NC_NAMES = [
    "N1 h=b-n+r (drops -d)",
    "N2 h=b-d (drops n-r)",
    "N3 h=b-k+1 (off by one)",
    "N4 (r-d) as n-k with k=dim F=d",
    "N5 total with k=dim F: (r-d)(d+h)",
    "N6 dim Hom(H,N/K) as h*k",
    "N7 total dropping H fibre: (r-d)(d+n-r)",
]


def control_rows(inst):
    n, r, d, h = inst["n"], inst["r"], inst["d"], inst["h"]
    k, h_c, b = inst["k"], inst["h_c"], inst["b"]
    q = r - d
    return [
        (NC_NAMES[0], b - n + r, h_c, d > 0),
        (NC_NAMES[1], b - d, h_c, n > r),
        (NC_NAMES[2], b - k + 1, h_c, True),
        (NC_NAMES[3], n - d, q, n > r),
        (NC_NAMES[4], q * (d + h), b * q, (n > r) and (r > d)),
        (NC_NAMES[5], h_c * k, h_c * q, (h_c > 0) and (k != q)),
        (NC_NAMES[6], q * (d + n - r), b * q, (h_c > 0) and (r > d)),
    ]


def corrupt_controls(chk, inst, rng, idx):
    """Construction-level controls: a corrupted L / F must make A1 fail."""
    n, r, d, h = inst["n"], inst["r"], inst["d"], inst["h"]
    R, F, L = inst["R"], inst["F"], inst["L"]
    tag = "corrupt case %03d: n=%d r=%d d=%d h=%d" % (idx, n, r, d, h)

    # L' : replace the first complement vector by R[0], which lies inside R
    bad_L = [list(R[0])] + [list(v) for v in L[1:]]
    dim_L_bad = rank(R + bad_L) - rank(R)
    chk.true("N8 corrupted L: dim L != n-r (checker bites)",
             dim_L_bad != n - r, tag)

    # F' : add one vector outside span(R) -> "F <= R" must fail
    v_out = None
    for _ in range(200):
        cand = [rng.randint(ENTRY_LO, ENTRY_HI) for _ in range(n)]
        if rank(R + [cand]) == r + 1:
            v_out = cand
            break
    if v_out is not None:
        bad_F = [list(v) for v in F] + [v_out]
        chk.true("N8 corrupted F: F <= R fails (checker bites)",
                 rank(R + bad_F) != r, tag)


# ---------------------------------------------------------------------------
# main
# ---------------------------------------------------------------------------
def main():
    rng = random.Random(SEED)
    chk = Checker()

    combos = [(n, r, d, h)
              for n in range(3, 6)
              for r in range(2, n)
              for d in range(0, r + 1)
              for h in range(0, n - r + 1)]

    print("=" * 78)
    print("verify_saturated_dim.py -- exact dimension bookkeeping, 845 saturated layer")
    print("seed = %d; python = %s; sympy = %s"
          % (SEED, sys.version.split()[0],
             _SYMPY_VERSION if _SYMPY_VERSION else "not available"))
    print("combos: %d (n in 3..5, 2<=r<n, 0<=d<=r, 0<=h<=n-r), "
          "instances/combo = %d" % (len(combos), INSTANCES_PER_COMBO))
    print("=" * 78)

    nc_bites = {name: 0 for name in NC_NAMES}
    nc_expect = {name: 0 for name in NC_NAMES}
    nonvacuity = {"d>0": 0, "d<r": 0, "h>0": 0, "r-d>0": 0}

    n_inst = 0
    for (n, r, d, h) in combos:
        for _ in range(INSTANCES_PER_COMBO):
            n_inst += 1
            c0 = (0, 1, 3)[n_inst % 3]  # external dim C, bookkeeping only
            inst = build_instance(rng, n, r, d, h, c0)
            check_instance(chk, inst, n_inst)
            corrupt_controls(chk, inst, rng, n_inst)

            for name, wrong, correct, pred in control_rows(inst):
                bite = wrong != correct
                chk.eq("negative control consistency: " + name, bite, pred,
                       "case %03d: n=%d r=%d d=%d h=%d got %r vs %r"
                       % (n_inst, n, r, d, h, wrong, correct))
                if bite:
                    nc_bites[name] += 1
                if pred:
                    nc_expect[name] += 1

            if d > 0:
                nonvacuity["d>0"] += 1
            if d < r:
                nonvacuity["d<r"] += 1
            if h > 0:
                nonvacuity["h>0"] += 1
            if r - d > 0:
                nonvacuity["r-d>0"] += 1

    print("-" * 78)
    print("negative controls (a control must bite on exactly its predicted cases):")
    for name in NC_NAMES:
        print("  %-42s bites %3d/%3d  (predicted %3d)"
              % (name, nc_bites[name], n_inst, nc_expect[name]))
    print("non-vacuity: d>0 in %d, d<r in %d, h>0 in %d, r-d>0 in %d of %d instances"
          % (nonvacuity["d>0"], nonvacuity["d<r"], nonvacuity["h>0"],
             nonvacuity["r-d>0"], n_inst))

    for name in NC_NAMES:
        if nc_bites[name] == 0:
            chk.true("negative control %s bites at least once" % name, False)

    print("-" * 78)
    print("combos: %d, instances: %d" % (len(combos), n_inst))
    print("checks run: %d, failed: %d (sympy cross-checks: %d)"
          % (chk.total, len(chk.failed), chk.cross))
    if chk.failed:
        print("FAIL")
        for lab, got, want, tag in chk.failed[:20]:
            print("  [%s] got %r want %r  %s" % (lab, got, want, tag))
        return 1
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
