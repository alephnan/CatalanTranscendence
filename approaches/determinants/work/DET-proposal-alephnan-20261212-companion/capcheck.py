"""Check the constants and kernel volumes, using exact arithmetic."""

import argparse
from fractions import Fraction as Q
from math import lcm

from replay import build, joint


def series(x):
    """Lower and upper bounds for log x when 1 <= x <= 2."""
    assert 1 <= x <= 2
    y = (x - 1) / (x + 1)
    t = sum(2 * y**j / j for j in range(1, 48, 2))
    return t, t + 2 * y**49 / (49 * (1 - y*y))


LOG2 = series(Q(2))


def log_bounds(x):
    assert x > 0
    x = Q(x)
    k = x.numerator.bit_length() - x.denominator.bit_length()
    x *= Q(2)**(-k)
    if x < 1:
        x *= 2
        k -= 1
    a, b = series(x)
    u, v = sorted(k * z for z in LOG2)
    return a + u, b + v


def constants():
    l2 = LOG2[1]
    ell = log_bounds(Q(4, 3))[1]
    psi, rho = Q("50.111339578"), Q("278.376313578")
    assert Q("33.052") + Q("3.2506") + 48*ell < psi
    assert 58 * Q("3.935603") + psi == rho
    r, eta = Q("295.062"), Q("32.627")
    assert rho + 58*ell < r
    d = Q("6447.4755")
    assert 58**2 * (Q("2.255858836") - l2/2) + Q("24.64") > d
    assert d - Q(24733, 4) + (1417 - Q(14009, 8))*l2 > eta
    delta = Q(1, 16)
    k = 5 - delta
    assert (6 * log_bounds(12 / (6+k))[1]
            + k * log_bounds(2*k / (6+k))[1]) < Q("0.052") < delta
    assert (70 * log_bounds(Q(70, 73))[1]
            + 3 * log_bounds(Q(3, 73))[1] + 5*l2) < 0
    loss = 78 * (2+l2) / 16
    assert eta - 58*delta - loss > (r/2 - delta)/10
    print("R", r, "eta", eta, "delta", delta, "quadratic rank > N/10")


def catalan(k):
    """Return g with g <= G <= g + 2**(-k)."""
    c = d = Q(1)
    value = Q(0)
    for j in range(k):
        value += d / 2**(j+1)
        c = 2*(j+1)*c / (2*j+3)
        d = (2*(j+1)*d + c) / (2*j+3)
    return value


def volume_squared(rows):
    """Integer Gram determinant by fraction-free elimination."""
    m = [[sum(x*y for x, y in zip(v, w)) for w in rows] for v in rows]
    n = len(m)
    last = 1
    for i in range(n):
        p = m[i][i]
        assert p > 0
        for j in range(i+1, n):
            for k in range(j, n):
                num = p * m[j][k] - m[j][i] * m[i][k]
                m[j][k], rem = divmod(num, last)
                assert rem == 0
                m[k][j] = m[j][k]
        last = p
    return last


def control(n):
    shape = [n] + [(2*n*x+58)//116 for x in (9, 3, 5, 3)]
    a, b = build(*shape)
    basis, divisor = joint(a, b)
    # Use a slightly smaller weight than exp(-R*n/58).
    width = (734*n+99)//100
    assert width*LOG2[0] > Q("295.062")*n/58
    k = width + 36
    eps = Q(1, 2**width)
    g = catalan(k)
    # Round g down so the exact linear algebra only needs a dyadic scale.
    scale = 2**k
    h = int(g * scale)
    iv = [[int(scale*eps)*x for x in v[:n]] +
          [scale*y - h*x for x, y in zip(v[:n], v[n:])] for v in basis]
    vol2 = Q(volume_squared(iv), scale**(2*n))
    # Independent calculation by the complementary row determinant.
    den = lcm(*(t.denominator for row in a+b for t in row))
    block = [[int(den*x)*scale + int(den*y)*h for x, y in zip(w, v)]
             + [int(den*y)*int(scale*eps) for y in v] for v, w in zip(a, b)]
    dual = Q(volume_squared(block), (den*scale)**(2*n)) / divisor**2
    assert vol2 == dual
    # log(1+z) <= z, ||T_G T_g^{-1}||, ||T_g T_G^{-1}|| <= 1+2**(-35).
    # Reduce vol2 to a short mantissa before taking the log.
    shift = 100 + vol2.denominator.bit_length() - vol2.numerator.bit_length()
    m = int(vol2 * Q(2)**shift)
    lo = log_bounds(m * Q(2)**(-shift))[0]
    hi = log_bounds((m+1) * Q(2)**(-shift))[1]
    margin = Q(n, 2**35)
    a0, b0 = (-hi/2 - margin)/n**2, (-lo/2 + margin)/n**2
    u = (a0 * 10**6).__floor__()
    assert a0 > Q(u, 10**6) and b0 < Q(u+1, 10**6)
    print("shape", *shape, "width", width, "rate times 10^6 in", u, u+1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--full", action="store_true")
    args = parser.parse_args()
    constants()
    for size in (8, 12, 16):
        control(size)
    if args.full:
        control(58)
