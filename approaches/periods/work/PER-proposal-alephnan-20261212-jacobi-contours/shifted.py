"""Polynomial multipliers at neighboring indices, including moving directions."""
from fractions import Fraction as Q
from math import comb
from replay import add, product, scale, slots, polynomial, power, IPOW, predicted


def inverse(z, p):
    a, b = z
    return scale(pow(a*a+b*b, -1, p), (a, -b))


def mod(x, p):
    return x.numerator*pow(x.denominator, -1, p) % p


def reduce_pair(z, p):
    return tuple(mod(x, p) for x in z)


def get_beta(d, p):
    # Compute I_d, t_d by the forward difference.
    v = (0, -1)
    a = (1, -1)
    for h in range(1, d):
        v = reduce_pair(add(v, product((-1, -2), a)), p)
        a = reduce_pair(scale(2*(2*h+1)*pow(h+1, -1, p), product((1, -1), a)), p)
    assert reduce_pair(scale(comb(2*d-1, d), power((1, -1), d)), p) == a
    return v, a


def shifted_value(n):
    # A_0=n+i+y^2, A_1=(1+i)y, A_2=2n-y^3 i.
    blocks = [[(n, 1), (0, 0), (1, 0)], [(0, 0), (1, 1)],
              [(2*n, 0), (0, 0), (0, 0), (0, -1)]]
    rows = [(0, 0)]*(2*n+8)
    for j, f in enumerate(blocks):
        for k, x in enumerate(polynomial(n+j)):
            for i, v in enumerate(f):
                rows[i+k] = add(rows[i+k], scale(x, v))
    (_, r), (_, t) = (slots(row) for row in zip(*rows))
    return add(r, product((0, 1), t))


def coordinate_test(d, p):
    # Compare the two-coordinate row to (6). The input n is -d modulo p.
    freq = [(-d-1, 1), (-1, 1), (-2*d-1, 0)]
    w = (-2, -2)
    xp = IPOW[p % 4]
    delta = product(add(xp, (-1, 0)), inverse(add(scale(-1, xp), (-1, 0)), p))
    I, t = get_beta(d, p)
    value = (0, 0)
    for j, a in enumerate(freq):
        if j:
            k = d-j
            rat = Q(k+1, 2*(2*k+1))
            t = reduce_pair(scale(rat, product(t, inverse((1, -1), p))), p)
            I = reduce_pair(add(I, product((1, 2), t)), p)
        weight = product(a, power(w, j))
        value = add(value, product(weight, add(I, scale(-1, delta))))
    factor = scale(2, product(power(inverse(w, p), d), add(xp, (1, 0))))
    return reduce_pair(product(factor, value), p)


def moments_test():
    count = 0
    for n in range(10, 91):
        raw = shifted_value(n)
        for p in range(n+8, 2*n):
            if any(p % l == 0 for l in range(2, p)):
                continue
            a = coordinate_test(p-n, p)
            assert reduce_pair(scale(p*p, raw), p) == a
            direct = (0, 0)
            for j, f in enumerate(((n-1, 1), (-1, 1), (2*n-1, 0))):
                direct = add(direct, product(f, predicted(n+j, p)))
            assert reduce_pair(scale(2, direct), p) == a
            count += 1
    print("neighboring-index tests of (6) and (7)", count)


if __name__ == "__main__":
    moments_test()
