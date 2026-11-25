"""Exact finite checks for reciprocal sampling and periodic tails."""

import argparse
from collections import defaultdict
from fractions import Fraction as Q
from itertools import product
from math import ceil, comb, factorial, floor, gcd, lcm
from pathlib import Path


def multiply(left, right, length):
    result = [Q(0)] * length
    for i, a in enumerate(left[:length]):
        for j, b in enumerate(right[:length - i]):
            result[i + j] += a * b
    return result


def powers(series, highest, length):
    out = [[Q(1)] + [Q(0)] * (length - 1)]
    for _ in range(highest):
        out.append(multiply(out[-1], series, length))
    return out


def compose(outer, inner, length):
    assert inner[0] == 0
    result = [Q(0)] * length
    for coefficient in reversed(outer[:length]):
        result = multiply(result, inner, length)
        result[0] += coefficient
    return result


def reciprocal(unit, length):
    result = [1 / unit[0]]
    for n in range(1, length):
        total = sum(unit[i] * result[n - i] for i in range(1, min(n + 1, len(unit))))
        result.append(-total / unit[0])
    return result


def inverse_composition(series, length):
    assert series[0] == 0 and series[1] != 0
    inv = [Q(0), 1 / series[1]]
    for n in range(2, length):
        residual = compose(series[:n + 1], inv, n + 1)[n]
        inv.append(-residual / series[1])
    return inv


def nullspace(matrix):
    rows = [[Q(entry) for entry in row] for row in matrix]
    width = len(rows[0])
    pivots = []
    for col in range(width):
        start = len(pivots)
        pivot = next((i for i in range(start, len(rows)) if rows[i][col]), None)
        if pivot is None:
            continue
        rows[start], rows[pivot] = rows[pivot], rows[start]
        scale = rows[start][col]
        rows[start] = [v / scale for v in rows[start]]
        for i in range(len(rows)):
            if i != start and rows[i][col]:
                factor = rows[i][col]
                rows[i] = [v - factor * w for v, w in zip(rows[i], rows[start])]
        pivots.append(col)
    basis = []
    for free in range(width):
        if free not in pivots:
            vector = [Q(0)] * width
            vector[free] = Q(1)
            for i, col in enumerate(pivots):
                vector[col] = -rows[i][free]
            basis.append(vector)
    return len(pivots), basis


def primitive_integer(vector):
    denominator = lcm(*(v.denominator for v in vector))
    entries = [int(v * denominator) for v in vector]
    content = gcd(*entries)
    sign = 1 if next(v for v in entries if v) > 0 else -1
    return [sign * v // content for v in entries]


def euler_series(length):
    euler = [1]
    for j in range(1, length - 1):
        euler.append(-sum(comb(2 * j, 2 * k) * euler[k] for k in range(j)))
    return [Q(0)] + [Q((2 * j + 1) * e, 2) for j, e in enumerate(euler)]


def shifted(series, offset, length):
    result = [Q(0)] * length
    result[0] = series[0]
    for j, value in enumerate(series[1:length], start=1):
        for n in range(j, length):
            result[n] += value * (-offset) ** (n - j) * comb(n - 1, j - 1)
    return result


def arithmetic_and_profiles():
    # The reciprocal of cosh gives a separate coefficient-level normalization.
    length = 33
    direct_sech = reciprocal(
        [Q(1, factorial(n)) if n % 2 == 0 else Q(0) for n in range(length)],
        length,
    )
    A = euler_series(length)
    centered = [Q(0)] * length
    for n in range(2, length):
        centered[n] = Q(factorial(n - 1), 2) * direct_sech[n - 2]
        assert centered[n] == (A[n // 2] if n % 2 == 0 else 0)

    # centered represents T(z+1), so translate by -1 to get T(z).
    tail = shifted(centered, -1, length)
    exp_minus_two = [Q((-2) ** n, factorial(n)) for n in range(length)]
    exp_minus_two[0] += 1
    borel_factor = reciprocal(exp_minus_two, length)
    assert tail[2:] == [factorial(n - 1) * borel_factor[n - 2] for n in range(2, length)]
    translated = shifted(tail, 2, length)
    assert [u + v for u, v in zip(tail, translated)] == [
        Q(int(i == 2)) for i in range(length)
    ]
    yield "centered A through y^5 = " + ", ".join(map(str, A[1:6]))
    yield "independent Laplace coefficients and shift T(z)+T(z+2)=z^-2 through z^-32"

    # With H(t)=t^2/(2(1+3t^2)), use v=t^2 to keep all series unramified.
    rlen = 10
    H = [Q(0)] + [Q((-3) ** k, 2) for k in range(rlen - 1)]
    inverse_A = inverse_composition(A, rlen)
    assert compose(A, inverse_A, rlen) == [0, 1] + [0] * (rlen - 2)
    inverse_sample = compose(inverse_A, H, rlen)
    optimal_scale = reciprocal(inverse_sample[1:], rlen - 2)
    assert optimal_scale[:3] == [1, 0, 16]
    assert A[3] - H[3] == 8
    yield "sharp example: M_*(n)=n^2+16/n^2+O(n^-4), T(n+1)-H(1/n)~8/n^6"

    # Small odd cutoffs in the explicit H(t)=t/2 exclusion.
    for b, lower_int in [(1, 0), (3, 5), (5, 18)]:
        lower = sum(Q((-1) ** k, (b + 2 * k) ** 2) for k in range(128))
        upper = lower + Q(1, (b + 256) ** 2)
        lo, hi = 1 / (2 * upper), 1 / (2 * lower)
        assert lower_int < lo < hi < lower_int + 1
        yield f"1/(2T({b})) lies in ({floor(10000 * lo)}/10000, {ceil(10000 * hi)}/10000)"
    assert 36**2 - 19 * 36 - 50 > 0 and 2 * 36 - 19 > 0
    assert 16 * 36**2 - 352 * 36 - 1281 > 0 and 32 * 36 - 352 > 0
    yield "cleared integral-bound quadratics and both derivatives positive at v=36"


def clean(data):
    return {k: v for k, v in data.items() if v}


def forcing(power, step, offset, weights, shift):
    count = Q(shift) / step
    assert count.denominator == 1 and count.numerator % len(weights) == 0
    return clean({(offset + k * step, power): -Q(weights[k % len(weights)])
                  for k in range(int(count))})


def residues(data, shift):
    result = defaultdict(Q)
    for (offset, power), value in data.items():
        result[(offset % shift, power)] += value
    return clean(result)


def combine(columns, coefficients):
    result = defaultdict(Q)
    for column, coefficient in zip(columns, coefficients):
        for key, value in column.items():
            result[key] += coefficient * value
    return clean(result)


def difference(data, shift):
    moved = {(offset + shift, power): c for (offset, power), c in data.items()}
    return combine([moved, data], [1, -1])


def rational_primitive(data, shift):
    if residues(data, shift):
        return None
    groups = defaultdict(dict)
    for (offset, order), value in data.items():
        representative = offset % shift
        location = int((offset - representative) / shift)
        groups[(representative, order)][location] = value
    result = {}
    for (representative, order), coefficients in groups.items():
        prefix = Q(0)
        for j in range(min(coefficients), max(coefficients) + 1):
            prefix += coefficients.get(j, 0)
            if prefix:
                result[(representative + j * shift, order)] = -prefix
        assert not prefix
    assert difference(result, shift) == data
    return result


def check_residue_profiles():
    shift = 4
    specs = [
        (2, 2, 0, (1, -1)), (2, 2, 2, (1, -1)), (2, 2, 4, (1, -1)),
        (2, 2, 0, (1, 2)), (3, 2, 0, (1, -1)), (1, 2, 0, (1, -1)),
        (2, 1, 0, (1, 0, -1, 0)), (2, 1, Q(1, 2), (1, 0, -1, 0)),
    ]
    columns = [forcing(*spec, shift) for spec in specs]
    profiles = [residues(col, shift) for col in columns]
    keys = sorted(set().union(*profiles))
    rank, kernel = nullspace([[col.get(key, 0) for col in profiles] for key in keys])
    assert rank == 5 and len(kernel) == 3
    for vector in kernel:
        assert rational_primitive(combine(columns, vector), shift) is not None
    assert rational_primitive(combine(columns[:2], [1, 1]), shift) == {(0, 2): 1}
    assert rational_primitive(combine([columns[2], columns[0]], [1, -1]), shift) == {
        (0, 2): -1, (2, 2): 1,
    }
    assert rational_primitive(combine([columns[0], columns[6]], [1, -1]), shift) == {}
    combos = 0
    for vector in product((-1, 0, 1), repeat=5):
        data = combine(columns[:5], vector)
        assert (rational_primitive(data, shift) is None) == bool(combine(profiles[:5], vector))
        combos += 1
    yield f"8 periodic tails, step 4, rank {rank} with nullity {len(kernel)}; {combos} ternary combinations"
    yield "exact dependencies include T(z)+T(z+2)=z^-2 and refined period with zero weights"

    # Check the independence certificate in (5) for three rational bases and
    # polynomial coefficients through degree two, over an exact field.
    bases, degree = (Q(1), Q(-1), Q(2)), 2
    matrix = [[b**k * k**j for b in bases for j in range(degree + 1)]
              for k in range(1, len(bases) * (degree + 1) + 1)]
    seq_rank, _ = nullspace(matrix)
    assert seq_rank == 9
    yield "exact exponential-polynomial test, 3 distinct bases and degrees 0..2: rank 9"


def check_auxiliary():
    # For H(t)=t/2 and u=(b-1)^-2, solve A(psi(t))=t/2.
    length = 18
    A = euler_series(length)
    half_t = [Q(0), Q(1, 2)]
    psi = compose(inverse_composition(A, length), half_t, length)
    assert compose(A, psi, length) == half_t + [Q(0)] * (length - 2)
    for degree in (1, 2, 3):
        monomials = list(product(range(degree + 1), repeat=2))
        vanishing = len(monomials) - 1
        u_powers = powers(psi, degree, length)
        matrix = [[
            u_powers[j][n - i] if n >= i else Q(0) for i, j in monomials
        ] for n in range(length)]
        rank, kernel = nullspace(matrix[:vanishing])
        assert rank == vanishing and len(kernel) == 1
        vector = primitive_integer(kernel[0])
        evaluation = [sum(c * d for c, d in zip(row, vector)) for row in matrix]
        assert all(c == 0 for c in evaluation[:vanishing])
        order = next(i for i, c in enumerate(evaluation) if c)
        assert order == vanishing
        yield (f"height witness bidegree ({degree},{degree}), order {order}, "
               f"l1={sum(map(abs, vector))}, first surviving coefficient={evaluation[order]}")
        if degree == 2:
            yield f"bidegree (2,2) integer coefficients indexed (i,j) lexicographically: {vector}"


def check_sampling():
    rows = [(1, 0), (0, 1)]
    for _ in range(38):
        rows.append(tuple(a + b for a, b in zip(rows[-2], rows[-1])))
    for n in range(30):
        assert all(2 * rows[n][i] - 5 * rows[n + 2][i] + rows[n + 5][i] == 0
                   for i in range(2))
    yield "order-2 companion check: 2a[n]-5a[n+2]+a[n+5]=0 for 30 states, both initial basis vectors"
    # Test arbitrary patterns, not just arithmetic progressions, in Lemma 1.
    count = 0
    for j in range(1, 9):
        for k in range(j + 1, 11):
            subset = [rows[0], rows[j], rows[k]]
            rank, kernel = nullspace(list(zip(*subset)))
            assert rank == 2 and len(kernel) == 1
            relation = primitive_integer(kernel[0])
            for n in range(20):
                for i in range(2):
                    assert sum(c * rows[n + delta][i] for c, delta in zip(relation, (0, j, k))) == 0
            count += 1
    yield f"companion transport on {count} arbitrary three-offset patterns and 20 translated states"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare with the recorded output")
    args = parser.parse_args()
    lines = [
        *arithmetic_and_profiles(), *check_residue_profiles(),
        *check_auxiliary(), *check_sampling(),
    ]
    output = "\n".join(lines) + "\n"
    if args.check:
        recorded = Path(__file__).with_name("output.txt").read_text(encoding="utf-8")
        if output != recorded:
            raise SystemExit("certificate mismatch")
    print(output, end="")


if __name__ == "__main__":
    main()
