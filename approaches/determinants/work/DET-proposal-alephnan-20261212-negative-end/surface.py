"""Exact split energy certificate. Based on the four-component checker of #151."""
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
ROWS = (V, U, C, D, vector(2, -3, 0, 0), P, vector(2, -3, I, 0), vector(I, 0, 1, 0))
CODES = """
abcd abed abfd acdb acbd bacd edba baed ebda beda bead agbd ebad aebd bdfa fdba abhd ahbd ahdb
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
ENDS = (256, 256, 256, 256)
TIMES = KNOTS + tuple(GRID // 2 + i * 75000000 for i in range(1, 49))
ANGLES = tuple(-x for x in KNOTS[:0:-1]) + KNOTS


def refine(points):
    return tuple(v for a, b in zip(points, points[1:]) for v in (a, (a+b)//2)) + points[-1:]


TIMES = refine(refine(TIMES))
ANGLES = refine(refine(ANGLES))
NY = len(ANGLES)-1
UNIT = 4 * 10**6


def data():
    # Rows in order of first use. Four differences of integer weights
    # from the preceding record, followed here by pointwise centering.
    prior = (0,) * 4
    step = prior
    for entry in Path(__file__).with_name('trial.txt').read_text().split():
        code, raw = entry[0], entry[1:].split(',')
        assert len(raw) == 4
        step = tuple(v + int(s) for v, s in zip(step, raw))
        prior = tuple(v + u for v, u in zip(prior, step))
        a = tuple(4 * v - sum(prior) for v in prior)
        assert tuple(sorted(a)) == a
        yield FLAGS[code], a


def address(j, x, y):
    if x == ENDS[j]:
        return j, x, 0
    if x == 0:
        if y == NY//2:
            return 0, 0, y
        if y < NY//2:
            return j % 2, 0, y
        return min(j, 3 - j), 0, y
    return j, x, y


def mesh():
    stream = data()
    seen = {}
    for j, end in enumerate(ENDS):
        for x in range(end + 1):
            for y in range(NY+1):
                key = address(j, x, y)
                if key not in seen:
                    seen[key] = next(stream)
                if y == 0:
                    check_side(seen[key], 1 + j % 2)
                if y == NY:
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



# Terminal flags with the common shift removed, in units of 1/7424.
TERMINALS = (
    ((U, V, P, D), (0, 1113, 9881, 9881), (2,)),
    ((V, C, P, U), (-8917, -8917, -2963, 0), ()),
    ((P, D, U, V), (-588, -454, 0, 380), ()),
    ((V, ROWS[7], D, P), (-584, -584, -584, 0), ()),
)


def path(pts):
    # Closed by reflection in the real line. The interior edges on
    # this path are protected in patches(), so interpolation is linear.
    pieces = [[(0, 0, i) for i in range(65)],
              [(3, 0, i) for i in range(64, 38, -1)],
              [(3, i, 39) for i in range(81)],
              [(3, 80, i) for i in range(39, NY+1)]]
    for a, b in zip(pieces, pieces[1:]):
        assert address(*a[-1]) == address(*b[0])

    def spread(p):
        _, w = pts[address(*p)]
        return Q(w[-1]-w[0], UNIT)
    return [max(map(spread, line)) for line in pieces]


# The correction coefficients are integers divided by UNIT * SUB.
# solve_strip suggests trial integers, evaluated exactly by patches.
SUB = 10**4
ZERO = (0,)*4


def solve_strip(l, cuts, nodes, forbidden):
    """Use integer elimination to choose zero-sum corrections."""
    scale = 10**16
    count = len(nodes)-1
    out = [ZERO] * (count+1)
    response = [0] * (count+1)
    codes = [a[0] if a[0] == b[0] else None for a, b in nodes]
    sums = [tuple(u+v for u, v in zip(a[1], b[1])) for a, b in nodes]
    for j in range(1, count):
        if j == forbidden or codes[j] is None or not codes[j-1] == codes[j] == codes[j+1]:
            continue
        k, h = cuts[j]-cuts[j-1], cuts[j+1]-cuts[j]
        c = scale*(k+h)*(10*k*h+3*l*l)//(90*l*k*h)
        left = scale*(5*k*k-3*l*l)//(90*k*l)
        right = scale*(5*h*h-3*l*l)//(90*h*l)
        pivot = c - left*response[j-1]//scale
        assert pivot > 0
        response[j] = scale*right//pivot
        out[j] = tuple(
            (-scale*SUB*l*((v-u)*h+(v-w)*k)//(12*k*h)-left*t)//pivot
            for u, v, w, t in zip(sums[j-1], sums[j], sums[j+1], out[j-1])
        )
    for j in range(count-1, 0, -1):
        z = [v-response[j]*t//scale for v, t in zip(out[j], out[j+1])]
        out[j] = tuple(z[:3])+(-sum(z[:3]),)
        if out[j] != ZERO:
            assert j != forbidden and codes[j] is not None
            assert codes[j-1] == codes[j] == codes[j+1]
    return out


def patches(pts):
    """Evaluate the two derivatives' squared integrals, grouped by divisor."""
    sums = defaultdict(int)
    used = 0
    for j in range(4):
        for vertical in (False, True):
            p, q = (ANGLES, TIMES) if vertical else (TIMES, ANGLES)
            forbidden = (80 if vertical else 39) if j == 3 else None
            for i in range(len(p)-1):
                l = p[i+1]-p[i]

                def node(t, k):
                    return pts[address(j, k, t) if vertical else address(j, t, k)]
                nodes = [(node(i, k), node(i+1, k)) for k in range(len(q))]
                trial = solve_strip(l, q, nodes, forbidden)
                for k, (a, b) in enumerate(zip(trial, trial[1:])):
                    if a == b == ZERO:
                        continue
                    used += int(a != ZERO)
                    # a,b are opposite edge corrections in this cell.
                    (f, u), (g, v) = nodes[k]
                    (r, w), (s, z) = nodes[k+1]
                    assert f == g == r == s and sum(a) == sum(b) == 0
                    h = q[k+1]-q[k]
                    along = normal = 0
                    for d in range(4):
                        x, y = a[d], b[d]
                        slope = (u[d]+v[d]-w[d]-z[d])*SUB
                        along += 10*(x*x+x*y+y*y)
                        normal += 3*(x-y)**2+15*slope*(x-y)
                    sums[l] += along*h
                    sums[h] += normal*l
    change = sum(Q(v, d) for d, v in sums.items()) / (90*(UNIT*SUB)**2)
    return used, change


def upper():
    assert NY == 128 and len(TIMES) == 257
    for seq in TIMES, ANGLES:
        assert all(x < y for x, y in zip(seq, seq[1:]))
    pts = mesh()
    lo, hi, log_hi = integrals()
    sums = defaultdict(int)
    terminal = Q(0)
    for j, end in enumerate(ENDS):
        def get(x, y):
            return pts[address(j, x, y)]
        for x in range(end):
            dt = TIMES[x+1]-TIMES[x]
            for y in range(NY):
                da = ANGLES[y+1]-ANGLES[y]
                a, b, c, d = get(x, y), get(x+1, y), get(x, y+1), get(x+1, y+1)
                corr = mixed(a, b, c, d)
                sums[dt] += da * (3*(distance2(a, b) + distance2(c, d)) - corr)
                sums[da] += dt * (3*(distance2(a, c) + distance2(b, d)) - corr)
        x = get(end, 0)
        flag, raw, ties = TERMINALS[j]
        weights = x[1]
        assert distance2(x, (flag, weights)) == 0
        assert tuple(i for i in range(3) if weights[i] == weights[i+1]) == ties
        s = tuple(Q(4*v-sum(raw), 4*7424) for v in raw)
        assert tuple(sorted(s)) == s
        t = hi * TIMES[end] / (2*GRID)
        terminal += (t+(log_hi/2 if j < 2 else 0))*sum(v*v for v in s)
        terminal -= sum(v*w for v, w in zip(s, weights)) / UNIT
    coarse = sum(Q(v, d) for d, v in sums.items()) / (6*UNIT**2)
    used, change = patches(pts)
    assert coarse + change > 0 and change < 0
    # Scalar trace less the two triangular factors at t=+1,-1.
    other = Q(2182*1752, 4) - (454 + 2*380)*584
    assert other > 0
    terminal += other / 7424**2 * log_hi
    total = terminal + (coarse+change)/(2*lo)
    print("Vertices, cells, patched edges", len(pts), sum(ENDS)*NY, used)
    print("Path spread per n", *path(pts))
    print("Coarse decay per N^2 scaled by 10^6, rounded down",
          (-(terminal+coarse/(2*lo))*58**2*10**6)//1)
    print("Gain per N^2 scaled by 10^6, rounded down", (-change/(2*hi)*58**2*10**6)//1)
    return -total*58**2, max(path(pts))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use Python with assertions enabled.")
    decay, spread = upper()
    print("Decay per N^2 scaled by 10^6, rounded down", decay*10**6//1)
