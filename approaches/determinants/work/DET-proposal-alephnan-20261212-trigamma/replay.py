"""Replay the classification and exact finite primitive checks. Python 3.10+."""

import argparse
import hashlib
import json
from functools import cache
from fractions import Fraction as Q
from itertools import combinations
from math import factorial, gcd, isqrt, lcm, log


def profile(a, b):
    q = lcm(a.denominator, b.denominator)
    theta = [min(r * a % 1 or Q(1), r * b % 1 or Q(1))
             for r in range(q) if gcd(r, q) == 1]
    return sum(1 / t + t / (1 + t) for t in theta) / len(theta)


def classification():
    # log(2) = 2 atanh(1/3), bounding the tail by a geometric sum.
    low = 2 * sum(Q(1, j * 3**j) for j in range(1, 25, 2))
    high = low + Q(9, 4 * 25 * 3**25)
    assert Q(693147, 10**6) < low < high < Q(693148, 10**6)
    low, high = Q(9, 2) * low, Q(9, 2) * high
    assert sum(Q(1, j) for j in range(1, 11)) + Q(1, 4) > high
    candidates = set()
    for h in range(2, 11):
        rate = profile(Q(1, h), Q(1))
        assert rate < low or rate > high
        if rate < low:
            candidates.add(h)
    assert candidates == {2, 3, 4, 5}
    poles = sorted({Q(i, j) for j in range(1, 6) for i in range(1, j + 1)})
    passed, failed = [], []
    for a, b in combinations(poles, 2):
        rate = profile(a, b)
        assert rate < low or rate > high
        if rate < low:
            passed.append((a, b))
        else:
            failed.append(rate)
    expected = [(a, b) for a, b in combinations(poles, 2)
                if b == 1 or {a.denominator, b.denominator} == {2, 3}]
    assert passed == expected and len(passed) + len(failed) == 45
    assert min(failed) == Q(265, 84)
    assert profile(Q(1, 4), Q(3, 4)) == Q(21, 5)
    assert profile(Q(1, 4), Q(1, 2)) == Q(49, 15)
    assert profile(Q(1, 4), Q(1)) == Q(313, 105)
    return passed


def determinant(matrix):
    """Integer Bareiss with row pivoting. The input is overwritten."""
    n = len(matrix)
    if n == 0:
        return 1
    sign = previous = 1
    for j in range(n - 1):
        if not matrix[j][j]:
            k = next((k for k in range(j + 1, n) if matrix[k][j]), None)
            if k is None:
                return 0
            matrix[k], matrix[j] = matrix[j], matrix[k]
            sign = -sign
        row = matrix[j]
        for i in range(j + 1, n):
            target = matrix[i]
            for k in range(j + 1, n):
                target[k], rem = divmod(
                    row[j] * target[k] - row[k] * target[j], previous)
                assert rem == 0
        previous = row[j]
    return sign * matrix[-1][-1]


def rational_det(matrix):
    den = lcm(*(x.denominator for row in matrix for x in row))
    return Q(determinant([[int(x * den) for x in row] for row in matrix]),
             den**len(matrix))


def prefix(a, n, d):
    out = [Q(0)]
    for i in range(n):
        out.append(out[-1] + (a + i)**(-d))
    return out


def pencil(a, b, n, s, t):
    def sums(d):
        u, v = prefix(a, n + s, d)[s:], prefix(b, n + t, d)[t:]
        return [x - y for x, y in zip(u, v)]
    f, e = sums(1), sums(2)
    return [[-e[i] if i == j else (f[i] - f[j]) / (i - j)
             for j in range(n)] for i in range(n)]


def interpolation_check():
    """Compare det M(X) det C with det D(X) by exact evaluation."""
    count = 0
    for n in range(1, 7):
        for a, b, s, t in [(Q(1, 4), Q(1), 0, 0),
                           (Q(2, 5), Q(3, 7), 2, 0),
                           (Q(1, 2), Q(2, 3), 0, 1)]:
            base = pencil(a, b, n, s, t)
            u = prefix(a, n + s, 2)[s:]
            v = prefix(b, n + t, 2)[t:]
            c = [[1 / (b + t + j - a - s - i) for j in range(n)]
                 for i in range(n)]
            dc = rational_det(c)
            for z in range(n + 1):
                dm = rational_det([[x + z * (i == j) for j, x in enumerate(row)]
                                   for i, row in enumerate(base)])
                dd = rational_det([[x * (z - u[i] + v[j])
                                    for j, x in enumerate(row)]
                                   for i, row in enumerate(c)])
                assert dm * dc == dd
                count += 1
    return count


def primitive(matrix, rows, cols):
    common = set(rows) & set(cols)
    d = len(common)
    m = len(rows)
    den = lcm(*(matrix[i][j].denominator for i in rows for j in cols))
    base = [[int(matrix[i][j] * den) for j in cols] for i in rows]
    diag = [(rows.index(i), cols.index(i)) for i in common]

    def evaluate(x):
        mat = [row[:] for row in base]
        for i, j in diag:
            mat[i][j] += den * x
        return determinant(mat)

    # Newton interpolation in the falling factorial basis.
    diffs = [evaluate(x) for x in range(d + 1)]
    p, basis = [0] * (d + 1), [1]
    for i in range(d + 1):
        coeff, remainder = divmod(diffs[0], factorial(i))
        assert not remainder
        for j, x in enumerate(basis):
            p[j] += coeff * x
        basis = [x - i * y for x, y in zip([0] + basis, basis + [0])]
        diffs = [b - a for a, b in zip(diffs, diffs[1:])]
    assert p[-1] and evaluate(-1) == sum(c * (-1)**i for i, c in enumerate(p))
    content = gcd(*p) * (1 if p[-1] > 0 else -1)
    p = [c // content for c in p]
    assert gcd(*p) == 1 and p[-1] > 0
    return p, Q(den**m, content)


def valuation(value, p):
    assert value
    exponent = 0
    while value % p == 0:
        value //= p
        exponent += 1
    return exponent


def prime_checks(a, b, n, s, t, m, matrix, multiplier):
    """Test (A5) and full equality when all active blocks are units."""
    limit = 4 * (n + max(s, t))
    checked, exact = [], []
    for p in range(isqrt(limit) + 1, limit + 1):
        if any(p % i == 0 for i in range(2, isqrt(p) + 1)):
            continue
        r = pow(p, -1, 4)
        ha = p * (a * r % 1 or 1) - a - s
        hb = p * (b * r % 1 or 1) - b - t
        if min(ha, hb) < 0:
            continue
        classes = [list(range(h, n, p)) for h in range(min(p, n))]
        active = [indices for indices in classes
                  if len(indices) > 1 or indices[0] > min(ha, hb)]
        z = len(classes) - len(active)
        val = (valuation(multiplier.denominator, p)
               - valuation(multiplier.numerator, p))
        assert val >= -2 * (n - z)
        checked.append(p)
        if m == n:
            def mod(x):
                return x.numerator * pow(x.denominator, -1, p) % p

            if all(determinant([[mod(p * p * matrix[i][j]) for j in block]
                                for i in block]) % p for block in active):
                assert val == -2 * (n - z)
                exact.append(p)
    return checked, exact


def ceildiv(a, b):
    return -((-a) // b)


def scaled_arctan(d, unit):
    """Enclose unit * arctan(1/d) using the alternating tail."""
    j, power, value, sign = 1, d, 0, 1
    while j * power <= unit:
        value += (sign * unit) // (j * power)
        j, power, sign = j + 2, power * d * d, -sign
    return value - 1, value + j // 2 + 1


@cache
def scaled_constants(bits):
    unit = 1 << bits
    a, b = scaled_arctan(5, unit)
    c, d = scaled_arctan(239, unit)
    lower, upper = 16 * a - 4 * d, 16 * b - 4 * c
    assert lower > 0
    pi2 = (lower**2 // unit, ceildiv(upper**2, unit))
    # C_k = int (1-x^2)^k dx and D_k with an extra factor -log x.
    cl = cu = dl = du = unit
    gl = gu = unit // 2
    for k in range(1, bits):
        cl = 2 * k * cl // (2 * k + 1)
        cu = ceildiv(2 * k * cu, 2 * k + 1)
        dl = (2 * k * dl + cl) // (2 * k + 1)
        du = ceildiv(2 * k * du + cu, 2 * k + 1)
        gl += dl >> (k + 1)
        gu += ceildiv(du, 1 << (k + 1))
    return pi2, (gl, gu + 1)


def scaled_target(a, b, bits):
    # T(a) = u*pi^2+v*G in the four cases.
    weights = {Q(1, 4): (Q(1), 8), Q(3, 4): (Q(1), -8),
               Q(1, 2): (Q(1, 2), 0), Q(1): (Q(1, 6), 0)}
    up, vp = weights[a]
    uq, vq = weights[b]
    u, v = up - uq, vp - vq
    pi2, g = scaled_constants(bits)
    corners = [u * x + v * y for x in pi2 for y in g]
    return min(corners) // 1, -(-max(corners) // 1)


def horner(coeff, arg, bits):
    unit = 1 << bits
    left = right = 0
    for c in reversed(coeff):
        values = [v * x for v in (left, right) for x in arg]
        left = c * unit + min(values) // unit
        right = c * unit + ceildiv(max(values), unit)
    return left, right


def finite(a, b, n, deleted):
    s, t = (isqrt(n), 1) if deleted else (0, 0)
    # A genuinely nonprincipal minor, including a common omission.
    rows = [i for i in range(n) if not deleted or i not in (1, n - 1)]
    cols = [i for i in range(n) if not deleted or i not in (0, n - 1)]
    matrix = pencil(a, b, n, s, t)
    coeff, mult = primitive(matrix, rows, cols)
    tested, exact = prime_checks(a, b, n, s, t, len(rows), matrix, mult)
    bits = 7 * n * n + 160
    target = scaled_target(a, b, bits)
    left, right = horner(coeff, target, bits)
    assert left * right > 0 and (right - left) << 48 < abs(left)
    data = dict(a=str(a), b=str(b), n=n, s=s, t=t, rows=rows, cols=cols,
                multiplier=str(mult), degree=len(coeff) - 1,
                primitive_ascending=coeff, height=max(map(abs, coeff)),
                l1=sum(map(abs, coeff)), denominator=1 << bits,
                target_numerators=target, primitive_value_numerators=[left, right],
                primes_A5=tested, primes_A5_equality=exact)
    return data


def show(data, details):
    raw = json.dumps(data, sort_keys=True, separators=(',', ':'))
    if details:
        print(raw)
        return
    a, b, n = data['a'], data['b'], data['n']
    s, t, m, d = data['s'], data['t'], len(data['rows']), data['degree']
    k = Q(data['multiplier'])
    scale = (log(abs(k.numerator)) - log(k.denominator)) / n**2
    margin = (log(data['denominator'])
              - log(abs(data['primitive_value_numerators'][0]))) / n**2
    hash_value = hashlib.sha256(raw.encode('ascii')).hexdigest()
    print(f'{a:>3} {b:>3} {n} {s} {t} {m:2} {d:2} {scale:.6f} '
          f'{scale + margin:.6f} {margin:+.6f} {hash_value}')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--details', action='store_true',
                        help='Emit exact finite records as JSON lines.')
    details = parser.parse_args().details
    passed = classification()
    checks = interpolation_check()
    if not details:
        print('Passing pairs among the 45 with denominators at most five')
        print(' '.join(f'({a},{b})' for a, b in passed))
        print(f'Exact divided-difference evaluations checked = {checks}')
        print('  a   b  n s t  m  d logscale  decay    margin    SHA256')
    tested = exact = 0
    for a, b, deleted in [(Q(1, 4), Q(1), False), (Q(3, 4), Q(1), False),
                          (Q(1, 4), Q(1, 2), False),
                          (Q(1, 4), Q(3, 4), False),
                          (Q(1, 4), Q(1), True)]:
        for n in (12, 18, 24):
            data = finite(a, b, n, deleted)
            tested += len(data['primes_A5'])
            exact += len(data['primes_A5_equality'])
            show(data, details)
    if not details:
        print(f'Prime tests for (A5) = {tested}, including {exact} for equality')


if __name__ == '__main__':
    main()
