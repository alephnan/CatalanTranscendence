"""Exact controls for the Legendre determinant. Python 3.10+, standard library."""

from fractions import Fraction as Q
from math import comb, factorial, gcd, isqrt, lcm, log
from pathlib import Path
import argparse
import json

HERE = Path(__file__).resolve().parent


def series(n, g):
    """Y through n, variable z=t/16."""
    y = [Q(g)]
    for i in range(1, n + 1):
        s = (32 * (i - 1) ** 2 - 4) * y[-1] - (i == 1) + 16 * (i == 2)
        if i > 1:
            s -= 256 * (i - 2) ** 2 * y[-2]
        y.append(s / i**2)
    return y


def multiply(a, b, n):
    return [sum(a[j] * b[i - j] for j in range(i + 1)) for i in range(n)]


def derivative(a):
    return [(i + 1) * value for i, value in enumerate(a[1:])]


def minus(a, b):
    return [x - y for x, y in zip(a, b)]


def bareiss(columns):
    """Unaltered determinant, computed on the transpose."""
    a = [row[:] for row in columns]
    sign = prev = 1
    for i in range(len(a) - 1):
        if not a[i][i]:
            j = next((j for j in range(i + 1, len(a)) if a[j][i]), None)
            if j is None:
                return 0
            a[i], a[j] = a[j], a[i]
            sign = -sign
        u = a[i][i]
        for j in range(i + 1, len(a)):
            v = a[j][i]
            for h in range(i + 1, len(a)):
                a[j][h], r = divmod(u * a[j][h] - v * a[i][h], prev)
                assert r == 0
        prev = u
    return sign * a[-1][-1]


def polynomial(k, n):
    """D(X) on the first m*n rows, variable X=G/2. Includes one extra sample."""
    m = (k + 1) * (k + 2) // 2
    size = m * n
    b = series(size, 0)
    a = minus(series(size, 1), b)
    d = lcm(*(q.denominator for q in b))
    assert all(x.denominator == 1 for x in a)
    degree = n * sum(r * (r + 1) for r in range(1, k + 1))

    def value(g):
        y = [int((s * g + t) * d) for s, t in zip(a, b)]
        yp = derivative(y)
        powers = [[1] + [0] * (size - 1)]
        for r in range(1, k + 1):
            powers.extend(multiply(row, y, size) for row in powers[-r:])
            powers.append(multiply(powers[-r - 1], yp, size))
        assert len(powers) == m
        # The first n columns are unit vectors. Remove their rows as well.
        return bareiss([f[n - j:size - j] for f in powers[1:] for j in range(n)])

    values = [value(i) for i in range(degree + 2)]
    result = [Q(0)] * (degree + 1)
    basis = [1]
    for i in range(degree + 1):
        w = Q(values[0], factorial(i) * d**degree)
        for j, z in enumerate(basis):
            result[j] += w * z
        basis = minus([0] + basis, [i * x for x in basis] + [0])
        values = minus(values[1:], values)
    assert values == [0]
    while result and result[-1] == 0:
        result.pop()
    assert result
    return result


def catalan(bits):
    den = 1 << bits
    r = s = Q(1)
    total = Q(0)
    for j in range(bits):
        if j:
            r *= Q(2 * j, 2 * j + 1)
            s += Q(1, 2 * j + 1)
        total += r * s / (1 << (j + 1))
    lo = int(den * total)
    return lo, lo + 2, den


def interval(coeff, enclosure):
    a, b, d = enclosure
    lo = hi = 0
    for v in reversed(coeff):
        lo = d * v + min(lo * a, lo * b) // d
        hi = d * v - min(-hi * a, -hi * b) // d
    assert lo > 0 or hi < 0
    return [str(lo), str(hi), str(d)]


def witness(k, n, enclosure):
    raw = polynomial(k, n)
    q = lcm(*(x.denominator for x in raw))
    coeff = [x / 2**i for i, x in enumerate(raw)]
    den = lcm(*(x.denominator for x in coeff))
    b = [int(den * v) for v in coeff]
    common = gcd(*b) * (1 if b[-1] > 0 else -1)
    normalized = [x // common for x in b]
    assert gcd(*normalized) == 1 and normalized[-1] > 0
    height = max(map(abs, normalized))
    l1 = sum(map(abs, normalized))
    assert all(x == Q(common * v, den) for x, v in zip(coeff, normalized))
    print(f"k={k} N={n} degree={len(b)-1} log q/N^2={log(q)/n**2:.8f}"
          f" log l1/N^2={log(l1)/n**2:.8f}")
    return dict(k=k, N=n, q=str(q), degree=len(b)-1,
                ascending=[str(x) for x in normalized],
                height=str(height), l1=str(l1), raw_factor=str(Q(common, den)),
                interval=interval(normalized, enclosure))


def positive(x):
    return max(0, x)


def counts(length, p):
    return [(length - r + p - 1) // p for r in range(p)]


def finite_bound(k, n, p):
    """Consecutive orders only, p^2 > m*n+k."""
    m = (k + 1) * (k + 2) // 2
    size = m * n
    d = (p + 1) // 2

    def rows(ell):
        return min(size, positive(size - ell * p + k))

    ordinary = bound = 0
    for ell in range(1, k + 1):
        a = n * (m - (ell + 1) * ell // 2)
        b = ell * sum(positive(n - s * d) for s in range(1, k - ell + 2))
        ordinary += 2 * min(a, rows(ell))
        bound += min(a, rows(ell)) + min(a - b, rows(ell))
    lifted = bound
    if k == 2 and 4 * n < 3 * p < 5 * n:
        b = 3 * n - 2 * positive(n - d - 1)
        lifted = min(lifted, 2 * rows(1) + 2 * b + rows(4))
    if k == 1:
        cut = positive(n - d - 1)
        lifted = min(lifted, 2 * min(2 * n - cut, rows(1))
                     + min(cut, rows(3)))
        if p < n:
            triples = list(zip(counts(size, p), counts(n+d, p), counts(n-d, p)))
            u = sum(positive(j - 2 * l - b) for j, l, b in triples)
            v = sum(positive(j - 2 * l - b + 1) for j, l, b in triples) - (p-d)
            lifted = min(lifted, 4 * n - (n - d) - max(0, u-1, v-1))
    return ordinary, bound, lifted


def primes(n):
    for p in range(2, n+1):
        if all(p % d for d in range(2, isqrt(p) + 1)):
            yield p


def check_primes(w):
    k, n = w["k"], w["N"]
    size = ((k+1)*(k+2)//2)*n
    q = int(w["q"])
    totals = [0, 0, 0, 0]
    for p in primes(size+k):
        v = 0
        while q % p == 0:
            v += 1
            q //= p
        if p*p <= size+k:
            continue
        a, b, c = finite_bound(k, n, p)
        assert a >= b >= c >= v
        totals = [x+y for x, y in zip(totals, [a, b, c, v])]
    assert q == 1
    print("  large-prime exponent sums ordinary, filtered, lifted, actual", totals)


def lift(p):
    """Use the recurrence, not the Frobenius formulas, to check polar support."""
    size = min(p*p-2, 4*p)
    y = series(size+1, 7)
    d = (p+1)//2
    h = d-1
    poly = [comb(2*j, j)**2 for j in range(d)] + [0]*(size+2-d)
    D = minus(poly, [0]+[16*x for x in poly])
    B = minus(minus(derivative(poly), [0]+[16*x for x in derivative(poly)]),
              [8*x for x in poly])
    yy = minus(multiply(D, derivative(y), size), multiply(B, y, size))
    zR = [Q(0)]+yy[:size-1]
    invroot = [4**j * comb(2*j, j) for j in range(size)]
    pW = multiply([p*x for x in zR], invroot, size)
    # p^2 Y/(vP) by formal division.
    polar = multiply([p*p*x for x in y], invroot, size)
    for j in range(size):
        polar[j] -= sum(poly[r]*polar[j-r] for r in range(1, min(h, j)+1))

    def reduced(x):
        assert x.denominator % p
        return x.numerator * pow(x.denominator, -1, p) % p

    J = list(map(reduced, pW))
    F = list(map(reduced, polar))
    assert not any((J[j] or F[j]) for j in range(size) if j % p)
    assert J[0] == F[0] == 0 and F[p] == (-(-1)**h) % p
    c = J[p]*pow(F[p], -1, p) % p
    w = (J[2*p] - c*F[2*p])*pow(F[p], -1, p) % p
    rhs = [0]*(2*d+1)
    rhs[0], rhs[1], rhs[p], rhs[p+1] = c, -16*c, w, -16*w
    # Solve DU+BV=rhs with deg U<=d, deg V<d by independent elimination.
    mat = []
    for i in range(2*d+1):
        row = [D[i-j] if i >= j else 0 for j in range(d+1)]
        row += [B[i-j] if i >= j else 0 for j in range(d)]
        mat.append(row+[rhs[i]])
    for i in range(2*d+1):
        j = next(j for j in range(i, len(mat)) if mat[j][i] % p)
        mat[i], mat[j] = mat[j], mat[i]
        inv = pow(mat[i][i], -1, p)
        mat[i] = [x*inv % p for x in mat[i]]
        for j, row in enumerate(mat):
            if j != i:
                mat[j] = [(x - row[i]*t) % p for x, t in zip(row, mat[i])]
    sol = [row[-1] for row in mat]
    U, V = sol[:d+1]+[0]*size, sol[d+1:]+[0]*size
    uY = multiply(U, y, size)
    vY = multiply(V, derivative(y), size)
    test = [reduced(p*r - p*p*(u+v)) for r, u, v in zip(zR, uY, vY)]
    assert not any(test[:3*p])
    start = next((i for i, x in enumerate(test) if x), None)
    return p, size, c, w, start


def extra_integral():
    def u(t):
        return positive(min(1, 3*t-Q(1, 2))-t) + positive(min(1, 3*t-Q(3, 2))-t)

    def w(t):
        return positive(min(2*t, Q(1, 2)-t))

    value = Q(0)
    for ell in range(30):
        cuts = [Q(0), Q(1, 6), Q(1, 4), Q(1, 2), Q(3, 4), Q(5, 6), Q(1)]
        if ell == 0:
            cuts = cuts[3:]

        def point(t):
            x = 1/(ell + Q(1, 2) + t)
            return x, x*(u(t) + w(t))

        for a, b in zip(cuts, cuts[1:]):
            x, y = point(a)
            X, Y = point(b)
            assert point((a+b)/2)[1] * 2 == (y/x + Y/X)*point((a+b)/2)[0]
            value += (x-X)*(y+Y)/2
    assert value > Q(23, 150)
    return value


def log_bounds(t, n=64):
    # t>=1. Bound the remaining positive odd terms by a geometric series.
    z = (Q(t)-1)/(Q(t)+1)
    assert 0 <= z < 1
    low = 2 * sum(z**(2*j+1)/(2*j+1) for j in range(n))
    return low, low+2*z**(2*n+1)/((2*n+1)*(1-z*z))


def constants():
    area = extra_integral()
    print("Additional residue area", area, ">", Q(23, 150))
    assert Q(5, 6)+Q(1, 12)+Q(23, 150) == Q(107, 100)
    assert Q(13, 4)+Q(1, 12) == Q(10, 3)
    assert Q(11, 6)-log_bounds(4)[1] > Q(445, 1000)
    assert log_bounds(Q(128, 100))[1] < Q(1, 4)
    for k in (1, 2, 3, 4, 8, 16):
        m = (k+1)*(k+2)//2
        H = [Q(0)]
        for r in range(1, k+3):
            H.append(H[-1]+Q(1, r))
        base = sum((r+1)**3*H[r] for r in range(k+1))
        assert base == m*m*H[k]-sum(Q(j*(j+1)**2, 4) for j in range(1, k+1))
        total = sum(ell*H[k-ell+1] for ell in range(1, k+1))
        assert total == m*(H[k+2]-Q(3, 2))
        weak = total-Q(1, 6)-(Q(1, 12) if k >= 2 else 0)
        gain = {1: Q(107, 100), 2: Q(10, 3)}.get(k, weak)
        cost = 2*(base-gain)/m
        if k <= 3:
            assert cost == [0, Q(231, 50), Q(271, 18), Q(633, 20)][k]

        def ceiling(a):
            t = Q(a, 4)
            c = log_bounds(t)[1] if t >= 1 else -log_bounds(1/t)[0]
            return 2*a*c+log_bounds(4)[1]

        upper = 4*(m-1)*log_bounds(2)[1] + (ceiling(m//2)+ceiling((m+1)//2))/2
        assert cost > upper
        print(f"k={k} m={m} B={base} S={weak} T={gain} cost={cost}"
              f" gap>{(cost-upper)*10**7//1/10**7:.7f}")


def delayed_control():
    # Force both algebraic roots of the first prefix determinant.
    # These choices exercise row selection only.
    a, b, c = polynomial(1, 1)
    assert [a, b, c] == [Q(62, 3), Q(1904, 3), Q(1696)]
    disc = 952**2 - 4*31*2544
    assert isqrt(disc)**2 < disc
    def det(g, s):
        y = series(s+1, g)
        return (s+1)*y[1]*y[s+1]-2*y[2]*y[s]
    for x in (-1, 0, 1):
        assert det(x, 2) == a + b*x + c*x*x
    assert det(0, 3)*det(1, 2) != det(1, 3)*det(0, 2)
    print("Delayed control, k=N=1, discriminant", disc,
          "both roots select [0,1,3]")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--emit", action="store_true")
    args = parser.parse_args()
    constants()
    delayed_control()
    print("Lifts (p, truncation, c0, c1, first residue or None)")
    for p in primes(31):
        if p > 2:
            print(lift(p))
    enclosure = catalan(1024)
    data = {"variable": "T, evaluated at Catalan's constant G",
            "normalization": "Delta(T/2) = raw_factor * P(T), ascending P primitive, positive leading",
            "interval": "[lo, hi, d] means [lo/d, hi/d]",
            "G": list(map(str, enclosure)),
            "examples": []}
    for k, n in [(1, 1), (1, 6), (1, 9), (1, 12), (2, 3), (2, 4), (2, 5)]:
        sample = witness(k, n, enclosure)
        check_primes(sample)
        data["examples"].append(sample)
    source = json.dumps(data, indent=2)+"\n"
    filename = HERE / "witnesses.json"
    if args.check:
        assert filename.read_text(encoding="utf-8") == source
        print("Witnesses match.")
    elif args.emit:
        print(source, end="")


if __name__ == "__main__":
    main()
