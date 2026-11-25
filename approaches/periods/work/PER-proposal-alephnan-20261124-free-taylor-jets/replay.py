"""Exact author checks for the odd-prime Taylor propagation criterion."""
from argparse import ArgumentParser
from fractions import Fraction as Q
from itertools import combinations
from math import comb, lcm
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run without -O, since the replay uses assertions.")

HERE = Path(__file__).resolve().parent
GRID = 120_000
LOG_SCALE = 10**8


def valuation(x, p):
    if not x:
        return float("inf")
    z = Q(x)
    v = 0
    for value, step in ((abs(z.numerator), 1), (z.denominator, -1)):
        while value % p == 0:
            value //= p
            v += step
    return v


def det(matrix):
    rows = [list(map(Q, row)) for row in matrix]
    result = Q(1)
    for col in range(len(rows)):
        pivot = next((i for i in range(col, len(rows)) if rows[i][col]), None)
        if pivot is None:
            return Q(0)
        if pivot != col:
            rows[col], rows[pivot] = rows[pivot], rows[col]
            result = -result
        v = rows[col][col]
        result *= v
        for i in range(col+1, len(rows)):
            ratio = rows[i][col] / v
            for j in range(col+1, len(rows)):
                rows[i][j] -= ratio*rows[col][j]
    return result


def pascal_checks():
    """All derivative row sets, including omissions below and above the target."""
    count = 0
    for degree in range(1, 10):
        for k in range(1, degree + 2):
            for indices in combinations(range(degree+1), k):
                matrix = [[comb(c, b) for c in range(degree-k+1, degree+1)]
                          for b in indices]
                value = det(matrix)
                assert valuation(value, 11) == valuation(value, 13) == 0
                count += 1
    return count


def sharp_weights():
    """Saturate (1) on individual polynomial weights with several row subsets."""
    examples = 0
    for p in (11, 13):
        T = Q(1, p*p)
        for degree, fixed in ((5, (0, 3)), (6, (1, 2, 5)), (7, (0, 4, 6)),
                              (8, (2, 5, 7, 8))):
            k = len(fixed)
            columns = list(range(degree-k, degree+1))
            rows = [[comb(c, b) for c in columns] for b in fixed]
            cof = [(-1)**i * det([row[:i]+row[i+1:] for row in rows])
                   for i in range(len(columns))]
            # The first cofactor is a p-unit. The higher polynomial
            # coefficients contain exactly the grading needed for the equations.
            coeff = [cof[i] * p**(2*i) for i in range(len(columns))]
            assert all(valuation(v, p) >= 0 for v in coeff)
            def derivative(b):
                return sum(v*comb(c, b)*T**(c-b) for c, v in zip(columns, coeff) if c >= b)
            assert all(derivative(b) == 0 for b in fixed)
            for a in range(degree+1):
                if a not in fixed:
                    assert valuation(derivative(a), p) == 2*k - 2*(degree-a)
                    examples += 1
    return examples


def multiply(a, b, degree):
    return [sum(a[i]*b[j-i] for i in range(max(0, j-len(b)+1), min(j+1, len(a))))
            for j in range(degree+1)]


def catalan_series(degree):
    f = [Q(1)]
    for j in range(1, degree+1):
        f.append(sum(Q((-1)**i*comb(j-1, i-1), (2*i+1)**2)
                     for i in range(1, j+1)) / 2**j)
    return f


def catalan_checks():
    """Test (1) on genuine jets of integer polynomials in the Catalan germ."""
    degree = 55
    f = catalan_series(degree)
    total = rebates = 0
    for m, s in ((4, 4), (7, 3), (9, 5)):
        clearing = lcm(*(x.denominator for x in f[:m]))
        # P = (clearing * (X - truncation of f through m-1))**s.
        # Translation u=1+y is integral. No height target is assumed in this local test.
        tail = [Q(0)]*m + f[m:]
        powers = [[Q(1)] + [Q(0)]*degree]
        for _ in range(s):
            powers.append(multiply(powers[-1], tail, degree))
        jets = [[clearing**s * comb(s, b) * v for v in powers[s-b]] for b in range(s+1)]
        orders = [(s-b)*m for b in range(s+1)]
        for b, order in enumerate(orders):
            assert all(v == 0 for v in jets[b][:order]) and jets[b][order]
        for p in (13, 17, 19, 23, 29):
            ell = (p-1)//2
            for a in range(s+1):
                for r in range(degree+1):
                    weight = r+a*ell
                    if p*p <= 2*max(weight, ell)+1:
                        continue
                    matched = [b for b, bound in enumerate(orders)
                               if b != a and 0 <= weight-b*ell < bound]
                    grade = 2*len(matched) - 2*min(s-a, r//ell)
                    assert valuation(jets[a][r], p) >= grade
                    total += 1
                    rebates += int(jets[a][r] != 0 and bool(matched) and r >= ell)
    return total, rebates


def log_interval(x):
    """Rational bounds on the natural logarithm, for x >= 1."""
    x = Q(x)
    assert x >= 1
    power = x.numerator.bit_length() - x.denominator.bit_length()
    if Q(2)**power > x:
        power -= 1
    def unit_log(z):
        t = (z-1)/(z+1)
        n = 18
        partial = 2*sum(t**(2*j+1)/(2*j+1) for j in range(n))
        return partial, partial + 2*t**(2*n+1)/((2*n+1)*(1-t*t))
    a, b = unit_log(Q(2))
    c, d = unit_log(x / 2**power)
    return power*a+c, power*b+d


def entropy_tangents():
    """The nonnegative relative entropy bounds H(x) by each cross-entropy."""
    points = {Q(1, 2**k) for k in range(1, 20)}
    points.update(Q(k, 64) for k in range(1, 33))
    def upper(value):
        q = log_interval(value)[1] * LOG_SCALE
        return -(-q.numerator // q.denominator)
    return [(upper(1/q), upper(1/(1-q))) for q in sorted(points)]


def certified_rates(s, lam, h, tangents):
    """Use grid bisections; every accepted update verifies a strict rational inequality."""
    scale = lcm(*range(1, s+1))
    lengths = [0] + [scale//j for j in range(1, s+1)]
    rates = [int(GRID*lam)]*2 + [0]*(s-1)
    assert Q(rates[0], GRID) == lam and (GRID*h).denominator == 1
    threshold = int(GRID*h) * LOG_SCALE
    updates = 0
    def valid(a, candidate):
        # Search below 1/2, where E_* is binary entropy. The tangent bound is
        # scaled up by GRID*LOG_SCALE. All other terms in this test are integers.
        entropy = min(candidate*l + (GRID-candidate)*r for l, r in tangents)
        incoming = sum((rates[b]-candidate)*lengths[a-b] for b in range(a)
                       if rates[b] > candidate)
        outgoing = sum((candidate-rates[b])*lengths[b-a] for b in range(a+1, s+1)
                       if candidate > rates[b])
        return 4*(incoming-outgoing)*LOG_SCALE > scale*(threshold+entropy)
    for _ in range(6):
        for order in (range(2, s+1), range(s, 1, -1)):
            for a in order:
                lo, hi = rates[a], GRID//2
                while hi > lo+1:
                    mid = (lo+hi)//2
                    if valid(a, mid):
                        lo = mid
                    else:
                        hi = mid
                if lo > rates[a]:
                    assert valid(a, lo)
                    rates[a] = lo
                    updates += 1
    return rates, updates


def x_log_x(x):
    if x == 0:
        return Q(0), Q(0)
    if x < 1:
        lo, hi = log_interval(1/x)
        return -x*hi, -x*lo
    lo, hi = log_interval(x)
    return x*lo, x*hi


def projection_upper(z):
    """Upper bound on B(z) using monotone sides for each log term."""
    return (x_log_x(1+z)[1] - x_log_x(1-z)[0] - 2*x_log_x(z)[0]
            - 2*z*log_interval(Q(4))[0]) / 2


def rank_certificates(s, lam, h):
    """Check every translated leading-row position and all targets 0..14."""
    scale = lcm(*range(1, s+1))
    lengths = [0] + [scale//j for j in range(1, s+1)]
    bins = 50
    max_update = 18
    # Use h+7/10 for every full-length translated Taylor prefix.
    arch = int(GRID*(h+Q(7, 10)))
    assert Q(arch, GRID) == h+Q(7, 10)
    margin = None
    updates = 0
    for i in range(bins):
        left, right = Q(i, bins), Q(i+1, bins)
        t0 = (lam-right)*GRID
        assert t0.denominator == 1
        rates = [int(t0), int(t0)] + [0]*(s-1)
        for _ in range(2):
            for order in (range(2, max_update+1), range(max_update, 1, -1)):
                for a in order:
                    def valid(x):
                        ins = sum((rates[b]-x)*lengths[a-b] for b in range(a)
                                  if rates[b] > x)
                        outs = sum((x-rates[b])*lengths[b-a] for b in range(a+1, s+1)
                                   if x > rates[b])
                        return 4*(ins-outs) > arch*scale
                    lo, hi = rates[a], GRID
                    while hi-lo > 1:
                        mid = (lo+hi)//2
                        if valid(mid):
                            lo = mid
                        else:
                            hi = mid
                    if lo > rates[a]:
                        assert valid(lo)
                        rates[a] = lo
                        updates += 1
        # B'(z) changes sign at 1/sqrt(17). The maximum on a straddling
        # interval is asinh(1/4)<1/4; on the other intervals use the closer end.
        if 17*right**2 <= 1:
            arch_first = projection_upper(right)
        elif 17*left**2 >= 1:
            arch_first = projection_upper(left)
        else:
            arch_first = Q(1, 4)
        for a in range(2, 15):
            gain = Q(4, GRID)*sum(Q(rates[b], a-b) for b in range(a))
            diff = gain - h - arch_first
            margin = diff if margin is None else min(margin, diff)
    assert margin > Q(1, 200)
    return int(margin*1_000_000), updates


def run():
    rows = [f"Pascal unit minors tested at 11 and 13: {pascal_checks()}",
            f"Exact sharp weight valuations: {sharp_weights()}"]
    count, rebates = catalan_checks()
    rows.append(f"Catalan jet valuations: {count}; nonzero refund tests with ell <= r: {rebates}")
    assert rebates > 0
    tangents = entropy_tangents()
    for s, lam, h in ((65, Q(19, 12), Q(7, 10)), (76, Q(3, 2), Q(627, 1000))):
        rates, updates = certified_rates(s, lam, h, tangents)
        final = max(a for a, val in enumerate(rates) if val)
        assert all(rates[:final+1])
        rows.append(f"s={s}: {updates} strict updates; last positive derivative={final}; scale={GRID}")
        rows.append("Numerators for derivative indices 2 through last: " +
                    " ".join(str(x) for x in rates[2:final+1]))
        margin, extra = rank_certificates(s, lam, h)
        rows.append(f"50 translated bins, {extra} certified updates; 650 projected rank "
                    f"tests through derivative 14; minimum gap > {margin}/1000000")
    return "\n".join(rows) + "\n"


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--check", action="store_true")
    opts = parser.parse_args()
    output = run()
    if opts.check:
        assert output == (HERE / "output.txt").read_text(encoding="utf-8")
        print("PASS: prime weights, Catalan series and exact Taylor-rate updates.")
    else:
        print(output, end="")
