"""Exact checks for the ratio of two dyadically vanishing Euler cutoffs."""

import argparse
from fractions import Fraction as Q
from math import comb, factorial, prod
from pathlib import Path
import sys

PACKAGE = Path(__file__).resolve().parent
sys.path.insert(0, str(PACKAGE.parents[3]))
from shared.catalan import enclosure, polynomial_interval


def v2(x):
    x = Q(x)
    if not x:
        raise ValueError('zero has no finite valuation')
    return ((abs(x.numerator) & -abs(x.numerator)).bit_length()
            - (x.denominator & -x.denominator).bit_length())


def odd_residue(x, modulus):
    assert x.denominator % 2
    return x.numerator * pow(x.denominator, -1, modulus) % modulus


def explicit_jets(limit):
    a = [Q(1)]
    b = [Q(1)]
    c = [Q(1)]
    h = Q(0)
    t = Q(1)
    for j in range(1, limit + 1):
        h += Q(1, 2*j+1)
        aj = Q(-2**(j-1), j*(2*j+1)*comb(2*j, j))
        if j > 1:
            t = Q(2*j+1, 2*j+2)*t + Q(1,(j+1)**2)
        s = Q(1, 2*j) + Q(1, j+1)
        a.append(aj)
        b.append(aj*h)
        c.append(aj*(s*h+t))
        assert c[j] == sum(a[k]*b[j-k] for k in range(j+1))
    return a, b, c


def derivative_certificate():
    # Differentiate the rational summands at zero; bounds in dyadic.md
    # guarantee that the omitted double tail is zero modulo four.
    a, _, c = explicit_jets(31)
    total = Q(0)
    for j in range(1, 32):
        outer = a[j] / a[1]
        douter = outer * sum((Q(1,h) - Q(2,2*h+3)) for h in range(1,j))
        h = sum(Q(1,2*i+1) for i in range(1,j+1))
        dh = -2 - sum(Q(2,(2*i+1)**2) for i in range(1,j+1))
        s = Q(1,2*j) + Q(1,j+1)
        ds = -Q(1,2*j*j) - Q(1,(j+1)**2)
        dt = Q(0)
        for k in range(32):
            top = prod(j+2+i for i in range(k))
            bottom = (j+k+2) * prod(2*j+2*i+3 for i in range(k+1))
            term = Q(2**(k+1)*top, bottom)
            derivative_ratio = (sum(Q(1,j+2+i) for i in range(k))
                                - Q(1,j+k+2)
                                - sum(Q(2,2*j+2*i+3) for i in range(k+1)))
            dt -= term*derivative_ratio
        total += douter*(c[j]/a[j]-1) + outer*(ds*h+s*dh+dt)
    assert odd_residue(total, 4) == 2
    return 'Finite dyadic derivative: 31 outer rows, 32 inner terms, residue 2 modulo 4.'


def modular_ratio(n, bits=32):
    # 2a_k and 2b_k are integral at two. Test the convolution independently.
    mod = 1 << (n + bits + 8)
    a = [2]
    b = [2]
    h = 0
    for j in range(1, n+1):
        inv = pow(2*j+1, -1, mod)
        h = (h + inv) % mod
        a.append(-inv % mod if j == 1 else a[-1]*(j-1)*inv % mod)
        b.append(a[-1]*h % mod)
    sums = a.copy()
    for j in range(1,n+1):
        sums[j] = (sums[j-1] + sums[j]) % mod
    product = sum(b[j]*sums[n-j] for j in range(n+1)) % mod
    assert sums[n] and product
    return v2(product-2*sums[n]) - 1 - v2(sums[n])


def report():
    a, b, c = explicit_jets(128)
    A, C = a[0], c[0]
    rows = []
    for n in range(1,129):
        A += a[n]
        C += c[n]
        assert v2(A) == n-n.bit_count()+v2(n+2)-1
        if n in (8, 24, 64):
            slope = C / A
            coeff = (-slope.numerator, slope.denominator)
            lo, hi = polynomial_interval(coeff, enclosure(224))
            scale = 2**24
            lower, upper = (lo*scale).__floor__(), (hi*scale).__ceil__()
            assert lower * upper > 0
            rows.append(f'n={n}, ascending primitive={list(coeff)}, H={max(map(abs,coeff))}, '
                        f'length={sum(map(abs,coeff))}, 2^24(qG-p) in ({lower},{upper})')
    terms = [modular_ratio(2**t) for t in range(3,13)]
    assert terms == [1,3,6,6,7,8,9,10,11,12]
    return '\n'.join(['128 exact convolution identities and 128 individual first-cutoff valuations.',
                      derivative_certificate(), 'v2(r_(2^t)-1), t=3,...,12: '+str(terms), *rows])+'\n'


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--check',action='store_true')
    args = parser.parse_args()
    output = report()
    if args.check and output != (PACKAGE/'output.txt').read_text(encoding='utf-8'):
        raise SystemExit('output mismatches frozen result')
    print(output,end='')
