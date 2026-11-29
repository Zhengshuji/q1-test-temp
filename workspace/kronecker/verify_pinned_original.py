"""Exact regression cases for the pinned-extension DEC proof."""

from sympy import Matrix, eye, gcd, ones, symbols, zeros


def coefficient_chains(first, second):
    """Extract the rational kernel-chain representatives described in the proof."""
    rows, cols = first.shape
    previous = []
    chains = []
    for degree in range(rows + 1):
        equations = zeros(rows * (degree + 2), cols * (degree + 1))
        for index in range(degree + 1):
            start = index * cols
            equations[index * rows:(index + 1) * rows, start:start + cols] = -second
            equations[(index + 1) * rows:(index + 2) * rows, start:start + cols] = first
        current = equations.nullspace()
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
    print("PASS: mixed kernel chains, tight prefix obstruction, fixed-order gap")
