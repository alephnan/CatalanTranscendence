"""Exact local blocks, theta parametrization and normalized degree bound."""

import argparse
from fractions import Fraction as Q
from itertools import permutations
from math import ceil, comb, floor, isqrt
from pathlib import Path


def multiply(a, b, n):
    result = [Q(0)] * (n + 1)
    left = [(i, v) for i, v in enumerate(a) if v]
    right = [(i, v) for i, v in enumerate(b) if v]
    for i, x in left:
        for j, y in right:
            if i + j > n:
                break
            result[i+j] += x*y
    return result


def add(a, b, multiplier=1):
    return [x + multiplier*y for x, y in zip(a, b)]


def deriv(a):
    return [n*a[n] for n in range(1, len(a))]


def divide_unit(a, b):
    result = []
    assert b[0] == 1
    for n, x in enumerate(a):
        result.append(x - sum(b[i]*result[n-i] for i in range(1, n+1) if b[i]))
    return result


def shift(a, r):
    return ([Q(0)]*r + a)[:len(a)]


def sqrt_unit(a):
    assert a[0] == 1
    result = [Q(1)]
    for n in range(1, len(a)):
        result.append((a[n] - sum(result[i]*result[n-i] for i in range(1, n)))/2)
    return result


def series(n):
    """E,V in their z-coordinate, using the t-coordinate operator."""
    c = [Q(1)]
    root = [Q(1)]
    r = [Q(0)]
    for j in range(n//2):
        root.append(root[j] * Q(2*j+1, 2*j+2))
        c.append(root[-1]**2)
        r.append(((j+Q(1, 2))**2*r[j] - root[j]/16)/(j+1)**2)
    E = [Q(0)]*(n+1)
    V = [Q(0)]*(n+1)
    E[0] = Q(1)
    for j in range(1, len(r)):
        for k in range((n-2*j)//2+1):
            change = 16**j * (-4)**k * comb(2*j+k-1, k)
            E[2*j+2*k] += change*c[j]
            V[2*j+2*k] += change*r[j]
    return E, V, r


def alternative(n):
    """Original x-ODE, then substitution B(-z²/(1+4z²)²)/v."""
    b = [Q(0), Q(1), Q(-3)]
    for j in range(3, n//2+1):
        b.append(((4-32*(j-1)**2)*b[-1] - 256*(j-2)**2*b[-2])/j**2)
    top = [Q(0)]*(n+1)
    bottom = [Q(0)]*(n+1)
    bottom[0] = Q(1)
    bottom[2] = Q(-4)
    for j in range(1, len(b)):
        for k in range((n-2*j)//2+1):
            top[2*j+2*k] += b[j]*(-1)**j*(-4)**k*comb(2*j+k-2, k)
    return divide_unit(top, bottom)


def theta_check(n):
    E, _, _ = series(n)
    top = [Q(0)]*(n+1)
    denom = [Q(0)]*(n+1)
    base = [Q(0)]*(n+1)
    denom[0] = base[0] = Q(1)
    for m in range(isqrt(n)+1):
        if 1+4*m*(m+1) <= n:
            top[1+4*m*(m+1)] += 1
        if m and 4*m*m <= n:
            denom[4*m*m] += 2
        if m and 2*m*m <= n:
            base[2*m*m] += 2
    phi = divide_unit(top, denom)
    assert phi[0] == 0 and phi[1] == 1
    lhs = [Q(0)]*(n+1)
    for coefficient in reversed(E):
        lhs = multiply(lhs, phi, n)
        lhs[0] += coefficient
    assert lhs == multiply(base, base, n)


def primes(n):
    return [p for p in range(3, n+1, 2)
            if all(p % i for i in range(3, isqrt(p)+1, 2))]


def mod(q, p):
    assert q.denominator % p, (p, q)
    return q.numerator * pow(q.denominator, -1, p) % p


def coefficient(n, a):
    return a[n] if n >= 0 else Q(0)


def prime_checks():
    n = 155
    E, V, germ = series(n)
    assert V == alternative(n)
    q = Q(-3, 5)
    H = add(V, E, q)
    Hp, Ep = deriv(H), deriv(E)
    # A multiple implicit root at the start, T² = z^4(1+zH).
    rad = shift(H, 1)
    rad[0] = Q(1)
    root = sqrt_unit(rad)
    implicit = shift(root, 2)
    implicit_dir = [v/2 for v in shift(divide_unit(E, root), 3)]
    # H² with the formal number-field control g=sqrt(2).
    ee, ev, vv = multiply(E, E, n), multiply(E, V, n), multiply(V, V, n)
    split = [(add(vv, ee, 2), [2*x for x in ev]), ([2*x for x in ev], [2*x for x in ee])]
    tests = [(H, E), (Hp, Ep), (implicit, implicit_dir)] + split
    comparisons = hits = 0
    for p in primes(71):
        if p < 13:
            continue
        chi = (-1)**((p-1)//2)
        assert mod(p*p*germ[p], p) == mod(Q(-chi, 16), p)
        for a, direction in tests:
            for j in range(-1, 9):
                left = mod(p*p*a[2*p+j], p)
                right = mod(-chi*coefficient(j, direction), p)
                assert left == right, (p, j, left, right)
                comparisons += 1
                hits += left != 0
    return comparisons, hits


def ramified_check():
    count = hits = 0
    for r, scale in ((1, Q(1)), (2, Q(-3, 2)), (3, Q(5, 3)), (5, Q(2))):
        E, V, _ = series(148)
        z = add(V, E, Q(7, 5))
        n = 144*r+9
        f = [Q(0)]*(n+1)
        e = [Q(0)]*(n+1)
        for k in range(min(n//r+1, len(z))):
            f[r*k] = scale**k*z[k]
            e[r*k] = scale**k*E[k]
        for p in primes(67):
            if p < 13:
                continue
            factor = -(-1)**((p-1)//2) * scale**(2*p)
            for a, direction in [(f, e), (deriv(f), deriv(e))]:
                for j in range(-1, 2*r+2):
                    val = mod(p*p*a[2*r*p+j], p)
                    assert val == mod(factor*coefficient(j, direction), p)
                    count += 1
                    hits += val != 0
    return count, hits


def atan_bounds(x, n=34):
    value = sum((-1)**k*x**(2*k+1)/(2*k+1) for k in range(n))
    return value, value + x**(2*n+1)/(2*n+1)


def numeric_bound():
    a1, a2 = atan_bounds(Q(1, 5))
    b1, b2 = atan_bounds(Q(1, 239))
    lo, hi = 16*a1-4*b2, 16*a2-4*b1
    n = 100
    c = [Q(1)]
    for j in range(1, n):
        c.append(c[-1]*Q(2*j-1, 2*j)**2)
    f_lo = sum(v / 2**i for i, v in enumerate(c))
    f_hi = f_lo + Q(1, 2**(n-1))
    simple = Q(11, 7)*Q(153, 128)**2
    assert hi*f_hi**2/2 < simple < Q(9, 4)
    assert 2*simple < sum(Q(2**i, fact) for i, fact in enumerate((1, 1, 2)))
    return floor(lo*f_lo**2*10**12/2), ceil(hi*f_hi**2*10**12/2)


def winding_check():
    """Check the affine parity for both transports and all six cusp orders."""
    def product_matrix(a, b):
        return tuple(tuple(sum(x*y for x, y in zip(row, col)) for col in zip(*b))
                     for row in a)

    def inverse_affine(a):
        ((x, y, _), (z, w, _), (r, s, _)) = a
        assert x*w-y*z == 1
        return ((w, -y, 0), (-z, x, 0), (s*z-r*w, r*y-s*x, 1))

    eye = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
    m0 = ((1, 0, 0), (2, 1, 0), (0, 0, 1))
    m1 = ((1, -2, 0), (0, 1, 0), (0, 0, 1))
    count = 0
    for p in (m1, inverse_affine(m1)):
        m = product_matrix(product_matrix(p, m0), inverse_affine(p))
        b = (-m[1][0]//2, -(m[1][1]-1)//2, 1)
        assert (b[0] % 2, b[1] % 2) == (1, 0)
        minus = (m[0], m[1], b)
        zero = product_matrix(m1, m1)
        for ordered in permutations((m0, zero, minus)):
            at_pole = inverse_affine(product_matrix(product_matrix(*ordered[:2]), ordered[2]))
            generators = [(a, t) for a, t in ((m0, 0), (zero, 0), (at_pole, 1))]
            generators += [(inverse_affine(a), t) for a, t in generators]
            level = [(eye, 0)]
            for _ in range(4):
                level = [(product_matrix(a, b), x ^ y)
                         for a, x in level for b, y in generators]
                for a, parity in level:
                    assert (a[2][0] % 2, a[2][1] % 2) == (parity, 0)
                count += len(level)
    # The crude analytic bound at the shifted base point, and exp(4)>40.
    assert 2*10*Q(13, 50)*Q(4, 3)**2 < 10
    assert sum(Q(4**n, d) for n, d in enumerate((1, 1, 2, 6, 24, 120))) > 40
    return count



def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    check = parser.parse_args().check
    theta_check(96)
    cnt, hits = prime_checks()
    rcnt, rhits = ramified_check()
    winding = winding_check()
    lo, hi = numeric_bound()
    lines = [
        "156 normalized Catalan coefficients agree with the source x-ODE",
        "97 theta coefficients give E(Phi(Q)) = theta_3(tau)^2",
        f"{cnt} first-block comparisons, {hits} exact double poles",
        f"{rcnt} ramified/scaled comparisons, {rhits} exact double poles",
        f"{winding} quotient monodromy words agree with winding parity",
        f"10^12 C_star between {lo} and {hi}",
        "2 C_star < 9/2 < 1 + 2 + 2^2/2 < exp(2)",
        "quotient derivative bound < 10; 40 < exp(4)",
    ]
    output = "\n".join(lines) + "\n"
    if check and Path(__file__).with_name("output.txt").read_text(encoding="utf-8") != output:
        raise SystemExit("certificate mismatch")
    print(output, end="")


if __name__ == "__main__":
    main()
