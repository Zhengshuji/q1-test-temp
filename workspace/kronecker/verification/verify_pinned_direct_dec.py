"""Direct exact DEC reference for tiny inputs, independent of Kronecker theory."""

from itertools import combinations
from random import Random

from sympy import Dummy, Matrix, Poly, QQ, expand, eye, groebner, symbols, zeros

from verify_pinned_pipeline import solve, solve_row_slots


def normalized_extensions(pinned, q):
    """Charts on q-dimensional row spaces, preserving each pinned row."""
    n = pinned.cols
    free_rows = q - pinned.rows
    variables = symbols(f"x:{free_rows * (n - q)}")
    identity = eye(q)
    for pivot in combinations(range(n), q):
        pinned_pivot = pinned[:, list(pivot)]
        if pinned_pivot.rank() != pinned.rows:
            continue
        _, pivots = pinned_pivot.col_join(identity).T.rref()
        extra = [i - pinned.rows for i in pivots if i >= pinned.rows]
        other = [i for i in range(n) if i not in pivot]
        free = zeros(free_rows, n)
        for i, basis_row in enumerate(extra):
            free[i, pivot[basis_row]] = 1
            for j, column in enumerate(other):
                free[i, column] = variables[i * len(other) + j]
        yield pinned.col_join(free), variables


def nonzero_minors(matrix, size):
    for rows in combinations(range(matrix.rows), size):
        for cols in combinations(range(matrix.cols), size):
            determinant = expand(matrix[list(rows), list(cols)].det())
            if determinant:
                yield determinant


def spectral_certificates(pencil, rank, frequency):
    coefficients = []
    for determinant in nonzero_minors(pencil, rank):
        polynomial = Poly(determinant, frequency)
        for shift in range(rank):
            coefficients.append(Matrix([polynomial.nth(i - shift) if i >= shift else 0
                                        for i in range(2 * rank)]))
    if len(coefficients) >= 2 * rank:
        yield from nonzero_minors(Matrix.hstack(*coefficients), 2 * rank)


def chart_feasible(h, g, variables):
    if all(entry == 0 for entry in h.col_join(g)):
        return True
    witness = Dummy("w")
    frequency = Dummy("frequency")
    # Rank zero requires that both compressed matrices vanish.
    zero_equations = list(h.col_join(g))
    if list(groebner(zero_equations, *variables, witness, domain=QQ)) != [1]:
        return True
    # A nonsingular square reduced pencil of positive size has a finite root.
    for rank in range(1, min(h.rows - 1, h.cols) + 1):
        constraints = tuple(dict.fromkeys(nonzero_minors(h.col_join(g), rank + 1)))
        if list(groebner(constraints, *variables, witness, domain=QQ)) == [1]:
            continue
        for cols in combinations(range(h.cols), rank):
            pencil = (frequency * h - g)[:, list(cols)]
            for certificate in spectral_certificates(pencil, rank, frequency):
                if list(groebner([*constraints, witness * certificate - 1],
                                 *variables, witness, domain=QQ)) != [1]:
                    return True
    return False


def direct_dec(a, c, pinned, q):
    """Decide complex feasibility at exact row rank q in the original model."""
    if q < pinned.rows or q > a.rows or pinned.rank() != pinned.rows:
        return False
    kernel = c.col_join(c * a).nullspace()
    n = Matrix.hstack(zeros(a.rows, 0), *kernel)
    return any(chart_feasible(l * n, l * a * n, variables)
               for l, variables in normalized_extensions(pinned, q))


def direct_slot_dec(a, c, pinned, q):
    """Use unrestricted symbolic row slots, including dependent pinned rows."""
    variables = symbols(f"x:{(q - pinned.rows) * a.rows}")
    observer = pinned.col_join(Matrix(q - pinned.rows, a.rows, variables))
    n = Matrix.hstack(zeros(a.rows, 0), *c.col_join(c * a).nullspace())
    return chart_feasible(observer * n, observer * a * n, variables)


def verify_original_witness(a, c, pinned, q, observer, *, independent=True):
    """Check (5a) and (5b) on the uncompressed, augmented matrices."""
    assert observer.shape == (q, a.rows)
    assert observer[:pinned.rows, :] == pinned
    if independent:
        assert observer.rank() == q
    output = (c * a).col_join(c)
    expected = observer.col_join(output).rank()
    observer_a = observer * a
    assert observer_a.col_join(observer).col_join(output).rank() == expected
    frequency = Dummy("frequency")
    pencil = (frequency * observer - observer_a).col_join(output)
    divisor = Poly(0, frequency, domain=QQ)
    for determinant in nonzero_minors(pencil, expected):
        divisor = divisor.gcd(Poly(determinant, frequency, domain=QQ))
        if divisor.degree() == 0:
            # (5a) also gives the upper rank bound at every frequency.
            return
    raise AssertionError("The augmented pencil loses rank at some complex frequency")


if __name__ == "__main__":
    shift = Matrix([[0, 0, 0, 0], [1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0]])
    cases = [
        (shift, eye(4)[[3], :], zeros(0, 4)),
        (shift, eye(4)[[3], :], eye(4)[[0], :]),
        (shift, eye(4)[[3], :], eye(4)[[0, 3], :]),
        (eye(3), zeros(0, 3), eye(3)[[0], :]),
        (eye(3), eye(3), eye(3)[[0], :]),
        (shift[:3, :3], eye(3)[[2], :], Matrix([[1, 2, 0]])),
        (shift, eye(4)[[3], :], eye(4)[[3], :]),
    ]
    rng = Random(4711)
    for n in [2, 3, 4]:
        for _ in range(4):
            a = Matrix(n, n, lambda i, j: rng.randrange(-1, 2))
            c = Matrix(1, n, lambda i, j: rng.randrange(-1, 2))
            pinned = eye(n)[[rng.randrange(n)], :]
            cases.append((a, c, pinned))
    results = []
    checked_witnesses = 0
    for a, c, pinned in cases:
        kronecker, _ = solve(a, c, pinned)
        direct = tuple(q for q in range(pinned.rows, a.rows + 1)
                       if direct_dec(a, c, pinned, q))
        assert direct == kronecker, (a, c, pinned, direct, kronecker)
        for q in direct:
            _, observer = solve(a, c, pinned, q)
            verify_original_witness(a, c, pinned, q, observer)
            checked_witnesses += 1
        results.append(direct)
    assert results[:7] == [(0, 1, 3, 4), (3, 4), (4,), (), (1, 2, 3), (2, 3), (1, 4)]
    count = sum(a.rows - pinned.rows + 1 for a, _, pinned in cases)
    a = Matrix.diag(shift, Matrix([[0, 0], [1, 0]]))
    c = eye(6)[[3, 5], :]
    pinned = eye(6)[[4], :]
    combined = c.col_join(pinned)
    direct = tuple(q for q in range(1, 5) if direct_dec(a, c, combined, q + c.rows))
    kronecker, _ = solve(a, c, pinned, independent_of_output=True)
    assert direct == kronecker == (1, 4)
    for q in direct:
        _, observer = solve(a, c, pinned, q, independent_of_output=True)
        assert c.col_join(observer).rank() == q + c.rank()
        verify_original_witness(a, c, pinned, q, observer)
        checked_witnesses += 1

    c = eye(4)[[3], :]
    pinned = eye(4)[[0, 0], :]
    direct = tuple(q for q in range(2, 5) if direct_slot_dec(shift, c, pinned, q))
    assert direct == solve_row_slots(shift, c, pinned)[0] == (4,)
    _, observer = solve_row_slots(shift, c, pinned, 4)
    verify_original_witness(shift, c, pinned, 4, observer, independent=False)
    checked_witnesses += 1
    print(f"PASS: direct Gröbner and Kronecker agree on {count} exact orders "
          f"in {len(cases)} inputs, 4 output-independent orders, and 3 row-slot orders")
    print(f"PASS: {checked_witnesses} witnesses checked on the original augmented matrices")
