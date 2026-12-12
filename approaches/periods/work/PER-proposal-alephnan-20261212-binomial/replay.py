"""Exact controls for the two-interval moment pencil. Python 3.10+."""

from argparse import ArgumentParser
from fractions import Fraction as Q
from functools import cache
from hashlib import sha256
import json
from math import ceil, comb, floor, gcd, isqrt, lcm, log, prod

# r, s, q for rho + r H + s K + q S.
CASES = ((0, 0, 0), (-2, 5, 2), (4, Q(-5, 2), 0))
SIZES = (8, 16, 32)


def chi(j):
    return (0, 1, 0, -1)[j % 4]


def step(n):
    return Q(chi(n) - (2 * chi(n // 2) if n % 2 == 0 else 0), n) if n else Q(0)


@cache
def seed(limit):
    v = [Q(0), Q(-1, 2), Q(1, 4), Q(-11, 18)]
    for j in range(4, limit + 1):
        v.append(((j-4)*v[j-4] - 2*step(j-2) - (step(j)+step(j-4))/2) / j)
    for j in range(1, min(128, limit) + 1):
        right = -step(j)/2
        for k in range(j-2, 0, -2):
            right -= (1 if (j-k) % 4 == 0 else 2) * step(k)
        assert j*v[j] == right
    return tuple(v[:limit+1])


def eighth(n):
    return 2*(-1)**(n//4) if n % 4 == 0 else 0


@cache
def companion(n):
    twice_sixth = (2, 1, -1, -2, -1, 1)[n % 6]
    fourth = (1, 0, -1, 0)[n % 4]
    twice_fifth = 4 if n % 5 == 0 else -1
    h = Q(4*((-1)**n - eighth(n)) + 3*twice_sixth - 2*fourth, 4*n*n)
    k = Q(10*(-1)**n - 5*twice_fifth + 3*twice_sixth + 4*fourth, 10*n*n)

    def sine(j):
        return Q(eighth(j) - (1, 0, -1, 0)[j % 4] - (-1)**j, j) if j else Q(0)

    return h, k, (sine(n+1) - sine(n-1))/2


def moments(limit, r, s, q, sign=1):
    v = [Q(q)]
    for j, value in enumerate(seed(limit)[1:], start=1):
        h, k, z = companion(j)
        v.append(sign*value + r*h + s*k + q*z)
    return v


def prime_list(bound):
    return [p for p in range(2, bound+1) if all(p % j for j in range(2, isqrt(p)+1))]


def residue(x, p):
    return x.numerator * pow(x.denominator, -1, p) % p


def valuation(z, p):
    assert z
    e = 0
    while z % p == 0:
        z //= p
        e += 1
    return e


def check_prefix(case, limit=1800):
    r, s, q = case
    v = moments(limit, r, s, q)
    compressed = {sig: moments(limit, r, s, 0, sig) for sig in (-1, 1)}
    rank_start = [next(j for j, x in enumerate(compressed[sig]) if x)
                  for sig in (1, -1)]
    prefix = [1]
    for x in v[1:]:
        prefix.append(lcm(prefix[-1], x.denominator))
    checked = thresholds = 0
    for p in prime_list(limit+1):
        if p < 7:
            continue
        start = next((j for j, d in enumerate(prefix) if d % p == 0), None)
        if p+2 <= limit:
            assert p-1 <= start <= p+2
            if q:
                assert start == p-1
        h, ph = 1, p
        while ph <= limit:
            t = compressed[chi(p)**h]
            first = next((j for j in range(1, p) if residue(t[j], p)), None)
            if first and first*ph <= limit:
                assert prefix[first*ph] % (ph*ph) == 0
                assert prefix[first*ph-1] % (ph*ph) != 0
                thresholds += 1
            for j in range(ph, min(limit, (p-1)*ph)+1):
                rhs = residue(t[j//ph], p) if j % ph == 0 else 0
                assert residue(v[j]*ph*ph, p) == rhs
                checked += 1
            h, ph = h+1, ph*p
    return rank_start, thresholds, checked, [log(prefix[j])/j for j in (450, 900, 1800)]


def determinant(rows):
    """Fraction-free elimination. The input is used as workspace."""
    previous = sign = 1
    for i in range(len(rows)-1):
        if not rows[i][i]:
            j = next((k for k in range(i+1, len(rows)) if rows[k][i]), None)
            if j is None:
                return 0
            rows[i], rows[j] = rows[j], rows[i]
            sign *= -1
        pivot = rows[i]
        for row in rows[i+1:]:
            entry = row[i]
            for j in range(i+1, len(row)):
                row[j], rem = divmod(row[j]*pivot[i] - entry*pivot[j], previous)
                assert rem == 0
        previous = pivot[i]
    return sign * rows[-1][-1]


def coefficients(indices, v):
    """Interpolate in the falling factorial basis, then remove all content."""
    n = len(indices)
    rows = [[v[i+j]+v[abs(i-j)] for i in indices] for j in indices]
    mult = [lcm(*(x.denominator for x in row)) for row in rows]
    matrix = [[int(x*d) for x in row] for row, d in zip(rows, mult)]

    def at(x):
        a = [row[:] for row in matrix]
        for j in range(n):
            a[j][j] += (2 if indices[j] == 0 else 1)*mult[j]*x
        return determinant(a)

    samples = [at(x) for x in range(n+1)]
    coeffs = [0]*(n+1)
    basis = [1]
    for j in range(n+1):
        for k, y in enumerate(basis):
            coeffs[k] += y*samples[0]
        samples = [Q(b-a, j+1) for a, b in zip(samples, samples[1:])]
        basis = [b-j*a for a, b in zip(basis+[0], [0]+basis)]
    assert all(x.denominator == 1 for x in coeffs)
    coeffs = list(map(int, coeffs))
    assert coeffs[-1] == (2 if 0 in indices else 1)*prod(mult)
    assert sum(x*(-3)**j for j, x in enumerate(coeffs)) == at(-3)
    content = gcd(*coeffs)
    return [x//content for x in coeffs], Q(prod(mult), content)


@cache
def constants(bits):
    """Euler's geometric expansion and Machin's identity at fixed precision."""
    unit = 1 << bits
    a = h = unit
    b = k = unit
    low, high = 0, 1
    for j in range(bits):
        if j:
            num, den = 2*j, 2*j+1
            a = a*num//den
            b = -((-b*num)//den)
            h += unit//den
            k -= (-unit)//den
        low += (a*h) >> (bits+j+1)
        high -= (-b*k) >> (bits+j+1)

    def atan(d):
        power, j, res = d, 0, 0
        while power <= unit:
            den = (2*j+1)*power
            res += ((-1)**j*unit)//den
            j, power = j+1, power*d*d
        return res-1, res+j+1

    s, t = atan(5), atan(239)
    p, q = 16*s[0]-4*t[1], 16*s[1]-4*t[0]
    assert 0 < p < q
    return (low, high), (p*p//unit, -((-q*q)//unit))


def enclose(poly, ab, bits):
    lo = hi = 0
    unit = 1 << bits
    for c in reversed(poly):
        bounds = [x*y for x in ab for y in (lo, hi)]
        lo = c*unit + min(bounds)//unit
        hi = c*unit - ((-max(bounds))//unit)
    assert lo*hi > 0 and (hi-lo)*10**15 < abs(lo)
    return lo, hi


def witness(n, case, indices=None):
    r, s, q = case
    b = Q(r, 24) + Q(s, 60)
    v = moments(2*n-2, r, s, q)
    if indices is None:
        indices = list(range(n))
    poly, mult = coefficients(indices, v)
    assert gcd(*poly) == 1 and poly[-1] == (2 if 0 in indices else 1)*mult
    bits = 3*n*n+180
    g, pi2 = constants(bits)
    candidates = [x+b*y for x in g for y in pi2]
    xx = (floor(min(candidates)), ceil(max(candidates)))
    at_target = enclose(poly, xx, bits)
    assert at_target[0] > 0
    cert = dict(n=n, indices=indices, r=str(r), s=str(s), q=str(q), b=str(b), coefficients=poly,
                multiplier=str(mult), height=max(map(abs, poly)), length=sum(map(abs, poly)),
                degree=len(poly)-1, denominator_bits=bits, at_target=at_target,
                at_G=enclose(poly, g, bits))
    return cert, mult


def log_interval(x, terms=100):
    y = (x-1)/(x+1)
    assert abs(y) < 1
    val = 2*sum(y**(2*j+1)/(2*j+1) for j in range(terms))
    err = 2*abs(y)**(2*terms+1)/((2*terms+1)*(1-y*y))
    return val-err, val+err


def energy():
    d = 10**12
    l = Q(isqrt(2*d*d), d)
    u = l+Q(1, d)
    assert l*l < 2 < u*u
    assert log_interval(4/(2+u))[0] > Q(158, 1000)
    lower = (9*log_interval(l/4)[0]+4*log_interval((2-u)/4)[0]
             + 6*log_interval(l*(2+l))[0])/25
    assert lower > -Q(304, 1000)
    # On the left arc J is linear between knots, while sin(t) >= sqrt(2)/2.
    assert Q(2, 5)*Q(22, 7) < l

def rank_mod(a, p):
    r = 0
    a = [row[:] for row in a]
    for j in range(len(a)):
        k = next((i for i in range(r, len(a)) if a[i][j] % p), None)
        if k is None:
            continue
        a[r], a[k] = a[k], a[r]
        unit = pow(a[r][j], -1, p)
        for row in a[r+1:]:
            if row[j]:
                c = row[j]*unit % p
                row[j:] = [(x-c*y) % p for x, y in zip(row[j:], a[r][j:])]
        r += 1
    return r


def spectrum(cert, mult):
    n, poly = cert["n"], cert["coefficients"]
    r, s, q = (Q(cert[k]) for k in ("r", "s", "q"))
    raw = moments(2*n-2, r, s, q)
    chosen = cert["indices"]
    size = len(chosen)
    tests = 0
    for p in prime_list(2*n):
        if p < 7 or 2*n > (p-1)*p:
            continue
        m = [residue(y*p*p, p) for y in raw]
        t = moments(2*n//p+1, r, s, 0, chi(p))
        a = [[(m[i+j]+m[abs(i-j)])*(pow(2, -1, p) if i == 0 else 1) % p
              for j in chosen] for i in chosen]
        for b in range(1, (p+1)//2):
            indices = [abs(b+p*z) for z in range(-n, n+1) if abs(b+p*z) < n]
            index = {v: k for k, v in enumerate(chosen)}
            for i, left in enumerate(indices):
                for j, right in enumerate(indices):
                    if left in index and right in index:
                        assert a[index[left]][index[right]] == residue(t[abs(i-j)], p)
        # Rank of the nth or any higher power counts nonzero eigenvalues,
        # including algebraic multiplicities. The block at zero is included.
        power = 1
        while power < n:
            cols = list(zip(*a))
            a = [[sum(x*y for x, y in zip(row, col)) % p for col in cols] for row in a]
            power *= 2
        count = rank_mod(a, p)
        cost = valuation(mult.numerator, p)
        assert cost >= 2*count
        assert valuation(poly[size-count], p) == cost-2*count
        if size == n and p > n and residue(t[1], p) == 0:
            first = next((i for i, y in enumerate(raw) if y.denominator % p == 0), None)
            assert cost == (2*n-1-first if first is not None else 0)
        tests += 1
    return tests


def central_gram():
    # Check the same integral by translating to 2+2cos(t) and using
    # the coefficients of the series in Theorem 1.
    for r, s, q in CASES + ((2, -5, 33), (-4, Q(5, 2), 33)):
        n = 10
        v = moments(2*n, r, s, q)
        poly, mult = coefficients(list(range(n)), v)
        for x in (-5, 0, 2, 31):
            a = [comb(2*j, j)*(v[0]+x) +
                 2*sum(comb(2*j, j-i)*v[i] for i in range(1, j+1)) for j in range(2*n)]
            d = lcm(*(z.denominator for z in a))
            t = determinant([[int(d*a[i+j]) for j in range(n)] for i in range(n)])
            assert Q(t, d**n)*Q(4, 2**n)*mult == sum(z*x**i for i, z in enumerate(poly))


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--records", action="store_true", help="emit the full JSON witnesses")
    args = parser.parse_args()
    all_records, primes = [], 0
    energy()
    central_gram()
    for case in CASES:
        start, powers, congruences, rates = check_prefix(case)
        if not args.records:
            print("r,s,q", *(str(x) for x in case), "k+,k-", *start)
            print("prefix 450 900 1800", *(f"{x:.6f}" for x in rates))
            print("even thresholds", powers, "residues", congruences)
            print(" n    cost      decay    log(P_n(x_b))/n^2    log(length)/n^2")
        for n in SIZES:
            record, mult = witness(n, case)
            all_records.append(record)
            primes += spectrum(record, mult)
            cost = (log(mult.numerator)-log(mult.denominator))/n**2
            size = (log(record["at_target"][1])-record["denominator_bits"]*log(2))/n**2
            length = log(record["length"])/n**2
            if not args.records:
                print(f"{n:2}  {cost:.6f}  {cost-size:.6f}        {size:.6f}             {length:.6f}")
    # Remove one residue class modulo four. Cycle the position including
    # the constant column, where the leading coefficient changes.
    for row, case in enumerate(CASES):
        if not args.records:
            print("delete indices congruent to", row, "mod 4 in case", row+1)
            print(" n    cost      decay    log(P(x_b))/n^2")
        for n in SIZES:
            keep = [j for j in range(n) if j % 4 != row]
            record, mult = witness(n, case, keep)
            all_records.append(record)
            primes += spectrum(record, mult)
            cost = (log(mult.numerator)-log(mult.denominator))/n**2
            size = (log(record["at_target"][1])-record["denominator_bits"]*log(2))/n**2
            if not args.records:
                print(f"{n:2}  {cost:.6f}  {cost-size:.6f}        {size:.6f}")
    data = json.dumps(all_records, sort_keys=True, separators=(",", ":"))
    if args.records:
        print(data)
    else:
        print("Spectra and primitive scale checks:", primes)
        print("Real bounds: 0.158 < D_E < 0.304")
        print("Records SHA256 (no terminal newline):", sha256(data.encode()).hexdigest())


if __name__ == "__main__":
    main()
