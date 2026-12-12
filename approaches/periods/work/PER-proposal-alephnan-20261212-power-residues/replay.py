"""Exact positive controls for the prescribed WZ residue tests. Python 3.10+."""
import argparse
import json
from fractions import Fraction as Q
from math import comb, factorial, gcd, isqrt, lcm, prod


def floor_log(x):
    """Binary floor logarithm for a positive integer or Fraction."""
    assert x > 0
    a, b = x.numerator, x.denominator
    k = a.bit_length() - b.bit_length()
    return k if a << max(0, -k) >= b << max(0, k) else k - 1


def nearest(a, b):
    return (2*a+b)//(2*b)


def centered(a, b):
    return a - b*nearest(a, b)


def exact(a, b):
    z, rem = divmod(a, b)
    assert not rem
    return z


def prime_powers(p, bound):
    prime = p
    while p <= bound:
        yield p
        p *= prime


def build(n):
    """Formula (2), independent factorial values, (4)-(6), and prefix lcms."""
    data = []
    R, b, B = Q(0), Q(1, 450), 1
    primes = [p for p in range(5, 6*n+6)
              if all(p % m for m in range(2, isqrt(p)+1))]
    for j in range(n+1):
        F = 18*(6*j+5)**2*b
        assert F == Q(2**(4*j)*factorial(j)**2*factorial(2*j),
                      prod(range(2*j+1, 6*j+2, 2))**2)
        assert (B*R).denominator == 1
        old = B
        B = lcm(old, b.denominator)
        if j:
            L = 9*(6*j+1)**2*(6*j+5)**2
            assert F*160 < data[-1][1] and F*729 >= 2*data[-1][1]
            assert L * b <= j*j*data[-1][1]/6
            assert R + L*b < Q(99, 100)
            assert L % (B//old) == 0 and gcd(int(b*B)*2, B//old) == 1
        assert B % 4 == 2
        expected = 1
        for p in primes:
            if p > 6*j+5:
                break
            exponent = 0
            for m in prime_powers(p, 6*j+5):
                s = j % m
                exponent += 2*(s >= m//6) - (2*s > m) + 2*(s >= 5*m//6)
            expected *= p**exponent
            if p*p > 6*j+5:
                e = 2*(p//6 <= j) + (5*p//6 <= j)
                assert B % p**e == 0 and B % p**(e+1) != 0
        rest = exact(b.denominator, expected)
        while rest % 2 == 0:
            rest //= 2
        while rest % 3 == 0:
            rest //= 3
        assert rest == 1
        data.append((R, F, b, B))
        R += (580*j*j+976*j+411)*b
        b *= Q(32*(j+1)**3*(2*j+1), 9*(6*j+7)**2*(6*j+11)**2)
    return data


def basis(powers, size):
    """Integer basis reduction for discovery. Track e_d in the changed basis."""
    r = len(powers)
    base = [[int(i == j) for j in range(r)] for i in range(r)]
    target = base[-1][:]
    grid = [nearest(size*x.numerator, x.denominator) for x in powers[1:]]
    vectors = [[1]+[-x for x in grid]]
    vectors += [[size*x for x in row] for row in base[1:]]
    matrix = [[sum(x*y for x, y in zip(v, w)) for w in vectors]
              for v in vectors]
    D = [1]
    for j in range(r):
        m = matrix[j][j]
        assert m > 0
        for i in range(j+1, r):
            for u in range(j+1, r):
                matrix[i][u] = exact(m*matrix[i][u]-matrix[i][j]*matrix[j][u],
                                     D[-1])
        D.append(m)
    k = 1
    while k < r:
        for i in reversed(range(k)):
            c = nearest(matrix[k][i], D[i+1])
            if c:
                for j in range(i):
                    matrix[k][j] -= c*matrix[i][j]
                matrix[k][i] -= c*D[i+1]
                base[k] = [x-c*y for x, y in zip(base[k], base[i])]
                target[i] += c*target[k]
        a = k-1
        t = matrix[k][a]
        new = exact(D[a]*D[k+1]+t*t, D[k])
        if 4*new >= 3*D[k]:
            k += 1
            continue
        base[a], base[k] = base[k], base[a]
        target[a], target[k] = target[k], target[a]
        matrix[a][:a], matrix[k][:a] = matrix[k][:a], matrix[a][:a]
        for i in range(k+1, r):
            old = matrix[i][a]
            matrix[i][a] = exact(D[a]*matrix[i][k]+t*old, D[k])
            matrix[i][k] = exact(new*old-t*matrix[i][a], D[a])
        D[k] = new
        k = max(1, a)
    assert combine(target, base) == [0]*(r-1)+[1]
    return base, target


def combine(coeffs, vectors):
    return [sum(x*y for x, y in zip(col, coeffs)) for col in zip(*vectors)]


def check_basis(base, powers, eps, T, q):
    """Direct rational coverage proof, independent of basis quality."""
    # Independently certify unimodularity by integer Gaussian elimination.
    A = [row[:] for row in base]
    for i in range(len(A)):
        for j in range(i+1, len(A)):
            while A[j][i]:
                m = A[i][i]//A[j][i]
                A[i], A[j] = A[j], [x-m*y for x, y in zip(A[i], A[j])]
        assert abs(A[i][i]) == 1
    radius = q//2
    lead = radius*sum(abs(v[0]) for v in base)
    error = radius*max(sum(abs(v[i]-v[0]*x) for v in base)
                       for i, x in enumerate(powers[1:], 1))
    assert lead <= T and 2*error <= eps
    return floor_log(Q(T, lead)), floor_log(eps/(2*error))


def encode(data, W, h, N, a, eps):
    """Descending construction (12), followed by a forward integer replay."""
    d = len(a)-1
    digits = {}
    y = [x*data[N][3]**i for i, x in enumerate(a)]
    for j in range(N, h, -1):
        R, _, b, B = data[j]
        J = B//data[j-1][3]
        A, C = int(R*B), int(b*B)
        row = []
        for s in range(d+1):
            unit = W[j]*C**s
            if s == 0:
                z = nearest(y[0], unit)
                assert abs(z) <= 256
            else:
                modulus = J**s
                z = centered(y[s]*pow(unit, -1, modulus), modulus)
                assert 2*abs(z) <= modulus
            row.append(z)
            for i in range(s, d+1):
                y[i] -= z*unit*comb(i, s)*A**(i-s)
        digits[j] = row
        y = [exact(v, J**i) for i, v in enumerate(y)]
    R, _, _, B = data[h]
    A = int(R*B)
    digits[h] = [y[0]]+[y[i]-y[0]*A**i for i in range(1, d+1)]
    assert abs(y[0]) <= 256
    assert all(abs(digits[h][i]) <= 4096*eps*B**i for i in range(1, d+1))
    # Sum all rational rows with one fixed scaling, independent of descent.
    D = data[N][3]
    for i, total in enumerate(a):
        z = digits[h]
        x = z[0]*int(R*D)**i
        if i:
            x += z[i]*(D//B)**i
        for j in range(h+1, N+1):
            Rj, _, bj, _ = data[j]
            Aj, Cj = int(Rj*D), int(bj*D)
            x += W[j]*sum(digits[j][s]*comb(i, s)*Aj**(i-s)*Cj**s
                          for s in range(i+1))
        assert x == total*D**i
    return [digits[j] for j in range(h, N+1)]


def control(data, d, h, N, details=False):
    q = h+1
    eps = (h+1)**3*data[h][1]
    W = {j: 1 << floor_log(eps*(h+1)/(data[j][1]*(j+1)**4))
         for j in range(h, N+1)}
    assert W[h] == 1 and all(4 <= W[j]//W[j-1] <= 512
                              for j in range(h+1, N+1))
    T = W[N]
    R, _, _, B = data[N]
    powers = [R**i for i in range(d+1)]
    size = 1 << ((1+floor_log(16*q*(d+1)/eps))*(d+1))
    base, coeffs = basis(powers, size)
    slack = check_basis(base, powers, eps, T, q)
    a = combine([centered(x, q) for x in coeffs], base)
    assert [x % q for x in a] == [0]*d+[1]
    assert abs(a[0]) <= T
    for i in range(1, d+1):
        D = R.denominator**i
        delta = a[0]*R.numerator**i - a[i]*D
        assert 2*abs(delta) <= eps*D
        assert delta == centered(a[0]*R.numerator**i-(i == d)*D, q*D)
    digits = encode(data, W, h, N, a, eps)
    if details:
        print(json.dumps(dict(d=d, h=h, N=N, q=q, a=a, basis=base, z=digits)))
    else:
        print(d, h, N, q, floor_log(B), floor_log(T), floor_log(1/eps),
              *slack, abs(a[0]).bit_length(), q**(d+1))


def main():
    if not __debug__:
        raise RuntimeError('run with assertions enabled')
    parser = argparse.ArgumentParser()
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    cases = [(n, n, 2*n*n) for n in range(2, 11)]
    cases += [(2, h, (5*h+isqrt(5*h*h))//2+1) for h in (8, 16, 32, 64)]
    data = build(max(c[2] for c in cases))
    if not args.details:
        print("d h N q lgB lgT lg(1/eps) sizeSlack errorSlack bBits residues")
    for d, h, N in cases:
        control(data, d, h, N, args.details)


if __name__ == "__main__":
    main()
