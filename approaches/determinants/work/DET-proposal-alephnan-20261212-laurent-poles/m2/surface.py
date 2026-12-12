"""Check the rational trial data and the energy upper bound. Standard library only."""
import base64
import zlib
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


def sample_basis(rows):
    # Eliminate with nonzero pivots over Q(i), avoiding divisions.
    pivots = {}
    chosen = []
    for i, row in enumerate(rows):
        for j, r in pivots.items():
            if row[j] != Z:
                row = tuple(sub(mul(r[j], x), mul(row[j], y)) for x, y in zip(row, r))
        for j, c in enumerate(row):
            if c != Z:
                pivots[j] = row
                chosen.append(i)
                break
    return chosen, tuple(pivots)


def minor(matrix, rows, cols):
    if not rows:
        return ONE
    value = Z
    for i, j in enumerate(cols):
        x = matrix[rows[0]][j]
        if x != Z:
            term = mul(x, minor(matrix, rows[1:], cols[:i]+cols[i+1:]))
            value = sub(value, term if i % 2 else sub(Z, term))
    return value


def vector(*coeff):
    return tuple(c if isinstance(c, tuple) else (c, 0) for c in coeff)


# Tuples of polynomial rows at K=1,...,11 in coordinates p,D,u,v,R.
# Entries have degree at most two. A 5 by 5 minor of degree at most
# ten which vanishes at all eleven values is identically zero.
def at(k):
    return (
        vector(0, 0, 0, 1, 0),  # a = v
        vector(0, 0, 1, 0, 0),  # b = u
        vector(1, 0, 0, 0, I),  # c = W
        vector(0, 1, 0, 0, (-k, 1)),
        vector(0, 0, 0, 0, 1),  # e = R
        vector(2, -3, 0, 0, 0),
        vector(0, 1, 0, 0, 0),  # g = D
        vector(1, -1, 0, 0, k),  # h = C
        vector(1, 0, (0, -1), 0, I),  # i = B
        vector(0, 3, 0, 0, (0, 2)),
        vector(0, 1, (0, -1), 0, (-k, 1)),
        vector(0, 1, 0, 0, 2*k),
        vector(0, (3*k, 1), 2, 0, (-3*k*k-1, 2*k)),
        vector(1, 0, 0, 0, 0),  # p
    )


ROWS = tuple(zip(*(at(k) for k in range(1, 12))))
V, U, W, _, R, _, D, C, B, *_, P = ROWS
CODES = """
abcde abfge ahdeb aibeg bacde fgbae ahbde aiegb aiebg abcje abhde fgabe
ahkbe ahdbe abfje aibde afbge fagbe ahble aikbe abfle abhle abceg fabge ahmbe afgbc
""".split()


@cache
def rank(rows):
    samples = tuple(zip(*rows))
    chosen, cols = sample_basis(samples[0])
    assert all(len(sample_basis(m)[0]) <= len(chosen) for m in samples)
    # A real or imaginary part of this one maximal minor is a
    # nonzero multiple of 1, K, or 1+9 K^2 on all eleven samples.
    # Degree at most ten then gives the same identity for all real K.
    parts = zip(*(minor(m, chosen, cols) for m in samples))
    assert any(values[0] and all(v*f(1) == values[0]*f(k)
                                 for k, v in enumerate(values, 1))
               for values in parts
               for f in (lambda k: 1, lambda k: k, lambda k: 1+9*k*k))
    return len(chosen)


FLAGS = {chr(65 + j): tuple(ROWS[ord(c) - 97] for c in code)
         for j, code in enumerate(CODES)}


def reflection(poly, side):
    return tuple(reflect_sample(row, side) for row in poly)


def reflect_sample(row, side):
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


@cache
def perm(a, b):
    return relative(FLAGS[a], FLAGS[b])


def distance2(x, y):
    a, p = x
    b, q = y
    return sum((u - q[j])**2 for u, j in zip(p, perm(a, b)))


def mixed(a, b, c, d):
    # A common basis is available for any two flags.
    if len({x[0] for x in (a, b, c, d)}) > 2:
        return 0
    x, y, z = (perm(a[0], u[0]) for u in (b, c, d))
    return sum((w-b[1][i]-c[1][j]+d[1][k])**2
               for w, i, j, k in zip(a[1], x, y, z))


@cache
def sideperm(code, side):
    a = FLAGS[code]
    return relative(a, tuple(reflection(c, side) for c in a))


def check_side(x, side):
    a, w = x
    assert all(u == w[j] for u, j in zip(w, sideperm(a, side)))


# Times and angles in units of pi/(2*GRID).
GRID = 10**9
KNOTS = (0, 23128, 122070, 323020, 644291, 1100693, 1704908,
         2468160, 3400588, 4511491, 5809491, 7302650, 8998561, 10904408,
         13027028, 15372946, 17948412, 20759433, 23811792, 27111073, 30662676,
         34471833, 38543620, 42882972, 47494689, 52383449, 57553813, 63010235,
         68757067, 74798564, 81138893, 87782134, 94732285, 101993272, 109568942,
         117463077, 125679391, 134221536, 143093102, 152297622, 161838575, 171719384,
         181943424, 192514019, 203434446, 214707937, 226337681, 238326824, 250678471,
         263395687, 276481500, 289938902, 303770847, 317980255, 332570015, 347542981,
         362901975, 378649790, 394789189, 411322905, 428253645, 445584085, 463316878,
         481454650, 500000000)
ENDS = (160, 160, 256, 160)
TIMES = KNOTS + tuple(GRID//2 + i*18750000 for i in range(1, 193))
ANGLES = tuple(-x for x in KNOTS[:0:-1]) + KNOTS
UNIT = 5*10**6


def data():
    """Each decoded row gives a code and four integer differences."""
    stream = b''.join(Path(__file__).with_name('trial.txt').read_bytes().split())
    decoder = zlib.decompressobj()
    raw = decoder.decompress(base64.b64decode(stream, validate=True), 1600000)
    assert decoder.eof and not (decoder.unused_data or decoder.unconsumed_tail)
    prior = [0]*4
    steps = [[0]*4 for _ in range(129)]
    for i, line in enumerate(raw.decode('ascii').splitlines()):
        code, *field = line.split()
        assert code in FLAGS and len(field) == 4
        step = [int(c)+x for c, x in zip(field, steps[i % 129])]
        steps[i % 129] = step
        prior = [u+v for u, v in zip(prior, step)]
        w = tuple(5*v-sum(prior) for v in (0, *prior))
        assert tuple(sorted(w)) == w
        yield code, w


def address(j, x, y):
    if x == ENDS[j]:
        return j, x, 0
    if x == 0:
        if y == 64:
            return 0, 0, y
        if y < 64:
            return j % 2, 0, y
        return min(j, 3-j), 0, y
    return j, x, y


def mesh():
    stream = data()
    seen = {}
    for j, end in enumerate(ENDS):
        for x in range(end+1):
            for y in range(129):
                key = address(j, x, y)
                if key not in seen:
                    seen[key] = next(stream)
                if y == 0:
                    check_side(seen[key], 1+j % 2)
                if y == 128:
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


# The weights are in units of 1/126.
TERMINALS = (
    ((U, V, W, P, D), (0, 16, 16, 157, 157), (3,)),
    ((V, C, P, D, U), (-142, -142, -35, -35, 0), (2,)),
    ((D, P, U, V, R), (-9, -8, 0, 0, 0), (0, 2)),
    ((V, B, R, D, P), (-25, -25, -25, -25, 0), ()),
)


# Use the same trial construction as in the four-component system.
# The corrections have denominator UNIT * SUB. We skip both rows of
# interior edges used by the separating path on the fourth strip.
SUB = 10**4
ZERO = (0,)*5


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
        out[j] = tuple(z[:4])+(-sum(z[:4]),)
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
            times = TIMES[:ENDS[j]+1]
            p, q = (ANGLES, times) if vertical else (times, ANGLES)
            forbidden = (34 if vertical else 37) if j == 3 else None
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
                    for d in range(5):
                        x, y = a[d], b[d]
                        slope = (u[d]+v[d]-w[d]-z[d])*SUB
                        along += 10*(x*x+x*y+y*y)
                        normal += 3*(x-y)**2+15*slope*(x-y)
                    sums[l] += along*h
                    sums[h] += normal*l
    change = sum(Q(v, d) for d, v in sums.items()) / (90*(UNIT*SUB)**2)
    return used, change


def upper():
    assert len(KNOTS) == 65 and len(TIMES) == 257
    assert all(x < y for x, y in zip(TIMES, TIMES[1:]))
    pts = mesh()
    lo, hi, log_hi = integrals()
    seam = ([(3, 34, y) for y in range(38)] +
            [(3, x, 37) for x in range(34)] +
            [(1, 0, y) for y in range(37, 129)])
    spread = max(w[-1]-w[0] for node in seam for _, w in [pts[address(*node)]])
    assert Q(spread, UNIT) <= Q('4.386868')
    sums = defaultdict(int)
    terminal = Q(0)
    for j, end in enumerate(ENDS):
        def get(x, y):
            return pts[address(j, x, y)]
        for x in range(end):
            dt = TIMES[x+1]-TIMES[x]
            for y in range(128):
                da = ANGLES[y+1]-ANGLES[y]
                a, b, c, d = get(x, y), get(x+1, y), get(x, y+1), get(x+1, y+1)
                corr = mixed(a, b, c, d)
                sums[dt] += da * (3*(distance2(a, b)+distance2(c, d))-corr)
                sums[da] += dt * (3*(distance2(a, c)+distance2(b, d))-corr)
        code, weights = get(end, 0)
        flag, raw, ties = TERMINALS[j]
        assert all(w == weights[i] for w, i in zip(weights, relative(FLAGS[code], flag)))
        assert tuple(i for i in range(4) if weights[i] == weights[i+1]) == ties
        s = tuple(Q(5*v-sum(raw), 630) for v in raw)
        assert tuple(sorted(s)) == s
        t = hi * TIMES[end] / (2*GRID)
        terminal += (t+(log_hi/2 if j < 2 else 0))*sum(v*v for v in s)
        terminal -= sum(v*w for v, w in zip(s, weights))/UNIT
    energy = sum(Q(v, h) for h, v in sums.items()) / (12*lo*UNIT**2)
    edges, change = patches(pts)
    assert change < 0
    return len(pts), energy, terminal, Q(spread, UNIT), edges, -change/(2*hi)


def check():
    if not __debug__:
        raise RuntimeError('Use Python with assertions enabled.')
    n, a, b, spread, edges, gain = upper()
    z = a+b-gain+Q(115, 126**2)*integrals()[2]
    print("Maximum spread on the infinity seam", spread)
    assert n == 94689 and z < Q('-2.02603420')
    print('Trial vertices, cells, flags', n, 128*sum(ENDS), len(FLAGS))
    print('Energy times 1e8, rounded up', -((-a*10**8)//1))
    print('Terminal terms times 1e8, rounded up', -((-b*10**8)//1))
    assert edges == 179173 and gain > Q('0.00028280868')
    print('Modified edges and gain times 1e11, rounded down', edges, (gain*10**11)//1)
    print('Total including trace and basis terms, times 1e8, rounded up', -((-z*10**8)//1))
    return spread, -z


if __name__ == '__main__':
    check()
