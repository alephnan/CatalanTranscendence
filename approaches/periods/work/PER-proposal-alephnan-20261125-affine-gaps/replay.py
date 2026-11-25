"""Verify the local arithmetic, finite quotient tests, and gap constants."""

from argparse import ArgumentParser
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from math import comb, floor, gcd, isqrt, lcm
from pathlib import Path

from certificate import coefficient_certificate, det3, triangular
from vertical import check_cells


def valuation(n, p):
    if n == 0:
        raise ValueError("valuation of zero")
    if p == 2:
        return (n & -n).bit_length() - 1
    count = 0
    while n % p == 0:
        n //= p
        count += 1
    return count


@lru_cache(maxsize=None)
def halfbin(a, q):
    value = F(1)
    for j in range(1, a + 1):
        value *= F(2 * (j + q) - 1, 2 * j)
    return value


@lru_cache(maxsize=None)
def harmonics(s, q):
    if not q:
        return F(0)
    return harmonics(s, q - 1) + F((-1) ** (q - 1), (2 * q - 1) ** s)


@lru_cache(maxsize=None)
def high(M, A, B, shift):
    weights = [comb(M, q) * halfbin(A, q + shift) * halfbin(B, q + shift)
               for q in range(M + 1)]
    return (sum(weights), *(sum(w * harmonics(s, q + shift)
                                  for q, w in enumerate(weights)) for s in (1, 2)))


def minor(left, right):
    return left[0] * right[-1] - left[-1] * right[0]


def small_quotients():
    unshifted = shifted = 0
    for M in range(1, 30):
        for A in range(M + 1):
            B = M - A
            assert minor(high(M, A, B, 0), high(M, A, B, 1))
            unshifted += 1
        for A in range(M):
            B = M - A - 1
            assert minor(high(M, A + 1, B, 0), high(M - 1, A, B, 1))
            shifted += 1
    assert minor(high(1, 1, 0, 1), high(1, 0, 0, 1))
    return unshifted, shifted


@lru_cache(maxsize=None)
def primes_to(n):
    sieve = bytearray([1]) * (n + 1)
    sieve[:2] = bytes(2)
    for p in range(2, isqrt(n) + 1):
        if sieve[p]:
            sieve[p*p::p] = bytes((n - p*p)//p + 1)
    return [p for p in range(2, n + 1) if sieve[p]]


@lru_cache(maxsize=None)
def odd_lcm(m):
    return lcm(*range(1, 2*m, 2))


def row(m, b):
    a = m - b
    L = odd_lcm(m)
    w = comb(2*a, a) * comb(2*b, b)
    weights = [w]
    for k in range(m):
        w, rem = divmod(w * (m - k) * (2*k + 2*a + 1) * (2*k + 2*b + 1),
                        (k + 1) * (2*k + 1)**2)
        assert not rem
        weights.append(w)
    content = gcd(*weights)
    content >>= valuation(content, 2)
    W = sum(weights)
    unit = (1 << valuation(W, 2)) * content
    tail = W
    A1 = A2 = 0
    for k, w in enumerate(weights[:-1]):
        tail -= w
        d = L // (2*k + 1)
        signed_tail = (-1)**k * tail
        A1 += signed_tail * d
        A2 += signed_tail * d*d
    assert W % unit == A1 % unit == (2*A2) % unit == 0
    return W // unit, A1 // unit, (2*A2) // unit


def modf(x, p):
    x = F(x)
    return x.numerator * pow(x.denominator, -1, p) % p


def determinant3(rows):
    a, b, c = rows
    return (a[0]*(b[1]*c[2] - b[2]*c[1]) - a[1]*(b[0]*c[2] - b[2]*c[0])
            + a[2]*(b[0]*c[1] - b[1]*c[0]))


def digit_checks():
    counts = dict.fromkeys(("no carry", "one low carry", "two high digits"), 0)
    for m in (40, 54, 80, 108, 144, 180, 240):
        L = odd_lcm(m)
        for b in range((m+2)//3, m//2 + 1):
            a = m-b
            U, V, P = row(m, b)
            for p in primes_to(2*m):
                if p*p <= 4*m + 1 or p <= 2*m//7 or p == 2:
                    continue
                M, u = divmod(m, p)
                A, i = divmod(a, p)
                B, j = divmod(b, p)
                h = (p-1)//2
                if max(M, A, B) >= h:
                    continue
                chi = (-1)**h
                reduced = (U % p, V*chi*pow(L//p, -1, p) % p,
                           P*chi*pow(2*(L//p)**2, -1, p) % p)
                if i+j == u:
                    kind = "no carry"
                    signed = [high(M, A, B, 0)]
                    if u > h:
                        signed.append(high(M, A, B, 1))
                    if max(i, j) > h:
                        signed = [high(M, A, B, 1)]
                elif u > h:
                    kind = "two high digits"
                    signed = [high(M, A, B, 1)]
                else:
                    signed = [high(M-1, A, B, 1)]
                    if min(i, j) <= h:
                        kind = "one low carry"
                        signed.append(high(M, A + (i > h), B + (j > h), 0))
                    else:
                        kind = "two high digits"
                basis = [tuple(modf(v, p) for v in w) for w in signed]
                if len(basis) == 1:
                    assert all((basis[0][r]*reduced[s]-basis[0][s]*reduced[r]) % p == 0
                               for r, s in combinations(range(3), 2))
                else:
                    assert determinant3([*basis, reduced]) % p == 0
                counts[kind] += 1
    return counts


def smith(rows):
    divisors = gcd(*(minor(a, b) for a, b in combinations(rows, 2)))
    exponent = valuation(divisors, 2)
    odd = divisors >> exponent
    return exponent, odd


def content_floor(left, right, cutoff):
    points = {F(1), F(cutoff)}
    for j in range(2, 2*cutoff + 1):
        points.add(F(j, 2))
    for j in range(1, cutoff):
        for endpoint in (j/right, j/(1-left)):
            if 1 < endpoint < cutoff:
                points.add(endpoint)
    points = sorted(points)
    area = F(0)
    for a, b in zip(points, points[1:]):
        x = (a+b)/2
        t = x.numerator//x.denominator
        if x-t < F(1, 2) and t-floor(right*x)-floor((1-left)*x) >= 1:
            area += 1/a - 1/b
    return area


def log2_bounds():
    x = F(1, 3)
    terms = 24
    left = 2*sum(x**(2*j+1)/(2*j+1) for j in range(terms))
    right = left + 2*x**(2*terms+1)/((2*terms+1)*(1-x*x))
    return left, right


def log_bounds(x):
    y = (x-1)/(x+1)
    terms = 100
    left = 2*sum(y**(2*j+1)/(2*j+1) for j in range(terms))
    return left, left + 2*y**(2*terms+1)/((2*terms+1)*(1-y*y))


def gap_checks():
    N = 24
    intervals = [(F(1, 3)+F(i, 6*N), F(1, 3)+F(i+1, 6*N)) for i in range(N)]
    c = min(content_floor(a, b, 24) for a, b in intervals)
    assert c > F(4285, 10000)
    ll, ul = log2_bounds()
    A = F(2246, 1000) + 9*ul/8 - c
    B = F(221, 200) - 9*ul/8 + c
    C = 3*ll
    mu = 8/(4-2/ll)
    rho = (B+C)/A
    R = mu*A/C
    upper_natural = (R-1)/(R-1/rho)
    log_R = log_bounds(R)[1]
    upper_log = log_R/(log_R+log_bounds(rho)[0])
    assert rho > F(109, 100)
    assert upper_natural < F(99, 100)
    assert upper_log < F(963, 1000)
    print(f"uniform content lower bound {c.numerator}/{c.denominator}")
    print("wide strip: different-slope gap exceeds 1.09; upper natural density < 0.99; "
          "upper logarithmic density < 0.963")

    cap = F(782, 1000)
    denom = F(2, 3)
    duration = (cap+denom)/(2*ll)
    inner_gap = (B+2*ll)/(cap+denom-C/mu)
    outer_gap = (B+C)/cap
    outer_duration = mu*cap/C
    assert outer_duration < inner_gap**2
    log_duration = log_bounds(duration)[1]
    log_inner = log_bounds(inner_gap)[0]
    log_outer = log_bounds(outer_gap)[0]
    log_cap = max(j*log_duration/(j*log_duration+(j-1)*log_inner+log_outer)
                  for j in (1, 2))
    natural_cap = max((1-1/duration)*sum((duration*inner_gap)**(-i) for i in range(j))
                      /(1-1/(outer_gap*duration**j*inner_gap**(j-1))) for j in (1, 2))
    assert natural_cap < F(76, 1000) and log_cap < F(45, 1000)
    print("actual lifts with normalizer exponent <= 0.782: upper natural density < 0.076; "
          "upper logarithmic density < 0.045")


def run():
    u, s = small_quotients()
    print(f"nonzero rational high minors: unshifted {u}, shifted {s}, exceptional 1")
    print("direct Lucas row checks:", digit_checks())
    deficient, exponent = check_cells(high, determinant3)
    print(f"three-coordinate rank-two cells {len(deficient)}/116; "
          f"odd vertical index log rate {exponent}")
    print("m profiles v2(projected) odd(projected) v2(vertical) "
          "excluded power of two reduction steps")
    for m in (32, 64, 96, 120, 180, 256, 360, 512, 768, 1024):
        data = [row(m, b) for b in range((m+2)//3, m//2+1)]
        t, odd = smith(data)
        # Put the projected coordinates first to read off their vertical fiber.
        basis = []
        for u, v, p in data:
            basis = triangular([*basis, (u, p, v)])
        pindex = basis[0][0]*basis[1][1]
        assert pindex == (1 << t)*odd
        if m <= 96:
            assert abs(det3(basis)) == gcd(*(det3(triple) for triple in combinations(data, 3)))
        certified, steps = coefficient_certificate(data, odd_lcm(m))
        print(m, len(data), t, odd, valuation(basis[2][2], 2), certified, steps)
    gap_checks()


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--check", action="store_true")
    if parser.parse_args().check:
        from contextlib import redirect_stdout
        from io import StringIO
        stream = StringIO()
        with redirect_stdout(stream):
            run()
        expected = Path(__file__).with_name("output.txt").read_text()
        if stream.getvalue() != expected:
            raise SystemExit("replayed output differs")
        print(expected, end="")
    else:
        run()
