"""Check eigenbasis reductions, shifts and trace products independently."""

from fractions import Fraction
from itertools import product
from math import prod

from replay import entry, facval, pivots, row, twice_eta, val, w


def valuation(x):
    return val(x.numerator) - val(x.denominator) if x else float("inf")


def transpose(a):
    return [list(row) for row in zip(*a)]


def multiply(a, b, p=0):
    result = [[sum(u*v for u, v in zip(row, col)) for col in zip(*b)] for row in a]
    if p:
        return [[x % p for x in row] for row in result]
    return result


def solve(a, b, p=0):
    """Solve A X = B by ordinary row operations over Q or F_p."""
    n = len(a)
    t = [x + y for x, y in zip(a, b)]
    for i in range(n):
        j = next(j for j in range(i, n) if t[j][i])
        t[i], t[j] = t[j], t[i]
        inv = pow(t[i][i], -1, p) if p else Fraction(1, t[i][i])
        t[i] = [inv * x for x in t[i]]
        for j in range(n):
            if j != i and t[j][i]:
                t[j] = [y - t[j][i]*x for x, y in zip(t[i], t[j])]
                if p:
                    t[j] = [x % p for x in t[j]]
    return [row[n:] for row in t]


def column_basis(labels, b):
    """Columns Z_i expressed in the unscaled cardinal polynomial basis."""
    n = len(labels)

    def value(j, i):
        num = (prod(-j - b + y for y in range(i))
               * prod(-2*j - 2*k - 1 for k in range(n-1-i)))
        den = prod(l - j for l in labels if l != j)
        return Fraction(num, den << i)

    return [[value(j, i) for i in range(n)] for j in labels]


def difference(a, b):
    return [[x-y for x, y in zip(u, v)] for u, v in zip(a, b)]


def identity(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def local_check(n):
    labels = range(n)
    u = column_basis(labels, 0)
    coeff = []
    for power in (0, 1):
        h = [[entry(i, j)[power] for j in labels] for i in labels]
        coeff.append(multiply(multiply(transpose(u), h), u))
    base, slope = coeff
    eta = Fraction(twice_eta(1 << (64*n + 64)), 2)
    a = [2*n-1 - 4*(n-1) + 7*i + 3*facval(i) for i in reversed(range(n))]
    e = [2-i + facval(i) - 2*facval(n-1-i) for i in range(n)]
    lam = [-1-w(i)+5*w(n-1-i) for i in labels]
    assert lam == [x-y for x, y in zip(a, e)]
    assert all(x-y >= 6 for x, y in zip(lam, lam[1:]))
    for i, j in product(labels, repeat=2):
        yy = slope[i][j]
        xx = base[i][j] + eta*yy
        lower = a[i]+4*(i-j)
        assert valuation(xx) >= lower + int(j > i)
        assert valuation(yy) >= e[i] + int(j < i)
        if i == j:
            assert valuation(xx) == a[i] and valuation(yy) == e[i]
        for r, x in enumerate(lam):
            scale = min(a[i], e[i]+x)+4*(max(0, i-r)-max(0, j-r))
            vv = valuation(xx + Fraction(2)**x*yy)
            assert vv >= scale
            if i == j:
                assert (vv == scale) == (i != r)
            if not (i <= j <= r or r <= j <= i) or i == r:
                assert vv > scale
    return [[x*Fraction(2)**(2*i+1-n) for i, x in enumerate(line)] for line in u]


def shift_check(n, monic):
    labels = range(n)
    half = Fraction(1, 2)
    gamma = half-n
    k = [[-i if i == j else gamma if i > j else 0 for j in labels] for i in labels]
    d = solve(monic, [[-j*x for x in line] for j, line in enumerate(monic)])
    for line in difference(d, k):
        assert all(x == line[0] for x in line)
    for e in labels:
        for s in range(e+1):
            for i in range(e, n):
                for j in labels:
                    z = -j
                    a = prod(z-half-t for t in range(e))
                    b = prod(z+n-1-t for t in range(s))
                    c = prod(z-half-t for t in range(s, e))
                    left = a*monic[j+s][i] if j+s < n else 0
                    assert left == b*c*monic[j][i-s]
    il = [[int(i == j)-int(i == j+1) for j in labels] for i in labels]
    power = identity(n)
    for t in range(1, min(5, n+1)):
        previous = power
        power = multiply(power, il)
        step = [[-i*il[i][j]+(gamma-t)*int(i == j+1) for j in labels] for i in labels]
        assert multiply(power, k) == multiply(step, previous)


def nullspace(rows, prime):
    """Return a basis of the right kernel over the given prime field."""
    size = len(rows[0])
    pivots = []
    for i in range(size):
        r = len(pivots)
        q = next((j for j in range(r, len(rows)) if rows[j][i] % prime), None)
        if q is None:
            continue
        rows[r], rows[q] = rows[q], rows[r]
        inv = pow(rows[r][i], -1, prime)
        rows[r] = [(x*inv) % prime for x in rows[r]]
        for j in range(len(rows)):
            if j != r and rows[j][i] % prime:
                c = rows[j][i]
                rows[j] = [(x-c*y) % prime for x, y in zip(rows[j], rows[r])]
        pivots.append(i)
    basis = []
    for i in range(size):
        if i not in pivots:
            vec = [0]*size
            vec[i] = 1
            for j, h in enumerate(pivots):
                vec[h] = -rows[j][i] % prime
            basis.append(vec)
    return basis


def dot(u, v, p):
    return sum(x*y for x, y in zip(u, v)) % p


def op(v, i, s, p, transposed=False):
    if transposed:
        return [0]*s+[(-j)**i*x % p for j, x in enumerate(v[:len(v)-s])]
    return [(-j)**i*x % p for j, x in enumerate(v[s:])]+[0]*s


def band_check(size, degree, shift):
    """Test (R3) when reduction of every evaluated entry is zero."""
    def entry(i, j, top):
        s = j-i
        if s == top:
            return prod(i-y for y in range(degree))
        if -degree <= s <= shift:
            return 2*(1+i**2+(s+degree)**3)
        return 0

    counts = []
    for top in (-degree, 0, shift):
        block = [[entry(i, j, top) for i in range(size)]
                 for j in range(shift, size-degree)]
        assert all(x % 2 == 0 for line in block for x in line)
        vals = pivots(block, 2, 2*size)
        assert len(vals) >= size-4*degree-shift
        assert vals and min(vals) >= 1
        counts.append(len(vals))
    print("band", size, degree, shift, "detected", *counts, "bound", size-4*degree-shift)


def combinations_check(n):
    p = 65537

    def reduced(x):
        return x.numerator*pow(x.denominator, -1, p) % p

    m = [[reduced(-Fraction(entry(i, j)[0], row(i)[2])) for j in range(n)]
         for i in range(n)]
    mt = transpose(m)

    def apply(v, matrix=m, sign=1):
        return [sign*dot(t, v, p) % p for t in matrix]

    def group(t):
        return product(range(t+1), repeat=2)

    def pick(basis):
        weights = [pow(i+3, i+10, p) for i in range(len(basis))]
        return [dot(column, weights, p) for column in zip(*basis)]

    def comm(i, s):
        left = transpose([op(x, i, s, p) for x in mt])
        right = [op(x, i, s, p, True) for x in m]
        return difference(left, right)

    for i, line in enumerate(comm(0, 1)[:-1]):
        for j, y in enumerate(line[1:], 1):
            t = Fraction(1, 2*j-1)
            factor = t/((i+1)*row(i)[2])
            assert (y-reduced(factor*(row(j-1)[0]+1+t+Fraction(1, 2*i+1)))) % p == 0

    def opposite_kernel(d, extra):
        rows = [line for i, s in group(d) for line in transpose(comm(i, s))]
        kernel = nullspace(rows+extra, p)
        assert len(kernel) >= n-(11*d+2)-len(extra)
        return kernel

    r = 7
    column_kernel = nullspace([line for i, s in group(2) for line in comm(i, s)], p)
    assert len(column_kernel) >= n-24
    v = pick(column_kernel)
    u = apply(v)
    tests = []
    trace = []
    for i, s in group(2):
        x, y = op(v, i, s, p), op(u, i, s, p)
        assert apply(x) == y
        tests.extend([x, y, apply(y, m, -1)])
        trace.append([(2*t-r*w) % p for t, w in zip(y, x)])
    assert len(nullspace(tests[:], p)) == n-27
    opposite = opposite_kernel(1, trace)
    b = pick(opposite)
    a = apply(b, mt, -1)
    dual_tests = []
    for i, s in group(1):
        x, y = op(a, i, s, p, True), op(b, i, s, p, True)
        assert apply(y, mt, -1) == x
        dual_tests.extend([y, apply(y, mt), apply(x, mt)])
    assert len(nullspace(dual_tests, p)) == n-12
    outputs = []
    for i, s in group(2):
        x, y = op(v, i, s, p), op(u, i, s, p)
        q = dot(b, x, p)
        value = dot(a, y, p)
        assert (2*dot(b, y, p)-r*q) % p == 0
        for t in (0, 1, 7, -4):
            left = dot([z+t*h for z, h in zip(a, b)], [z-t*h for z, h in zip(y, x)], p)
            assert (left-value+(t*t-r*t)*q) % p == 0
        outputs.append([value, q])
    assert not nullspace(outputs, p)
    print(n, "dims after boundary, opposite with traces", len(column_kernel), len(opposite),
          "test ranks 27 12, product rank 2")


if __name__ == "__main__":
    for size in range(1, 13):
        shift_check(size, local_check(size))
    print("Basis estimates, monic shift identities and K reduction for n=1,...,12")
    for test in [(24, 2, 1), (48, 4, 2), (96, 6, 3)]:
        band_check(*test)
    for size in (48, 56, 64):
        combinations_check(size)
