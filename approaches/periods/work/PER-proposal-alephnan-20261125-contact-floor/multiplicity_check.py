"""Exact finite controls for algebraic-multiplicity.md. Run from any directory."""

from fractions import Fraction as F
from math import comb


def constant(value, size):
    return [F(value)] + [F(0)] * (size - 1)


def add(a, b):
    return [x + y for x, y in zip(a, b)]


def scale(a, scalar):
    return [scalar * x for x in a]


def mul(a, b):
    return [sum(a[i] * b[k - i] for i in range(k + 1)) for k in range(len(a))]


def power(a, exponent):
    result = constant(1, len(a))
    for _ in range(exponent):
        result = mul(result, a)
    return result


def inverse(a):
    result = [1 / a[0]]
    for k in range(1, len(a)):
        result.append(-sum(a[i] * result[k - i] for i in range(1, k + 1)) / a[0])
    return result


def root(a):
    assert a[0] == 1
    result = [F(1)]
    for k in range(1, len(a)):
        result.append((a[k] - sum(result[i] * result[k - i] for i in range(1, k))) / 2)
    return result


def derivative(a):
    return [i * a[i] for i in range(1, len(a))] + [F(0)]


def primitive(a, value):
    return [F(value)] + [a[i - 1] / i for i in range(1, len(a))]


def coordinates(q, y, x, stride):
    z = mul(add(constant(1, len(y)), y), x)
    result = constant(0, len(y))
    for (i, a), coefficient in q.items():
        monomial = mul(power(y, stride * i), power(z, a))
        result = add(result, scale(monomial, coefficient))
    return result


def source_checks(size=13):
    u = [F(0), F(1)] + [F(0)] * (size - 2)
    one = constant(1, size)
    z = mul(u, inverse(add(constant(2, size), scale(u, -1))))
    germ = constant(0, size)
    for j in range(size):
        germ = add(germ, scale(power(z, j), F((-1) ** j, (2 * j + 1) ** 2)))
    for k in range(1, size):
        independent = sum(F((-1) ** j * comb(k - 1, j), (2 * j + 3) ** 2) for j in range(k))
        assert germ[k] == -independent / (2**k)
    reflected = mul(z, germ)
    y = add(u, constant(-1, size))
    checked = 0
    for stride in (2, 4, 6):
        for degree in range(1, 5):
            q = {(i, a): (i * 5 + a * 3 + degree) % 7 - 3
                 for i in range(3) for a in range(degree + 1)}
            direct = coordinates(q, y, germ, stride)
            assert coordinates(q, scale(y, -1), reflected, stride) == direct
            checked += size
            target = {(0, a): (-1) ** a for a in range(degree + 1)}
            for contact in range(1, 5):
                q = {(i, a): (-1) ** i * comb(contact, i) * c
                     for i in range(contact + 1) for (_, a), c in target.items()}
                actual = coordinates(q, y, germ, stride)
                assert actual[:contact] == [0] * contact and actual[contact] == stride**contact
                assert coordinates(q, constant(0, size), u, stride) == coordinates(target, constant(0, size), u, stride)
                checked += 1
    return checked


def tangent_checks(size=13):
    y = [F(0), F(1)] + [F(0)] * (size - 2)
    one = constant(1, size)
    radicand = add(one, scale(power(y, 2), -1))
    radical = root(radicand)
    t = root(mul(add(one, y), inverse(add(one, scale(y, -1)))))
    log_slope = mul(derivative(t), inverse(t))
    angle_slope = mul(derivative(t), inverse(add(one, mul(t, t))))
    assert log_slope[:-1] == inverse(radicand)[:-1]
    assert angle_slope[:-1] == scale(inverse(radical), F(1, 2))[:-1]
    cases = 0
    for catalan, quarter_pi in ((F(1), F(0)), (F(0), F(1)), (F(19, 21), F(11, 14))):
        angle = primitive(angle_slope, quarter_pi)
        ti2 = primitive(mul(angle, log_slope), catalan)
        mixed = mul(radical, ti2)
        f = mul(ti2, inverse(t))
        assert mixed == mul(add(one, y), f)
        assert f[1] == quarter_pi - catalan and mixed[1] == quarter_pi
        atanh = primitive(inverse(radicand), 0)
        odd = [coefficient if j % 2 else F(0) for j, coefficient in enumerate(mixed)]
        assert odd == scale(mul(radical, atanh), quarter_pi)
        for stride in (2, 4, 6, 8):
            q = {(i, a): (-1) ** (i + a) * (2 * i + a + 1) for i in range(3) for a in range(5)}
            direct = coordinates(q, y, f, stride)
            endpoint = sum(q[0, a] * a * catalan ** (a - 1) for a in range(1, 5))
            assert direct[1] == quarter_pi * endpoint
            leading = constant(0, size)
            for a in range(5):
                leading = add(leading, scale(power(mixed, a), q[0, a]))
            assert direct[:stride] == leading[:stride]
            cases += stride
    return cases


def norm_checks():
    # alpha = sqrt(2)/2, with primitive minimal polynomial 2 X^2 - 1.
    tested = 0
    for m in range(2, 15):
        for order in range(m + 1):
            scalar = 4**order * 2**m
            rational = [F(0) for _ in range(order + 1)]
            radical = list(rational)
            for v in range(order + 1):
                for a in range(v, order + 1):
                    for degree in range(a, m + 1):
                        coefficient = 1 + ((order - a) * 7 + degree * 3) % 11
                        exponent = degree - v
                        weight = F(scalar * coefficient * (-1) ** (a - v) * comb(degree, a) * comb(a, v),
                                   4**v * 2 ** ((exponent + 1) // 2))
                        target = radical if exponent % 2 else rational
                        target[v] += weight
            assert all(z.denominator == 1 for array in (rational, radical) for z in array)
            n = 2 * order + 1
            rat = rational + [F(0)] * order
            rad = radical + [F(0)] * order
            norm = add(mul(rat, rat), scale(mul(rad, rad), -2))
            assert len(norm) == n and any(norm) and all(z.denominator == 1 for z in norm)
            for x in (-2, 1, 3):
                def at(array):
                    return sum(z * x**v for v, z in enumerate(array))
                assert at(norm) == at(rat) ** 2 - 2 * at(rad) ** 2
            tested += 1
    return tested


def multiplicity_controls():
    r = F(7, 8)
    tested = 0
    for alpha in (F(1, 3), F(2, 5), F(3, 5), F(2, 3), F(4, 5)):
        for e in range(1, 19):
            # Multiplication by any power of X leaves the coefficient height unchanged.
            height = max(comb(e, i) * alpha.numerator ** (e - i) * alpha.denominator**i for i in range(e + 1))
            assert (r / alpha) ** e <= height / (1 - r)
            tested += 1
    return tested


if __name__ == "__main__":
    print(f"{source_checks()} rational source/reflection and unrestricted-endpoint checks")
    print(f"{tangent_checks()} rational center jet comparisons; f'(1)=pi/4-G and U'(0)=pi/4")
    print(f"{norm_checks()} nonmonic tangent norm and denominator cases, including all orders through degree 14")
    print(f"{multiplicity_controls()} degree-independent multiplicity inequalities for integral fixtures")
