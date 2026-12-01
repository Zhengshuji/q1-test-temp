"""Exact determinant divisors from truncated Taylor ranks, with Smith as an oracle."""

from itertools import combinations
from math import factorial

from sympy import Matrix, Poly, QQ, Rational, diag, eye, symbols, zeros

from verify_pinned_pipeline import (
    Sections, generic_specialization, plucker_defects, polynomial_pivots, rank_strata,
    reference_minor, smith_factors, t,
)


def truncated_taylor_matrix(coefficients, cutoff):
    rows, cols = coefficients[0].shape
    result = zeros(rows * cutoff, cols * cutoff)
    for j in range(cutoff):
        for order, coefficient in enumerate(coefficients[:cutoff - j]):
            i = j + order
            result[i * rows:(i + 1) * rows, j * cols:(j + 1) * cols] = coefficient
    return result


def determinantal_divisors(matrix):
    """Return monic delta_0 through delta_rho over QQ[t], without factoring."""
    pivots = polynomial_pivots(matrix)
    rho = len(pivots)
    divisors = [Poly(1, t, domain=QQ) for _ in range(rho + 1)]
    if not rho:
        return divisors
    reference = reference_minor(matrix[:, list(pivots)])
    bound = reference.degree()
    if bound == 0:
        return divisors

    coefficients = [matrix]
    strata = [(reference.sqf_part().monic(), 0, ())]
    for cutoff in range(1, bound + 1):
        if cutoff > 1:
            coefficients.append(matrix.diff(t, cutoff - 1) / factorial(cutoff - 1))
        jet = truncated_taylor_matrix(coefficients, cutoff)
        refined = []
        for factor, previous_defect, counts in strata:
            for piece, rank in rank_strata(jet, factor):
                defect = rho * cutoff - rank
                count = defect - previous_defect
                assert 0 <= count <= (counts[-1] if counts else rho)
                refined.append((piece.monic(), defect, counts + (count,)))
        strata = refined

    for factor, _, counts in strata:
        for j in range(1, rho + 1):
            # Only the final "count" invariant factors have valuation >= cutoff.
            valuation = sum(max(0, j + count - rho) for count in counts)
            divisors[j] *= factor ** valuation
    return divisors


if __name__ == "__main__":
    for first, second, weights, expected in (
        (t, 1, (2, 3), (0, 1)),  # diagonal Gram alone has false roots +/-i
        ((t**2 + 1)**2, t*(t**2 + 1)**2 / 3, (6, 7), (4, 2)),
        (t*(t-1), t**2*(t-1), (2, 3), (2, 0)),
    ):
        frame = Matrix([[first, 0], [second, 0], [0, 1]])
        reverse = diag(t**weights[0], t**weights[1], 1) * frame.subs(t, 1/t)
        reverse = reverse.applyfunc(lambda entry: entry.expand())
        def explicit_gcd(matrix):
            g = Poly(0, t, domain=QQ)
            for rows in combinations(range(matrix.rows), matrix.cols):
                g = g.gcd(Poly(matrix[list(rows), :].det(), t, domain=QQ))
            return g
        common, infinity_order = plucker_defects(frame, reverse)
        assert common == explicit_gcd(frame).monic()
        assert (common.degree(), infinity_order) == expected
        assert infinity_order == explicit_gcd(reverse).terms()[-1][0][0]
    print("PASS: finite and infinity Plucker defects vs explicit minors on 3 frames")
    # Two frames of the same generic plane with a nonconstant change determinant.
    lengths = (5, 4, 2)
    e = 1
    base = Matrix([[1, 0], [t, 1], [0, 1]])
    for frame in (base, base * diag(t**2 + 1, 1)):
        sections = Sections(lengths, zeros(0, sum(lengths) + len(lengths)))
        terms, _ = sections.spaces[e]
        vectors = [Matrix([Poly(frame[i, j], t).nth(p) for i, p in terms])
                   for j in range(frame.cols)]
        sections.spaces[e] = (terms, vectors)
        minors = []
        common = Poly(0, t, domain=QQ)
        for rows in combinations(range(len(lengths)), frame.cols):
            minor = Poly(frame[list(rows), :].det(), t, domain=QQ)
            if not minor.is_zero:
                minors.append((sum(lengths[i] for i in rows), minor))
                common = common.gcd(minor)
        primitive_degree = min(weight - minor.exquo(common).degree()
                               for weight, minor in minors)
        weighted = diag(*(t**(max(lengths) - a) for a in lengths)) * frame
        gram_degree = Poly((weighted.T * weighted).det(), t).degree()
        assert gram_degree == 2 * (frame.cols * max(lengths) + common.degree() - 5)
        assert primitive_degree == sections.profile(e)[2] == 5
    single = Sections((1,), zeros(0, 2))
    assert single.profile(0) == (1, 1, 1)
    assert set(single.dimensions()) == {0, 2}
    print("PASS: weighted affine minors vs two-chart saturation, frame change, tight DP rejection")
    # Includes distinct roots later meeting modulo a prime, an extraneous
    # root of the reference minor, unequal multiplicities, and rank deficiency.
    rectangular = diag(t**2, t**3, 0).row_join(zeros(3, 1))
    change = eye(3)
    change[1, 0] = t + 1
    fixtures = (
        (diag(t, t + 2), (1, 1, t * (t + 2))),
        (Matrix([[t - 2, 0, 1], [0, t**2 + 1, 0], [0, 0, 0]]), (1, 1, t**2 + 1)),
        (change * rectangular, (1, t**2, t**5)),
        (Matrix([[t**2, t], [t**3, t**2]]), (1, t)),
        (eye(2), (1, 1, 1)),
        (zeros(2, 3), (1,)),
    )
    for matrix, expected in fixtures:
        divisors = determinantal_divisors(matrix)
        running = Poly(1, t, domain=QQ)
        smith = [running]
        for factor in smith_factors(matrix):
            running = running * factor.monic()
            smith.append(running)
        assert divisors == smith == [Poly(x, t, domain=QQ) for x in expected]

    # Exercise all rank branches over one squarefree factor, including a
    # nonreal pair and a pivot inverse with rational coefficients.
    full = diag(t * (t**2 + 1), (t - 1) * (t**2 + 1), t - 1)
    left, right = eye(3), eye(3)
    left[0, 1], right[1, 2] = Rational(1, 3) * t, Rational(2, 5) * (t + 1)
    modulus = Poly(t * (t - 1) * (t**2 + 1) * (t - 2), t, domain=QQ)
    actual = {}
    for factor, rank in rank_strata(left * full * right, modulus):
        actual[rank] = actual.get(rank, Poly(1, t, domain=QQ)) * factor.monic()
    expected = {1: (t - 1) * (t**2 + 1), 2: t, 3: t - 2}
    assert actual == {rank: Poly(factor, t, domain=QQ) for rank, factor in expected.items()}

    # The last column is dependent on the first two; individual minors also
    # have roots at inconvenient small integers and use rational denominators.
    matrix = Matrix([[t - 2, Rational(1, 3), 0],
                     [t**2 - 4, (t - 2) / 5, t + 1],
                     [0, t - 3, Rational(1, 7)]])
    matrix = matrix.row_join(matrix[:, 0] + matrix[:, 1])
    specialized = generic_specialization(matrix)
    minor_checks = 0
    for order in range(1, min(matrix.shape) + 1):
        for rows in combinations(range(matrix.rows), order):
            for cols in combinations(range(matrix.cols), order):
                exact = Poly(matrix[list(rows), list(cols)].det(), t, domain=QQ)
                numeric = specialized[list(rows), list(cols)].det()
                assert exact.is_zero == (numeric == 0)
                minor_checks += 1
    print("PASS: 6 determinant-divisor computations vs exact Smith, modular rank strata, "
          f"and {minor_checks} minors at one generic specialization")

    # The older witness-shrinkage argument claimed that substituting
    # u_s = z * u_{s-1} preserves nonvanishing.  That is false: a 2x2 minor is
    # nonzero but vanishes on the diagonal.  The repair uses a single-column
    # hyperplane instead (PINNED_HYPERPLANE_RESTRICTION.md).
    us1, us2, us3, us4, z = symbols("us1 us2 us3 us4 z")
    diagonal_minor = us1 * us4 - us3 * us2
    assert diagonal_minor != 0
    assert diagonal_minor.subs({us3: z * us1, us4: z * us2}) == 0

    # Hyperplane factor counting on a single block: deg C <= 2 in x, three
    # non-proportional forms x2 = c*x1 must contain one nonzero restriction.
    x1, x2 = symbols("x1 x2")
    certificate = x2 * (x2 - x1)
    restrictions = [certificate.subs(x2, c * x1) for c in range(3)]
    assert restrictions[0] == 0 and restrictions[1] == 0 and restrictions[2] != 0

    # D = 0: the constant-frequency certificate is still linear in the block,
    # so B = max(1, 2D) = 1 and one of two hyperplanes must survive.
    degree_zero = x2
    restrictions = [degree_zero.subs(x2, c * x1) for c in range(2)]
    assert any(r != 0 for r in restrictions)
    print("PASS: diagonal-substitution counterexample and hyperplane restriction counts")

    # deg(g_rho) = rho*deg(Delta) - rank_Q(M mod Delta), independent of Smith.
    def quotient_rank(matrix, modulus):
        m, n = matrix.shape
        degree = modulus.degree()
        if degree == 0:
            return 0
        mod = Poly(modulus, t, domain=QQ).monic()
        columns = []
        for j in range(n):
            for k in range(degree):
                column = []
                for i in range(m):
                    entry = Poly(matrix[i, j] * t**k, t, domain=QQ).rem(mod)
                    coefficients = entry.all_coeffs()
                    coefficients = [0] * (degree - len(coefficients)) + coefficients
                    column.extend(coefficients)
                columns.append(column)
        return Matrix(m * degree, n * degree,
                      [columns[j][i] for i in range(m * degree) for j in range(n * degree)]).rank()

    max_minor_fixtures = [
        diag(t, t),
        diag(1, t),
        diag(t, t**2),
        Matrix([[t, 0, 1], [0, t, t]]),
        Matrix([[t - 1, t], [t, t + 1]]),
        # Rank one, rectangular, non-monic reference minor.
        Matrix([[t, 2 * t], [t**2, 2 * t**2]]),
        # Rational denominators and a repeated root.
        Matrix([[Rational(1, 2) * t, Rational(1, 3)],
                [Rational(1, 5) * t, Rational(1, 7)]]),
    ]
    identity_checks = 0
    for candidate in max_minor_fixtures:
        pivots = polynomial_pivots(candidate)
        if not pivots:
            continue
        reference = Poly(reference_minor(candidate[:, list(pivots)]), t, domain=QQ).monic()
        degree = reference.degree()
        if degree == 0:
            continue
        rho = len(pivots)
        delta_rho = determinantal_divisors(candidate)[-1]
        lhs = delta_rho.degree()
        rhs = rho * degree - quotient_rank(candidate, reference)
        assert lhs == rhs, (candidate, lhs, rhs)
        identity_checks += 1
    print(f"PASS: max-minor gcd identity on {identity_checks} matrices")
