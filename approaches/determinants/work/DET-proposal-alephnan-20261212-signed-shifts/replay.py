"""Maximal-minor volume controls. Rational, modular and integer arithmetic."""

from fractions import Fraction
from functools import lru_cache
from math import ceil, isqrt, lcm, log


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


def odd(n, den, h, s):
    r = [line+[s[i] if i == j else 0 for j in range(n)] for i, line in enumerate(h)]
    height = 0
    for p in range(3, 2*n+1, 2):
        if any(p % q == 0 for q in range(3, isqrt(p)+1, 2)):
            continue
        loss = n*valuation(den, p)-minval(r, p, 32)
        assert loss >= 0
        height += loss*log(p)
        if p*p > 2*n:
            high = sum(int(2*(i % p) > p) for i in range(n))
            if 3*p <= 2*n:
                assert loss <= 2*n+high
            elif p <= n:
                assert loss <= n + 2*high + 2*(n-p)
            else:
                assert loss <= 4*high
    return height/n**2


def dyadic(n, h, s, t, r):
    bits = 20*n+120
    eta2 = twice_eta(1 << bits)
    rows = [[2*x+(s[i]*eta2 if i == j else 0) for j, x in enumerate(row)]
            + [(s[i] << (t+r+1)) if i == j else 0 for j in range(n)]
            for i, row in enumerate(h)]
    v = minval(rows, 2, bits)-n*(t+1)
    assert v == min(sum(2+w(i)+r for i in range(n-m)) + m*(2*m-1)-t*m
                    + sum(w(i)+4*facval(i) for i in range(m)) for m in range(n+1))
    return v


def real(n, den, h, s, cap):
    """Control with dyadic cap within a factor two of the asymptotic prescription."""
    q = int(n*cap/log(2))
    bits = q+64
    x, y = catalan(bits)
    assert (y-x)*n < 2**20
    rows = [[(v << bits)+(x*s[i] if i == j else 0) for j, v in enumerate(row)]
            for i, row in enumerate(h)]
    gram = [[sum(a*b for a, b in zip(u, v)) +
             ((s[i] << (bits-q))**2 if i == j else 0)
             for j, v in enumerate(rows)] for i, u in enumerate(rows)]
    value = gram_det(gram)
    assert value > 0
    return q, (n*log(den << bits) - .5*log(value))/n**2


def main():
    print("n odd  dyadic minimum (10n,0)  real q  real rate")
    print("design n  row minimum   q  real rate  column net  row net")
    for n in (8, 16, 24, 32):
        den, h, s = clear(n)
        clear_m = (1 << (2*n))*lcm(*range(1, 2*n+1))**2
        assert all((clear_m*x) % s[i] == 0 for i, line in enumerate(h) for x in line)
        cost = odd(n, den, h, s)
        gain = dyadic(n, h, s, 0, 10*n)
        rowq, rowrate = real(n, den, h, s, 5.268)
        print(n, f"{cost:.8f}", gain, rowq, f"{rowrate:.8f}")
        for label, cap, kap in (("I", 5.268, .125), ("II", 3.67, 5.25)):
            q, rate = (rowq, rowrate) if cap == 5.268 else real(n, den, h, s, cap)
            loss = dyadic(n, h, s, ceil(kap*n), 0)
            a = rate-cost + log(2)*(gain-n*(isqrt(n-1)+1))/n**2
            b = rowrate-cost + log(2)*(loss-n)/n**2
            print(label, n, loss, q, f"{rate:.8f} {a:.8f} {b:.8f}")


if __name__ == "__main__":
    main()
