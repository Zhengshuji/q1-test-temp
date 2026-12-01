"""Exact regression cases for the pinned-extension DEC proof."""

from sympy import Matrix, eye, gcd, ones, symbols, zeros


def coefficient_system(first, second, degree):
    rows, cols = first.shape
    equations = zeros(rows * (degree + 2), cols * (degree + 1))
    for index in range(degree + 1):
        start = index * cols
        equations[index * rows:(index + 1) * rows, start:start + cols] = -second
        equations[(index + 1) * rows:(index + 2) * rows, start:start + cols] = first
    return equations


def coefficient_chains(first, second, max_degree=None):
    """Reference extraction, solving the truncated kernel separately at each degree."""
    rows, cols = first.shape
    previous = []
    chains = []
    last = rows if max_degree is None else max_degree
    for degree in range(last + 1):
        current = coefficient_system(first, second, degree).nullspace()
        span = Matrix.hstack(
            zeros(cols * (degree + 1), 0),
            *(vector.col_join(zeros(cols, 1)) for vector in previous),
            *(zeros(cols, 1).col_join(vector) for vector in previous),
        )
        if current:
            _, pivots = span.row_join(Matrix.hstack(*current)).rref()
            for pivot in pivots:
                if pivot >= span.cols:
                    vector = current[pivot - span.cols]
                    chains.append([vector[i * cols:(i + 1) * cols, :] for i in range(degree + 1)])
        previous = current
    return chains


def filtered_coefficient_chains(first, second, max_degree):
    """Extract all chains from one degree-ordered kernel and small endpoint ranks."""
    if max_degree < 0 or first.cols == 0:
        return []
    width = first.cols
    # Use the same row operations on both coefficient matrices.
    _, independent_rows = first.row_join(second).T.rref()
    first = first[list(independent_rows), :]
    second = second[list(independent_rows), :]
    kernel = coefficient_system(first, second, max_degree).nullspace()
    by_degree = [[] for _ in range(max_degree + 1)]
    # This nullspace basis is the RREF free-coordinate basis in column order.
    for vector in kernel:
        last = max(i for i, entry in enumerate(vector) if entry) // width
        chain = [vector[i * width:(i + 1) * width, :] for i in range(last + 1)]
        by_degree[last].append(chain)

    previous_endpoints = zeros(width, 0)
    chains = []
    for candidates in by_degree:
        endpoints = previous_endpoints.row_join(
            Matrix.hstack(zeros(width, 0), *(chain[-1] for chain in candidates)))
        _, pivots = endpoints.rref()
        chains.extend(candidates[j - previous_endpoints.cols]
                      for j in pivots if j >= previous_endpoints.cols)
        previous_endpoints = endpoints[:, list(pivots)]
    return chains


def verify_mixed_blocks():
    from sympy import diag

    first = diag(zeros(0, 1), Matrix([[1, 0]]), Matrix([[1, 0, 0], [0, 1, 0]]),
                 Matrix([[1, 0, 0], [0, 1, 0]]), Matrix([[1]]), Matrix([[0]]),
                 Matrix([[1], [0]]))
    second = diag(zeros(0, 1), Matrix([[0, 1]]), Matrix([[0, 1, 0], [0, 0, 1]]),
                  Matrix([[0, 1, 0], [0, 0, 1]]), Matrix([[2]]), Matrix([[1]]),
                  Matrix([[0], [1]]))
    # Rationally mix the source and target coordinates of all summands.
    source_change = eye(first.cols) + ones(first.cols)
    target_change = eye(first.rows) + ones(first.rows)
    h = target_change * first * source_change
    g = target_change * second * source_change
    chains = coefficient_chains(h, g)
    assert [len(chain) - 1 for chain in chains] == [0, 1, 2, 2]
    source = Matrix.hstack(*(vector for chain in chains for vector in chain))
    target = Matrix.hstack(*(h * vector for chain in chains for vector in chain[:-1]))
    assert source.rank() == 9 and target.rank() == 5
    assert (source_change * source)[9:, :] == zeros(first.cols - 9, 9)
    for chain in chains:
        assert g * chain[0] == h * chain[-1] == zeros(first.rows, 1)
        assert all(g * right == h * left for left, right in zip(chain, chain[1:]))

    filtered = filtered_coefficient_chains(h, g, 2)
    assert [len(chain) - 1 for chain in filtered] == [0, 1, 2, 2]
    filtered_source = Matrix.hstack(*(v for chain in filtered for v in chain))
    assert filtered_source.rank() == filtered_source.row_join(source).rank() == 9
    for chain in filtered:
        assert g * chain[0] == h * chain[-1] == zeros(first.rows, 1)
        assert all(g * right == h * left for left, right in zip(chain, chain[1:]))

    specializations = [i * h - g for i in range(2 * h.rows + 1)]
    ranks = [pencil.rank() for pencil in specializations]
    normal_rank = max(ranks)
    assert ranks[2] < normal_rank  # The finite regular block has eigenvalue 2.
    sampled = zeros(h.cols, 0)
    dimensions = []
    for pencil, rank in zip(specializations, ranks):
        if rank == normal_rank:
            sampled = sampled.row_join(Matrix.hstack(*pencil.nullspace()))
            dimensions.append(sampled.rank())
            if len(dimensions) == normal_rank + 1:
                break
    assert len(dimensions) == normal_rank + 1
    assert dimensions == [sum(min(s, a + 1) for a in (0, 1, 2, 2))
                          for s in range(1, normal_rank + 2)]
    assert sampled.rank() == sampled.row_join(source).rank() == source.rank()


def verify_pinned_lift():
    """A proper diagonal copy of I_2 in I_2 + I_2, lifted with one kernel row."""
    from sympy import diag

    shift = Matrix([[0, 0, 0, 0], [1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0]])
    a = diag(shift, shift)
    c = eye(8)[[3, 7], :]
    n = Matrix.hstack(*c.col_join(c * a).nullspace())
    realization = n.row_join(a * n)
    assert realization.rank() == 6
    basis = eye(8)
    pinned = basis[0, :] + basis[4, :]

    # Use the annihilator of the constant relation between the two blocks.
    diagonal = eye(3).row_join(eye(3))
    environment = realization[[0, 1, 2, 4, 5, 6], :]
    w = diagonal * environment
    assert w.rank() == 3 and pinned * realization == w[0, :]
    # The first row remains pinned. Lift the remaining pair basis and add a kernel row.
    lifted = pinned
    for index in (1, 2):
        solution, parameters = realization.T.gauss_jordan_solve(w[index, :].T)
        lifted = lifted.col_join(solution.subs({p: 0 for p in parameters}).T)
    lifted = lifted.col_join(realization.T.nullspace()[0].T)
    assert lifted.rank() == 4 and lifted[0, :] == pinned
    assert lifted * realization == w.col_join(zeros(1, realization.cols))
    h, g = lifted * n, lifted * a * n
    assert h.rank() == g.col_join(h).rank() == 2
    t = symbols("t")
    assert (t * h - g)[[1, 2], [0, 1]].det() == 1


def verify_tight_prefix():
    # Every point has a nonzero evaluation, but no one section works globally.
    x, y = symbols("x y")
    first, second = Matrix([x, 0]), Matrix([y, 0])
    assert gcd(first[0], second[0]) == 1
    assert first.row_join(second).rank() == 1
    alpha, beta = symbols("alpha beta")
    assert (alpha * first + beta * second).subs({x: -beta, y: alpha}) == zeros(2, 1)


def verify_fixed_order_gap():
    # The original observer input realizes exactly one I_2 relation.
    a = Matrix([[0, 0, 0, 0], [1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0]])
    c = Matrix([[0, 0, 0, 1]])
    n = Matrix.hstack(*c.col_join(c * a).nullspace())
    m = n.row_join(a * n)
    assert m.rank() == 3
    feasible_dimensions = (0, 3)  # Single-block lemma.
    kappa = a.rows - m.rank()
    assert [q for q in range(5) if any(q - kappa <= w <= q for w in feasible_dimensions)] == [0, 1, 3, 4]
    for indices in ([3], [0, 1, 2], [0, 1, 2, 3]):
        l = eye(4)[indices, :]
        h, g = l * n, l * a * n
        assert g.col_join(h).rank() == h.rank()
        if h.rank() == 2:
            t = symbols("t")
            pencil = t * h - g
            assert pencil[[1, 2], :].det() == 1


if __name__ == "__main__":
    verify_mixed_blocks()
    verify_tight_prefix()
    verify_fixed_order_gap()
    verify_pinned_lift()
    print("PASS: mixed kernel chains and sampled kernels, tight prefix obstruction, "
          "fixed-order gap, pinned lift")
