"""Test the two kernel bounds on the actual rounded pencils and minors."""

from fractions import Fraction as Q
from math import isqrt

from arithmetic import projection


def order(n, p):
    assert n
    v = 0
    while n % p == 0:
        n //= p
        v += 1
    return v


def check_pencil(rows, cols, matrix, poles, factor):
    """Enumerate hits directly, including those below zero, for prime squares > M."""
    top = 1 + max(rows+cols)
    bound = max(top, *(abs((a+j).numerator) for a, c, k in poles if c
                       for j in (min(k, 0), k+top-1)))
    tests = []
    for p in range(3, bound+1, 2):
        if p*p <= bound or any(p % d == 0 for d in range(3, isqrt(p)+1, 2)):
            continue
        negative = False
        v, e = [Q(0)]*top, [Q(0)]*top
        for t in range(top):
            for a, c, k in poles:
                count = k+t
                for j in range(min(count, 0), max(count, 0)):
                    if c and (a+j).numerator % p == 0:
                        negative |= j < 0
                        q = p/(a+j)
                        sign = 1 if count >= 0 else -1
                        v[t] += sign*c*q
                        e[t] += sign*c*q*q

        def entry(t, s):
            return -e[t] if t == s else p*(v[s]-v[t])/(s-t)

        # Check both the diagonal blocks and the cross terms modulo p^2.
        for t, row in zip(rows, matrix):
            for s, value in zip(cols, row):
                diff = p*p*value - entry(t, s)
                assert diff.denominator % p and diff.numerator % (p*p) == 0

        unrestricted = generic = 0
        extra = {}
        for k in range(min(top, p)):
            r = [t for t in rows if t % p == k]
            s = [t for t in cols if t % p == k]
            for side, (a, b) in enumerate(((r, s), (s, r))):
                block = [[entry(t, u) for u in b] for t in a]
                dim, fixed, tag = projection(block, [v[t] for t in b])
                if side == 0:
                    unrestricted += dim
                generic += fixed
                if tag is not None:
                    extra[tag] = extra.get(tag, 0)+1
        saving = max(unrestricted, generic+max(extra.values(), default=0))
        # factor * det is primitive, so its Gauss valuation is zero.
        actual = 2*len(rows) + order(factor.denominator, p) - order(factor.numerator, p)
        assert 0 <= saving <= actual
        tests.append((p, saving, actual, negative))
    return tests
