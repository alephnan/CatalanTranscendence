"""Generate the sampled rational records or check the proof controls.

Use Python 3.10+ with assertions enabled.
"""

import json
import sys
from fractions import Fraction as F
from math import comb, gcd, isqrt, lcm
from pathlib import Path

import bounds
import telescope


def valuation(n):
    assert n != 0
    return (n & -n).bit_length() - 1


def c(i):
    return F(comb(2 * i, i), 4**i)


def f(i):
    return i - i.bit_count()


def w(i):
    return i + f(i)


def graph(n):
    values = [F(0)]
    derivatives = [F(0)]
    for j in range(n - 1):
        ell = F(1, 2*j+1)
        z = values[-1] + ell
        derivatives.append((1+ell) * (derivatives[-1] - 2*ell**2) - 2*ell**2*z)
        values.append((1+ell)*z)
    return [
        [-c(i)/4 * (derivatives[i] if i == j else
                    (values[i] - values[j]) / (i-j)) for j in range(n)]
        for i in range(n)
    ]


def rank(rows):
    a = [row[:] for row in rows]
    s = 0
    for j in range(len(a[0]) if a else 0):
        i = next((i for i in range(s, len(a)) if a[i][j]), None)
        if i is None:
            continue
        a[s], a[i] = a[i], a[s]
        for i in range(s+1, len(a)):
            t = a[i][j] / a[s][j]
            a[i] = [u - t*v for u, v in zip(a[i], a[s])]
        s += 1
    return s


def vectors(matrix, m, degree):
    # Use Q(h)=h^degree in (12).
    r = m-1
    base = [F(comb(r, h)**2 * h**degree) / c(r-h) for h in range(m)]
    v = []
    for i in range(m):
        b = F(1)
        a = F(0)
        for h, x in enumerate(base):
            a += x*b
            b *= F(2*i+1+2*h, 2*h+2)
        v.append((-1)**i * comb(r, i) * a)
    u = [sum(x*y for x, y in zip(row, v)) for row in matrix]
    assert all(x == 0 for x in u[m:])
    return v, u[:m]


def check_spaces():
    total = 0
    for n in range(1, 14):
        matrix = graph(n)
        for m in range(1, n+1):
            d = max(0, 2*m-n)
            assert rank([row[:m] for row in matrix[m:]]) == m-d
            vs = [vectors(matrix, m, i)[0] for i in range(d)]
            assert rank(vs) == d
            total += 1
    print(f"prefixes checked  {total}")


def rational_interval(n):
    # Euler expansion of 1/(1+x^2) against -log(x).
    harmonic, value = F(0), F(0)
    for k in range(n):
        harmonic += F(1, 2*k+1)
        value += harmonic / (2**(k+1) * (2*k+1) * c(k))
    return value, value + F(1, 2**n)


def eta_twice(bits):
    # Direct reduction of the defining series for 2 eta.
    total, k, modulus = 0, 0, 1 << bits
    while w(k) < bits:
        unit = (comb(2*k, k) >> k.bit_count()) * (2*k + 1)**2
        total += (1 << w(k)) * pow(unit, -1, modulus)
        k += 1
    return total % modulus


def lcm_odd(r):
    return lcm(*range(1, 2*r+1, 2))


def integer(x):
    assert x.denominator == 1
    return x.numerator


def common(r):
    v, u = vectors(graph(2*r+1), r+1, 0)
    factor = 2**(2*w(r)+1) * c(r) * lcm_odd(r)**2
    return [(integer(factor*x), integer(factor*y)) for x, y in zip(v, u)]


def odd_savings(pairs):
    r = len(pairs)-1
    cases = [0]*4
    for p in range(max(isqrt(2*r)+1, 3), 2*r+1):
        if any(p % d == 0 for d in range(2, isqrt(p)+1)):
            continue
        for i, (x, y) in enumerate(pairs):
            a = int(i % p > r % p)
            b = int((p-1)//2 < i % p <= (2*r) % p)
            assert gcd(x, y) % p**(a+b) == 0
            cases[2*a+b] += 1
    return cases


def check_endpoints(limit):
    old = (F(1), F(0))
    prev = (F(7, 4), F(13, 8))
    for r in range(limit+1):
        v, u = vectors(graph(2*r+1), r+1, 0)
        pair = tuple((-1)**r * c(r) * x for x in (v[-1], u[-1]))
        if r < 2:
            assert pair == (old, prev)[r]
        else:
            d, q, n = telescope.recurrence(r-1)
            nxt = tuple((q*y+n*x)/d for x, y in zip(old, prev))
            assert nxt == pair
            old, prev = prev, nxt
    print(f"endpoint recurrence through  {limit}")


def check_odd():
    counts = [0]*4
    exact_two = 0
    for r in range(1, 40):
        pairs = common(r)
        counts = [x+y for x, y in zip(counts, odd_savings(pairs))]
        for p in range(3, 2*r+1, 2):
            if p*p <= 2*r or any(p % d == 0 for d in range(2, isqrt(p)+1)):
                continue
            for i, (x, y) in enumerate(pairs):
                if i % p > r % p and (p-1)//2 < i % p <= (2*r) % p:
                    assert gcd(x, y) % p**2 == 0
                    exact_two += bool(gcd(x, y) % p**3)
                    if (r, i, p) == (12, 8, 5):
                        assert gcd(x, y) == 32175
                        assert (x // 25 % 5, y // 25 % 5) == (0, 4)
                        print("overlap (12,8,5)  gcd 32175  residues after /25  (0,4)")
    print("prime tests (neither, extra only, carry only, both)", *counts)
    print("overlap cases exact to two powers", exact_two)
    assert min(counts) > 0


def rate(x, r):
    # Certify the displayed six-decimal truncation of log(x)/r.
    assert x >= 1
    x = F(x)
    k = x.numerator.bit_length()-x.denominator.bit_length()
    if x < 2**k:
        k -= 1
    log = (bounds.log_small(x / 2**k) + k*bounds.log_small(2)) * F(1, r)
    lo, hi = [bounds.decimal(t, 6) for t in (log.lo, log.hi)]
    assert lo == hi
    return lo


def samples(emit):
    records = []
    sizes = (24, 60, 96)
    g_lo, g_hi = rational_interval(16*max(sizes)+128)
    bits = 12*max(sizes)+128
    twice = eta_twice(bits)
    precision = 64
    if not emit:
        print("r   i   primitive log H/r, log |P(G)|/r, -log |P(eta)|_2/r, log content/r")
    for r in sizes:
        pairs = common(r)
        odd_savings(pairs)
        selected = {0, 2*r//3, 2*r//3+1, r}
        maximum = F(0)
        for i, (x, y) in enumerate(pairs):
            assert (-1)**i * x > 0
            lower, upper = sorted((x*g_lo-y, x*g_hi-y))
            assert lower > 0
            expected = 4*r-1-w(i)+3*f(r)+f(2*r-i)-f(r-i) + w(r)+1
            value = (twice*x-2*y) % (1 << bits)
            assert expected+1 < bits and valuation(value)-1 == expected
            assert valuation(x) == 1 + valuation(comb(r, i))
            assert valuation(y) == valuation(x)-1
            maximum = max(maximum, upper / 2**expected)
            if i not in selected:
                continue
            content = gcd(x, y)
            den = (-1)**i * x // content
            num = (-1)**i * y // content
            assert den > 0 and gcd(den, num) == 1
            h = max(den, abs(num))
            a = bounds.floor_scaled(den*g_lo-num, 2**precision)
            b = 1 + bounds.floor_scaled(den*g_hi-num, 2**precision)
            assert b-a == 1 and a*b > 0
            dyadic = expected-valuation(content)
            records.append({
                "r": r, "i": i, "degree": 1, "coefficients_ascending": [-num, den],
                "height": h, "length": den+abs(num), "content": content,
                "value_interval_times_2_pow_64": [a, b], "valuation_at_eta": dyadic,
            })
            if not emit:
                low = rate(F(min(abs(a), abs(b)), 2**precision), r)
                high = rate(F(max(abs(a), abs(b)), 2**precision), r)
                assert low == high
                print(f"{r:2d} {i:3d}  {rate(h,r)}  {low}  {rate(2**dyadic,r)}  {rate(content,r)}")
        if not emit:
            assert maximum < 1
            print(f"  all {r+1} common products < 2^-{(1 // maximum).bit_length()-1}")
    return json.dumps(records, indent=2) + "\n"


def main():
    assert __debug__
    if sys.argv[1:] == ["--emit"]:
        print(samples(True), end="")
        return
    assert len(sys.argv) == 1
    bounds.check()
    telescope.check()
    check_spaces()
    check_endpoints(24)
    check_odd()
    assert samples(False) == Path(__file__).with_name("examples.json").read_text()
    print("all checks passed")


if __name__ == "__main__":
    main()
