"""Prime seed checks and discrete rate controls. Python 3.10+ standard library."""

from fractions import Fraction as Q
from functools import cache
from math import comb, isqrt, log


@cache
def c(i):
    return Q(comb(i, i // 2), 1 << i) if i >= 0 and i % 2 == 0 else Q(0)


def moment(i):
    return 2 / ((i + 1) * c(i)) if i >= 0 and i % 2 == 0 else Q(0)


@cache
def rational(i, j):
    if i and j:
        return rational(i - 1, j - 1) - moment(i - 1) / j
    if i:
        prev = (i - 1) * rational(i - 2, 0) if i >= 2 else Q(0)
        return (prev + moment(i - 2) + moment(i - 1)) / i
    if j >= 2:
        return ((j - 2) * rational(0, j - 2) + Q(2, j - 1)) / (j - 1)
    return Q(0)


@cache
def harmonic(i, order):
    return harmonic(i-1, order) + Q(1, i**order) if i else Q(0)


def ordinary(i, j):
    if i == j:
        return -harmonic(i, 2)
    return (harmonic(i, 1) - harmonic(j, 1)) / (i - j)


def slope(i, j):
    return 4 * c(i-j)


def pool(first, count, array):
    delta = (1, -3, 3, -1)
    return [[sum(x*y*array(i+r, j+s) for r, x in enumerate(delta)
                 for s, y in enumerate(delta))
             for j in range(9, 67)] for i in range(first, first+count)]


def seeds():
    """Entries on W_0,...,W_53,Z_48,...,Z_52 after eliminating low Z."""
    basic = pool(21, 54, rational)
    aux = pool(22, 53, ordinary)
    a = pool(21, 54, slope) + [[Q(0)]*58 for _ in range(5)]
    b = []
    for i, row in enumerate(basic):
        b.append([x - Q(3, 2) * sum(c(k-i)*aux[k][j] for k in range(i, 48, 2))
                  for j, x in enumerate(row)])
    b.extend([[-Q(3, 2)*x for x in row] for row in aux[48:]])
    return b, a


def det(rows, prime):
    ans = 1
    for i in range(len(rows)):
        k = next((k for k in range(i, len(rows)) if rows[k][i]), None)
        if k is None:
            return 0
        if k != i:
            rows[k], rows[i] = rows[i], rows[k]
            ans = -ans
        pivot = rows[i][i]
        ans = ans * pivot % prime
        inv = pow(pivot, -1, prime)
        tail = rows[i][i+1:]
        for k in range(i+1, len(rows)):
            scale = rows[k][i] * inv % prime
            if scale:
                rows[k][i+1:] = [(x - scale*y) % prime
                                  for x, y in zip(rows[k][i+1:], tail)]
    return ans


def seed(e, prime, b, a):
    """Interpolate the full 59-square augmented determinant over F_prime."""
    def reduce_matrix(m):
        return [[x.numerator*pow(x.denominator, -1, prime) % prime
                 for x in row] for row in m]

    bb, aa = reduce_matrix(b), reduce_matrix(a)

    def value(z):
        return det([[(x+z*y) % prime for x, y in zip(l, r)]
                    + [(e**i if i < 54 else 0) % prime]
                    for i, (l, r) in enumerate(zip(bb, aa))], prime)

    values = [value(z) for z in range(54)]
    f = [0]*54
    base = [1]
    for k in range(54):
        for j, x in enumerate(base):
            f[j] = (f[j] + x*values[0]) % prime
        base = [((x - k*y) * pow(k+1, -1, prime)) % prime
                for x, y in zip([0]+base, base+[0])]
        values = [(y-x) % prime for x, y in zip(values, values[1:])]
    for z in (-1, 101):
        assert value(z) == sum(x * pow(z, j, prime) for j, x in enumerate(f)) % prime
    return f


def irreducible(f, p):
    if not (f[0] and f[53]):
        return False
    for z in range(p):
        t = 0
        for x in reversed(f):
            t = (t*z + x) % p
        if not t:
            return False
    mod = [x * pow(f[53], -1, p) % p for x in f[:53]]

    def multiply(a, b):
        out = [0]*105
        for j, x in enumerate(a):
            if x:
                for k, y in enumerate(b):
                    out[j+k] += x*y
        for j in range(104, 52, -1):
            lead = out[j] % p
            for k, x in enumerate(mod):
                out[j-53+k] -= lead*x
        return [x % p for x in out[:53]]

    z = [0, 1]+[0]*51
    ans, base, exponent = [1]+[0]*52, z, p**53
    while exponent:
        if exponent & 1:
            ans = multiply(ans, base)
        base = multiply(base, base)
        exponent >>= 1
    return ans == z


def check_digits():
    """Cross-check all three monomial arrays against direct rational entries."""
    total = 0
    for N, ps in [(1, (19, 23, 29, 41, 59, 73)), (2, (31, 47, 79, 97)), (5, (83,))]:
        for p in ps:
            assert p*p > 4*78*N

            def zero(x):
                assert x.denominator % p and x.numerator % p == 0

            for i in range(78*N):
                for j in range(9*N, 70*N):
                    J, l = divmod(j, p)
                    I = (i-l)//p
                    e = c((j-i-1) % p)
                    reduced = rational(I, J) if I >= 0 else rational(0, J+1)
                    zero(p*p*rational(i, j) - e*reduced)
                    zero(c(i-j) - (-1)**((p-1)//2)*e*c(I-J))
                    zero(p*p*ordinary(i, j) - (i % p == l)*ordinary(i//p, J))
                    total += 1
    print("digit triples", total)


def log_bounds(x):
    y = (x-1)/(x+1)
    low = sum(2*y**i/i for i in range(1, 48, 2))
    error = 2*abs(y)**49/(49*(1-y*y))
    return low-error, low+error


def count(d):
    return (d+2)**2//4


def checks():
    two = log_bounds(Q(2))[1]
    intervals = [
        ([0, Q(59, 2), Q(69, 2), 39, Q(81, 2), 48, 69, 70, 78],
         [116, 116, 106, 106, 103, 73, 10, 8, 0]),
        ([Q(64, 3), 23, 24, Q(53, 2)], [0, 5, 5, 0]),
        ([16, Q(69, 4), Q(53, 3)], [0, Q(5, 4), 0]),
    ]
    areas = [sum(Q((y-x)*(h+k), 2) for x, y, h, k in
                 zip(points, points[1:], heights, heights[1:]))
             for points, heights in intervals]
    assert areas == [Q(24733, 4), Q(185, 12), Q(25, 24)]
    cost = areas[0] - sum(areas[1:]) + Q(14009, 8)*two
    eta, R, delta0, delta = Q("31.3"), 418, Q(1, 15), Q(1, 16)
    assert cost < Q("7380.580") and Q("2.20330")*58**2-cost > eta
    assert R > 58*Q("7.2")
    assert (eta-58*delta0)/(R-delta0) > Q(3, 50)
    assert (eta-58*delta0-Q(2*R, 50))/(R-delta0) > Q(3, 200)
    print('areas', *areas, 'eta', eta, 'R', R)
    print('N d m w-margin/N z-margin/N log-slack/N')
    for N in (10**14, 10**15, 10**16):
        n = 58*N
        d = isqrt(N//50)
        m = 800*d
        assert m < N
        for l in (d, 2*d):
            assert count(400*l) > 160*(count(400*l)-count(399*l))
        w = (eta-58*delta0)/(R-delta0) - Q(3*count(2*d)+16030*2*d, N)
        z = ((eta-58*delta0-Q(2*R*count(2*d), N))/(R-delta0)
             - Q(3*count(d)+16030*d, N))
        height = log(2*n*3*count(2*d)) + 2*d*log(4*n)
        print(N, d, m, f'{float(w):.8f}', f'{float(z):.8f}',
              f'{float(delta0-delta)-height/N:.8f}')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Use Python with assertions enabled.')
    checks()
    check_digits()
    b0, a0 = seeds()
    for e0, q0 in [(0, 673), (1, 577), (-1, 421)]:
        assert all(q0 % i for i in range(2, isqrt(q0)+1))
        f0 = seed(e0, q0, b0, a0)
        assert irreducible(f0, q0)
        print("evaluation", e0, "prime", q0, "degree 53 irreducible, ascending residues")
        print(*f0)
