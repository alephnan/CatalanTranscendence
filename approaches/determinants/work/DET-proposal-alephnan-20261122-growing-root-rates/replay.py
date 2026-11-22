"""Exact finite controls for the growing-rank-r Hankel theorem (standard library)."""
from argparse import ArgumentParser
from fractions import Fraction as Q
from itertools import product
from math import gcd, isqrt, lcm
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT))
from shared.catalan import enclosure, polynomial_interval

NODES = (Q(1), Q(1, 4))
TRIPLE = (Q(1), Q(1, 2), Q(1, 4))


def det_int(matrix):
    """Fraction-free determinant with row pivoting and exact-division checks."""
    a = [row[:] for row in matrix]
    divisor = sign = 1
    for k in range(len(a) - 1):
        if not a[k][k]:
            pivot_row = next((i for i in range(k + 1, len(a)) if a[i][k]), None)
            if pivot_row is None:
                return 0
            a[k], a[pivot_row] = a[pivot_row], a[k]
            sign = -sign
        pivot = a[k][k]
        for i in range(k + 1, len(a)):
            for j in range(k + 1, len(a)):
                a[i][j], remainder = divmod(a[i][j] * pivot - a[i][k] * a[k][j], divisor)
                if remainder:
                    raise ArithmeticError("nonexact Bareiss division")
            a[i][k] = 0
        divisor = pivot
    return sign * a[-1][-1] if a else 1


def det_q(matrix):
    row_scales = [lcm(*(x.denominator for x in row)) for row in matrix]
    a = [[int(x * d) for x in row] for row, d in zip(matrix, row_scales)]
    denominator = 1
    for d in row_scales:
        denominator *= d
    return Q(det_int(a), denominator)


def det_naive(matrix):
    """Independent tiny control: recursive cofactor expansion."""
    if not matrix:
        return Q(1)
    return sum((-1)**j * x * det_naive([row[:j] + row[j+1:] for row in matrix[1:]])
               for j, x in enumerate(matrix[0]))


def pencil(n, x, nodes):
    tail = x
    row = []
    for k in range(2 * n - 1):
        row.append(tail * sum(z**k for z in nodes))
        tail = Q(1, (2*k + 1)**2) - tail
    return [[row[i+j] for j in range(n)] for i in range(n)]


def interpolate(values):
    """Interpolate at 0, 1, ..., d using exact forward differences."""
    ans = [Q(0)] * len(values)
    basis = [Q(1)]
    k = 0
    while values:
        for i, b in enumerate(basis):
            ans[i] += values[0] * b
        values = [y-x for x, y in zip(values, values[1:])]
        k += 1
        basis = [x / k for x in (Q(0), *basis)]
        for i in range(k):
            basis[i] -= (k-1) * basis[i+1]
    return ans


def evaluate(poly, x):
    result = Q(0)
    for a in reversed(poly):
        result = a + x * result
    return result


def primitive(poly):
    d = lcm(*(x.denominator for x in poly))
    integers = [int(d*x) for x in poly]
    c = gcd(*integers)
    scale = c if integers[-1] > 0 else -c
    return [a // scale for a in integers]


def decimal_floor(x, places):
    return x.numerator * 10**places // x.denominator


def scientific(x, significant=9):
    """Outward decimal endpoints as (integer significand, shared exponent)."""
    if x <= 0:
        raise ValueError("expected positive interval endpoint")
    e = len(str(x.numerator)) - len(str(x.denominator))
    if x < Q(10)**e:
        e -= 1
    return decimal_floor(x / Q(10)**e, significant - 1), e - significant + 1


def outward(low, high):
    if not 0 < low <= high:
        raise ArithmeticError("expected a positive resolved interval")
    m, e = scientific(low)
    m2 = -((-high / Q(10)**e).__floor__())
    return f"[{m},{m2}]*10^{e}"


def quadratic_gaps(p, bounds, value_bounds):
    """Exact outward intervals for G minus each quadratic root."""
    c, b, a = p
    discriminant = b*b - 4*a*c
    if discriminant <= 0:
        raise ArithmeticError("quadratic has no two simple real roots")
    scale = 10**105
    d = isqrt((discriminant * scale**2) // a**2)
    # S = 2G+b/a is the sum of the two gaps, and sqrt(D)/a is
    # their difference. Recover the small gap by their product.
    large_lo = bounds[0] + Q(b, 2*a) + Q(d, 2*scale)
    large_hi = bounds[1] + Q(b, 2*a) + Q(d+1, 2*scale)
    if not 0 < large_lo <= large_hi:
        raise ArithmeticError("larger gap unresolved")
    small_lo = value_bounds[0] / (a*large_hi)
    small_hi = value_bounds[1] / (a*large_lo)
    if not 0 < small_lo <= small_hi < large_lo:
        raise ArithmeticError("smaller gap unresolved or overlaps larger gap")
    return (small_lo, small_hi), (large_lo, large_hi)


def check_small():
    checks = 0
    # Cofactors exercise pivoting, the determinant degree, and a third
    # independent evaluation at a noninteger argument.
    for nodes, n in product(((Q(1),), NODES, TRIPLE), range(1, 5)):
        d = min(n, len(nodes))
        poly = interpolate([det_q(pencil(n, Q(x), nodes)) for x in range(d+1)])
        if poly[-1] <= 0:
            raise ArithmeticError("wrong leading sign or rank")
        for x in (Q(-1, 3), Q(0), Q(3, 2), Q(2)):
            matrix = pencil(n, x, nodes)
            if not det_q(matrix) == det_naive(matrix) == evaluate(poly, x):
                raise ArithmeticError("independent cofactor/interpolation mismatch")
            checks += 1
    # A two-node closed form exposes every factor of the n=2 leading term.
    if interpolate([det_q(pencil(2, Q(x), NODES)) for x in range(3)])[-1] != Q(9, 16):
        raise ArithmeticError("n=2 leading coefficient is not 9/16")
    return checks


def reduce_q(x, p):
    return x.numerator * pow(x.denominator, -1, p) % p


def prime_window(n, poly, leading):
    """Check the smaller-block identity and its height test at every sampled prime."""
    q = lcm(*(a.denominator for a in poly))
    primes = [p for p in range(2*n+1, 4*n-4)
              if all(p % k for k in range(2, isqrt(p)+1))]
    raw = [p for p in primes if q % p == 0]
    leading_primes = [p for p in primes if leading % p == 0]
    undecided = []
    for p in primes:
        s = (p+1)//2 - n + 1
        m = n - s
        small = interpolate([det_q(pencil(s, Q(x), NODES)) for x in range(3)])
        residues = [reduce_q(a, p) for a in small]
        scalar = (-1)**(m*(m-1)//2)*pow(5*pow(4, -1, p), m, p)
        if [reduce_q(p**(2*m)*a, p) for a in poly] != [scalar*u % p for u in residues]:
            raise ArithmeticError(f"prime-block mismatch at n={n}, p={p}")
        if any(residues):
            if q % p**(2*m) or q % p**(2*m+1) == 0:
                raise ArithmeticError("wrong raw denominator exponent")
            if (leading % p == 0) != (residues[-1] == 0):
                raise ArithmeticError("wrong leading coefficient divisibility")
        else:
            undecided.append(p)
    return raw, leading_primes, undecided


def replay():
    lines = [f"independent cofactor/interpolation checks: {check_small()}"]
    g_bounds = enclosure(512)
    grid_scale = 10**105
    lo = decimal_floor(g_bounds[0], 105)
    hi = decimal_floor(g_bounds[1], 105) + 1
    bounds = Q(lo, grid_scale), Q(hi, grid_scale)
    lines.append(f"G in [{lo},{hi}]/10^105")
    lines.append("n: ascending primitive coefficients; l1 norm")
    for n in (2, 3, 4, 5, 6, 8, 10, 12, 16, 20, 24):
        poly = interpolate([det_q(pencil(n, Q(x), NODES)) for x in range(3)])
        if poly[-1] <= 0 or det_q(pencil(n, Q(-2, 3), NODES)) != evaluate(poly, Q(-2, 3)):
            raise ArithmeticError(f"rank/interpolation mismatch n={n}")
        p = primitive(poly)
        height = sum(map(abs, p))
        exact_values = polynomial_interval(p, bounds)
        # p'(x)>0 on the interval if the endpoint is to the right
        # of the vertex. Then evaluating endpoints sharpens Horner.
        if 2*p[2]*bounds[0] + p[1] <= 0:
            raise ArithmeticError(f"monotonicity not certified n={n}")
        p_low, p_high = (evaluate(p, g) for g in bounds)
        if not 0 < exact_values[0] <= p_low <= p_high <= exact_values[1]:
            raise ArithmeticError(f"evaluations inconsistent n={n}")
        small, large = quadratic_gaps(p, bounds, (p_low, p_high))
        lines.append(f"{n}: {','.join(map(str, p))}; {height}")
        lines.append(f"  P(G) {outward(p_low, p_high)}; "
                     f"score {outward(height*p_low, height*p_high)}")
        lines.append(f"  smaller gap {outward(*small)}; larger gap {outward(*large)}")
        raw, leading_primes, undecided = prime_window(n, poly, p[-1])
        lines.append(f"  primes in (2n,4n-5] with raw poles: {raw}; "
                     f"dividing the primitive leading coefficient: {leading_primes}; "
                     f"zero smaller polynomial modulo p: {undecided}")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    result = replay()
    if args.check:
        if result != Path(__file__).with_name("certificate.txt").read_text(encoding="utf-8"):
            raise SystemExit("certificate does not match")
        print("PASS: exact growing-rank-r certificate replay.")
    else:
        print(result, end="")
