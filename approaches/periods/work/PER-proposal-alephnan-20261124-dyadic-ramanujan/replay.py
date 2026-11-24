"""Replay the dyadic reflection, recurrence and prime bands with exact arithmetic."""
import argparse
import math
from fractions import Fraction
from pathlib import Path


def digit_sum(n):
    return n.bit_count()


def valuation_2(x):
    num, den = x.as_integer_ratio()
    if num == 0:
        raise ValueError("zero has no finite valuation")
    return (num & -num).bit_length() - (den & -den).bit_length()


def residue(x, modulus):
    return x.numerator * pow(x.denominator, -1, modulus) % modulus


def moments(limit):
    return [Fraction(4**j, (2*j + 1)*math.comb(2*j, j)) for j in range(limit+1)]


def recurrence(first, second, limit):
    values = [None, Fraction(first), Fraction(second)]
    for n in range(3, limit+1):
        num = (4-32*(n-1)**2)*values[-1] - 256*(n-2)**2*values[-2]
        values.append(num/n**2)
    return values


def odd_primes(bound):
    return [p for p in range(3, bound+1, 2)
            if all(p % k for k in range(3, math.isqrt(p)+1, 2))]


def checks():
    nmax = 256
    bits = 8*nmax + 10
    limit = bits
    cs = moments(limit)
    modulus = 1 << bits
    # For both target series the omitted terms vanish modulo 2^bits.
    assert 2*(limit+1)-digit_sum(limit+1) > bits
    twice_ramanujan = sum(residue(c/(2*j+1), modulus) for j, c in enumerate(cs)) % modulus
    twice_companion = -sum(residue(c*c, modulus) for c in cs) % modulus
    assert twice_ramanujan == twice_companion
    # Independent truncated Taylor translation. Already c[256] is zero modulo 2^256.
    small = 1 << 256
    for k in range(33):
        translated = sum(math.comb(j,k)*residue(cs[j], small) for j in range(k,256))
        assert (translated+(-1)**k*residue(cs[k], small)) % small == 0

    us, vs = recurrence(1,-3,nmax), recurrence(-2,14,nmax)
    for n in range(1,nmax+1):
        assert valuation_2(vs[n]) == 2*digit_sum(n)-1
        expected = 8*n-5-2*digit_sum(n)-2*digit_sum(n-1)
        difference = (residue(2*us[n]/vs[n],modulus)-twice_ramanujan) % modulus
        assert valuation_2(difference) == expected+1 < bits
    n = 40000
    large_prediction = 8*n-5-2*digit_sum(n)-2*digit_sum(n-1)

    ts = [Fraction(0)]
    for j in range(nmax):
        ts.append(ts[-1]+cs[j]/(2*(2*j+1)))
    primes = odd_primes(2*nmax)
    prime_cases = 0
    for n in range(1,nmax+1):
        difference = (residue(2*ts[n],modulus)-twice_ramanujan) % modulus
        assert valuation_2(difference) == 2*n-digit_sum(n)
        assert valuation_2(ts[n]) == -1
        assert math.lcm(*range(1,2*n+1))**2 % ts[n].denominator == 0
        for p in primes:
            if p*p <= 2*n or p > 2*n-1:
                continue
            k = ((2*n-1)//p + 1)//2
            lhs = residue(p*p*ts[n],p)
            rhs = (-1)**((p-1)//2)*residue(ts[k],p)
            assert (lhs-rhs) % p == 0
            prime_cases += 1
    # For N=17, p=11 sees K=2 and numerator(T_2)=11.
    assert ts[2] == Fraction(11,18) and residue(11**2*ts[17],11) == 0
    assert ts[17].denominator % 11**2 != 0
    result = [
        f"2 eta mod 2^64 = {twice_ramanujan % (1<<64)}",
        f"Ramanujan and companion series agree modulo 2^{bits} after doubling",
        "33 Taylor reflection coefficients matched modulo 2^256",
        f"original recurrence and Ramanujan tail valuations checked through n={nmax}",
        f"v2(error) at n=40000 from the proved formula = {large_prediction}",
        f"exact reduced-denominator divisibility tests = {nmax}",
        f"prime band congruences with p^2>2N = {prime_cases}",
        "finite exceptional cancellation at N=17, p=11, K=2",
        "N | reduced denominator bits | exact Ramanujan dyadic error valuation",
    ]
    for n in (8,16,32,64,128,256):
        result.append(f"{n} | {ts[n].denominator.bit_length()} | {2*n-digit_sum(n)-1}")
    return "\n".join(result)+"\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare with committed output")
    args = parser.parse_args()
    actual = checks()
    if args.check and actual != Path(__file__).with_name("certificate.txt").read_text():
        raise SystemExit("certificate mismatch")
    print(actual,end="")
