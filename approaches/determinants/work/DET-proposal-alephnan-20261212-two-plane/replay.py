"""Maximal-minor volume controls. Rational, modular and integer arithmetic."""

from fractions import Fraction
from functools import lru_cache
from math import gcd, isqrt, lcm, log, prod


def val(k):
    assert k
    return (k & -k).bit_length() - 1


def facval(k):
    assert k >= 0
    return k - k.bit_count()


def w(k):
    return k + facval(k)


@lru_cache(maxsize=None)
def row(j):
    """T, T' at X=0, then the coefficient of X in T'."""
    if j == 0:
        return 0, 0, 4
    a, h, k = row(j-1)
    t = 2*j-1
    scale = Fraction(2*j, t)
    return (scale*a + Fraction(2*j, t*t),
            scale*h - Fraction(2*a, t*t) + Fraction(2, t*t)
            - Fraction(8*j, t**3), scale*k)


def entry(i, j):
    if i == j:
        return row(i)[1:]
    return Fraction(row(j)[0]-row(i)[0], j-i), 0


def gram_det(a):
    """Fraction-free elimination on the lower triangle of a positive Gram matrix."""
    last = 1
    for k in range(len(a)-1):
        pivot = a[k][k]
        assert pivot > 0
        for i in range(k+1, len(a)):
            for j in range(k+1, i+1):
                a[i][j], rem = divmod(pivot*a[i][j]-a[j][k]*a[i][k], last)
                assert rem == 0
        last = pivot
    return a[-1][-1] if a else 1


def twice_eta(modulus):
    """Return 2 eta modulo a power of two."""
    term = total = 1
    for j in range(modulus.bit_length() + 1):
        term = term * (2 * j + 1) * (2 * j + 2) * pow((2 * j + 3)**2, -1, modulus)
        term %= modulus
        if term == 0:
            return total % modulus
        total += term
    raise AssertionError("dyadic tail")


def ceil_div(num, den):
    return -((-num) // den)


def catalan(bits):
    unit = 1 << bits
    zl = zh = gl = gh = unit // 2
    lo = hi = 0
    for j in range(bits):
        lo += gl
        hi += gh
        den = 2 * j + 3
        zl = (j + 1) * zl // den
        zh = ceil_div((j + 1) * zh, den)
        gl = ((j + 1) * gl + zl) // den
        gh = ceil_div((j + 1) * gh + zh, den)
    return lo, hi + 1


def clear(n):
    entries = [[entry(i, j) for j in range(n)] for i in range(n)]
    den = lcm(*(x.denominator for line in entries for pair in line for x in pair))
    assert den % 2
    return den, [[int(x*den) for x, _ in line] for line in entries], [
        int(line[i][1]*den) for i, line in enumerate(entries)]


def valuation(k, p):
    assert k
    if p == 2:
        return val(k)
    v = 0
    while k % p == 0:
        k //= p
        v += 1
    return v


def pivots(matrix, p, bits):
    """Return the valuations detected below working precision."""
    mod = p**bits
    values = []
    a = [[x % mod for x in row] for row in matrix]
    for k in range(len(a)):
        candidates = ((valuation(a[i][j], p), i, j)
                      for i in range(k, len(a))
                      for j in range(k, len(a[i])) if a[i][j])
        v, i, j = min(candidates, default=(bits, 0, 0))
        if v == bits:
            break
        a[k], a[i] = a[i], a[k]
        for row in a:
            row[k], row[j] = row[j], row[k]
        pivot = a[k]
        factor = p**v
        unit_inv = pow(pivot[k]//factor, -1, mod)
        for i in range(k+1, len(a)):
            if a[i][k]:
                assert a[i][k] % factor == 0
                mult = (a[i][k]//factor)*unit_inv % mod
                a[i] = [(x-mult*y) % mod for x, y in zip(a[i], pivot)]
                assert not a[i][k]
        values.append(v)
    return values


def minval(matrix, p, bits):
    """Minimum valuation of maximal minors by elimination modulo p**bits."""
    values = pivots(matrix, p, bits)
    assert len(values) == len(matrix)
    return sum(values)


def det(a):
    """Bareiss on a cross minor, all leading pivots strictly positive."""
    last = 1
    for i in range(len(a)-1):
        pivot = a[i][i]
        assert pivot > 0
        for j in range(i+1, len(a)):
            for k in range(i+1, len(a)):
                a[j][k], rem = divmod(pivot*a[j][k]-a[i][k]*a[j][i], last)
                assert not rem
        last = pivot
    return a[-1][-1] if a else 1


def index(matrix, modulus):
    """Index of column lattice containing modulus times the full lattice."""
    size = 1
    columns = [list(c) for c in zip(*matrix)]
    for k in range(len(matrix)):
        # Add the redundant vector modulus*e_k and eliminate this coordinate.
        pivot = [modulus]+[0]*(len(matrix)-1-k)
        reduced = []
        for v in columns:
            a, b = pivot[0], v[0]
            if b:
                d = gcd(a, b)
                aa, bb = a//d, b//d
                x = pow(aa, -1, bb)
                y = (1-x*aa)//bb
                w = [(aa*r-bb*l) % modulus for l, r in zip(pivot[1:], v[1:])]
                pivot = [d]+[(x*l+y*r) % modulus for l, r in zip(pivot[1:], v[1:])]
            else:
                w = v[1:]
            if any(w):
                reduced.append(w)
        columns = reduced
        size *= pivot[0]
    assert modulus % size == 0
    return size


def odd(n, m, den, h, s):
    matrix = [line[:m]+[s[i] if i == j else 0 for j in range(m)]
              for i, line in enumerate(h)]
    modulus = prod(s[:m])*det([line[:n-m] for line in h[m:]])
    common = index(matrix, modulus)
    for p in (3, 5, 7, 11):
        expected = valuation(common, p)
        assert expected == minval(matrix, p, max(32, expected+1))
    return common >> val(common), (n*log(den)-log(common >> val(common)))/n**2


def projected_savings(n, m, full, limited):
    """Control (S2) on primes tested with unit quotient determinants."""
    assert limited % full == 0
    for p in range(3, 2*n+1, 2):
        if p*p <= 2*n or 3*p == 2*n+1:
            continue
        if any(p % f == 0 for f in range(3, isqrt(p)+1, 2)):
            continue
        if 3*p <= 2*n:
            # Ensure leading blocks are units, including finite exceptions.
            F = Fraction
            vv = [row(k)[0:2] for k in range((n+p-1)//p)]
            ww = [(F(v, 2*k+1)+F(1, (2*k+1)**2),
                   F(d, 2*k+1)-F(2*v, (2*k+1)**2)-F(4, (2*k+1)**3))
                  for k, (v, d) in enumerate(vv)]

            def unit(table, size):
                a = [[(d if i == j else F(w-v, j-i))
                      for j, (w, _) in enumerate(table[:size])]
                     for i, (v, d) in enumerate(table[:size])]
                z = [[f.numerator*pow(f.denominator, -1, p) % p for f in row]
                     for row in a]
                return pivots(z, p, 1) == [0]*size

            if any(not unit(vv if 2*j < p else ww, (n+p-1-j)//p)
                   for j in range(p)):
                continue
        loss = 2*sum(p <= 2*i for i in range(m, n))
        if 3*p <= 2*n:
            loss += max(0, p-m)
        elif p < n:
            loss += max(0, p-m-((3*p+1)//2-n))-1
        assert valuation(limited//full, p) >= loss, (n, m, p, loss)


def dyadic(n, m, h, s, r):
    bits = 20*n+120
    eta2 = twice_eta(1 << bits)
    rows = [[2*x+(s[i]*eta2 if i == j else 0) for j, x in enumerate(row[:m])]
            + [(s[i] << (r+1)) if i == j else 0 for j in range(m)]
            for i, row in enumerate(h)]
    v = minval(rows, 2, bits)-n-(n-m)*r
    assert v == min(sum(2+w(i) for i in range(n-j)) + j*(2*j-1)+r*(m-j)
                    + sum(w(i)+4*facval(i) for i in range(j)) for j in range(n-m, m+1))
    return v


def real(n, m, den, h, s, cap):
    """Control with dyadic cap within a factor two of the asymptotic prescription."""
    q = int(n*cap/log(2))
    bits = q+96
    x, y = catalan(bits)
    assert (y-x)*n < 2**20
    rows = [[(v << bits)+(x*s[i] if i == j else 0) for j, v in enumerate(row[:m])]
            for i, row in enumerate(h)]
    gram = [[sum(a*b for a, b in zip(u, v)) +
             ((s[i] << (bits-q))**2 if i == j and i < m else 0)
             for j, v in enumerate(rows)] for i, u in enumerate(rows)]
    value = gram_det(gram)
    assert value > 0
    return q, (n*log(den << bits) - .5*log(value) - (n-m)*q*log(2))/n**2


def main():
    print("n m ell_label r odd_gcd_bits odd dyadic_min q real net")
    for n in (16, 20, 24, 28):
        den, h, s = clear(n)
        full, _ = odd(n, n, den, h, s)
        for tau, cap, ell in ((Fraction(4, 7), 2.11, Fraction(34, 7)),
                              (Fraction(7, 12), 2.11, 5),
                              (Fraction(5, 8), 2.11, Fraction(11, 2)),
                              (Fraction(2, 3), 2.11, 6),
                              (1, 1.6, Fraction(13, 4)),
                              (1, 2.11, 4), (1, 3.67, 10)):
            m = int(tau*n)
            assert m*2 > n
            common, cost = odd(n, m, den, h, s)
            projected_savings(n, m, full, common)
            gain = dyadic(n, m, h, s, int(ell*n))
            q, rate = real(n, m, den, h, s, cap)
            a = rate-cost + log(2)*(gain-(2*m-n)*(isqrt(n-1)+1))/n**2
            print(n, m, str(ell), cap, common.bit_length(), f"{cost:.8f}",
                  gain, q, f"{rate:.8f} {a:.8f}")


if __name__ == "__main__":
    main()
