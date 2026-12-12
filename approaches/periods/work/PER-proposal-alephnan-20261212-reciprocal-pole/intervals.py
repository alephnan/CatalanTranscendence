"""Outward rational intervals. Adapted from #155, commit
d3e5f1eaaaa8a9c99ea9f28488ae21149ec916c1, with fresh justifications in checks.md.
"""
from fractions import Fraction as Q


def log_small(x):
    """Enclose log(x), 1 <= x <= 2, by the series for twice atanh."""
    assert 1 <= x <= 2
    t = (x-1) / (x+1)
    s = 2 * sum(t**k/k for k in range(1, 40, 2))
    return s, s + 2*t**41/(41*(1-t*t))


LOG2 = log_small(Q(2))


def log_range(x):
    """Enclose log(x) using power-of-two scaling and 48-bit rounding."""
    assert x > 0
    e = x.numerator.bit_length() - x.denominator.bit_length()
    y = x / Q(2)**e
    if y < 1:
        y *= 2
        e -= 1
    assert 1 <= y < 2
    scale = 1 << 48
    a = int(y * scale)
    return (log_small(Q(a, scale))[0] + e*LOG2[e < 0],
            log_small(Q(a+1, scale))[1] + e*LOG2[e >= 0])


def rounded(lo, hi):
    """Accept only if the interval forces the same rounded decimal."""
    def nearest(x):
        return (x*10**6 + Q(1, 2)) // 1
    assert lo <= hi and nearest(lo) == nearest(hi)
    v = nearest(lo)
    return ("-" if v < 0 else "") + f"{abs(v)//10**6}.{abs(v)%10**6:06d}"


def constants(bits):
    """Outward enclosures of G, pi², pi, log 2 and 1."""
    unit = 1 << bits
    g0 = g1 = p0 = p1 = h0 = h1 = 0
    a0 = a1 = unit//2
    for k in range(bits):
        h0 += unit//(2*k+1)
        h1 -= (-unit)//(2*k+1)
        g0 += (a0*h0)//unit
        g1 -= (-a1*h1)//unit
        p0 += a0
        p1 += a1
        a0 = a0*(k+1)//(2*k+3)
        a1 = -((-a1*(k+1))//(2*k+3))
    g0, g1 = Q(g0, unit), Q(g1+bits+2, unit)
    p0, p1 = Q(4*p0, unit), Q(4*(p1+1), unit)
    l = sum((unit >> k)//k for k in range(1, bits+1))
    return ((g0, g1), (p0**2, p1**2), (p0, p1),
            (Q(l, unit), Q(l+bits+1, unit)), (Q(1), Q(1)))


def rank(rows):
    base = {}
    for row in rows:
        row = list(row)
        for k, u in enumerate(row):
            if u:
                if k not in base:
                    base[k] = [Q(x, u) for x in row]
                    break
                row[:] = [x-u*y for x, y in zip(row, base[k])]
    return len(base)
