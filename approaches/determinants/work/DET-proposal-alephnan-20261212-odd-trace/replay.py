"""Exact bounds for the odd gcd with four trace constraints."""

from fractions import Fraction as Q
from itertools import permutations
from math import comb, gcd, lcm, prod
from pathlib import Path
import json

from matrix import coarse, data, generators, graph, prime


def dot(x, y):
    return sum(u*v for u, v in zip(x, y))


def det(rows):
    n = len(rows)
    return sum((-1)**sum(x > y for k, y in enumerate(p) for x in p[:k])
               * prod(rows[i][p[i]] for i in range(n))
               for p in permutations(range(n)))


def operators(v):
    return [[i**k*q for i, q in enumerate(v[s:]+[0]*s)]
            for s in range(2) for k in range(2)]


def valuation(x, p):
    assert x
    a = 0
    while x % p == 0:
        x //= p
        a += 1
    return a


def combo(X, seed, p):
    """Small deterministic coefficients. Each resulting vector is checked."""
    a = []
    for _ in X:
        seed = (1664525*seed + 1013904223) % 2**32
        a.append((seed >> 12) % p)
    return [dot(r, a) for r in zip(*X)]


def local(p, X, den):
    power = valuation(den, p)
    V = generators(X, p, power)
    W = generators(list(zip(*X)), p, power)
    lower = min(valuation(z, p) for x in V for y in W if (z := dot(x, y)))

    def witness(seed):
        v = combo(V, seed, p)
        rows = [combo(W, seed*6+j, p) for j in range(5)]
        f = [2*dot(r, v) - den*v[i] for i, r in enumerate(X)]
        tests = operators(f)
        matrix = [[dot(x, r) for r in rows] for x in tests]
        z = [(-1)**i*det([r[:i]+r[i+1:] for r in matrix]) for i in range(5)]
        g = gcd(*z)
        if not g:
            return None
        u = [dot(z, col)//g for col in zip(*rows)]
        for M, y in ((X, v), (list(zip(*X)), u)):
            for x in operators(y)[:2]:
                assert all(dot(r, x) % p**power == 0 for r in M)
        assert all(dot(q, u) == 0 for q in tests)
        return [dot(u, col) for col in operators(v)]

    span_prime = {16: 5, 32: 13, 48: 23, 64: 31}[len(X)]
    images = []
    upper = None
    for t in range(1, 25):
        arr = witness(t)
        if arr is None:
            continue
        if p == span_prime:
            assert lower == 4 and all(z % p**4 == 0 for z in arr)
            images.append([z//p**4 % p for z in arr])
        if not arr[0]:
            continue
        val = valuation(arr[0], p)
        if upper is None or val < upper:
            upper, seed = val, t
        assert upper >= lower
        if upper == lower and (p != span_prime or rank(images, p) == 4):
            break
    if p == span_prime:
        assert rank(images, p) == 4
        print(f"q array at n={len(X)} after division by {p}^4: rank 4 mod {p}")
    assert upper is not None and valuation(witness(seed)[0], p) == upper
    return [p, lower, upper, seed]


def log_unit(y):
    z = (y-1)/(y+1)
    assert 0 <= z <= Q(1, 3)
    s = sum(2*z**j/j for j in range(1, 32, 2))
    return s, s + 2*z**33/(33*(1-z*z))


def rate(x, n):
    k = x.bit_length()-1
    lo, hi = log_unit(Q(x, 1 << k))
    l2, h2 = log_unit(Q(2))
    a = round((lo+k*l2)*10**6/n)
    assert a == round((hi+k*h2)*10**6/n)
    return f"{a//10**6}.{a%10**6:06d}"


def check_commutators(X, den):
    n = len(X)
    t, _, _, _ = data(n)
    c = [Q(comb(2*i, i), 4**i) for i in range(n)]
    for i in range(n):
        for j in range(n):
            assert (i-j)*X[i][j] == -den*c[i]*(t[i]-t[j])/4
            if i < n-1 and j:
                a, b = Q(1, 2*i+1), Q(1, 2*j-1)
                expected = den*c[i]*b*(t[j-1]+1+a+b)/(4*(i+1))
                assert X[i+1][j]-X[i][j-1] == expected


def finite(n):
    X, den = graph(n)
    check_commutators(X, den)
    A = 2**(2*n+1+(n-1).bit_length())*lcm(*range(1, 2*n+1, 2))**2
    B = A//prod(p for p in range(n+1, 2*n+1) if prime(p))
    assert A % den == 0
    assert all(B*t % den == 0 for row in X for t in row[:(n+1)//2])
    print("A and B log rates", n, rate(A, n), rate(B, n))
    images = operators([2*Q(r[0], den) - int(i == 0) for i, r in enumerate(X)])
    terms = [det([r[j:j+4] for r in images]) for j in (1, 2)]
    assert terms == [Q(2599, 40642560000), -Q(891739601, 811160469504000000)]
    assert gcd(*(t.numerator for t in terms)) == 23
    rows = [local(p, X, den) for p in range(3, 2*n+1, 2) if prime(p)]
    L = prod(p**l for p, l, u, seed in rows)
    U = prod(p**u for p, l, u, seed in rows)
    print(n, rate(L, n), rate(U, n), "ratio", U//L)
    return {"n": n, "lower": L, "upper": U, "witnesses": rows}


def rank(matrix, p):
    a = [r[:] for r in matrix]
    steps = 0
    while a:
        pair = next(((i, j) for i, r in enumerate(a)
                     for j, u in enumerate(r) if u % p), None)
        if pair is None:
            break
        i, j = pair
        r = a.pop(i)
        inv = pow(r[j], -1, p)
        for l, s in enumerate(a):
            t = s[j]*inv % p
            a[l] = [(x-t*y) % p for x, y in zip(s, r)]
        steps += 1
    return steps


def pearson(n, p, trim=0):
    assert prime(p)
    b = (p-1)//2
    h, d = n-b-1, p-n-trim
    low = b-trim
    assert h >= 4 and d >= 32 and (trim == 0 or 2*low < n)
    t, deriv, _, _ = data(b+1)
    base, slope = [0]*(2*d+1), [0]*(2*d+1)
    t1 = 4
    for i in range(low+1):
        si = [i-j for j in range(b+1, n)]
        ti = [i-j for j in range(low+1) if j != i]
        v = (prod(si)*pow(prod(ti), -1, p))**2 % p
        a = t[i].numerator*pow(t[i].denominator, -1, p) % p
        da = deriv[i].numerator*pow(deriv[i].denominator, -1, p) % p
        log_deriv = 2*(sum(pow(x, -1, p) for x in si)
                       - sum(pow(x, -1, p) for x in ti)) % p
        for j in range(len(base)):
            x = pow(i, j, p)
            y = j*pow(i, j-1, p) if j else 0
            base[j] += v*((da + a*log_deriv)*x + a*y)
            slope[j] += v*t1*x
        if i < low:
            t1 = t1*(2*i+2)*pow(2*i+1, -1, p) % p

    def transform(moments, v):
        return sum(c*x for c, x in zip(v, moments)) % p

    def mul(poly, z):
        return [(b-z*a) % p for a, b in zip(poly+[0], [0]+poly)]

    shift = [1]
    for j in range(2*d-1):
        lhs = mul(mul(mul([0]*j+[1], 0), n), n)
        rhs = mul(mul(mul(shift, b), low), low)
        for moments in (base, slope):
            assert transform(moments, lhs) == transform(moments, rhs)
        shift = mul(shift, -1)
    m = d//8+1
    blocks = [A[i:i+d] for A in (base, slope) for i in range(m)]
    assert rank(blocks, p) == 2*m
    print("Pearson", n, p, "d", d, "joint rank", 2*m)
    # Test replacement of the weights on seven consecutive intervals.
    w = [(-1)**(low+h-i)*comb(low, i)*comb(n-1-i, h)
         for i in range(low+1)]
    for k in range(7):
        a = k*(low+1)//7
        L = (k+1)*(low+1)//7 - a - 1
        D = comb(a+L, L)*comb(n-1-a, L)*lcm(*range(1, L+1))**2
        t = w[a]*pow(D, -1, p**6) % p**6
        for s in range(L+1):
            num = (-1)**s*comb(low-a, s)*comb(b-a, s)
            den = comb(a+s, s)*comb(n-1-a, s)
            assert D % den == 0 and w[a+s]*den == w[a]*num
            assert (t*D*num//den-w[a+s]) % p**6 == 0


def main():
    assert __debug__, "Assertions must be enabled"
    coarse()
    _, upper = log_unit(Q(2))
    assert 3 + 2*upper < Q(4387, 1000)
    assert 4 + Q(44, 10) + Q(29, 4)*upper < Q(1344, 100)
    assert Q(10, 3) + (144+6*(4+2*upper))/1000 < Q(351, 100)
    for n, p, trim in ((96, 167, 39), (144, 227, 43), (240, 383, 72)):
        pearson(n, p)
        pearson(n, p, trim)
    print("n lower_rate upper_rate")
    values = [finite(n) for n in (16, 32, 48, 64)]
    assert values == json.loads(Path(__file__).with_name("records.json").read_text())
    print("All records agree.")


if __name__ == "__main__":
    main()
