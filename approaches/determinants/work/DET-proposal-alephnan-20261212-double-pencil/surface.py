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


# Component order p,D,u,v,R in the upper half-plane.
P = vector(1, 0, 0, 0, 0)
D = vector(0, 1, 0, 0, 0)
U = vector(0, 0, 1, 0, 0)
V = vector(0, 0, 0, 1, 0)
R = vector(0, 0, 0, 0, 1)
C = vector(3, -3, 0, 0, 4)
W = vector(1, 0, 0, 0, I)
B = vector(1, 0, (0, -1), 0, I)
ROWS = (
    V, U, W, vector(0, 3, 0, 0, (-4, 3)), R,
    vector(2, -3, 0, 0, 0), D, C, B,
    vector(0, 3, 0, 0, (0, 2)), P,
    vector(0, 3, (0, -3), 0, (-4, 3)),
    vector(0, 3, 0, 0, 8), vector(0, 51, (24, -6), 0, (-68, 51)),
    vector(2, -3, I, 0, 0), vector(2, 3, 0, 0, 0),
)
CODES = """
abcde abfge ahdeb aibeg bacde abceg abcje ahbde abfje abkge abhde kgabe ahdbe
kabge kagbe akbge ahlbe aibde ahbme ailbe abfme abhme ahnbe akgbe aobge abpge
""".split()
FLAGS = {chr(65 + j): tuple(ROWS[ord(c) - 97] for c in code)
         for j, code in enumerate(CODES)}


def reflection(row, side):
    # Coefficients are conjugated before applying the indicated changes.
    p, d, u, v, r = ((x, -y) for x, y in row)
    if side in (0, 1):
        p = sub(Z, p)
    if side == 1:
        u = sub(u, mul((0, 2), v))
    if side == 2:
        p = sub(p, mul((0, -2), u))
    if side == 3:
        p = sub(p, mul((0, 2), u))
        d = sub(d, mul((0, -3), u))
    return p, d, u, v, r


@cache
def relative(a, b):
    assert rank(a) == rank(b) == 5
    # The j-th increment of the second flag first occurs at row i
    # when b[j] belongs to the sum of b[:j] and a[:i+1].
    pos = [None] * 5
    for j in range(5):
        for i in range(5):
            rows = b[:j] + a[:i+1]
            if rank(rows) == rank(rows + (b[j],)):
                assert pos[i] is None
                pos[i] = j
                break
    assert sorted(pos) == list(range(5))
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
KNOTS = (0, 122070, 644291, 1704908, 3400588, 5809491, 8998561, 13027028,
         17948412, 23811792, 30662676, 38543620, 47494689, 57553813,
         68757067, 81138893, 94732285, 109568942, 125679391, 143093102,
         161838575, 181943424, 203434446, 226337681, 250678471, 276481500,
         303770847, 332570015, 362901975, 394789189, 428253645, 463316878,
         500000000)
ENDS = (80, 80, 128, 80)
TIMES = KNOTS + tuple(GRID // 2 + i * 37500000 for i in range(1, 97))
ANGLES = tuple(-x for x in KNOTS[:0:-1]) + KNOTS
UNIT = 5 * 10**6


def data():
    # Rows in order of first use. Five differences of integer weights
    # from the preceding record, followed here by pointwise centering.
    prior = (0,) * 5
    for line in Path(__file__).with_name('trial.txt').read_text().splitlines():
        code, *raw = line.split()
        assert len(raw) == 5
        prior = tuple(v + int(s) for v, s in zip(prior, raw))
        a = tuple(5 * v - sum(prior) for v in prior)
        assert tuple(sorted(a)) == a
        yield FLAGS[code], a


def address(j, x, y):
    if x == ENDS[j]:
        return j, x, 0
    if x == 0:
        if y == 32:
            return 0, 0, y
        if y < 32:
            return j % 2, 0, y
        return min(j, 3 - j), 0, y
    return j, x, y


def mesh():
    stream = data()
    seen = {}
    for j, end in enumerate(ENDS):
        for x in range(end + 1):
            for y in range(65):
                key = address(j, x, y)
                if key not in seen:
                    seen[key] = next(stream)
                if y == 0:
                    check_side(seen[key], 1 + j % 2)
                if y == 64:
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


# Terminal flags in the same order as the strips. Weights are the
# uncentered negatives of d_ai per n, in fortieths.
TERMINALS = (
    ((U, V, W, P, D), (0, 6, 6, 55, 55), (3,)),
    ((V, C, P, D, U), (-46, -46, -12, -12, 0), (2,)),
    ((P, D, U, V, R), (-4, -2, 0, 0, 0), (2,)),
    ((V, B, P, R, D), (0, 0, 0, 0, 0), (2,)),
)


def upper():
    assert len(KNOTS) == 33 and len(TIMES) == 129
    assert all(x < y for x, y in zip(TIMES, TIMES[1:]))
    pts = mesh()
    lo, hi, log_hi = integrals()
    # Add a rectangle of strip 3 to strip 1, closing by reflection.
    seam = ([(3, 13, y) for y in range(20)] +
            [(3, x, 19) for x in range(13)] +
            [(1, 0, y) for y in range(19, 65)])
    spread = max(w[-1] - w[0] for node in seam for _, w in [pts[address(*node)]])
    assert Q(spread, UNIT) < Q('4.4734')
    sums = defaultdict(int)
    terminal = Q(0)
    for j, end in enumerate(ENDS):
        def get(x, y):
            return pts[address(j, x, y)]
        for x in range(end):
            dt = TIMES[x + 1] - TIMES[x]
            for y in range(64):
                da = ANGLES[y + 1] - ANGLES[y]
                a, b, c, d = get(x, y), get(x+1, y), get(x, y+1), get(x+1, y+1)
                corr = mixed(a, b, c, d)
                sums[dt] += da * (3*(distance2(a, b) + distance2(c, d)) - corr)
                sums[da] += dt * (3*(distance2(a, c) + distance2(b, d)) - corr)
        x = get(end, 0)
        flag, raw, ties = TERMINALS[j]
        weights = x[1]
        assert distance2(x, (flag, weights)) == 0
        assert tuple(i for i in range(4) if weights[i] == weights[i+1]) == ties
        s = tuple(Q(5*v - sum(raw), 200) for v in raw)
        assert tuple(sorted(s)) == s
        t = hi * TIMES[end] / (2*GRID)
        terminal += (t + (log_hi/2 if j < 2 else 0)) * sum(v*v for v in s)
        terminal -= sum(v*w for v, w in zip(s, weights)) / UNIT
    energy = sum(Q(v, h) for h, v in sums.items()) / (12*lo*UNIT**2)
    return len(pts), energy, terminal, Q(spread, UNIT)


def check():
    if not __debug__:
        raise RuntimeError('Use Python with assertions enabled.')
    n, a, b, spread = upper()
    z = a+b
    print("Maximum spread on the infinity seam", spread)
    assert n == 23793 and z < Q('-2.193771')
    print('Trial vertices, cells, flags', n, 64 * sum(ENDS), len(FLAGS))
    print('Energy times 1e8, rounded up', -((-a*10**8)//1))
    print('Terminal terms times 1e8, rounded up', -((-b*10**8)//1))
    print('Total times 1e8, rounded up', -((-z*10**8)//1))


if __name__ == '__main__':
    check()
