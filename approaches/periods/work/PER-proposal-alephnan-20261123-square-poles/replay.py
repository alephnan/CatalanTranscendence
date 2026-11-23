"""Replay the square-series denominator calculations using exact rational arithmetic."""
from fractions import Fraction as Q
from math import comb, gcd, lcm
from pathlib import Path
import sys


def convolve(left, right):
    """Ordinary product of two series truncated after the same index."""
    return [sum((left[i] * right[n-i] for i in range(n+1)), Q(0))
            for n in range(len(left))]


def series(last):
    a = [Q(1, 2*j+1) for j in range(last+1)]
    f = [value**2 for value in a]
    square = convolve(f, f)
    second = convolve(a, a)
    fourth = convolve(second, second)
    dilated = [a[j//3] if j % 3 == 0 else Q(0) for j in range(last+1)]
    mixed = convolve(convolve(second, a), dilated)
    return square, fourth, mixed


def diagonal(h, n):
    if n < 0 or n % (2*h):
        return Q(0)
    return Q(1, (n//h+1)**4)


def entry(values, n):
    return values[n] if n >= 0 else Q(0)


def residue(value, p):
    """Reduce p^4 * value mod p. A deeper denominator fails this check."""
    scaled = p**4 * value
    return scaled.numerator * pow(scaled.denominator, -1, p) % p


def check_window(p):
    last = 3*p + 2
    square, fourth, mixed = series(last)
    first_seed = first_optimal = None
    for n in range(last+1):
        raw = square[n] - diagonal(1, n)
        rows = [raw]
        expected = [Q(2, 9)*(n == 2*p-1) + Q(2, 25)*(n == 3*p-1)]
        for j in range(3):
            rows.append(entry(fourth, n-j))
            expected.append(Q(n == 2*p-2+j) + Q(4, 3)*(n == 3*p-2+j))
        for j in range(3):
            rows.append(entry(mixed, n-j))
            expected.append(Q(n == 3*p-3+j))
        for actual, weight in zip(rows, expected):
            assert residue(actual - weight / p**4, p) == 0, (p, n, weight)
        seed = raw - Q(2, 9)*entry(fourth, n-1) + Q(22, 9)*mixed[n]
        optimal = raw - Q(2, 9)*entry(fourth, n-1) + Q(22, 9)*entry(mixed, n-2)
        if first_seed is None and residue(seed, p):
            first_seed = n
        if first_optimal is None and residue(optimal, p):
            first_optimal = n

    assert first_seed == 3*p-3
    assert first_optimal == (None if p == 47 else 3*p-1)
    failure = first_optimal if first_optimal is not None else "none through cutoff"
    return f"p={p}: 7 residue columns, n=0..{last}; seed={first_seed}; optimal={failure}"


def primitive_weight(h):
    return sum((Q(1, (a*(2*h-a))**2) for a in range(1, 2*h, 2)
                if gcd(a, 2*h-a) == 1), Q(0))


def ray(h, n):
    return diagonal(h, n-h+1)


def corrected(square_value, k, weights, n):
    removed = sum(weights[h]*ray(h, n) for h in range(1, k+1))
    restored = (-1)**(k+1) * sum((-1)**(h-1)*weights[h] for h in range(1, k+1))
    return square_value - removed + restored*ray(k+2, n)


def check_rays(p, largest):
    last = (largest+1)*p-1
    f = [Q(1, (2*j+1)**2) for j in range(last+1)]
    square = convolve(f, f)
    weights = {h: primitive_weight(h) for h in range(1, largest+2)}
    count = 0
    exceptional = []
    for k in range(1, largest+1):
        boundary = (k+1)*p-1
        for n in range(boundary):
            value = corrected(square[n], k, weights, n)
            assert (value*p**2).denominator % p != 0, (k, p, n)
            count += 1
        value = corrected(square[boundary], k, weights, boundary)
        assert ((value - weights[k+1]/p**4)*p**2).denominator % p != 0
        if weights[k+1].numerator % p == 0:
            exceptional.append(k)
        else:
            assert residue(value, p) != 0
    return (f"p={p}: K=1..{largest}; {count} coefficients have v_p >= -2; "
            f"{largest-len(exceptional)} sharp boundaries; exceptional K={exceptional}")


def check_exception():
    k, p = 3, 137
    n = (k+1)*p-1
    weights = {h: primitive_weight(h) for h in range(1, k+2)}
    direct = sum(Q(1, ((2*i+1)*(2*(n-i)+1))**2) for i in range(n+1))
    value = corrected(direct, k, weights, n)
    assert weights[4] == Q(548, 11025)
    assert (value*p**3).denominator % p != 0
    assert (value*p**2).denominator % p == 0
    return f"K=3, p={p}: exceptional boundary n={n} has v_p=-3"


def check_general(p):
    # The fourth and mixed products have opposite weights in the same offset.
    # The diagonal terms deliberately give contributions in several offsets.
    degree = 6
    last = degree*p+2
    square, fourth, mixed = series(last)
    small_square, small_fourth, small_mixed = series(degree)
    c = {0: Q(1), 2: Q(3, 5)}
    w = {1: Q(1)}
    z = {2: Q(-1)}
    b = {(1, 0): Q(-1), (2, 1): Q(-2, 9), (3, 3): Q(-7, 5)}

    def actual(n):
        value = 2*(n == 0) + Q(3, (2*n+1)**2)
        for coefficients, values in ((c, square), (w, fourth), (z, mixed)):
            value += sum(a*entry(values, n-j) for j, a in coefficients.items())
        return value + sum(a*diagonal(h, n-j) for (h, j), a in b.items())

    checks = 0
    for k in range(1, degree+1):
        for r in range(-3, 3):
            predicted = (c.get(r+1, 0) * entry(small_square, k-1)
                         + w.get(r+2, 0) * entry(small_fourth, k-2)
                         + z.get(r+3, 0) * entry(small_mixed, k-3))
            for (h, j), a in b.items():
                if j == r+h and k % h == 0 and (k//h) % 2:
                    predicted += a*Q(1, (k//h)**4)
            assert residue(actual(k*p+r) - predicted/p**4, p) == 0, (p, k, r)
            checks += 1
    return f"p={p}: mixed polynomial family, {checks} coefficient congruences"


def check_substitution(p):
    # phi=z^2*C(z), where the Catalan-number series satisfies C=1+z*C^2.
    # Compute actual integer coefficients of successive powers by multiplication.
    k = 2
    first = (k+1)*p-1
    degree = 2*first
    weights = {h: primitive_weight(h) for h in range(1, k+2)}
    f = [Q(1, (2*j+1)**2) for j in range(first+1)]
    square = convolve(f, f)
    terms = [corrected(value, k, weights, n) for n, value in enumerate(square)]
    catalan = [comb(2*j, j)//(j+1) for j in range(degree-1)]
    power = [1]
    composed = [Q(0)]*(degree+1)
    for i, term in enumerate(terms):
        for j, coefficient in enumerate(power):
            composed[2*i+j] += term*coefficient
        if i < first:
            limit = degree-2*(i+1)
            power = [sum(power[a]*catalan[j-a] for a in range(min(j+1, len(power))))
                     for j in range(limit+1)]
    assert all((p**3*value).denominator % p for value in composed[:-1])
    assert residue(composed[-1], p) == residue(terms[-1], p) != 0
    multiple = 1
    for n, value in enumerate(composed):
        multiple = lcm(multiple, 2*n+1, max(1, 2*n))
        assert (value*multiple**4).denominator == 1
    return f"p={p}: algebraic substitution of order 2, first v_p=-4 at n={degree}; lcm upper bound checked"


def report():
    lines = [check_window(p) for p in (7, 13, 17, 47)]
    assert Q(8, 3) - (Q(2, 9) + Q(146, 675)) == Q(1504, 675)
    lines.append("endpoint discrepancy = 1504/675")
    lines.extend(check_rays(p, 6) for p in (17, 19, 23, 29, 31, 37))
    lines.append(check_exception())
    lines.extend(check_general(p) for p in (17, 23, 31))
    lines.extend(check_substitution(p) for p in (11, 13))
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("run without -O so exact assertions are enabled")
    output = report()
    if sys.argv[1:] == ["--check"]:
        expected = Path(__file__).with_name("certificate.txt").read_text(encoding="utf-8")
        if expected != output:
            raise SystemExit("certificate.txt differs from the replay")
    elif sys.argv[1:]:
        raise SystemExit("usage: python -B replay.py [--check]")
    print(output, end="")
