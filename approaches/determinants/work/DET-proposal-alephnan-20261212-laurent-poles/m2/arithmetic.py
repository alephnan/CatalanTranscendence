"""Three endpoint orders after Laurent reduction. Python 3.10+, standard library."""

from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, pairwise
from math import ceil, floor


def cuts():
    # Include all changes of order and all exchanges of two remainders.
    points = {Q(2), Q(61), Q(141, 2), Q(157, 2), Q(107), Q(126),
              Q(141), Q(142), Q(157)}
    for a, b in combinations((0, 16, 35, 142, 157), 2):
        points.update(Q(b-a, j) for j in range(1, (b-a)//2+1))
    for d in (8, 9, 25, 33, 34, 1):
        points.update(Q(2*d, j) for j in range(1, d+1))
    return sorted(points)


def pairs(z):
    if z <= 61:
        a = 0
    elif z <= Q(141, 2):
        a = 2*z-122
    elif z <= Q(157, 2):
        a = 19
    elif z <= 107:
        a = 2*z-138
    elif z <= 126:
        a = z-31
    elif z <= 141:
        a = 2*z-157
    elif z <= 142:
        a = z-16
    else:
        a = 126
    return a, max(0, min(2*z-157, z-31))


def slots(z):
    marks = (35, 157, 16, 142)
    rr = sorted({Q(0), z, *(m % z for m in marks)})
    return [(tuple(ceil((m-a)/z) for m in marks), h-a) for a, h in pairwise(rr)]


def scores(z, half=None):
    # For an exact count with modulus p, half = (p-1)/(2N).
    if half is None:
        half = z/2
    sigma = ceil((25-half)/z)
    tau = floor((half+8)/z)
    delta = floor(9/z)
    counts = []
    for (i, j, b, end), width in slots(z):
        nq, nd = j-i+1+sigma-tau, j-i-delta
        assert min(nq, nd) >= 0
        counts.append((nq+nd-2*(end-b), width))
    orders = sorted((half+8-tau*z, 9-delta*z, half-25+sigma*z), reverse=True)
    assert 0 <= orders[-1] <= orders[0] < z
    a, c = pairs(z)
    values = [a]
    for f in range(4):
        free = sum(max(0, k-f)*w for k, w in counts)
        values.append(free-sum(orders[f:]))
    return [v+c for v in values]


def envelope():
    lines = []
    for lo, hi in pairwise(cuts()):
        x, y = (scores(lo+(hi-lo)*Q(i, 3)) for i in (1, 2))
        segs = sorted({(2*u-v, 2*v-u) for u, v in zip(x, y)})
        for t in (Q(1, 11), Q(1, 2), Q(10, 11)):
            assert {u*(1-t)+v*t for u, v in segs} == set(scores(lo+t*(hi-lo)))
        split = {Q(0), Q(1)}
        for (a, b), (c, d) in combinations(segs, 2):
            if (a-c)*(b-d) < 0:
                split.add(Q(c-a, c-a+b-d))
        for s, t in pairwise(sorted(split)):
            x = (s+t)/2
            v1, v2 = max(segs, key=lambda line: line[0]*(1-x)+line[1]*x)
            m = (v2-v1)/(hi-lo)
            c = v1-m*lo
            a, b = lo+s*(hi-lo), lo+t*(hi-lo)
            assert all(0 <= u*m+c <= 252 for u in (a, b))
            if lines and lines[-1][2:] == (m, c):
                a = lines.pop()[0]
            lines.append((a, b, m, c))
    return lines


def finite(N, p):
    """Check the counts before the extra equation at t^A, for odd moduli."""
    n, b, A, L, H = (d*N for d in (126, 16, 35, 142, 157))
    s = (p-1)//2
    sigma = (25*N-s+p-1)//p
    tau = (s+8*N)//p
    delta = 9*N//p
    orders = sorted(((s+8*N) % p, (9*N) % p, (s-25*N) % p), reverse=True)
    z = Q(p, N)
    counts = Counter()
    for a in range(p):
        def count(start, end):
            return len(range(start+(a-start) % p, end, p))
        d = (count(A, H+(1+sigma-tau)*p) + count(A, H-delta*p)
             - 2*count(b, L))
        counts[d] += 1
    coordinate = [sum(max(0, d-f)*w for d, w in counts.items())-sum(orders[f:])
                  for f in range(4)]
    if 2*p <= H:
        a = len(range(max(b, H-2*p), min(p, L-p, A)))
        c = 0
    else:
        low, high = set(range(b, H-p)), set(range(L-p))
        T = len(low & high & set(range(A)))
        a = n-len(low)-len(high)+T
        central = len(range(max(b, H-p), min(p, L)))
        c = max(0, central-len(set(range(H-p))-low-high))
    assert (a, c) == tuple(v*N for v in pairs(z))
    assert [a+c]+[v+c for v in coordinate] == [v*N for v in scores(z, Q(s, N))]


def check():
    if not __debug__:
        raise RuntimeError('Use Python with assertions enabled.')
    lines = envelope()
    assert len(lines) == 328 and lines[0][0] == 2 and lines[-1][1] == 157
    assert all(a[1] == b[0] for a, b in pairwise(lines))
    area = sum((b-a)*(c+(b+a)*m/2) for a, b, m, c in lines)
    assert area > Q('12998.8446404')
    odd = 2*126*157-area
    # Upper tail from the positive series 2 atanh(1/3).
    theta = sum(Q(2, j*3**j) for j in range(1, 24, 2))+Q(9, 100*3**25)
    upper = (odd+7720*theta)/126**2
    assert upper < Q('2.01034591')
    print('Affine pieces', len(lines), 'integrated saving', area)
    print('Odd loss', odd, 'dyadic loss 7720 log(2) per N^2')
    print('Clearing below 2.01034591 per n^2')
    for N in (1, 2, 4):
        for p in range(2*N+1, 157*N+1, 2):
            finite(N, p)
    print('Finite counts checked at all odd moduli in range for N = 1, 2, 4')
    return upper


if __name__ == '__main__':
    check()
