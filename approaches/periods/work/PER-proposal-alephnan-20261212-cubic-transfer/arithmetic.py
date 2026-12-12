"""Exact finite controls for both conjugate Fricke series."""

from fractions import Fraction as Q
from math import comb, isqrt, lcm

ZERO = (0, 0)


def plus(*pairs):
    return tuple(sum(x) for x in zip(*pairs))


def times(q, p):
    return q*p[0], q*p[1]


def mul(p, q):
    a, b = p
    x, y = q
    return a*x+2*b*y, a*y+b*x


def sign(p):
    a, b = p
    if a*b >= 0:
        return int(a+b > 0)-int(a+b < 0)
    return (1 if a > 0 else -1)*(1 if a*a > 2*b*b else -1)


def v2(x):
    if not x:
        return 10**9
    a, b = x.numerator, x.denominator
    return (a & -a).bit_length()-(b & -b).bit_length()


def twice_val(p):
    return min(2*v2(p[0]), 1+2*v2(p[1]))


def sequences(N):
    A, B, derivative = [(1, 0)], [ZERO], [ZERO]
    for j in range(1, N+1):
        c = 6*j*(j-1)+2, 1-2*j

        def transfer(row):
            return plus(mul(c, row[j-1]), times(-(j-1)**2, row[j-2]))

        A.append(times(Q(1, j*j), transfer(A)))
        B.append((Q(1, 4), Q(1, 8)) if j == 1 else times(Q(1, j*j), transfer(B)))
        z = plus(transfer(derivative), mul((12*j-6, -2), A[j-1]),
                 times(-2*(j-1), A[j-2]), times(-2*j, A[j]))
        derivative.append(times(Q(1, j*j), z))
    return A, B, derivative


def h_odd(l):
    return Q(4**l, (2*l+1)*comb(2*l, l))**2/4


def initial(N):
    a = [(Q(comb(j, j//2), 2**j)**2 if j % 2 == 0 else Q(0)) for j in range(N+1)]
    b = []
    for j in range(N+1):
        if j % 2:
            w = h_odd(j//2)
            b.append((w*sum(a[:j]), w/2))
        else:
            b.append((a[j]*sum(h_odd(i) for i in range(j//2)), 0))
    return a, b


def diagonal(row, j):
    # (1-z^2) (R^j)' = -2j R^j, followed by D_s = 1+s z/(1+z)
    r, g = [1], []
    for k in range(1, j+1):
        v = -2*j*r[-1]+((k-2)*r[k-2] if k > 1 else 0)
        assert v % k == 0
        r.append(v//k)
    for k, x in enumerate(r):
        g.append(x-(g[-1] if k else 0))
    return times((-1)**j, plus(*(mul(row[j-k], (r[k], g[k-1] if k else 0))
                                 for k in range(j+1))))


def check_sequences(A, B):
    a, b = initial(60)
    for j in range(61):
        assert diagonal([(x, 0) for x in a], j) == A[j]
        assert diagonal(b, j) == times(-1, B[j])
    rho = -sum(h_odd(k) for k in range(len(A)+1))
    D = 1
    for j in range(1, len(A)):
        D = lcm(D, j)
        assert all((x.denominator >> v2(x.denominator)) == 1
                   for x in (*A[j], *times(D*D, B[j])))
        W = plus(mul(A[j-1], B[j]), times(-1, mul(A[j], B[j-1])))
        assert times(j*j, W) == B[1]
        assert twice_val(A[j]) == -4*j+4*j.bit_count()+j % 2
        residual = plus(times(rho, A[j]), times(-1, B[j]))
        assert twice_val(residual) >= 4*j-16*(j+2).bit_length()
    print("diagonal 0..60 both sequences")
    print("Wronskian, dyadic and odd checks through", len(A)-1)


def check_blocks(A, B, D):
    count = 0
    for p in range(3, isqrt(len(A))+1, 2):
        if any(p % d == 0 for d in range(3, isqrt(p)+1, 2)):
            continue
        chi, mod = (-1)**(p//2), p*p
        unit = pow(4, 1-p, mod)

        def reduce_pair(x):
            return tuple((v.numerator*pow(v.denominator, -1, mod)) % mod for v in x)

        for l in range(p):
            aa = times(pow(unit, l, mod), (A[l][0], chi*A[l][1]))
            bb = times(pow(unit, l, mod), (chi*B[l][0], B[l][1]))
            for j in range(p):
                factor = plus(A[j], times(l*p, D[j]))
                assert reduce_pair(A[l*p+j]) == reduce_pair(mul(aa, factor))
                assert reduce_pair(times(mod, B[l*p+j])) == reduce_pair(mul(bb, factor))
                count += 1
    print("prime-square checks 3..", isqrt(len(A)), "all l,j<p, count", count)


def filtered(row, m):
    b = [comb(10*m, k)*(-6)**k for k in range(10*m+1)]
    for _ in range(2*m):
        b = [x-6*y+z for x, y, z in zip(b+[0, 0], [0]+b+[0], [0, 0]+b)]
    assert len(b) == 14*m+1 and sum(b) == (-5)**(10*m)*(-4)**(2*m)
    assert all(v2(x) >= k-4*m for k, x in enumerate(b))
    return tuple(plus(*(times(x, row[118*m+k+i]) for k, x in enumerate(b)))
                 for i in (0, 1))


if __name__ == "__main__":
    a0, b0, d0 = sequences(31**2-1)
    check_sequences(a0, b0)
    check_blocks(a0, b0, d0)
