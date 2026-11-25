"""Exact adjacent-cutoff interpolation and least odd denominator certificates."""

import argparse
from fractions import Fraction as Q
from math import gcd

from replay import PACKAGE, enclosure, explicit_jets, odd_residue, polynomial_interval, v2


def floor_sum(count, modulus, slope, intercept):
    """Sum floor((slope*j+intercept)/modulus) for 0 <= j < count."""
    result = 0
    while count:
        a, slope = divmod(slope, modulus)
        b, intercept = divmod(intercept, modulus)
        result += a*count*(count-1)//2 + b*count
        height = slope*count + intercept
        if height < modulus:
            break
        count, intercept = divmod(height, modulus)
        slope, modulus = modulus, slope
    return result


def count_pairs(bound, lo, hi):
    count = (bound+1)//2
    high = floor_sum(count, 2*hi.denominator, 2*hi.numerator, hi.numerator+hi.denominator)
    low = floor_sum(count, 2*lo.denominator, 2*lo.numerator, lo.numerator+lo.denominator-1)
    return high-low


def least_odd_pair(lo, hi):
    assert 0 < lo < hi < 1
    top = 1
    while count_pairs(top, lo, hi) == 0:
        top *= 2
    bottom = top//2 if top > 1 else 0
    while bottom+1 < top:
        mid = (bottom+top)//2
        if count_pairs(mid, lo, hi):
            top = mid
        else:
            bottom = mid
    q = top
    a = (lo*q).__ceil__()
    a += int(a%2 == 0)
    assert q%2 and gcd(a,q)==1 and lo <= Q(a,q) <= hi
    assert count_pairs(q-1,lo,hi)==0 and count_pairs(q,lo,hi)>0
    return a,q


def samples():
    # Simple exhaustive counts also cover inclusive and strict endpoints.
    cross = 0
    for l,h,d in ((1,3,11),(2,9,19),(5,7,23),(3,15,28)):
        lo, hi = Q(l,d), Q(h,d)
        for qmax in range(1,40):
            direct = sum(lo <= Q(a,q) <= hi for q in range(1,qmax+1,2) for a in range(1,q+1,2))
            assert count_pairs(qmax,lo,hi)==direct
            cross += 1
    # Direct convolution in explicit_jets also checks the product recurrence.
    a, _, c = explicit_jets(129)
    en = enclosure(320)
    rows = [f'{cross} floor-sum counts independently exhaustively enumerated.']
    for n,k in ((16,8),(32,16),(64,16),(64,32),(128,64),(128,160)):
        A, C = sum(a[:n+1]), sum(c[:n+1])
        da, dc = a[n+1], c[n+1]
        rn, rn1 = C/A,(C+dc)/(A+da)
        alpha, beta = (C-A)/2**(n-2), (dc-da)/2**(n-2)
        modulus = 2**(k+2)
        y = modulus+1
        x = (2**(k+1)-y*odd_residue(alpha,modulus))*pow(odd_residue(beta,modulus),-1,modulus)%modulus
        linear = (y*C+x*dc)/(y*A+x*da)
        assert rn <= linear <= rn1 and v2(linear-1)==k
        lo, hi = (1-rn1)/2**k,(1-rn)/2**k
        numerator, q = least_odd_pair(lo,hi)
        p = q-2**k*numerator
        best = Q(p,q)
        mixing = (C-best*A)/(best*da-dc)
        assert 0 <= mixing <= 1 and (C+mixing*dc)/(A+mixing*da)==best
        assert best.denominator==q and v2(best-1)==k
        lower, upper = polynomial_interval((-p,q),en)
        # At the high-precision boundary the unscaled linear form can grow.
        scale = 2**(n+12)
        left,right=(lower*scale).__floor__(),(upper*scale).__ceil__()
        assert 0<left<=right
        rows.append(f'n={n}, k={k}, explicit interpolation height {linear.denominator.bit_length()} bits; '
                    f'optimal ascending primitive={[ -p,q ]}, H={q}, length={p+q}; '
                    f'2^{n+12}(qG-p) in ({left},{right}).')
    return '\n'.join(rows)+'\n'


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--check',action='store_true')
    args=parser.parse_args()
    out=samples()
    if args.check and out!=(PACKAGE/'interpolation-output.txt').read_text(encoding='utf-8'):
        raise SystemExit('mismatched optimal-denominator certificate')
    print(out,end='')
