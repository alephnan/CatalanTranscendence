"""Check the rational trial data and the energy upper bound. Standard library only."""
from collections import defaultdict
from fractions import Fraction as Q
from functools import cache
from pathlib import Path

# Gaussian integers are stored as (real, imaginary) pairs.
Z, ONE, I = (0, 0), (1, 0), (0, 1)


def mul(a, b):
    x, y = a
    u, v = b
    return (x * u - y * v, x * v + y * u)


def sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def rank(rows):
    # Eliminate with nonzero pivots over Q(i), avoiding divisions.
    pivots = {}
    for row in rows:
        for j, r in pivots.items():
            if row[j] != Z:
                row = tuple(sub(mul(r[j], x), mul(row[j], y)) for x, y in zip(row, r))
        for j, c in enumerate(row):
            if c != Z:
                pivots[j] = row
                break
    return len(pivots)


def vector(*coeff):
    return tuple(c if isinstance(c, tuple) else (c, 0) for c in coeff)


# Component order p,D,u,v in the upper half-plane.
P = vector(1, 0, 0, 0)
D = vector(0, 1, 0, 0)
U = vector(0, 0, 1, 0)
V = vector(0, 0, 0, 1)
C = vector(1, -1, 0, 0)
ROWS = (V, U, C, D, vector(2, -3, 0, 0), P, vector(2, -3, I, 0))
CODES = """
abcd abed abfd acdb acbd bacd edba baed ebda beda bead agbd ebad aebd bdfa
""".split()
FLAGS = {chr(65 + j): tuple(ROWS[ord(c) - 97] for c in code)
         for j, code in enumerate(CODES)}


def reflection(row, side):
    # Coefficients are conjugated before applying the indicated changes.
    p, d, u, v = ((x, -y) for x, y in row)
    if side in (0, 1):
        p = sub(Z, p)
    if side == 1:
        u = sub(u, mul((0, 2), v))
    if side == 2:
        p = sub(p, mul((0, -2), u))
    if side == 3:
        p = sub(p, mul((0, 2), u))
        d = sub(d, mul((0, -3), u))
    return p, d, u, v


@cache
def relative(a, b):
    assert rank(a) == rank(b) == 4
    # The j-th increment of the second flag first occurs at row i
    # when b[j] belongs to the sum of b[:j] and a[:i+1].
    pos = [None] * 4
    for j in range(4):
        for i in range(4):
            rows = b[:j] + a[:i+1]
            if rank(rows) == rank(rows + (b[j],)):
                assert pos[i] is None
                pos[i] = j
                break
    assert sorted(pos) == list(range(4))
    return tuple(pos)


def distance2(x, y):
    a, p = x
    b, q = y
    return sum((u - q[j])**2 for u, j in zip(p, relative(a, b)))


def mixed(a, b, c, d):
    # Any two full flags admit one adapted basis.
    if len({a[0], b[0], c[0], d[0]}) > 2:
        return 0
    x, y, z = (relative(a[0], pt[0]) for pt in (b, c, d))
    return sum((v - b[1][i] - c[1][j] + d[1][k])**2
               for v, i, j, k in zip(a[1], x, y, z))


def check_side(x, side):
    a, p = x
    assert distance2(x, (tuple(reflection(c, side) for c in a), p)) == 0


# Angles and times in units of pi/2, all multiplied by GRID.
GRID = 10**9
KNOTS = (0, 644291, 3400588, 8998561, 17948412, 30662676,
         47494689, 68757067, 94732285, 125679391, 161838575,
         203434446, 250678471, 303770847, 362901975, 428253645, 500000000)
ENDS = (40, 40, 64, 40)
TIMES = KNOTS + tuple(GRID // 2 + i * 75000000 for i in range(1, 49))
ANGLES = tuple(-x for x in KNOTS[:0:-1]) + KNOTS
UNIT = 4 * 10**6


def data():
    # Rows in order of first use. Four differences of integer weights
    # from the preceding record, followed here by pointwise centering.
    prior = (0,) * 4
    for line in Path(__file__).with_name('trial.txt').read_text().splitlines():
        code, *raw = line.split()
        assert len(raw) == 4
        prior = tuple(v + int(s) for v, s in zip(prior, raw))
        a = tuple(4 * v - sum(prior) for v in prior)
        assert tuple(sorted(a)) == a
        yield FLAGS[code], a


def address(j, x, y):
    if x == ENDS[j]:
        return j, x, 0
    if x == 0:
        if y == 16:
            return 0, 0, y
        if y < 16:
            return j % 2, 0, y
        return min(j, 3 - j), 0, y
    return j, x, y


def mesh():
    stream = data()
    seen = {}
    for j, end in enumerate(ENDS):
        for x in range(end + 1):
            for y in range(33):
                key = address(j, x, y)
                if key not in seen:
                    seen[key] = next(stream)
                if y == 0:
                    check_side(seen[key], 1 + j % 2)
                if y == 32:
                    check_side(seen[key], 3 if j in (1, 2) else 0)
    assert next(stream, None) is None
    return seen


def integrals():
    # Short rational inequalities from Machin's formula and atanh(1/3).
    def arctan(x):
        v = sum((-1)**j * x**(2*j + 1) / (2*j + 1) for j in range(12))
        return v, v + x**25 / 25
    a, b = arctan(Q(1, 5))
    c, d = arctan(Q(1, 239))
    lo, hi = Q('3.14159265358'), Q('3.14159265360')
    assert lo < 16*a - 4*d < 16*b - 4*c < hi
    log_hi = Q('0.69314718057')
    value = sum(Q(2, (2*j + 1)*3**(2*j + 1)) for j in range(12))
    assert value + Q(2, 25 * 3**25) * Q(9, 8) < log_hi
    return lo, hi, log_hi


# Terminal flags in strip order. The negatives of d_ai per n
# appear in 58ths, up to common shifts removed by centering.
TERMINALS = (
    ((U, V, P, D), (0, 9, 78, 78), (2,)),
    ((V, C, P, U), (-70, -70, -22, 0), ()),
    ((P, D, U, V), (-3, -3, 0, 3), (0,)),
    ((V, U, P, D), (0, 0, 0, 0), (1,)),
)


def upper():
    assert len(KNOTS) == 17 and len(TIMES) == 65
    assert all(x < y for x, y in zip(TIMES, TIMES[1:]))
    pts = mesh()
    lo, hi, log_hi = integrals()
    # All corners of cells that can meet the evaluation circles.
    for (_, x, _), (_, w) in pts.items():
        if x == 0 or lo * TIMES[x-1] / (2*GRID) <= Q('0.15'):
            assert Q('-3.4') * UNIT < w[0] and w[-1] < Q('2.1') * UNIT
    sums = defaultdict(int)
    terminal = Q(0)
    for j, end in enumerate(ENDS):
        def get(x, y):
            return pts[address(j, x, y)]
        for x in range(end):
            dt = TIMES[x + 1] - TIMES[x]
            for y in range(32):
                da = ANGLES[y + 1] - ANGLES[y]
                a, b, c, d = get(x, y), get(x+1, y), get(x, y+1), get(x+1, y+1)
                corr = mixed(a, b, c, d)
                sums[dt] += da * (3*(distance2(a, b) + distance2(c, d)) - corr)
                sums[da] += dt * (3*(distance2(a, c) + distance2(b, d)) - corr)
        x = get(end, 0)
        flag, raw, ties = TERMINALS[j]
        weights = x[1]
        assert distance2(x, (flag, weights)) == 0
        assert tuple(i for i in range(3) if weights[i] == weights[i+1]) == ties
        s = tuple(Q(4*v - sum(raw), 232) for v in raw)
        assert tuple(sorted(s)) == s
        t = hi * TIMES[end] / (2*GRID)
        terminal += (t + (log_hi/2 if j < 2 else 0)) * sum(v*v for v in s)
        terminal -= sum(v*w for v, w in zip(s, weights)) / UNIT
    energy = sum(Q(v, h) for h, v in sums.items()) / (12*lo*UNIT**2)
    return len(pts), energy, terminal


def check():
    if not __debug__:
        raise RuntimeError('Use Python with assertions enabled.')
    n, a, b = upper()
    z = a+b
    assert n == 6009 and z < Q('-2.203328')
    print('Trial vertices, cells, flags', n, (len(ANGLES)-1) * sum(ENDS), len(FLAGS))
    print('Energy times 1e8, rounded up', -((-a*10**8)//1))
    print('Terminal terms times 1e8, rounded up', -((-b*10**8)//1))
    print('Total times 1e8, rounded up', -((-z*10**8)//1))


if __name__ == '__main__':
    check()
