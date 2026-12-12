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


def primes(top):
    sieve = bytearray([1])*(top+1)
    for i in range(2, isqrt(top)+1):
        if sieve[i]:
            sieve[i*i::i] = b'\x00'*((top-i*i)//i+1)
    return [i for i in range(2, top+1) if sieve[i]]


def saving(N, p, k):
    inside = (64*N < 3*p and 2*p <= 53*N if k == 2
              else 16*N < p and 3*p <= 53*N)
    if not inside:
        return 0
    first = max(70*N, 22*N + k*p + 1)
    end = min(78*N, 9*N + (k+1)*p)
    return max(0, end - first - 3*N)


def log_bounds(x):
    y = (x-1)/(x+1)
    low = sum(2*y**i/i for i in range(1, 48, 2))
    error = 2*abs(y)**49/(49*(1-y*y))
    return low-error, low+error


def costs(log2):
    K, R = 78*(2+log2), Q("295.062")
    step = R + (R+70) + 70 + 2*(R+K+6)
    return K, R, step


def analytic_checks():
    two = log_bounds(Q(2))[1]
    points = [0, Q(59, 2), Q(69, 2), 39, Q(81, 2), 48, 69, 70, 78]
    losses = [116, 116, 106, 106, 103, 73, 10, 8, 0]
    assert sum(Q((y-x)*(a+b), 2) for x, y, a, b in
               zip(points, points[1:], losses, losses[1:])) == Q(24733, 4)
    areas = []
    for points, heights in [([Q(64, 3), 23, 24, Q(53, 2)], [0, 5, 5, 0]),
                            ([16, Q(69, 4), Q(53, 3)], [0, Q(5, 4), 0])]:
        areas.append(sum(Q((y-x)*(h+k), 2) for x, y, h, k in
                         zip(points, points[1:], heights, heights[1:])))
    assert sum(areas) == Q(395, 24)
    D = Q("6447.4755")
    assert 58**2*(Q("2.255858836")-two/2)+Q("24.64") > D
    eta = Q("49.08")
    assert D - Q(24733, 4) + (1417-Q(14009, 8))*two + sum(areas) > eta
    K, R, step = costs(two)
    assert Q("278.376313578")+58*log_bounds(Q(4, 3))[1] < R
    a = Q(39, 8)
    assert (6*log_bounds(12/(6+a))[1]+a*log_bounds(2*a/(6+a))[1]) < Q("0.059")
    assert (70*log_bounds(Q(70, 73))[1] + 3*log_bounds(Q(3, 73))[1] + 5*two) < 0
    delta = Q(1, 16)
    for rows, target in [(Q(1, 16), Q("0.21")), (Q(1, 8), Q("0.13"))]:
        assert (eta - 58*delta - K*rows)/(R/2-delta) > target
    delta1 = Q(1, 15)
    slack = eta - 58*delta1 - K*Q(9, 128) - step/128
    assert slack > Q("16.75")
    assert slack/(R/2-delta1) > Q("0.11")
    assert slack/(R-delta1) > Q(1, 18) > Q(2*560, 128*159)
    print("areas", *areas, "sum", sum(areas))
    print("eta >", eta, "shifted slack >", Q("16.75"), "rank > 0.11N")


def controls():
    ns = [32768, 65536, 131072]
    ps = primes(53*ns[-1]//2)
    two = log(2)
    K, R, step = costs(two)
    base = 6447.4755 - 24733/4 + (1417 - 14009/8)*two
    for N in ns:
        gain = sum(log(p)*(saving(N, p, 2)+saving(N, p, 3)) for p in ps)/N**2
        shift, rows = N//128, N//16
        t = shift//159
        charge = ((rows+shift)*K + shift*step)/N
        print("N", N, "shifts", shift, "t", t, "gain", f"{gain:.6f}",
              "charge", f"{charge:.6f}", "balance", f"{base+gain-charge-58/15:.6f}")


if __name__ == '__main__':
    analytic_checks()
    controls()
    check_digits()
    b0, a0 = seeds()
    for e0, q0 in [(0, 673), (1, 577), (-1, 421)]:
        f0 = seed(e0, q0, b0, a0)
        assert irreducible(f0, q0)
        print("evaluation", e0, "prime", q0, "degree 53 irreducible, ascending residues")
        print(*f0)
