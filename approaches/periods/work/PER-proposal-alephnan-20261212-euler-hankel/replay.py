"""Exact checks of Euler minors, Python 3.10+ standard library."""

from fractions import Fraction as Q
from math import comb, factorial, isqrt, lcm, log, prod


# Explicit power sums in Z[z]/(z^d-1). The coefficient at z^0 is
# the normalized mean over all d-th roots, including nonprimitive ones.
def trace(d, limit, reciprocal):
    def act(v, shifted):
        if not shifted:
            return [10*t for t in v]
        return [10*t + v[i-1] + v[(i+1) % d] for i, t in enumerate(v)]

    e = [1] + [0]*(d-1)
    a, b = not reciprocal, reciprocal
    first = act(e, a)
    second = [x-2*y for x, y in zip(act(first, a), act(e, b))]
    u = [[3*t for t in e], first, second]
    for _ in range(3, limit+1):
        u.append([x-y+z for x, y, z in zip(act(u[-1], a), act(u[-2], b), u[-3])])
    return [d*v[0] for v in u]


def source(K, limit):
    n = 2*limit + 1
    cols = []
    for d in range(1, K+3):
        cols.append([a-b for a, b in zip(trace(d, n, False), trace(d, n, True))])
    M = [0]*(n+1)
    weights = []
    for d in range(1, K+1):
        col = [Q(v - d*(a-b), 2) for v, a, b in zip(cols[d-1], cols[-1], cols[-2])]
        assert col[:d] == [0]*d and col[d] == d
        c, rem = divmod(1+2*K*(d == K)-M[d], d)
        assert rem == 0
        weights.append(int(c))
        M = [x+c*y for x, y in zip(M, col)]
    c = sum(i*t for i, t in enumerate(weights, 1))
    weights += [c, -c]
    assert all(x.denominator == 1 for x in M)
    assert M[:K+1] == [0] + [1]*(K-1) + [1+2*K]
    U = [(-1)**j * Q((t-1)**2*(t+2), 2*(2*j+1)**2) for j, t in enumerate(M[1::2])]
    return weights, U


def series(U, N):
    # A separate division-free determinant in the truncated series ring.
    # Strip the common x^s0 from each row before any product.
    lim = len(U) - 1
    s = next(i for i, a in enumerate(U) if a)
    top = lim - N*s
    inds = [0, *range(2, N+1)]
    scale = lcm(*(x.denominator for x in U))
    w = [int(scale*x) for x in U[s:s+top+1]]
    deriv = [[a*(2*j+1)**k for j, a in enumerate(w, s)] for k in range(2*N+1)]
    states = {0: [1]}
    for i in inds:
        update = {}
        for mask, A in states.items():
            for j, b in enumerate(inds):
                if mask >> j & 1:
                    continue
                z = update.setdefault(mask | (1 << j), [0]*(top+1))
                sign = (-1)**((mask >> (j+1)).bit_count())
                B = deriv[i+b]
                for k, a in enumerate(A):
                    if a:
                        t = sign*a
                        for h in range(top-k+1):
                            z[k+h] += t*B[h]
        states = update
    den = scale**N * prod(2**i*factorial(i) for i in inds)**2
    return [Q(0)]*(N*s) + [Q(v, den) for v in states[(1 << N)-1]]


def first_term(U, N):
    S = [i for i, t in enumerate(U) if t][:N]
    delta = prod(j-i for j in S for i in S if i < j)
    elem = sum(prod(Q(2*i+1, 2) for i in S if i != j) for j in S)
    a = delta*elem/prod(factorial(i) for i in range(2, N+1))
    return sum(S), a*a*prod(U[i] for i in S)


def prime(n):
    return n >= 2 and all(n % i for i in range(2, isqrt(n)+1))


def vp(t, p):
    assert t
    r = 0
    while t % p == 0:
        r += 1
        t //= p
    return r


def check_source():
    limit = 110
    D = [1]
    for i in range(1, 2*limit+2):
        D.append(lcm(D[-1], i))
    for K in (3, 5, 7):
        weights, U = source(K, limit)
        print(f'K={K} weights={weights}')
        if K == 3:
            assert weights == [1, -11, 111, 312, -312]
        for N in (1, 2, 3, 4):
            A = series(U, N)
            first, lead = first_term(U, N)
            assert not any(A[:first]) and A[first] == lead
            b = N*(K-1)//2 + comb(N, 2)
            assert first >= b
            fixed = 2**(N-1)*factorial(N)*factorial(N-1)
            prefix = []
            q = 1
            for j, t in enumerate(A):
                q = lcm(q, t.denominator)
                prefix.append(q)
                if j >= b:
                    k = (2*(j-b)+K+2*N-2)//K
                    assert (fixed*D[k])**2 % q == 0
            S = [j for j, t in enumerate(U) if t][:N-1]
            count, lost = 0, []
            for p in range(3, 2*limit+1):
                if (not prime(p) or p <= 2*max(S, default=0)+1 or p <= N or
                        2*K*(2*K+3) % p == 0):
                    continue
                j = (K*p-1)//2 + sum(S)
                if j <= limit:
                    v = max(0, 2-sum(vp(U[i].numerator, p) for i in S))
                    assert vp(prefix[j-1], p) == 0 and vp(prefix[j], p) == v
                    if v == 2:
                        count += 1
                    else:
                        lost.append((p, v))
            assert count
            print(f'  N={N} first={first} shells={count} exceptions={lost} q[50,80,110]=' +
                  ','.join(str(prefix[j]) for j in (50, 80, 110)))


# The target check uses ascending coefficient lists over F_p.
P = 23509
I = 16441


def mul(A, B):
    C = [0]*(len(A) + len(B) - 1)
    for i, a in enumerate(A):
        for j, b in enumerate(B):
            C[i+j] += a*b
    return [x % P for x in C]


def rem(A, B):
    assert B and B[-1]
    if len(B) == 1:
        return [0]
    A = A[:]
    z = pow(B[-1], -1, P)
    while len(A) >= len(B):
        a = A.pop()*z % P
        s = len(A) - len(B) + 1
        for j, b in enumerate(B[:-1]):
            A[s+j] = (A[s+j]-a*b) % P
    while len(A) > 1 and A[-1] == 0:
        A.pop()
    return A


def gcd_degree(A, B):
    while B != [0]:
        A, B = B, rem(A, B)
    return len(A)-1


def pairs(A):
    # The polynomial on all ordered products, by Newton identities.
    d = len(A)-1
    assert A[-1] == 1 and d*d < P
    powers = [d]
    B = [1]
    for j in range(1, d*d+1):
        t = -sum(A[-1-i]*powers[j-i] for i in range(1, min(j, d+1)))
        if j <= d:
            t -= j*A[-1-j]
        powers.append(t % P)
        coeff = -sum(B[j-i]*powers[i]**2 for i in range(1, j+1))
        B.append(coeff*pow(j, -1, P) % P)
    return B[::-1]


def check_target():
    assert prime(P) and (I*I+1) % P == 0
    S = [2, -2, -1] + [x for x in range(P) if (x*x+x-1) % P == 0]
    assert len(S) == 5 and (-9*I-9) % P == S[-1]
    s0, z0 = 440833844, 161358708
    assert s0 % P == S[-1] and z0 % P == I
    assert (s0*s0+s0-1) % (P*P) == 0
    assert (z0**3-(10+s0)*z0**2+10*z0-1) % (P*P) == 0
    assert (1+z0*z0) % (P*P) == 17773*P
    A = [1]
    for s in S:
        A = mul(A, mul([-1, 10, -10-s, 1], [-1, 10+s, -10, 1]))
    assert gcd_degree(A, [j*A[j] % P for j in range(1, len(A))]) == 0
    B = pairs(A)
    C = [a*pow(I, j, P) % P for j, a in enumerate(A)][::-1]
    T = [1]
    for _ in range(30):
        T = mul(T, C)
    d = gcd_degree(B, T)
    assert d == 88
    print(f'p={P} i={I} parameters={S} squarefree=yes triples={d}')
    m = -312
    total = 6*sum((a*pow(2, -1, P))**2 for a in (101, 301, 222, -624, -624)) % P
    b = 3*m*(m*m-total-1)*pow(2, -1, P) % P
    c = m**3*pow(2, -1, P) % P
    assert (total, b, c) == (6226, 2570, 1150)
    print(f'S={total} b={b} c={c}')
    size = 256
    a = [factorial(3+2*j)*(b-c*pow(3, -4-2*j, P)) % P for j in range(2*size)]
    Z = [a[i:i+size] for i in range(size)]
    det = 1
    for k in range(size):
        assert Z[k][k]
        det = det*Z[k][k] % P
        if k+1 in (1, 2, 4, 8, 16, 32, 64, 128, 256):
            n = 2*k+3
            print(f'  N={n} block determinant={det} v_p(alpha)={1-n*n}')
        inv = pow(Z[k][k], -1, P)
        for i in range(k+1, size):
            z = Z[i][k]*inv % P
            Z[i][k+1:] = [(v-z*w) % P for v, w in zip(Z[i][k+1:], Z[k][k+1:])]
    print('All 256 consecutive leading block determinants nonzero.')


def digit_product(m):
    # Product of row m of Pascal's triangle modulo P, with m < P.
    c = total = 1
    for j in range(1, m+1):
        c = c*(m-j+1)*pow(j, -1, P) % P
        total = total*c % P
    return total


def check_subsequence():
    # The first three exact specialization costs. Large determinants are
    # covered by the proof. This checks their antidiagonal weights,
    # digit products, and the factorial contribution to each exponent.
    upper, lower = digit_product(P-2), digit_product(P-1)
    assert (upper, lower) == (P-1, 1)
    for a in (1, 2, 3):
        n = (P-1)*P**(a-1)-1
        h = I*pow(2, -1, P)*(2570-1150*pow(3, -n-1, P)) % P
        assert h and n % 2 == 1
        f = sum(n // P**j for j in range(1, a+1))
        assert n < P**a
        bins = pow(upper, P**(a-1), P)*pow(lower, (a-1)*((n+1)//P), P)
        unit = pow(-1, (n-1)*(n-2)//2, P)*pow(h, n-1, P)*bins % P
        assert unit == pow(h, -2, P) == 5232
        v = 1-n*n-2*f
        print(f'a={a} N={n} h_N={h} unit={unit} v_p(N!)={f} v_p(alpha)={v}')


def check_real():
    # The real Gram matrix of sech(pi t) has exponential generating
    # function sec(z/2). Test the odd projection and the even residual
    # polynomial independently of the trace-dependent sine sum.
    limit = 16
    moment = [Q(1)]
    for n in range(1, 4*limit+1):
        moment.append(-sum(Q((-1)**(j//2)*comb(n, j), 2**j)*moment[n-j]
                           for j in range(2, n+1, 2)))
    # Coefficients of P_n in increasing powers.
    polynomials = [[Q(1)], [Q(0), Q(2)]]
    for j in range(1, 2*limit):
        prev = polynomials[j-1] + [Q(0)]*2
        xcurr = [Q(0)] + polynomials[j]
        polynomials.append([(2*x-j*y)/(j+1) for x, y in zip(xcurr, prev)])
    a = Q(2)
    projection = []
    norm = Q(0)
    for m in range(1, 257):
        if m > 1:
            a *= Q(-2*(m-1), 2*m-1)
        norm += a*a
        bound = 4*m*m*a*a/(2*m+1)
        if m <= limit:
            odd = polynomials[2*m-1]
            assert sum(t*moment[j-1] for j, t in enumerate(odd) if j) == a
            projection = [x+a*y for x, y in zip(projection+[0, 0], odd)]
            assert all(sum(t*moment[i+j] for j, t in enumerate(projection))
                       == moment[i-1] for i in range(1, 2*m, 2))
            assert norm == sum(t*moment[j-1] for j, t in enumerate(projection) if j)
            residual = [m*a*t for t in polynomials[2*m]]
            residual[0] += 1
            assert residual == [0]+projection
        if m in (1, 2, 8, 32, 128, 256):
            print(f'N={2*m},{2*m+1} odd_norm_sq={float(norm):.9f} '
                  f'correction_multiplier={float(bound):.9f}')


if __name__ == '__main__':
    check_source()
    check_target()
    check_subsequence()
    check_real()
    print(f'log(2)={log(2):.8f} log(p)={log(P):.8f}')
    print(f'source Cauchy threshold={log(1.5)/log(4*12**6):.8f}')
