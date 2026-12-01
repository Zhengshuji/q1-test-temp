"""Exact Kronecker pipeline, with an exhaustive Smith-based reference oracle."""

from collections import deque
from itertools import combinations, combinations_with_replacement, product
from math import factorial, lcm
from random import Random

from sympy import Matrix, Poly, QQ, diag, eye, ones, symbols, zeros
from sympy.matrices.normalforms import smith_normal_form

from verify_pinned_original import coefficient_chains, filtered_coefficient_chains


t = symbols("t")
polynomial_ring = QQ.poly_ring(t)


def columns(rows, vectors):
    return Matrix.hstack(zeros(rows, 0), *vectors)


def smith_factors(matrix):
    smith = smith_normal_form(matrix, domain=polynomial_ring)
    return [Poly(smith[i, i], t, domain=QQ)
            for i in range(min(matrix.shape)) if smith[i, i] != 0]


def rank_profile(finite, infinity):
    factors = smith_factors(finite)
    # The first nonconstant invariant factor has a root shared by all later ones.
    min_finite_rank = next((i for i, f in enumerate(factors) if f.degree()),
                           len(factors))
    return len(factors), min(min_finite_rank, infinity.rank())


def rank_strata(matrix, squarefree):
    """Partition the roots by rank using Schur complements modulo their factors."""
    entries = [[Poly(matrix[i, j], t, domain=QQ).rem(squarefree)
                for j in range(matrix.cols)] for i in range(matrix.rows)]
    pending = [(squarefree, entries, 0)]
    while pending:
        factor, entries, rank = pending.pop()
        pivot = next(((i, j) for i, row in enumerate(entries)
                      for j, entry in enumerate(row) if not entry.is_zero), None)
        if pivot is None:
            yield factor, rank
            continue
        i, j = pivot
        common = factor.gcd(entries[i][j])
        if common.degree():
            pending.append((common, [[entry.rem(common) for entry in row] for row in entries],
                            rank))
            factor = factor.exquo(common)
            entries = [[entry.rem(factor) for entry in row] for row in entries]

        inverse = entries[i][j].invert(factor)
        remaining = []
        for row_index, row in enumerate(entries):
            if row_index != i:
                multiplier = (row[j] * inverse).rem(factor)
                remaining.append([(entry - multiplier * entries[i][col_index]).rem(factor)
                                  for col_index, entry in enumerate(row) if col_index != j])
        pending.append((factor, remaining, rank + 1))


def rank_at_roots(matrix, squarefree):
    return min(rank for _, rank in rank_strata(matrix, squarefree))


def generic_specialization(matrix):
    """Return an integer specialization preserving the zero pattern of all minors."""
    if not matrix.rows or not matrix.cols:
        return matrix
    polynomials = [Poly(entry, t, domain=QQ) for entry in matrix]
    coefficients = [coefficient for poly in polynomials for coefficient in poly.all_coeffs()]
    denominator = lcm(*(int(coefficient.q) for coefficient in coefficients))
    height = max(abs(int(coefficient * denominator)) for coefficient in coefficients)
    degree = max((poly.degree() for poly in polynomials if not poly.is_zero), default=0)
    order = min(matrix.shape)
    bound = (order * (degree + 1) * max(1, height)) ** order
    frequency = bound + 2
    values = [denominator * poly.eval(frequency) for poly in polynomials]
    return Matrix(matrix.rows, matrix.cols, values)


def polynomial_pivots(matrix):
    return generic_specialization(matrix).rref()[1]


def independent_representatives(labels, independent):
    """Intersect the column and label matroids by shortest augmenting paths."""
    selected = set()
    ground = range(len(labels))
    while True:
        outside = [i for i in ground if i not in selected]
        parent = {i: None for i in outside if independent(selected | {i})}
        queue = deque(parent)
        owner = {labels[i]: i for i in selected}
        while queue:
            index = queue.popleft()
            if index in selected:
                adjacent = [j for j in outside if j not in parent
                            and independent((selected - {index}) | {j})]
            else:
                conflict = owner.get(labels[index])
                if conflict is None:
                    while index is not None:
                        selected.symmetric_difference_update({index})
                        index = parent[index]
                    break
                adjacent = [conflict] if conflict not in parent else []
            for neighbor in adjacent:
                parent[neighbor] = index
                queue.append(neighbor)
        else:
            return tuple(sorted(selected))
        if len(selected) == len(set(labels)):
            return tuple(sorted(selected))


def reference_minor(frame):
    """Return a nonzero full-column minor of an independent polynomial frame."""
    rows = polynomial_pivots(frame.T)
    assert len(rows) == frame.cols
    return interpolated_determinant(frame[list(rows), :])


def tight_labels_from_representatives(matrix, labels, chosen):
    """Labels that cannot reach a direction outside the representative span."""
    if not chosen:
        return set()
    representatives = matrix[:, list(chosen)]
    candidates = representatives.row_join(eye(matrix.rows))
    _, pivots = candidates.rref()
    coordinates = candidates[:, list(pivots)].inv() * matrix
    owners = [labels[i] for i in chosen]
    predecessors = {owner: set() for owner in owners}
    escaping = set()
    for col, label in enumerate(labels):
        if any(coordinates[row, col] for row in range(len(owners), matrix.rows)):
            escaping.add(label)
        for row, owner in enumerate(owners):
            if coordinates[row, col]:
                predecessors[owner].add(label)
    pending = list(escaping)
    while pending:
        for label in predecessors[pending.pop()] - escaping:
            escaping.add(label)
            pending.append(label)
    return set(owners) - escaping


class SplitRoots(Exception):
    def __init__(self, factors):
        self.factors = factors


def representatives_at_roots(matrix, labels, count, squarefree):
    """Check independent representatives on every root, using only gcd splits."""
    pending = [squarefree] if squarefree.degree() else []
    while pending:
        factor = pending.pop()
        cache = {}

        def independent(indices):
            key = tuple(sorted(indices))
            if not key:
                return True
            if key not in cache:
                good = Poly(1, t, domain=QQ)
                for piece, rank in rank_strata(matrix[:, list(key)], factor):
                    if rank == len(key):
                        good *= piece
                if 0 < good.degree() < factor.degree():
                    raise SplitRoots((good, factor.exquo(good)))
                cache[key] = good.degree() == factor.degree()
            return cache[key]

        try:
            if len(independent_representatives(labels, independent)) != count:
                return False
        except SplitRoots as split:
            pending.extend(split.factors)
    return True


def full_column_rank_everywhere(finite, infinity):
    if infinity.rank() != finite.cols:
        return False
    minor = reference_minor(finite)
    return not minor.degree() or rank_at_roots(finite, minor.sqf_part()) == finite.cols


def multiplication_defect(matrix, modulus):
    """Compute the codimension in the domain of multiplication modulo modulus."""
    d = modulus.degree()
    if d == 0:
        return 0
    vectors = []
    for col in range(matrix.cols):
        residues = [Poly(matrix[row, col], t, domain=QQ).rem(modulus)
                    for row in range(matrix.rows)]
        for _ in range(d):
            vectors.append(Matrix([residue.nth(j) for residue in residues for j in range(d)]))
            residues = [(residue * Poly(t, t, domain=QQ)).rem(modulus) for residue in residues]
    return d * matrix.cols - columns(d * matrix.rows, vectors).rank()


def interpolate_integer_nodes(values):
    """Newton interpolation at 0,...,D, over the rationals."""
    result = Poly(0, t, domain=QQ)
    basis = Poly(1, t, domain=QQ)
    differences = list(values)
    for j in range(len(values)):
        result += basis * (differences[0] / factorial(j))
        differences = [b - a for a, b in zip(differences, differences[1:])]
        basis *= Poly(t - j, t, domain=QQ)
    return result


def minor_degree_bound(frame):
    row_degrees = [max((Poly(entry, t).degree() for entry in row if entry != 0),
                       default=0) for row in frame.tolist()]
    return sum(sorted(row_degrees, reverse=True)[:frame.cols])


def interpolated_determinant(matrix):
    """Compute a univariate determinant from exact rational evaluations."""
    bound = minor_degree_bound(matrix)
    return interpolate_integer_nodes([matrix.subs(t, j).det() for j in range(bound + 1)])


def quotient_rank(matrix, modulus):
    """Q-rank of the map given by `matrix` modulo the monic polynomial `modulus`."""
    modulus = Poly(modulus, t, domain=QQ).monic()
    degree = modulus.degree()
    rows, cols = matrix.shape
    if degree == 0:
        return 0
    columns_list = []
    for j in range(cols):
        for k in range(degree):
            column = []
            for i in range(rows):
                entry = Poly(matrix[i, j] * t**k, t, domain=QQ).rem(modulus)
                coefficients = entry.all_coeffs()
                coefficients = [0] * (degree - len(coefficients)) + coefficients
                column.extend(coefficients)
            columns_list.append(column)
    return Matrix(rows * degree, cols * degree,
                  [columns_list[j][i] for i in range(rows * degree)
                   for j in range(cols * degree)]).rank()


def plucker_defects(frame, reverse):
    """Finite monic common divisor and infinity order of a full column frame."""
    bound = minor_degree_bound(frame)
    values = [frame.subs(t, j) for j in range(bound + 1)]
    common = Poly(0, t, domain=QQ)
    for left in values:
        cross = interpolate_integer_nodes([(left.T * right).det() for right in values])
        common = common.gcd(cross)
        if common.degree() == 0:
            break
    assert not common.is_zero
    diagonal = []
    for j in range(2 * minor_degree_bound(reverse) + 1):
        value = reverse.subs(t, j)
        diagonal.append((value.T * value).det())
        if j == 0 and diagonal[0] != 0:
            return common.monic(), 0
    terms = interpolate_integer_nodes(diagonal).terms()
    order = terms[-1][0][0]
    assert order % 2 == 0
    return common.monic(), order // 2


class Sections:
    def __init__(self, lengths, pinned):
        self.lengths = lengths
        self.size = len(lengths)
        self.source_dim = sum(lengths) + self.size
        self.degree_sum = sum(lengths)
        self.offsets = []
        offset = 0
        for a in lengths:
            self.offsets.append(offset)
            offset += a + 1
        self.spaces = {}
        for e in range(max(lengths, default=-1) + 1):
            terms = [(i, p) for i, a in enumerate(lengths)
                     for p in range(a - e + 1)]
            equations = Matrix(pinned.rows * (e + 1), len(terms),
                               lambda j, h: pinned[j // (e + 1),
                                   self.offsets[terms[h][0]] + terms[h][1] + j % (e + 1)])
            self.spaces[e] = (terms, equations.nullspace())

    def evaluate(self, e, vectors, reversed_chart=False):
        terms = self.spaces[e][0]
        result = zeros(self.size, len(vectors))
        for j, vector in enumerate(vectors):
            for (i, p), coefficient in zip(terms, vector):
                exponent = self.lengths[i] - e - p if reversed_chart else p
                result[i, j] += coefficient * t ** exponent
        return result

    def profile(self, e, determinant_degrees=None):
        """Compute the full profile, or reuse only the degrees needed by the DP."""
        vectors = self.spaces[e][1]
        finite = self.evaluate(e, vectors)
        other = self.evaluate(e, vectors, True)
        selected = list(polynomial_pivots(finite))
        g = len(selected)
        if g == 0:
            return 0, 0, 0
        frame = finite[:, selected]
        reversed_frame = other[:, selected]
        delta = reference_minor(frame).monic()
        c = min(g, other.subs(t, 0).rank())
        if c and delta.degree():
            c = min(c, rank_at_roots(finite, delta.sqf_part()))
        if determinant_degrees is not None:
            if c < g:
                return g, c, None
            if g in determinant_degrees:
                return g, c, determinant_degrees[g]

        # Finite part: deg(g_g) = g*deg(Delta) - rank_Q(frame mod Delta).
        if delta.degree() == 0:
            finite_degree = 0
        else:
            finite_degree = g * delta.degree() - quotient_rank(frame, delta)

        # Infinity: local truncation v_infinity = g*B - rank_Q(reverse mod t^B).
        truncation = Poly(t ** (minor_degree_bound(reversed_frame) + 1), t, domain=QQ)
        infinity_order = g * truncation.degree() - quotient_rank(reversed_frame, truncation)
        degree = g * e + finite_degree + infinity_order
        if determinant_degrees is None:
            common, gram_order = plucker_defects(frame, reversed_frame)
            assert (finite_degree, infinity_order) == (common.degree(), gram_order)
        else:
            determinant_degrees[g] = degree
        return g, c, degree

    def splitting_layers(self):
        """Store the greatest attainable last degree for each layer and sum."""
        determinant_degrees = {}
        profiles = {}
        for e in reversed(self.spaces):
            profiles[e] = self.profile(e, determinant_degrees)
        layers = [[max(self.spaces, default=0)] + [-1] * self.degree_sum]
        for j in range(1, self.size + 1):
            following = [-1] * (self.degree_sum + 1)
            for total, last in enumerate(layers[-1]):
                for e in range(last + 1):
                    g, c, degree = profiles[e]
                    s = total + e
                    if s <= self.degree_sum and c >= j:
                        if g > j or s == degree:
                            following[s] = max(following[s], e)
            layers.append(following)
        return layers

    def dimensions(self):
        """Return one splitting type for each attainable source dimension."""
        layers = self.splitting_layers()
        terminals = {self.source_dim: (0, 0)}
        for j, layer in enumerate(layers[1:], start=1):
            for s, last in enumerate(layer):
                if last >= 0:
                    terminals[self.source_dim - s - j] = (j, s)

        dimensions = {}
        for w, (j, s) in terminals.items():
            reversed_degrees = []
            while j:
                e = layers[j][s]
                reversed_degrees.append(e)
                j -= 1
                s -= e
            dimensions[w] = tuple(reversed(reversed_degrees))
        return dimensions

    def fixed_type_feasible(self, degrees, spaces):
        return self.fixed_type_tight_columns(degrees, spaces) is not None

    def fixed_type_tight_columns(self, degrees, spaces):
        """Return basis representatives for tight labels, or None if infeasible."""
        count = len(degrees)
        if count == 0:
            return []
        finite = Matrix.hstack(*(self.evaluate(e, v) for e, v in zip(degrees, spaces)))
        infinity = Matrix.hstack(*(self.evaluate(e, v, True).subs(t, 0)
                                   for e, v in zip(degrees, spaces)))
        tags = [(label, index) for label, space in enumerate(spaces)
                for index in range(len(space))]
        labels = [label for label, _ in tags]
        generic = generic_specialization(finite)

        def generic_representatives(matrix, groups):
            cache = {}

            def independent(indices):
                key = tuple(sorted(indices))
                if key not in cache:
                    cache[key] = len(key) == matrix[:, list(key)].rank()
                return cache[key]

            return independent_representatives(groups, independent)

        chosen = generic_representatives(generic, labels)
        if len(chosen) != count:
            return None
        at_infinity = independent_representatives(
            labels, lambda indices: infinity[:, sorted(indices)].rank() == len(indices))
        if len(at_infinity) != count:
            return None
        reference = reference_minor(finite[:, list(chosen)])
        if not representatives_at_roots(finite, labels, count, reference.sqf_part()):
            return None
        tight_labels = tight_labels_from_representatives(generic, labels, chosen)
        tight = [i for i in chosen if labels[i] in tight_labels]
        if tight and not full_column_rank_everywhere(finite[:, tight], infinity[:, tight]):
            return None
        return [tags[i] for i in tight]

    def reference_fixed_type_feasible(self, degrees, spaces):
        """Check the general fixed-type criterion by enumerating label subsets."""
        indices = range(len(degrees))
        finite = [self.evaluate(e, v) for e, v in zip(degrees, spaces)]
        reversed_ = [self.evaluate(e, v, True) for e, v in zip(degrees, spaces)]
        infinity = [matrix.subs(t, 0) for matrix in reversed_]
        tight = set()
        for count in range(1, len(degrees) + 1):
            for labels in combinations(indices, count):
                g, c = rank_profile(Matrix.hstack(*(finite[i] for i in labels)),
                                    Matrix.hstack(*(infinity[i] for i in labels)))
                if c < count:
                    return False
                if g == count:
                    tight.update(labels)
        if not tight:
            return True
        labels = sorted(tight)
        for choice in product(*(range(len(spaces[i])) for i in labels)):
            f = Matrix.hstack(*(finite[i][:, j] for i, j in zip(labels, choice)))
            if len(smith_factors(f)) == len(labels):
                inf = Matrix.hstack(*(infinity[i][:, j] for i, j in zip(labels, choice)))
                return rank_profile(f, inf)[1] == len(labels)
        raise AssertionError("Tight labels passed the pointwise criterion without representatives")

    def reference_generic_gcd(self, degrees, spaces):
        """Tiny exact oracle using the entire symbolic family, without Hall tests."""
        if not degrees:
            return True
        if len(degrees) > self.size or any(not space for space in spaces):
            return False
        parameters = symbols(f"u:{sum(map(len, spaces))}")
        finite_columns, infinity_columns = [], []
        offset = 0
        for degree, space in zip(degrees, spaces):
            end = offset + len(space)
            vector = Matrix.hstack(*space) * Matrix(parameters[offset:end])
            finite_columns.append(self.evaluate(degree, [vector]))
            infinity_columns.append(self.evaluate(degree, [vector], True).subs(t, 0))
            offset = end
        finite = Matrix.hstack(*finite_columns)
        infinity = Matrix.hstack(*infinity_columns)
        row_sets = list(combinations(range(self.size), len(degrees)))
        if not any(infinity[list(rows), :].det().expand() != 0 for rows in row_sets):
            return False
        domain = QQ.frac_field(*parameters)
        common = Poly(0, t, domain=domain)
        for rows in row_sets:
            minor = Poly(finite[list(rows), :].det(), t, domain=domain)
            common = common.gcd(minor)
            if common.degree() == 0:
                return True
        return False

    def choose_columns(self, degrees):
        """Perform the bounded line restrictions of the paper construction."""
        spaces = [list(self.spaces[e][1]) for e in degrees]
        tight = self.fixed_type_tight_columns(degrees, spaces)
        if tight is None:
            raise AssertionError("A splitting type sent to witness construction is infeasible")
        for label, index in tight:
            spaces[label] = [spaces[label][index]]
        largest = sorted(self.lengths, reverse=True)[:len(degrees)]
        minor_degree = sum(largest) - sum(degrees)
        bound = max(1, 2 * minor_degree)
        for i, space in enumerate(spaces):
            while len(space) > 1:
                for c in range(bound + 1):
                    trial = space[:-2] + [space[-2] + c * space[-1]]
                    spaces[i] = trial
                    if self.fixed_type_feasible(degrees, spaces):
                        space = trial
                        break
                else:
                    raise AssertionError("A feasible type lost all bounded restrictions")
        chosen = [space[0] for space in spaces]
        if chosen:
            finite = Matrix.hstack(*(self.evaluate(e, [v]) for e, v in zip(degrees, chosen)))
            inf = Matrix.hstack(*(self.evaluate(e, [v], True).subs(t, 0)
                                  for e, v in zip(degrees, chosen)))
            assert full_column_rank_everywhere(finite, inf)
        return chosen

    def source_annihilator(self, degrees, chosen):
        sections = []
        for e, v in zip(degrees, chosen):
            for shift in range(e + 1):
                section = zeros(1, self.source_dim)
                for (i, p), coefficient in zip(self.spaces[e][0], v):
                    section[0, self.offsets[i] + p + shift] = coefficient
                sections.append(section)
        equations = Matrix.vstack(zeros(0, self.source_dim), *sections)
        return columns(self.source_dim, equations.nullspace()).T

    def witness(self, degrees):
        return self.source_annihilator(degrees, self.choose_columns(degrees))


def lift(realization, pinned, row_pairs, q):
    current = pinned
    images = current * realization
    for i in range(row_pairs.rows):
        image = row_pairs[i, :]
        if images.col_join(image).rank() > images.rank():
            row, parameters = realization.T.gauss_jordan_solve(image.T)
            current = current.col_join(row.subs(dict.fromkeys(parameters, 0)).T)
            images = images.col_join(image)
    for row in realization.T.nullspace():
        if current.rows == q:
            break
        enlarged = current.col_join(row.T)
        if enlarged.rank() > current.rows:
            current = enlarged
    assert current.rows == q and current.rank() == q
    return current


def observability_staircase(a, c):
    """Return the observable row basis and its positive rank increments."""
    rows = zeros(0, a.rows)
    block = c
    increments = []
    for _ in range(a.rows):
        extended = rows.col_join(block)
        _, pivots = extended.T.rref()
        growth = len(pivots) - rows.rows
        if growth == 0:
            break
        increments.append(growth)
        rows = extended[list(pivots), :]
        block = block * a
    return rows, tuple(increments)


def right_block_lengths(increments):
    """Right minimal indices of the original row-pair pencil."""
    return tuple(j - 2 for j, (current, following) in
                 enumerate(zip(increments, (*increments[1:], 0)), start=1)
                 if j >= 3 for _ in range(current - following))


def solve(a, c, pinned, q=None, *, independent_of_output=False):
    """Return (all feasible exact orders, chosen witness), or no witness."""
    output = (Matrix.vstack(zeros(0, a.rows), *c.rowspace())
              if independent_of_output else zeros(0, a.rows))
    fixed = output.col_join(pinned)
    if fixed.rank() != fixed.rows:
        return (), None
    observable, increments = observability_staircase(a, c)
    if observable.col_join(pinned).rank() != observable.rows:
        return (), None
    n = columns(a.rows, c.col_join(c * a).nullspace())
    realization = n.row_join(a * n)
    observable_images = observable * realization
    environment = Matrix.vstack(zeros(0, realization.cols), *observable_images.rowspace())
    lengths = right_block_lengths(increments)
    chains = filtered_coefficient_chains(environment[:, :n.cols].T, environment[:, n.cols:].T,
                                         max_degree=max(lengths, default=-1))
    assert tuple(len(chain) - 1 for chain in chains) == lengths
    transform = columns(environment.rows, [v for chain in chains for v in chain])
    standard = transform.T * environment
    w0 = pinned * realization
    assert standard.rows == environment.rows and standard.rank() == environment.rows
    coords = zeros(w0.rows, standard.rows)
    for i in range(w0.rows):
        coords[i, :] = standard.T.gauss_jordan_solve(w0[i, :].T)[0].T
    sections = Sections(lengths, coords)
    minimum_order = {}
    kappa = sum(increments[:2]) - len(lengths) - output.rows
    for w, degrees in sections.dimensions().items():
        lower = pinned.rows + w - w0.rank()
        upper = w + kappa
        for order in range(lower, upper + 1):
            minimum_order.setdefault(order, degrees)
    orders = tuple(sorted(minimum_order))
    if not orders or (q is not None and q not in minimum_order):
        return orders, None
    order = orders[0] if q is None else q
    target = sections.witness(minimum_order[order]) * standard
    assert target.col_join(w0).rank() == target.rows
    result = lift(realization, fixed, target, order + output.rows)[output.rows:, :]
    assert result[:pinned.rows, :] == pinned
    assert output.col_join(result).rank() == order + output.rows
    h, g = result * n, result * a * n
    assert g.col_join(h).rank() == h.rank()
    target_rank = h.rank()
    _, independent_rows = h.T.rref()
    _, independent_cols = h.rref()
    reference = interpolated_determinant((t * h - g)[list(independent_rows), list(independent_cols)])
    assert not reference.degree() or rank_at_roots(t * h - g, reference.sqf_part()) == target_rank
    return orders, result


def solve_row_slots(a, c, pinned, q=None):
    """Use the Paper II row-slot convention, including dependent pinned rows."""
    basis = Matrix.vstack(zeros(0, a.rows), *pinned.rowspace())
    _, witness = solve(a, c, basis)
    if witness is None:
        return (), None
    minimum = pinned.col_join(witness[basis.rows:, :])
    orders = tuple(range(minimum.rows, a.rows + 1))
    if not orders or (q is not None and q not in orders):
        return orders, None
    order = minimum.rows if q is None else q
    return orders, minimum.col_join(zeros(order - minimum.rows, a.rows))


if __name__ == "__main__":
    shift = Matrix([[0, 0, 0, 0], [1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0]])
    orders, witness = solve(shift, eye(4)[[3], :], zeros(0, 4))
    assert orders == (0, 1, 3, 4) and witness.shape == (0, 4)
    assert solve(shift, eye(4)[[3], :], zeros(0, 4), 2) == (orders, None)
    a = diag(shift, shift)
    c = eye(8)[[3, 7], :]
    pinned = eye(8)[0, :] + eye(8)[4, :]
    spectrum, witness = solve(a, c, pinned)
    assert spectrum == (3, 4, 5, 6, 7, 8) and witness.rows == 3
    assert solve(a, c, pinned, 4)[1].rows == 4
    assert solve_row_slots(shift, eye(4)[[3], :], eye(4)[[3], :])[0] == (1, 2, 3, 4)
    repeated = eye(4)[[3, 3], :]
    slots, witness = solve_row_slots(shift, eye(4)[[3], :], repeated, 4)
    assert slots == (2, 3, 4) and witness == repeated.col_join(zeros(2, 4))
    assert solve(shift, eye(4)[[3], :], repeated) == ((), None)

    # The long exact-order gap survives independence from the output rows.
    shift_two = Matrix([[0, 0], [1, 0]])
    a = diag(shift, shift_two)
    c = eye(6)[[3, 5], :]
    pinned = eye(6)[[4], :]
    orders, witness = solve(a, c, pinned, 4, independent_of_output=True)
    assert orders == (1, 4) and c.col_join(witness).rank() == 6
    assert solve(a, c, c[[0], :], independent_of_output=True) == ((), None)

    a = diag(shift, Matrix([[2]]))
    c = eye(5)[[3], :]
    assert observability_staircase(a, c)[0].rank() == 4
    assert solve(a, c, eye(5)[[4], :]) == ((), None)
    assert solve(a, c, eye(5)[[0], :])[0] == (3, 4)
    assert solve(a, c, eye(5)[[0], :], independent_of_output=True)[0] == (3,)

    # Observable and hidden dynamics share the nonreal factor t^2+1.
    # The lower-left coupling permits a Jordan chain across the two parts.
    observable_block = Matrix([[0, 1, 0], [0, 0, 1], [0, -1, 0]])
    hidden_block = Matrix([[0, -1], [1, 0]])
    a = diag(observable_block, hidden_block)
    a[3, 2] = 1
    change = eye(5) + ones(5)
    a = change * a * change.inv()
    c = eye(5)[[0], :] * change.inv()
    mixed_pin = (eye(5)[[0], :] + eye(5)[[3], :]) * change.inv()
    observable, increments = observability_staircase(a, c)
    assert increments == (1, 1, 1) and right_block_lengths(increments) == (1,)
    assert (a * (a**2 + eye(5))) != zeros(5)
    assert rank_profile((t * eye(5) - a).col_join(c.col_join(c*a)),
                        eye(5).col_join(zeros(2, 5))) == (5, 4)
    assert solve(a, c, mixed_pin) == ((), None)
    orders, lifted = solve(a, c, c, 3)
    assert orders == (1, 3) and lifted.col_join(observable).rank() == 3

    # Mixed observable lengths (1, 3, 4), plus an unobservable regular mode.
    # Mix all state coordinates and compare with extraction on the full pencil.
    a = diag(Matrix([[0]]), shift[:3, :3], shift, Matrix([[2]]))
    change = eye(9) + ones(9)
    a = change * a * change.inv()
    c = eye(9)[[0, 3, 7], :] * change.inv()
    observable, increments = observability_staircase(a, c)
    assert increments == (3, 2, 2, 1)
    assert right_block_lengths(increments) == (1, 2)
    n = columns(a.rows, c.col_join(c * a).nullspace())
    realization = n.row_join(a * n)
    assert a.rows - realization.rank() == sum(increments[:2]) - increments[2] == 3
    full = Matrix.vstack(*realization.rowspace())
    chains = coefficient_chains(full[:, :n.cols].T, full[:, n.cols:].T)
    assert tuple(len(chain) - 1 for chain in chains) == right_block_lengths(increments)
    assert (observable * realization).rank() == 5

    assert solve(eye(2), zeros(0, 2), eye(2)[[0], :]) == ((), None)
    assert solve(eye(2), eye(2), eye(2)[[0], :])[0] == (1, 2)

    irreducible = t**2 + 1
    matrix = diag(irreducible * (t - 2), irreducible**2)
    reference = Poly(matrix.det(), t, domain=QQ)
    assert multiplication_defect(matrix, reference) == 7
    assert rank_at_roots(matrix, reference.sqf_part()) == 0

    # The first augmenting path must release the first representative.
    exchange = Matrix([[1, 0, 1], [0, 1, 0]])
    assert independent_representatives(
        [0, 0, 1], lambda ids: exchange[:, sorted(ids)].rank() == len(ids)) == (1, 2)
    # At the two nonreal roots only the second representative works, and at 2
    # only the first works. Other labels must still be tested on both branches.
    roots = Poly(irreducible * (t - 2), t, domain=QQ)
    branch = Matrix([[irreducible, t - 2, 0], [0, 0, 1]])
    assert representatives_at_roots(branch, [0, 0, 1], 2, roots)
    branch[1, 2] = irreducible
    assert not representatives_at_roots(branch, [0, 0, 1], 2, roots)

    # One collective tight pair, although neither singleton is tight.
    constant = Sections((0, 0, 0, 0), zeros(0, 4))
    plane = [eye(4)[:, i] for i in (0, 1)]
    complement = [eye(4)[:, i] for i in (2, 3)]
    frozen = constant.fixed_type_tight_columns((0, 0, 0), [plane, plane, complement])
    assert frozen is not None and {label for label, _ in frozen} == {0, 1}
    # Every choice of three extra coordinate directions for a fixed transversal.
    colors = [0, 0, 1, 1, 2, 2]
    basis = eye(4) + ones(4)
    for directions in product(range(4), repeat=3):
        indices = [v for i, extra in enumerate(directions) for v in (i, extra)]
        labelled = basis[:, indices]
        graph_tight = tight_labels_from_representatives(labelled, colors, (0, 2, 4))
        by_copy = set()
        for label in range(3):
            doubled = labelled.row_join(labelled[:, [2 * label, 2 * label + 1]])
            transversal = independent_representatives(colors + [3, 3],
                lambda ids: doubled[:, sorted(ids)].rank() == len(ids))
            if len(transversal) == 3:
                by_copy.add(label)
        assert graph_tight == by_copy

    # Independently intersect the zero sets of every labelled full-size minor.
    factors = [t, t - 2, irreducible]
    modulus = Poly(t * (t - 2) * irreducible, t, domain=QQ)
    labels = [0, 0, 1, 1]
    for f in factors:
        for h in factors:
            pencil = Matrix([[f, h, 1, 0], [0, 0, f, h], [0, 0, 0, f]])
            obstruction = modulus
            for i, j in product((0, 1), (2, 3)):
                for rows in combinations(range(3), 2):
                    minor = Poly(pencil[list(rows), [i, j]].det(), t, domain=QQ)
                    obstruction = obstruction.gcd(minor)
            assert obstruction.degree() == (Poly(f, t).degree() if f == h else 0)
            assert representatives_at_roots(pencil, labels, 2, modulus) == (obstruction.degree() == 0)

    for lengths in [(1,), (2, 1), (3, 1, 1), (2, 2, 0)]:
        width = sum(lengths) + len(lengths)
        for pinned in [zeros(0, width), eye(width)[[0], :], Matrix([[1] * width])]:
            sections = Sections(lengths, pinned)
            by_list = set()
            all_degrees = range(max(lengths) + 1)
            for k in range(len(lengths) + 1):
                for increasing in combinations_with_replacement(all_degrees, k):
                    degrees = increasing[::-1]
                    if sum(degrees) <= sections.degree_sum:
                        spaces = [sections.spaces[e][1] for e in degrees]
                        expected = sections.reference_fixed_type_feasible(degrees, spaces)
                        assert sections.fixed_type_feasible(degrees, spaces) == expected
                        if expected:
                            by_list.add(width - sum(degrees) - k)
            assert set(sections.dimensions()) == by_list

    # Enumerate all types in these tiny cases with the independent gcd oracle,
    # so the reference reachable dimensions do not assume the prefix criterion.
    generic_types = 0
    for lengths, pinned in [
        ((1, 1), zeros(0, 4)),
        ((1, 1), Matrix([[1, 0, 0, 1]])),
        ((2, 1), Matrix([[1, 0, 1, 1, 0]])),
        ((1, 1, 1), Matrix([[1, 0, 0, -1, 0, 0], [0, 0, 1, 0, 1, 0]])),
    ]:
        sections = Sections(lengths, pinned)
        feasible_types = set()
        expected_last = {}
        for count in range(len(lengths) + 1):
            for increasing in combinations_with_replacement(range(max(lengths) + 1), count):
                degrees = increasing[::-1]
                if sum(degrees) > sections.degree_sum:
                    continue
                spaces = [sections.spaces[e][1] for e in degrees]
                if sections.reference_generic_gcd(degrees, spaces):
                    feasible_types.add(degrees)
                    if degrees:
                        key = (count, sum(degrees))
                        expected_last[key] = max(expected_last.get(key, -1), degrees[-1])
                generic_types += 1
        layers = sections.splitting_layers()
        for j, layer in enumerate(layers[1:], 1):
            for s, last in enumerate(layer):
                assert last == expected_last.get((j, s), -1)
        recovered = sections.dimensions()
        assert set(recovered) == {sections.source_dim - len(ds) - sum(ds) for ds in feasible_types}
        for w, degrees in recovered.items():
            assert degrees in feasible_types and w == sections.source_dim - len(degrees) - sum(degrees)
    # The two different terminal states (1,1) and (2,0) both give w=4.
    collision = Sections((1, 1, 1), zeros(0, 6))
    for degrees in [(1,), (0, 0)]:
        assert collision.reference_generic_gcd(degrees, [collision.spaces[e][1] for e in degrees])
    assert collision.dimensions()[4] in {(1,), (0, 0)}

    # Three one-dimensional V_0 spaces with the same total determinant degree:
    # a double finite root, a double root at infinity, and two nonreal roots.
    for pinned in [
        eye(3)[[0, 1], :],
        eye(3)[[1, 2], :],
        Matrix([[0, 1, 0], [1, 0, -1]]),
    ]:
        assert Sections((2,), pinned).profile(0) == (1, 0, 2)
        assert Sections((2,), pinned).profile(0, {}) == (1, 0, None)

    # Equal generic ranks have the same saturation degree across degree layers.
    sections = Sections((2, 1), zeros(0, 5))
    determinant_degrees = {}
    assert sections.profile(2, determinant_degrees) == (1, 1, 2)
    assert sections.profile(1, determinant_degrees) == (2, 2, 3)
    assert sections.profile(0, determinant_degrees) == sections.profile(0) == (2, 2, 3)
    assert determinant_degrees == {1: 2, 2: 3}

    # All fibres admit a representative at degree zero in O(1), yet no
    # single representative works. The finite-chart constant vanishes at infinity.
    sections = Sections((1,), zeros(0, 2))
    frame = sections.evaluate(0, [Matrix([1, 0])])
    infinity = sections.evaluate(0, [Matrix([1, 0])], True).subs(t, 0)
    assert reference_minor(frame).degree() == 0 and infinity.rank() == 0
    assert sections.profile(0) == (1, 1, 1)
    assert not sections.fixed_type_feasible((0,), [sections.spaces[0][1]])
    assert sections.dimensions() == {2: (), 0: (1,)}

    # Both (3, 0) and (2, 1) reach layer 2 at sum 3. Only the latter can
    # accept a further 1, and (2, 1, 1) is feasible in this environment.
    sections = Sections((3, 2, 1, 1, 0), zeros(0, 12))
    for degrees in [(3, 0), (2, 1), (2, 1, 1)]:
        assert sections.fixed_type_feasible(degrees, [sections.spaces[e][1] for e in degrees])
    layers = sections.splitting_layers()
    assert layers[2][3] == layers[3][4] == 1

    sections = Sections((2, 2, 1), zeros(0, 8))
    random = Random(1904)
    for degrees in [(2, 1), (1, 1), (1, 0), (2, 1, 0)]:
        for _ in range(6):
            spaces = []
            for degree in degrees:
                terms = len(sections.spaces[degree][0])
                candidates = Matrix(terms, 2, lambda i, j: random.randrange(-1, 2))
                spaces.append(candidates.columnspace())
            expected = sections.reference_generic_gcd(degrees, spaces)
            assert sections.fixed_type_feasible(degrees, spaces) == expected
            assert sections.reference_fixed_type_feasible(degrees, spaces) == expected

    # Moving root, nonreal root, infinity-only root, and a positive case
    # that needs both coordinates to cover the projective line.
    for lengths, space, expected in [
        ((1,), [Matrix([1, 0]), Matrix([0, 1])], False),
        ((2, 2), [Matrix([1, 0, 1, 0, 0, 0])], False),
        ((2, 2), [Matrix([1, 0, 0, 0, 1, 0])], False),
        ((1, 1), [Matrix([1, 0, 0, 0]), Matrix([0, 0, 0, 1])], True),
    ]:
        sections = Sections(lengths, zeros(0, sum(lengths) + len(lengths)))
        assert sections.reference_generic_gcd((0,), [space]) == expected
        assert sections.fixed_type_feasible((0,), [space]) == expected

    # In E = O(2) + O(1) + O(1), the section (Y, 1, 0) spans O(1).
    # Check both annihilators against explicit quotient maps, with different
    # source and target dimensions.
    sections = Sections((2, 1, 1), zeros(0, 7))
    generator = Matrix([0, 1, 1, 0])
    sections.spaces[1] = (sections.spaces[1][0], [generator])
    w = sections.witness((1,))
    expected_source = Matrix([
        [1, 0, 0, 0, 0, 0, 0],
        [0, 1, 0, -1, 0, 0, 0],
        [0, 0, 1, 0, -1, 0, 0],
        [0, 0, 0, 0, 0, 1, 0],
        [0, 0, 0, 0, 0, 0, 1],
    ])
    expected_target = Matrix([[1, 0, 0, 0], [0, 1, -1, 0], [0, 0, 0, 1]])
    h = diag(eye(3)[:2, :], eye(2)[:1, :], eye(2)[:1, :])
    g = diag(eye(3)[1:, :], eye(2)[1:, :], eye(2)[1:, :])
    assert w.rows == w.col_join(expected_source).rank() == 5
    assert (w * h.T).rank() == (w * h.T).col_join(expected_target).rank() == 3
    assert (w * g.T).col_join(expected_target).rank() == 3
    assert rank_profile(w * (t * h - g).T, w * h.T)[1] == 3

    # With E = O^2 every valid type has e = 0 and the target dimension is zero.
    zero_blocks = Sections((0, 0), zeros(0, 2))
    assert set(zero_blocks.dimensions().values()) == {(), (0,), (0, 0)}

    # A tight label can be frozen to a basis member. The other label needs
    # a nontrivial sum: each basis member alone vanishes somewhere.
    sections = Sections((1, 1, 1), zeros(0, 6))
    tight_space = [Matrix([1, 0, 0])]
    first = Matrix([0, 0, 1, 0, 0, 0])
    second = Matrix([0, 0, 0, 0, 0, 1])
    sections.spaces[1] = (sections.spaces[1][0], tight_space)
    sections.spaces[0] = (sections.spaces[0][0], [first, second])
    assert sections.fixed_type_tight_columns((1, 0), [tight_space, [first, second]]) == [(0, 0)]
    assert not sections.fixed_type_feasible((1, 0), [tight_space, [first]])
    assert not sections.fixed_type_feasible((1, 0), [tight_space, [second]])
    assert sections.witness((1, 0)).rows == 3

    # One minimum witness covers every exact order after deleting kernel
    # columns of weights 1 and 5. Neither the minimum nor those columns are
    # recomputed while lifting the different orders.
    shift_three = shift[:3, :3]
    shift_six = zeros(1, 6).col_join(eye(6)[:5, :])
    a = diag(shift_three, shift_three, shift_six)
    c = eye(12)[[2, 5, 11], :]
    physical = [0, 1, 3, 4, 6, 7, 8, 9, 10]
    pinned = eye(12)[[1, 3], :].col_join(eye(12)[0, :] - eye(12)[4, :])
    n = columns(a.rows, c.col_join(c * a).nullspace())
    realization = n.row_join(a * n)
    standard = realization[physical, :]
    sections = Sections((1, 1, 4), pinned[:, physical])
    degrees = (4, 0)
    selected = sections.choose_columns(degrees)
    assert min(sections.dimensions()) == pinned.rows
    orders = set()
    for size in range(3):
        for kept in combinations(range(2), size):
            source = sections.source_annihilator(tuple(degrees[i] for i in kept),
                                                 [selected[i] for i in kept]) * standard
            assert source.col_join(pinned * realization).rank() == source.rows
            h, g = source[:, :n.cols], source[:, n.cols:]
            assert h.col_join(g).rank() == rank_profile(t * h - g, h)[1] == h.rank()
            for order in range(source.rows, source.rows + 4):
                observer = lift(realization, pinned, source, order)
                assert observer[:pinned.rows, :] == pinned
                assert source.col_join(observer * realization).rank() == source.rows
                orders.add(order)
    assert orders == set(range(3, 13))
    print(f"PASS: independent DP comparison over {generic_types} generic splitting types")
    print("PASS: all three order conventions, observability, rank and exchange cases, 12 DP comparisons, "
          "28 generic-gcd comparisons, bundle cases, and complete order family from one witness")
