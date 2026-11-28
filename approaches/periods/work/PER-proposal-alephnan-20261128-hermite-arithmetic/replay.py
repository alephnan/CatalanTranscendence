"""Exact checks of the Catalan equilibrium, particle insertions and both Padé systems."""

from argparse import ArgumentParser
from fractions import Fraction as Q
from functools import cache
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations
import json
from math import comb, gcd, isqrt, lcm, prod
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Run without -O. The replay uses assertions.")

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3]))
from shared.catalan import enclosure, polynomial_interval

BORDER = HERE.parent / "PER-proposal-alephnan-20261124-pade-large-prime-content"
NORMALITY = HERE.parent / "PER-proposal-alephnan-20261124-hermite-normality"
spec = spec_from_file_location("catalan_border", BORDER / "replay.py")
border = module_from_spec(spec)
spec.loader.exec_module(border)


def poly_value(polynomial, x):
    out = 0
    for coefficient in reversed(polynomial):
        out = out * x + coefficient
    return out


def root_interval(number, index, digits):
    """Bracket the positive nth root in consecutive units of 10**(-digits)."""
    scale = 10**digits
    target = number * scale**index
    lo, hi = 0, scale
    while hi**index <= target:
        hi *= 2
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if mid**index <= target:
            lo = mid
        else:
            hi = mid
    return Q(lo, scale), Q(hi, scale)


def log_bounds(x, terms=38):
    """Certified rational bounds at x>1 using twice the atanh series."""
    s = (x - 1) / (x + 1)
    assert 0 < s < 1
    total = 2 * sum(s ** (2 * k + 1) / (2 * k + 1) for k in range(terms))
    tail = 2 * s ** (2 * terms + 1) / ((2 * terms + 1) * (1 - s * s))
    return total, total + tail


def decimal_band(lo, hi, digits):
    scale = 10**digits
    left = int(lo * scale // 1)
    right = -int(-hi * scale // 1)
    return [left, right, digits]


def equilibrium_checks():
    # The inner measure is the sum of beta(1/3,2/3) and beta(2/3,1/3).
    # Its moments also come from the two powers in the Cauchy transform.
    degree = 56
    moments = []
    for a in [Q(1, 3), Q(2, 3)]:
        row = [Q(1)]
        for k in range(degree):
            row.append(row[-1] * (k + a) / (k + 1))
        moments.append(row)
    mu = [sum(pair) for pair in zip(*moments)]
    centered = [
        sum(comb(j, k) * 2**k * (-1) ** (j - k) * mu[k] for k in range(j + 1))
        for j in range(degree + 1)
    ]
    assert all(centered[k] == 0 for k in range(1, degree + 1, 2))
    assert all(0 < centered[k] <= 2 for k in range(0, degree + 1, 2))
    # log(1+x)=log(3/2)+log(1+(2x-1)/3); odd centered powers integrate to zero.
    a, b = log_bounds(Q(3, 2))
    correction = sum(centered[k] / (k * 3**k) for k in range(2, degree + 1, 2))
    tail = Q(2, (degree + 2) * 3 ** (degree + 2)) / (1 - Q(1, 9))
    low_moment = 2 * a - correction - tail
    high_moment = 2 * b - correction

    cube_lo, cube_hi = root_interval(Q(2), 3, 30)
    k_lo, k_hi = (27 * (value - 1) ** 3 for value in [cube_lo, cube_hi])
    gamma_lo = log_bounds(1 / k_hi)[0]
    gamma_hi = log_bounds(1 / k_lo)[1]
    assert max(low_moment, gamma_lo) < min(high_moment, gamma_hi)
    assert max(high_moment, gamma_hi) - min(low_moment, gamma_lo) < Q(1, 10**25)

    for w in [Q(1, 4), Q(1, 2), Q(3, 4), Q(4, 3), Q(2), Q(5, 2)]:
        s = w**3 / (w**3 - 1)
        phi = (w * w + w + 1) / (w - 1) ** 2
        derivative = (2 * w + 1) / (w * w + w + 1) - 2 / (w - 1)
        assert derivative * (-w / (3 * s * (s - 1))) == (w + w * w) / s
        assert (w * w - w) / s > 0 and phi > 0
    ln3_lo, ln3_hi = log_bounds(Q(3), terms=65)
    ln2_lo, ln2_hi = log_bounds(Q(2))
    e_lo, e_hi = 9 * ln3_lo / 2, 9 * ln3_hi / 2
    return dict(
        shift_factor=decimal_band(k_lo, k_hi, 15),
        real_exponent=decimal_band(gamma_lo, gamma_hi, 15),
        cutoff=decimal_band(
            e_lo / 2 + 3 * gamma_lo / 4, e_hi / 2 + 3 * gamma_hi / 4, 15
        ),
        all_degree_cutoff=decimal_band(
            e_lo / 3 + gamma_lo / 2, e_hi / 3 + gamma_hi / 2, 15
        ),
        full_height=decimal_band(21 - 6 * ln2_hi - e_hi, 21 - 6 * ln2_lo - e_lo, 15),
        centered_moments=degree + 1,
    )


def det(matrix):
    a = [list(map(Q, row)) for row in matrix]
    value = Q(1)
    for j in range(len(a)):
        row = next((i for i in range(j, len(a)) if a[i][j]), None)
        if row is None:
            return Q(0)
        if row != j:
            a[row], a[j] = a[j], a[row]
            value = -value
        pivot = a[j][j]
        value *= pivot
        for i in range(j + 1, len(a)):
            factor = a[i][j] / pivot
            for k in range(j + 1, len(a)):
                a[i][k] -= factor * a[j][k]
    return value


@cache
def vandermonde_square(nodes):
    return prod((b - a) ** 2 for a, b in combinations(nodes, 2))


def discrete_checks(n):
    # Finite positive measures on both exterior cuts. Pythagorean nodes
    # keep b(t)=sqrt(1+t^2) rational in the two insertion identities.
    inner = tuple(Q(i + 1, 2 * n + 3) for i in range(2 * n + 2))
    outer = tuple(
        sorted({sign * (Q(k) - Q(1, k)) / 2 for k in (3, 4, 5) for sign in [-1, 1]})
    )

    def b(t):
        val = 1 + t * t
        root = Q(isqrt(val.numerator), isqrt(val.denominator))
        assert root * root == val
        return root

    def alpha(x):
        return 1 + x

    def sigma(t):
        return 1 + Q(1, 1 + t * t)

    def h(y):
        return y * sum(sigma(t) / (y - t) for t in outer)

    def feature(y):
        return [y**j for j in range(n + 1)] + [y**j * h(y) for j in range(n)]

    cols = 2 * n + 1
    mat = [
        [sum(x**k * feature(x)[j] * alpha(x) for x in inner) for j in range(cols)]
        for k in range(cols)
    ]
    d_n = abs(det(mat))
    assert d_n > 0
    coef = [
        (-1) ** j * det([r[:j] + r[j + 1 :] for r in mat[:-1]]) for j in range(cols)
    ]
    p, q = coef[: n + 1], coef[n + 1 :]

    @cache
    def weight(xs, ts):
        return (
            vandermonde_square(xs)
            * vandermonde_square(ts)
            * prod(alpha(x) for x in xs)
            * prod(abs(t) * sigma(t) for t in ts)
            / prod((abs(x - t) for x in xs for t in ts), start=Q(1))
        )

    def orientation(xs, ts):
        return prod(1 if t / prod(x - t for x in xs) > 0 else -1 for t in ts)

    full = sum(
        weight(xs, ts)
        for xs in combinations(inner, cols)
        for ts in combinations(outer, n)
    )
    assert d_n == full
    points = (Q(-3, 2), Q(-1), Q(1, 2), Q(3, 2))
    signed_q = [Q(0)] * len(points)
    signed_g = [Q(0)] * len(points)
    add_one = add_two = Q(0)
    for xs in combinations(inner, 2 * n):
        for ts in combinations(outer, n):
            raw = weight(xs, ts)
            for index, y in enumerate(points):
                signed_g[index] += (
                    raw
                    * orientation(xs, ts)
                    * prod(y - x for x in xs)
                    / prod(y - t for t in ts)
                )
            base = raw / prod(b(t) for t in ts)
            for y in set(inner) - set(xs):
                insertion = alpha(y) * prod((y - x) ** 2 for x in xs)
                add_one += base * insertion * prod(b(t) / abs(y - t) for t in ts)

        for ts in combinations(outer, n - 1):
            raw = weight(xs, ts)
            for index, y in enumerate(points):
                signed_q[index] += raw * orientation(xs, ts) * prod(y - t for t in ts)
            base = raw * prod(b(t) for t in ts)
            for y in set(inner) - set(xs):
                for s in set(outer) - set(ts):
                    fac = alpha(y) * abs(s) * sigma(s) / abs(y - s)
                    fac *= prod((y - x) ** 2 / abs(s - x) for x in xs)
                    fac *= prod((s - t) ** 2 / (abs(y - t) * b(t)) for t in ts)
                    add_two += base * fac
    assert add_one == cols * full
    assert add_two == cols * n * full
    actual_q = [poly_value(q, y) for y in points]
    actual_g = [poly_value(p, y) + h(y) * poly_value(q, y) for y in points]
    for x, y in [(actual_q, signed_q), (actual_g, signed_g)]:
        assert x == y or x == [-v for v in y]

    # The dual type-II polynomial via the positive smaller ensemble.
    # All three determinants below use alpha'=x(1+x)alpha.
    def dual_weight(xs, ts):
        return weight(xs, ts) * prod(x * (1 + x) for x in xs)

    size = 2 * n - 1
    configurations = [
        (xs, dual_weight(xs, ts))
        for xs in combinations(inner, size)
        for ts in combinations(outer, n - 1)
    ]
    star = sum(v for xs, v in configurations)
    dual_points = (Q(-3, 2), Q(-1), Q(11, 17), Q(3, 2))

    def pi_value(z):
        return sum(v * prod(z - x for x in xs) for xs, v in configurations) / star

    pi_nodes = {x: pi_value(x) for x in inner}
    for series, count in [(lambda x: Q(1), n), (h, n - 1)]:
        for k in range(count):
            assert (
                sum(
                    x**k * pi_nodes[x] * series(x) * x * (1 + x) * alpha(x)
                    for x in inner
                )
                == 0
            )
    next_moment = sum(u * v for u, v in zip(mat[-1], coef))
    dual_checks = [[], []]
    matched = [[], []]
    for z in dual_points:
        weights = [pi_nodes[x] * x * (1 + x) * alpha(x) / (z - x) for x in inner]
        v1 = sum(weights)
        v2 = sum(weight_x * h(x) for x, weight_x in zip(inner, weights))
        dual_checks[0].append(star * v1)
        dual_checks[1].append(star * (v2 - h(z) * v1))
        g_transform = sum(
            (poly_value(p, x) + poly_value(q, x) * h(x)) * alpha(x) / (z - x)
            for x in inner
        )
        assert (
            z * (1 + z) * pi_value(z) * g_transform
            - poly_value(p, z) * v1
            - poly_value(q, z) * v2
            == next_moment
        )
        s1 = s2 = Q(0)
        for xs in combinations(inner, 2 * n):
            for ts in combinations(outer, n - 1):
                s1 += (
                    dual_weight(xs, ts)
                    * orientation(xs, ts)
                    * prod(z - t for t in ts)
                    / prod(z - x for x in xs)
                )
            for ts in combinations(outer, n):
                s2 += (
                    dual_weight(xs, ts) * orientation(xs, ts) / prod(z - t for t in ts)
                )
        matched[0].append(s1)
        matched[1].append(s2)
    for values, expanded in zip(dual_checks, matched):
        assert values == expanded or values == [-x for x in expanded]
    return len(points) * 2 + len(dual_points) * 2


def primitive(row):
    scale = lcm(*(x.denominator for x in row))
    integers = [int(x * scale) for x in row]
    divisor = gcd(*integers)
    assert divisor
    while integers[-1] == 0:
        integers.pop()
    if integers[-1] < 0:
        divisor = -divisor
    return [v // divisor for v in integers], Q(scale, divisor)


def raw_cofactors(rows):
    scales = [lcm(*(v.denominator for v in row)) for row in rows]
    determinant, numerators, divisor = border.bareiss_solve(
        [row[:-1] for row in rows], [row[-1] for row in rows], scales
    )
    kernel = [Q(v, divisor) * determinant for v in numerators + [divisor]]
    assert all(sum(a * b for a, b in zip(row, kernel)) == 0 for row in rows)
    return kernel


def integer_lift(n):
    odd = [1] * (6 * n + 4)
    for s in range(1, len(odd)):
        odd[s] = lcm(odd[s - 1], s) if s % 2 else odd[s - 1]
    W = prod(odd[2 * r + 1] ** 2 for r in range(n + 1, 3 * n + 2))
    W *= prod(odd[3 * n + 2 - j] ** 2 for j in range(n + 1))
    exponent = max(
        0, 2 * (3 * n * n + n) - (2 * n + 1) * (2 * (3 * n).bit_length() + 2)
    )
    return Q(W * odd[2 * n + 1] ** 4, 2**exponent), exponent


def dual_values(n, u, v):
    """Both Cauchy values at -1 are rational since alpha'=x(1+x)alpha."""
    size = 2 * n - 1
    rows = [
        [s[2 + k + j] + s[3 + k + j] for j in range(size + 1)]
        for s, count in [(u, n), (v, n - 1)]
        for k in range(count)
    ]
    cofactor = raw_cofactors(rows)
    monic = [x / cofactor[-1] for x in cofactor]
    return [-sum(c * s[j + 2] for j, c in enumerate(monic)) for s in [u, v]]


def dyadic_interval(low, high):
    assert low * high > 0
    unit_exp = border.floor_log2(min(abs(low), abs(high))) - 14
    unit = Q(2) ** unit_exp
    return [int(low // unit), int(-(-high // unit)), unit_exp]


def actual_record(n, refs, shifted_refs, g_bounds):
    f, square = border.series(3 * n + 2)
    u = [(-1) ** k * v for k, v in enumerate(f)]
    v = [(-1) ** k * a for k, a in enumerate(square)]

    def row(k, last_q):
        return [u[1 + k + j] for j in range(n + 1)] + [
            v[1 + k + j] for j in range(last_q + 1)
        ]

    numbers = {}
    d_n = None
    for shift in [0, 1]:
        mat = [row(k, n - shift) for k in range(2 * n + 1 - shift)]
        kernel = raw_cofactors(mat)
        p, q = kernel[: n + 1], kernel[n + 1 :] + [Q(0)] * shift
        b = [(-1) ** j * p[n - j] for j in range(n + 1)]
        c = [(-1) ** j * q[n - j] for j in range(n + 1)]

        def term(k):
            return sum(
                b[j] * f[k - j] + c[j] * square[k - j] for j in range(min(k, n) + 1)
            )

        a = [-term(k) for k in range(n + 1)]
        order = 3 * n + 2 - shift
        assert all(term(k) == 0 for k in range(n + 1, order))
        primitive_row, scale = primitive([sum(a), sum(b), sum(c)])
        lo, hi = polynomial_interval(primitive_row, g_bounds)
        height = max(map(abs, primitive_row))
        norm = sum(map(abs, primitive_row))
        result = dict(
            ascending=primitive_row,
            degree=len(primitive_row) - 1,
            height=height,
            l1=norm,
            value_dyadic=dyadic_interval(lo, hi),
        )
        if shift == 0:
            assert primitive_row == refs[n]["ascending"]
            d_n = abs(q[-1])
            common, exponent = integer_lift(n)
            assert all((common * x).denominator == 1 for x in a + b + c)
            result.update(
                determinant_floor_log2=border.floor_log2(d_n),
                largest_cofactor_floor_log2=border.floor_log2(max(map(abs, kernel))),
                common_dyadic_exponent=exponent,
            )
            numbers["original"] = result
        else:
            assert c[0] == 0 and abs(term(order)) == d_n
            moment = sum(coef * entry for coef, entry in zip(kernel, row(2 * n, n - 1)))
            v1, v2 = dual_values(n, u, v)
            assert -(poly_value(p, -1) * v1 + poly_value(q, -1) * v2) == moment
            result["dual_max_floor_log2"] = border.floor_log2(max(abs(v1), abs(v2)))
            first = scale * term(order)
            if n in shifted_refs:
                assert primitive_row == shifted_refs[n]["primitive_ascending"]
                assert first == Q(*shifted_refs[n]["first_taylor"])
            low_ratio, high_ratio = sorted((lo / first, hi / first))
            assert Q(1, 2 ** (2 * n + 1)) < low_ratio <= high_ratio < 1
            lower = root_interval(low_ratio, n, 6)[0]
            upper = root_interval(high_ratio, n, 6)[1]
            assert upper - lower == Q(1, 10**6)
            result["ratio_root_millionths"] = [int(lower * 10**6), int(upper * 10**6)]
            numbers["shifted"] = result
    return dict(n=n, **numbers)


def run():
    for k in range(23):
        for ell in range(23):
            assert k * ell - k * (k - 1) - ell * (ell - 1) <= int(k > 0 and ell > 0)
    discrete = sum(discrete_checks(n) for n in (1, 2, 3))
    originals = {}
    for source in border.filenames()[:2]:
        for line in source.read_text(encoding="utf-8").splitlines():
            row = json.loads(line)
            originals[row["n"]] = row
    shifted = {
        r["n"]: r
        for r in map(
            json.loads,
            (NORMALITY / "certificate.jsonl").read_text(encoding="utf-8").splitlines(),
        )
    }
    g_bounds = enclosure(320)
    return dict(
        constants=equilibrium_checks(),
        local_count_pairs=23**2,
        signed_discrete_evaluations=discrete,
        discrete_insertions=6,
        exact_dual_identities=19,
        records=[
            actual_record(n, originals, shifted, g_bounds)
            for n in [1, 2, 4, 6, 8, 10, 12]
        ],
    )


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check", action="store_true", help="compare with the frozen certificate"
    )
    options = parser.parse_args()
    output = json.dumps(run(), indent=2) + "\n"
    if options.check:
        if output != (HERE / "certificate.json").read_text(encoding="utf-8"):
            raise SystemExit("Certificate mismatch")
        print(
            "PASS: equilibrium constants and 57 moments, 529 contact counts, 48 signed evaluations, "
            "6 insertions, 19 dual identities, 14 primitive specializations and 7 common integer lifts."
        )
    else:
        sys.stdout.write(output)
