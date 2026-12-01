#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Exact Kronecker implementation for the numerical example in Paper II.

Install:
    python -m pip install sympy

Run:
    python kronecker_paper_ii_example.py

All computations are exact over Q or Q[t]; no floating-point arithmetic is used.

Pipeline:
  1. Compress [A,C,L0] to N, M=[N,AN], and W0.
  2. Recover right Kronecker minimal indices from polynomial kernel chains.
  3. Recover rational Kronecker block coordinates.
  4. Construct the allowed section spaces V_e, compute (g(e),c(e),D(e)),
     and run the splitting-degree dynamic program.
  5. Recover a minimum-order observer by annihilating the selected section
     and lifting its compressed row-pair space.
  6. Verify (5a) and (5b) on the original matrices. For (5b), the Smith form
     over Q[lambda] proves that the gcd of all maximal minors is a unit;
     hence the pencil has rank 7 at every finite complex lambda.

This is a complete run for this Paper II instance. The general matroid-intersection
selection routine is unnecessary here: the DP selects the single degree e=1,
and V_1 is one-dimensional. The program checks that this section is nonvanishing
on all of P^1.
"""

from __future__ import annotations

from itertools import combinations
import sys

import sympy as sp
from sympy import Matrix, Poly, QQ, zeros
from sympy.matrices.normalforms import smith_normal_form


# ---------------------------------------------------------------------------
# 0. Corrected Paper II Appendix input
# ---------------------------------------------------------------------------

A = Matrix([
    [0,  1,  0,  1,  0,  0,  0,  0],
    [0, -1,  1,  0,  0,  0,  0, -1],
    [1,  0, -1,  1,  0,  0,  1, -1],
    [-1,-1,  0, -2,  0,  0,  0,  0],
    [0,  0,  0,  0, -2,  0,  0,  1],
    [0,  0,  0,  0,  0, -2,  1,  0],
    [0,  0,  0,  0,  0, -1, -2,  1],
    [0,  0,  0,  0,  0,  0,  1, -2],
])

C = Matrix([
    [-2, -2,  2, -2, -1, 0,  1, -3],
    [ 0,  0,  1,  2,  2, 3, -1, -2],
])

L0 = Matrix([
    [-2, -1, -2, -3, -1, 3, 2, 0],
    [ 1, -1, -2,  1,  0, 2, 0, 1],
])

t = sp.symbols("t")
lam = sp.symbols("lam")


# ---------------------------------------------------------------------------
# 1. Exact linear-algebra helpers
# ---------------------------------------------------------------------------

def rank(M: Matrix) -> int:
    return int(M.rank())


def row_basis(M: Matrix) -> Matrix:
    rows = M.rowspace()
    return Matrix.vstack(*rows) if rows else zeros(0, M.cols)


def columns(height: int, vectors) -> Matrix:
    vectors = list(vectors)
    return Matrix.hstack(*vectors) if vectors else zeros(height, 0)


def qpoly(expr) -> Poly:
    return Poly(sp.expand(expr), t, domain=QQ)


# ---------------------------------------------------------------------------
# 2. Observability staircase and right minimal indices
# ---------------------------------------------------------------------------

def observability_staircase(A: Matrix, C: Matrix):
    rows = zeros(0, A.rows)
    block = C
    increments = []

    for _ in range(A.rows):
        extended = rows.col_join(block)
        _, pivots = extended.T.rref()
        growth = len(pivots) - rows.rows
        if growth == 0:
            break
        rows = extended[list(pivots), :]
        increments.append(growth)
        block = block * A

    return rows, tuple(increments)


def right_block_lengths(increments):
    """The original row-pair pencil has no I_0 blocks."""
    lengths = []
    padded = (*increments[1:], 0)

    for j, (current, following) in enumerate(zip(increments, padded), start=1):
        if j >= 3:
            lengths.extend([j - 2] * (current - following))

    return tuple(lengths)


# ---------------------------------------------------------------------------
# 3. Polynomial kernel chains and rational Kronecker coordinates
# ---------------------------------------------------------------------------

def coefficient_system(H: Matrix, G: Matrix, degree: int) -> Matrix:
    """Coefficient equations for (t H-G)(v_0+v_1 t+...+v_d t^d)=0."""
    rows, cols = H.shape
    equations = zeros(rows * (degree + 2), cols * (degree + 1))

    for j in range(degree + 1):
        start = j * cols
        equations[j * rows:(j + 1) * rows, start:start + cols] = -G
        equations[(j + 1) * rows:(j + 2) * rows, start:start + cols] = H

    return equations


def filtered_coefficient_chains(H: Matrix, G: Matrix, max_degree: int):
    """One truncated-kernel computation followed by endpoint-rank filtering."""
    if max_degree < 0 or H.cols == 0:
        return []

    width = H.cols
    _, independent_rows = H.row_join(G).T.rref()
    Hc = H[list(independent_rows), :]
    Gc = G[list(independent_rows), :]

    kernel = coefficient_system(Hc, Gc, max_degree).nullspace()
    by_degree = [[] for _ in range(max_degree + 1)]

    for vector in kernel:
        last = max(i for i, entry in enumerate(vector) if entry) // width
        chain = [
            vector[i * width:(i + 1) * width, :]
            for i in range(last + 1)
        ]
        by_degree[last].append(chain)

    previous_endpoints = zeros(width, 0)
    chains = []

    for candidates in by_degree:
        endpoints = previous_endpoints.row_join(
            columns(width, [chain[-1] for chain in candidates])
        )
        _, pivots = endpoints.rref()

        chains.extend(
            candidates[j - previous_endpoints.cols]
            for j in pivots
            if j >= previous_endpoints.cols
        )
        previous_endpoints = endpoints[:, list(pivots)]

    return chains


# ---------------------------------------------------------------------------
# 4. Exact polynomial rank profiles and splitting-degree DP
# ---------------------------------------------------------------------------

def generic_specialization(M: Matrix) -> Matrix:
    """Integer specialization preserving the zero pattern of every minor."""
    if M.rows == 0 or M.cols == 0:
        return M

    polys = [qpoly(x) for x in M]
    coefficients = [c for p in polys for c in p.all_coeffs()]
    denominator = 1
    for coefficient in coefficients:
        denominator = sp.ilcm(denominator, int(coefficient.q))
    height = max([abs(int(c * denominator)) for c in coefficients] or [1])
    degree = max([p.degree() for p in polys if not p.is_zero] or [0])
    order = min(M.shape)

    bound = (order * (degree + 1) * max(1, height)) ** order
    point = bound + 2
    return Matrix(M.rows, M.cols, [denominator * p.eval(point) for p in polys])


def polynomial_pivots(M: Matrix):
    return generic_specialization(M).rref()[1]


def rank_strata(M: Matrix, squarefree: Poly):
    """Partition roots by rank using gcd splits and polynomial Schur complements."""
    if squarefree.degree() <= 0:
        return []

    entries = [
        [qpoly(M[i, j]).rem(squarefree) for j in range(M.cols)]
        for i in range(M.rows)
    ]
    pending = [(squarefree, entries, 0)]
    result = []

    while pending:
        factor, current, current_rank = pending.pop()
        pivot = next(
            ((i, j) for i, row in enumerate(current)
             for j, entry in enumerate(row) if not entry.is_zero),
            None
        )

        if pivot is None:
            result.append((factor, current_rank))
            continue

        i, j = pivot
        common = factor.gcd(current[i][j])

        if common.degree() > 0:
            pending.append((
                common,
                [[entry.rem(common) for entry in row] for row in current],
                current_rank
            ))
            factor = factor.exquo(common)
            if factor.degree() <= 0:
                continue
            current = [
                [entry.rem(factor) for entry in row]
                for row in current
            ]

        inverse = current[i][j].invert(factor)
        reduced = []

        for row_index, row in enumerate(current):
            if row_index == i:
                continue
            multiplier = (row[j] * inverse).rem(factor)
            reduced.append([
                (entry - multiplier * current[i][column]).rem(factor)
                for column, entry in enumerate(row)
                if column != j
            ])

        pending.append((factor, reduced, current_rank + 1))

    return result


def minimum_rank_on_roots(M: Matrix, squarefree: Poly) -> int:
    strata = rank_strata(M, squarefree)
    return min((r for _, r in strata), default=rank(M))


def minor_degree_bound(M: Matrix) -> int:
    row_degrees = [
        max([qpoly(x).degree() for x in row if x != 0] or [0])
        for row in M.tolist()
    ]
    return sum(sorted(row_degrees, reverse=True)[:M.cols])


def quotient_rank(M: Matrix, modulus: Poly) -> int:
    """Q-rank of the map M over Q[t]/(modulus), in the power basis."""
    modulus = modulus.monic()
    degree = modulus.degree()
    if degree <= 0:
        return 0

    rows, cols = M.shape
    image_columns = []

    for j in range(cols):
        for power in range(degree):
            column = []
            for i in range(rows):
                residue = qpoly(M[i, j] * t**power).rem(modulus)
                column.extend([residue.nth(k) for k in range(degree)])
            image_columns.append(column)

    return Matrix(
        rows * degree,
        cols * degree,
        lambda i, j: image_columns[j][i]
    ).rank()


class Sections:
    """Allowed section spaces V_e and their exact profiles."""

    def __init__(self, lengths, pinned_coordinates: Matrix):
        self.lengths = tuple(lengths)
        self.block_count = len(lengths)
        self.source_dimension = sum(lengths) + self.block_count
        self.degree_sum = sum(lengths)

        self.offsets = []
        offset = 0
        for a in lengths:
            self.offsets.append(offset)
            offset += a + 1

        self.spaces = {}
        for e in range(max(lengths, default=-1) + 1):
            terms = [
                (i, p)
                for i, a in enumerate(lengths)
                for p in range(a - e + 1)
            ]

            equations = zeros(pinned_coordinates.rows * (e + 1), len(terms))
            for row in range(pinned_coordinates.rows):
                for h in range(e + 1):
                    equation_row = row * (e + 1) + h
                    for column, (block, power) in enumerate(terms):
                        equations[equation_row, column] = pinned_coordinates[
                            row, self.offsets[block] + power + h
                        ]

            self.spaces[e] = (terms, equations.nullspace())

    def evaluate(self, e, vectors, reversed_chart=False):
        terms = self.spaces[e][0]
        result = zeros(self.block_count, len(vectors))

        for j, vector in enumerate(vectors):
            for (block, power), coefficient in zip(terms, vector):
                exponent = (
                    self.lengths[block] - e - power
                    if reversed_chart else power
                )
                result[block, j] += coefficient * t**exponent

        return result

    def profile(self, e):
        vectors = self.spaces[e][1]
        finite = self.evaluate(e, vectors)
        reverse = self.evaluate(e, vectors, reversed_chart=True)

        if finite.cols == 0:
            return 0, 0, 0

        smith = smith_normal_form(finite, domain=QQ.poly_ring(t))
        factors = [
            Poly(smith[i, i], t, domain=QQ).monic()
            for i in range(min(finite.shape))
            if smith[i, i] != 0
        ]
        g = len(factors)

        if g == 0:
            return 0, 0, 0

        # Product of nonzero Smith factors = gcd of all maximal minors.
        common = Poly(1, t, domain=QQ)
        for factor in factors:
            common *= factor
        common = common.monic()

        finite_minimum = (
            g if common.degree() == 0
            else minimum_rank_on_roots(finite, common.sqf_part())
        )
        infinity_rank = rank(reverse.subs(t, 0))
        c = min(g, finite_minimum, infinity_rank)

        # Pick g columns independent over Q(t).
        selected = list(polynomial_pivots(finite))[:g]
        frame = finite[:, selected]

        # Pick one nonzero g x g minor of this frame.
        row_indices = list(generic_specialization(frame).T.rref()[1])
        if len(row_indices) != g:
            raise AssertionError("Could not find a generic full-size minor")
        delta = Poly(frame[list(row_indices), :].det(), t, domain=QQ).monic()

        finite_degree = (
            0 if delta.degree() == 0
            else g * delta.degree() - quotient_rank(frame, delta)
        )

        # Count the zeros of the same frame wedge on both charts.
        reverse_frame = reverse[:, selected]
        B = minor_degree_bound(reverse_frame) + 1
        modulus = Poly(t**B, t, domain=QQ)
        infinity_order = g * B - quotient_rank(reverse_frame, modulus)

        D = g * e + finite_degree + infinity_order
        return g, c, D

    def splitting_layers(self):
        profiles = {e: self.profile(e) for e in self.spaces}
        layers = [
            [max(self.spaces, default=0)] + [-1] * self.degree_sum
        ]

        for j in range(1, self.block_count + 1):
            following = [-1] * (self.degree_sum + 1)

            for total, last in enumerate(layers[-1]):
                if last < 0:
                    continue

                for e in range(last + 1):
                    g, c, D = profiles[e]
                    new_sum = total + e

                    if new_sum > self.degree_sum or c < j:
                        continue
                    if g == j and new_sum != D:
                        continue

                    following[new_sum] = max(following[new_sum], e)

            layers.append(following)

        return layers, profiles

    def dimensions(self):
        layers, _ = self.splitting_layers()
        terminals = {self.source_dimension: (0, 0)}

        for j, layer in enumerate(layers[1:], start=1):
            for total, last in enumerate(layer):
                if last >= 0:
                    dim_w = self.source_dimension - total - j
                    terminals[dim_w] = (j, total)

        dimensions = {}
        for dim_w, (j, total) in terminals.items():
            reversed_degrees = []
            while j:
                e = layers[j][total]
                reversed_degrees.append(e)
                total -= e
                j -= 1
            dimensions[dim_w] = tuple(reversed(reversed_degrees))

        return dict(sorted(dimensions.items()))

    def source_annihilator(self, degrees):
        """
        Construct W=H^0(K)^perp in standard source coordinates.
        For this example V_1 is one-dimensional, so the chosen section is unique
        up to a nonzero rational scalar.
        """
        chosen = []
        for e in degrees:
            basis = self.spaces[e][1]
            if len(basis) != 1:
                raise NotImplementedError(
                    "This example-specific constructor expects dim(V_e)=1 "
                    "for each selected degree."
                )
            chosen.append(basis[0])

        equations_rows = []
        for e, vector in zip(degrees, chosen):
            for shift in range(e + 1):
                row = zeros(1, self.source_dimension)
                for (block, power), coefficient in zip(self.spaces[e][0], vector):
                    row[0, self.offsets[block] + power + shift] = coefficient
                equations_rows.append(row)

        equations = Matrix.vstack(*equations_rows)
        return Matrix.hstack(*equations.nullspace()).T


# ---------------------------------------------------------------------------
# 5. Lift compressed row-pair data to original observer rows
# ---------------------------------------------------------------------------

def lift(realization: Matrix, pinned: Matrix, row_pairs: Matrix, q: int) -> Matrix:
    current = pinned
    images = current * realization

    for i in range(row_pairs.rows):
        image = row_pairs[i, :]
        if images.col_join(image).rank() > images.rank():
            solution, parameters = realization.T.gauss_jordan_solve(image.T)
            substitutions = {parameter: 0 for parameter in parameters}
            current = current.col_join(solution.subs(substitutions).T)
            images = images.col_join(image)

    for kernel_vector in realization.T.nullspace():
        if current.rows == q:
            break
        enlarged = current.col_join(kernel_vector.T)
        if enlarged.rank() > current.rows:
            current = enlarged

    if current.rows != q or current.rank() != q:
        raise AssertionError("Could not lift the compressed space to q independent rows")

    return current


# ---------------------------------------------------------------------------
# 6. Exact verification of (5a) and (5b)
# ---------------------------------------------------------------------------

def verify_observer(A: Matrix, C: Matrix, L: Matrix):
    CA = C * A
    LA = L * A

    base = L.col_join(CA).col_join(C)
    extended = LA.col_join(L).col_join(CA).col_join(C)
    rank_base = rank(base)
    rank_extended = rank(extended)

    if rank_base != rank_extended:
        raise AssertionError("(5a) failed")

    pencil = (lam * L - LA).col_join(CA).col_join(C)
    if pencil.rows != pencil.cols:
        raise AssertionError("Expected a square pencil in this example")

    smith = smith_normal_form(pencil, domain=QQ.poly_ring(lam))
    diagonal = [
        Poly(smith[i, i], lam, domain=QQ)
        for i in range(min(pencil.shape))
    ]
    nonzero = [factor for factor in diagonal if not factor.is_zero]

    if len(nonzero) != rank_base:
        raise AssertionError("Unexpected generic pencil rank")

    # Unit invariant factors mean the gcd of all rank_base-minors is a unit.
    # Thus no finite complex lambda can make all maximal minors vanish.
    if any(factor.degree() != 0 for factor in nonzero):
        raise AssertionError("The maximal-minor gcd is nonconstant; (5b) not certified")

    if any(not factor.is_zero for factor in diagonal[rank_base:]):
        raise AssertionError("Unexpected nonzero Smith factors beyond the rank")

    return rank_base, rank_extended, [sp.factor(f.as_expr()) for f in diagonal]


# ---------------------------------------------------------------------------
# 7. End-to-end run
# --------------------------------------------------------------------------------------

def main() -> int:
    # The frame X vanishes at infinity although the full pair (X, Y) spans there.
    assert Sections((1,), zeros(0, 2)).profile(0) == (1, 1, 1)
    n = A.rows
    p = C.rows
    r0 = L0.rows
    CA = C * A

    print("=== Paper II Appendix example: exact Kronecker pipeline ===")
    print(f"n={n}, p={p}, r0={r0}")
    print()

    # Standing assumption: prescribed rows independent modulo output rows.
    rank_CL0 = rank(C.col_join(L0))
    assert rank_CL0 == p + r0
    print(f"rank([C;L0]) = {rank_CL0}")

    # A. Compression.
    kernel_basis = (C.col_join(CA)).nullspace()
    N = columns(n, kernel_basis)
    k = N.cols
    realization = N.row_join(A * N)
    d0 = rank(realization)
    W0 = L0 * realization
    s0 = rank(W0)
    kappa = n - d0

    U0 = L0 * N
    V0 = L0 * A * N
    rank_U0 = rank(U0)
    rank_UV = rank(U0.col_join(V0))

    print("\n--- A. Compression ---")
    print(f"dim ker[C;CA] = k = {k}")
    print(f"rank M, M=[N AN] = d0 = {d0}")
    print(f"dim W0 = rank(L0 M) = s0 = {s0}")
    print(f"kappa = dim ker(l -> lM) = {kappa}")
    print(f"rank U0 = {rank_U0}")
    print(f"rank [U0;V0] = {rank_UV}")

    # B. Paper II spectral lower bound.
    lower_increment = max(0, rank_UV - s0 + 1)
    spectral_lower_bound = r0 + lower_increment
    print("\n--- B. Paper II spectral lower bound ---")
    print(
        f"q_min >= {r0} + max(0, {rank_UV}-{s0}+1)"
        f" = {spectral_lower_bound}"
    )

    # C. Right Kronecker blocks.
    observable, increments = observability_staircase(A, C)
    lengths = right_block_lengths(increments)

    print("\n--- C. Right Kronecker blocks ---")
    print(f"observability rank increments = {increments}")
    print(f"right minimal indices = {lengths}")
    assert lengths == (2, 2)

    # D. Recover rational standard block coordinates.
    environment = row_basis(observable * realization)
    H = environment[:, :k].T
    G = environment[:, k:].T

    chains = filtered_coefficient_chains(H, G, max(lengths))
    recovered_lengths = tuple(sorted(len(chain) - 1 for chain in chains))
    assert recovered_lengths == tuple(sorted(lengths))

    transform = columns(
        environment.rows,
        [vector for chain in chains for vector in chain]
    )
    standard = transform.T * environment
    assert standard.rows == environment.rows
    assert standard.rank() == environment.rows

    coordinates = zeros(W0.rows, standard.rows)
    for i in range(W0.rows):
        solution, parameters = standard.T.gauss_jordan_solve(W0[i, :].T)
        if parameters:
            solution = solution.subs({parameter: 0 for parameter in parameters})
        coordinates[i, :] = solution.T

    print("\n--- D. Rational Kronecker coordinates ---")
    print(f"environment dimension = {environment.rows}")
    print(f"standard transform rank = {transform.rank()}")
    print(f"rank of W0 in standard coordinates = {coordinates.rank()}")

    # E. Allowed sections and splitting-degree dynamic program.
    sections = Sections(lengths, coordinates)
    _, profiles = sections.splitting_layers()
    assert profiles[0] == (2, 2, sum(lengths))  # Full-rank saturation is E.

    print("\n--- E. Allowed-section profiles ---")
    for e in sorted(profiles):
        g, c, D = profiles[e]
        print(
            f"e={e}: dim(V_e)={len(sections.spaces[e][1])}, "
            f"g(e)={g}, c(e)={c}, D(e)={D}"
        )

    dimensions = sections.dimensions()
    print("\n--- F. Splitting-degree DP ---")
    for dim_w, degrees in dimensions.items():
        print(f"dim(W)={dim_w}, splitting type={degrees}")

    # Convert each feasible compressed dimension into its row-order interval.
    feasible_orders = {}
    for dim_w, degrees in dimensions.items():
        lower = r0 + dim_w - s0
        upper = min(n, dim_w + kappa)
        for q in range(lower, upper + 1):
            feasible_orders.setdefault(q, degrees)

    orders = tuple(sorted(feasible_orders))
    if not orders:
        print("No feasible observer order.")
        return 1

    q_min = orders[0]
    degrees = feasible_orders[q_min]
    t_min = q_min - r0

    print(f"\nfeasible observer orders = {orders}")
    print(f"DP minimum order q_min = {q_min}")
    print(f"minimum quotient dimension t_min = {t_min}")
    print(f"selected splitting type = {degrees}")

    if q_min != spectral_lower_bound:
        raise AssertionError("The DP minimum and Paper II lower bound do not match")

    # G. Construct the minimum-dimensional compressed space.
    W_standard = sections.source_annihilator(degrees)
    target_pairs = W_standard * standard

    if target_pairs.col_join(W0).rank() != target_pairs.rows:
        raise AssertionError("The constructed W does not contain W0 correctly")

    # H. Lift to original observer rows.
    L = lift(realization, L0, target_pairs, q_min)
    R = L[r0:, :]

    print("\n--- G. Recovered rational observer ---")
    print("R =")
    sp.pprint(R)
    print(f"rank(L) = {rank(L)}")

    # I. Verify both original conditions for every finite complex lambda.
    rank_base, rank_extended, smith_diagonal = verify_observer(A, C, L)

    print("\n--- H. Exact verification on original matrices ---")
    print(f"rank([L;CA;C]) = {rank_base}")
    print(f"rank([LA;L;CA;C]) = {rank_extended}")
    print(f"Smith diagonal over Q[lambda] = {smith_diagonal}")
    print("The seven nonzero Smith factors are units.")
    print("Therefore the augmented pencil has rank 7 for every finite complex lambda.")

    print("\n--- Conclusion ---")
    print(f"Paper II lower bound: q_min >= {spectral_lower_bound}")
    print(f"Kronecker/DP construction: q_min <= {L.rows}")
    print(f"Thus q_min = {L.rows}.")

    assert L.rows == q_min == spectral_lower_bound == 4
    assert L[:r0, :] == L0
    assert L.rank() == q_min
    return 0


if __name__ == "__main__":
    sys.exit(main())
