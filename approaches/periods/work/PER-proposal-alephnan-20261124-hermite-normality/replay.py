"""Exact finite checks of the Catalan mixed-moment sign and Padé theorems."""
from argparse import ArgumentParser
from fractions import Fraction as Q
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations
import json
from math import gcd, lcm, prod
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Run without -O: the replay uses assertions.")

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3]))
from shared.catalan import enclosure, polynomial_interval

PREVIOUS = HERE.parent / "PER-proposal-alephnan-20261122-beta-grh" / "replay.py"
spec = spec_from_file_location("previous_beta_replay", PREVIOUS)
previous = module_from_spec(spec)
spec.loader.exec_module(previous)
BORDER = HERE.parent / "PER-proposal-alephnan-20261124-pade-large-prime-content"
LIMIT = 8


def det(rows):
    a = [list(map(Q, row)) for row in rows]
    value = Q(1)
    for j in range(len(a)):
        pivot = next((k for k in range(j, len(a)) if a[k][j]), None)
        if pivot is None:
            return Q(0)
        if j != pivot:
            a[j], a[pivot] = a[pivot], a[j]
            value = -value
        value *= a[j][j]
        for k in range(j + 1, len(a)):
            t = a[k][j] / a[j][j]
            for i in range(j + 1, len(a)):
                a[k][i] -= t * a[j][i]
    return value


def vandermonde(xs):
    return prod((b - a for a, b in combinations(xs, 2)), start=Q(1))


def discrete_tests():
    """Both exterior cuts. Evaluate (2) and (3) by finite sums, independently."""
    outer = list(map(Q, [-6, -2, -1, 2, 3, 7]))
    for m, ell in ((2, 1), (3, 2), (4, 1)):
        ncols = m + ell
        inner = [Q(k + 1, ncols + 2) for k in range(ncols + 1)]

        def features(x):
            h = x * sum(1 / (x - t) for t in outer)
            return [x**j for j in range(m)] + [x**j * h for j in range(ell)]

        determinant_sum = weighted_sum = Q(0)
        for xs in combinations(inner, ncols):
            v = vandermonde(xs)
            j_value = det([features(x) for x in xs])
            integral = v * sum(
                vandermonde(ts)**2 * prod(t / prod(x - t for x in xs) for t in ts)
                for ts in combinations(outer, ell))
            assert abs(j_value) == abs(integral) > 0
            determinant_sum += v * j_value
            weighted_sum += v * j_value / prod(1 + x for x in xs)

        def matrix(weight):
            return [[sum(x**i * features(x)[j] * weight(x) for x in inner)
                     for j in range(ncols)] for i in range(ncols)]

        assert determinant_sum == det(matrix(lambda x: 1))
        assert weighted_sum == det(matrix(lambda x: 1 / (1 + x)))
        assert Q(1, 2**ncols) < weighted_sum / determinant_sum < 1


def trim(p):
    while p and p[-1] == 0:
        p.pop()
    return p


def polynomial_value(p, x):
    y = 0
    for a in reversed(p):
        y = y * x + a
    return y


def sturm_counts(p):
    """Count roots in the three open intervals for these endpoint-regular inputs."""
    p = trim(list(map(Q, p)))
    chain = [p, [j*p[j] for j in range(1, len(p))]]
    while len(chain[-1]) > 1:
        a = chain[-2].copy()
        b = chain[-1]
        while len(a) >= len(b):
            degree = len(a) - len(b)
            t = a[-1] / b[-1]
            for j, coeff in enumerate(b):
                a[degree + j] -= t * coeff
            trim(a)
        assert a, "repeated finite root"
        scale = abs(a[-1])
        chain.append([-c / scale for c in a])
    assert p[0] and polynomial_value(p, 1)
    columns = [
        [q[-1] * (-1)**(len(q)-1) for q in chain],
        [q[0] for q in chain],
        [polynomial_value(q, 1) for q in chain],
        [q[-1] for q in chain],
    ]
    changes = []
    for column in columns:
        nonzero = [x > 0 for x in column if x]
        changes.append(sum(a != b for a, b in zip(nonzero, nonzero[1:])))
    return [a - b for a, b in zip(changes, changes[1:])]


def lcm_odd(last):
    return lcm(*range(1, last+1, 2))


def integral_primitive(values):
    scale = lcm(*(Q(v).denominator for v in values))
    ints = [int(v * scale) for v in values]
    divisor = gcd(*ints)
    return [v // divisor for v in ints]


def f_interval(z, terms=256):
    """Positive geometric expansion about the reciprocal of 1+z."""
    r = z / (1 + z)
    plain = log_moment = Q(1)
    power = Q(1)
    total = Q(0)
    for j in range(terms):
        total += power * log_moment
        factor = Q(2*j + 2, 2*j + 3)
        plain *= factor
        log_moment = factor * log_moment + plain / (2*j + 3)
        power *= r
    low = total / (1 + z)
    return low, low + power


def elementary_bounds():
    """Machin's identity and twice the inverse hyperbolic tangent at 1/3."""
    def arctan_interval(x):
        count = 96
        partial = sum((-1)**j * x**(2*j+1) / (2*j+1) for j in range(count))
        return partial, partial + x**(2*count+1) / (2*count+1)

    a, b = arctan_interval(Q(1, 5))
    c, d = arctan_interval(Q(1, 239))
    pi_bounds = 16*a - 4*d, 16*b - 4*c
    x = Q(1, 3)
    count = 96
    log_low = 2 * sum(x**(2*j+1)/(2*j+1) for j in range(count))
    log_high = log_low + 2*x**(2*count+1)/((2*count+1)*(1-x*x))
    return pi_bounds, (log_low, log_high)


def exterior_bounds():
    pi, log_two = elementary_bounds()
    m_bounds = pi[0]**2 / 8, pi[1]**2 / 8
    values = {-1: m_bounds}
    for k in (7, 8):
        root = 2**k
        z = root**2
        small = f_interval(Q(1, z), terms=40)
        values[z] = tuple(small[j]/z + Q(k, 2*root)*pi[j]*log_two[j]
                          for j in (0, 1))
    return values


def interval_sign(bounds):
    lo, hi = bounds
    if lo > 0:
        return 1
    if hi < 0:
        return -1
    raise ArithmeticError("more terms needed to separate the sign")


def outward_interval(low, high):
    """Signed dyadic endpoints, each a multiple of 2**exp."""
    amin = min(abs(low), abs(high))
    exp = amin.numerator.bit_length() - amin.denominator.bit_length() - 12
    unit = Q(2)**exp
    return [int(low // unit), int(-(-high // unit)), exp]


def at_point(polys, z):
    return [polynomial_value(poly, z) for poly in polys]


def certificate(n, diagonal_ref, f_bounds, exterior):
    f = [Q((-1)**k, (2*k + 1)**2) for k in range(3*n + 4)]
    v = [sum(f[i]*f[k-i] for i in range(k+1)) for k in range(len(f))]

    def solve(shift):
        start_c = int(shift)
        end = 3*n + 2 - int(shift)
        rows = [[f[r-j] for j in range(n+1)] + [v[r-j] for j in range(start_c, n+1)]
                for r in range(n+1, end)]
        kernel = previous.kernel_generator(rows)
        b = kernel[:n+1]
        c = [Q(0)] * start_c + kernel[n+1:]
        def term(k):
            return sum(b[j]*f[k-j] + c[j]*v[k-j] for j in range(min(k, n)+1))
        a = [-term(k) for k in range(n+1)]
        assert all(not term(k) for k in range(n+1, end))
        return (a, b, c), term(end)

    diagonal, diagonal_first = solve(False)
    c = diagonal[2]
    assert c[0] and diagonal[0][-1] and diagonal_first
    q = [(-1)**(n-j) * c[n-j] for j in range(n+1)]
    roots = sturm_counts(q)
    assert sum(roots) == n and roots[1] <= 1
    assert q[-1] and polynomial_value(q, -1) and sum(c)
    assert polynomial_value(q, -1) == (-1)**n * sum(c)
    assert list(previous.primitive(at_point(diagonal, 1))) == diagonal_ref

    first_sign = 1 if diagonal_first > 0 else -1
    signs = {z: interval_sign(polynomial_interval(at_point(diagonal, z), bounds))
             for z, bounds in exterior.items()}
    assert signs[-1] == first_sign * (-1)**(3*n+2)
    positive_zero = diagonal[0][-1] * diagonal_first < 0
    assert signs[4**7] == first_sign
    assert signs[4**8] == first_sign * (-1 if positive_zero else 1)

    polys, first = solve(True)
    assert first and polys[2][0] == 0
    full = integral_primitive([v for poly in polys for v in poly])
    integer_polys = [full[i*(n+1):(i+1)*(n+1)] for i in range(3)]
    specialized = at_point(integer_polys, 1)
    d = gcd(*specialized)
    primitive = list(previous.primitive(specialized))
    norm = sum(map(abs, primitive))
    assert sum(map(abs, specialized)) == norm * d
    scale = Q(primitive[-1], at_point(polys, 1)[len(primitive)-1])
    t_value = scale * first
    D = lcm_odd(6*n+3)**2 * lcm_odd(3*n+1)**2
    assert (t_value * d * D).denominator == 1
    for z, bounds in f_bounds.items():
        pz = at_point(polys, z)
        lo, hi = polynomial_interval(pz, bounds)
        denom = first * z**(3*n+1)
        ratio = sorted((lo / denom, hi / denom))
        assert (1+z)**(-2*n-1) < ratio[0] <= ratio[1] < 1

    lo, hi = polynomial_interval(primitive, enclosure(256))
    assert lo * hi > 0
    assert min(abs(lo), abs(hi)) > abs(t_value) / 2**(2*n+1)
    assert max(abs(lo), abs(hi)) < abs(t_value)
    return dict(n=n, diagonal_reversed_roots=roots,
                diagonal_extra_zero_interval=[4**7, 4**8] if positive_zero else [],
                shifted_order=3*n+1,
                primitive_ascending=primitive, degree=len(primitive)-1,
                height=max(map(abs, primitive)), l1=norm,
                value_dyadic=outward_interval(lo, hi),
                first_taylor=[t_value.numerator, t_value.denominator],
                full_specialization_gcd=d)


def main():
    parser = ArgumentParser()
    parser.add_argument("--check", action="store_true")
    opts = parser.parse_args()
    discrete_tests()
    z_bounds = {z: f_interval(z) for z in [Q(1, 2), Q(1), Q(2)]}
    refs = [json.loads(row)["ascending"] for row in
            (BORDER / "certificate-01-08.jsonl").read_text().splitlines()]
    exterior = exterior_bounds()
    records = [certificate(n, refs[n-1], z_bounds, exterior) for n in range(1, LIMIT+1)]
    output = "".join(json.dumps(r, separators=(",", ":")) + "\n" for r in records)
    if opts.check:
        assert output == (HERE / "certificate.jsonl").read_text(encoding="utf-8")
        print(f"PASS: 3 two-cut determinant checks; {LIMIT} principal-branch diagonal classifications and "
              f"{LIMIT} shifted kernels; {3*LIMIT} strict positive-argument bounds.")
    else:
        print(output, end="")


if __name__ == "__main__":
    main()
