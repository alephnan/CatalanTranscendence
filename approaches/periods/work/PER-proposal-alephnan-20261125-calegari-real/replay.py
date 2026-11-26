"""Reproduce the real and dyadic recurrence checks with rational arithmetic."""

import argparse
from fractions import Fraction as Q
from math import ceil, comb, floor, lcm
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[4]))
from shared.catalan import enclosure


def sequence(last):
    u, v = [Q(0), Q(1), Q(-3)], [0, -2, 14]
    for n in range(3, last + 1):
        a = 4 - 32 * (n - 1) ** 2
        b = -256 * (n - 2) ** 2
        u.append((a * u[-1] + b * u[-2]) / n**2)
        numerator = a * v[-1] + b * v[-2]
        assert numerator % n**2 == 0
        v.append(numerator // n**2)
    return u, v


def v2_integer(x):
    assert x
    return (x & -x).bit_length() - 1


def v2(x):
    x = Q(x)
    return v2_integer(x.numerator) - v2_integer(x.denominator)


def pi_interval():
    def atan_inverse(d):
        partial = sum((Q((-1)**j, (2*j + 1) * d**(2*j + 1))
                       for j in range(48)), Q(0))
        return partial, partial + Q(1, 97 * d**97)

    a, b = atan_inverse(5)
    c, d = atan_inverse(239)
    return 16*a - 4*d, 16*b - 4*c


def log2_interval():
    terms = 48
    lo = sum((Q(2, (2*j + 1) * 3**(2*j + 1)) for j in range(terms)), Q(0))
    tail = Q(2, (2*terms + 1) * 3**(2*terms + 1)) / (1 - Q(1, 9))
    return lo, lo + tail


def gamma_interval(log2):
    n = 1024
    harmonic = sum((Q(1, j) for j in range(1, n+1)), Q(0))
    center = harmonic - Q(1, 2*n) + Q(1, 12*n**2) - Q(1, 120*n**4)
    return center - 10*log2[1], center - 10*log2[0] + Q(1, 252*n**6)


def outward(interval, scale):
    lo, hi = interval
    assert lo <= hi
    return f"[{floor(lo*scale)}, {ceil(hi*scale)}]"


def hyper_sum(argument, terms, inverse_binomial=False):
    coefficient = Q(1)
    power = Q(1)
    partial = Q(0)
    for j in range(terms):
        partial += coefficient**2 * power
        if inverse_binomial:
            coefficient *= Q(2*j + 2, 2*j + 3)
        else:
            coefficient *= Q(2*j + 1, 2*j + 2)
        power *= argument
    return partial, partial + power / (1 - argument)


def connection_interval(u, pi):
    terms = 128
    t = Q(25, 36)
    z = 1-t
    x = -z/16
    root = Q(5, 6)
    a0, a1 = hyper_sum(z, terms)
    c0, c1 = hyper_sum(t, terms)
    d0, d1 = hyper_sum(t, terms, inverse_binomial=True)
    b = sum((u[n] * x**n for n in range(1, terms)), Q(0))
    growth = 40 * abs(x)
    tail = growth**terms / (1 - growth)
    # The recurrence and 32/40 + 256/40^2 < 1 give |u_n| <= 40^n.
    lo = -t*d1/4 + pi[0]**2*root*c0/16 - b - tail
    hi = -t*d0/4 + pi[1]**2*root*c1/16 - b + tail
    assert 0 < lo
    return lo/(root*a1), hi/(root*a0)


def normalized_error(ratio, g_interval, pi, log2, gamma, a, root_order):
    gap = g_interval[0]-ratio, g_interval[1]-ratio
    assert 0 < gap[0]
    shift = sum((Q(2, 2*j+1) for j in range(1, root_order+1)), Q(0))
    return (pi[0]**3 / (8*gap[1]) - (a+6)*log2[1] - gamma[1] + 2 + shift,
            pi[1]**3 / (8*gap[0]) - (a+6)*log2[0] - gamma[0] + 2 + shift)


def shift_value(values, n, order):
    return sum(comb(order, j) * 16**(order-j) * values[n+j]
               for j in range(order+1))


def polynomial_transform(values, n, k, r, h=1):
    poly = h + sum(r[j] * n**(k+1-j) for j in range(k+1))
    return n**(k+1) * (n+1)**2 * values[n+1] + 16 * n**2 * poly * values[n]


def coefficients(order):
    """Formal solution q(x)=f(x+1)/f(x) to q(x)+1/q(x-1)=2-1/(4x^2).

    Determine each next coefficient by equating one Laurent coefficient.
    The parameters are rational and the coefficient test itself is exact.
    """
    def residual(r, j):
        # At s=1/x, q(x-1) = sum r_i [s/(1-s)]^i.
        shifted = [Q(1)] + [sum((r[i] * comb(m-1, i-1)
                                for i in range(1, min(m, len(r)-1)+1)), Q(0))
                            for m in range(1, j+1)]
        inverse = [Q(1)]
        for m in range(1, j+1):
            inverse.append(-sum(shifted[i]*inverse[m-i] for i in range(1, m+1)))
        return inverse[j] + (r[j] if j < len(r) else 0) + (Q(1, 4) if j == 2 else 0)

    r = [Q(1), Q(1, 2)]
    for j in range(2, order+1):
        constant = residual(r + [Q(0)], j+1)
        slope = residual(r + [Q(1)], j+1) - constant
        assert slope
        r.append(-constant/slope)
        assert residual(r, j+1) == 0
    return r


def beta(n, j):
    value = Q(2, 2*j+3)
    for k in range(1, n):
        value *= Q(2*k, 2*j+2*k+3)
    return value


def truncated_weights(n, lengths):
    """Ratios of neighboring beta moments, normalized by the first beta term."""
    mass = moment = Q(0)
    weight = Q(1)
    for j in range(max(lengths)):
        mass += weight
        moment += weight * Q(2*n, 2*n+2*j+3)
        if j+1 in lengths:
            yield j+1, moment/mass, mass
        weight *= Q((2*j+1)**2 * (2*j+3), (2*j+2)**2 * (2*n+2*j+3))


def growing_checks(u, v, pi):
    g = enclosure(1100)
    for n in (4, 8, 16):
        length = 64
        _, _, mass = next(truncated_weights(n, {length}))
        mass *= beta(n, 0)
        moment_interval = (pi[0]*mass/16, pi[1]*(mass+beta(n-1, length))/16)
        measured = sorted((x*v[n]-u[n]) / (-16)**n for x in g)
        assert moment_interval[0] < measured[0] <= measured[1] < moment_interval[1]

    lines = ["3 positive defect-moment checks using beta-tail enclosures",
             "n N theta_den_bits reduced_den_bits dyadic_bits "
             "scaled_real_error_in_millionths"]
    for a in (5, 6, 7, 8):
        n = 2**a
        for length, theta, _ in truncated_weights(n, {n//2, n, 2*n}):
            ratio = (u[n+1] + 16*theta*u[n]) / (v[n+1] + 16*theta*v[n])
            assert v2(theta) == 1+a
            observed = v2(ratio - Q(u[n+8], v[n+8]))
            reference = 8*(n+8)-5-2*(n+8).bit_count()-2*(n+7).bit_count()
            assert observed == 8*n-a-4 < reference
            gap = ratio - g[1], ratio - g[0]
            assert gap[0] > 0 and gap[0]*ratio.denominator**2 > 1
            factor = Q(n**n * length**length, (n+length)**(n+length)) * n
            scaled = tuple(x/factor for x in gap)
            # Square after scaling to compare with the exact leading constant.
            constant_sq = pi[0]**4 * Q(length**2, 8*(n+length)**2)
            assert Q(9, 10)*constant_sq < scaled[0]**2
            assert scaled[1]**2 < Q(11, 10)*constant_sq
            lines.append(f"{n} {length} {theta.denominator.bit_length()} "
                         f"{ratio.denominator.bit_length()} {observed} "
                         f"{outward(scaled, 10**6)}")
    return lines


def joint_scan(u, v):
    """Certify lower bounds for every consecutive truncation in the range."""
    upper = enclosure(2600)[1]
    lines = ["joint two-place scan: n count lower_bound_minimizer_N "
             "floor_log2_of_minimum_lower_bound"]
    for a in range(3, 10):
        n = 2**a
        full = lcm(*range(1, n+2))**2
        d = full >> v2_integer(full)
        bits = 8*n-a-4
        best = None
        for length, theta, _ in truncated_weights(n, range(1, 4*n+1)):
            raw_den = theta.denominator*v[n+1] + 16*theta.numerator*v[n]
            raw_num = theta.denominator*u[n+1] + 16*theta.numerator*u[n]
            ratio = raw_num/raw_den
            p, q = ratio.numerator, ratio.denominator
            assert ratio > upper and v2_integer(q) == 1
            common, remainder = divmod(abs(d*raw_den), q)
            assert remainder == 0 and v2_integer(common) == 2
            assert (d//(n+1))**2 % (common//4) == 0
            # The product is q(p-qG) / 2^(bits+2), and p-qG > p-q*upper.
            lower_num = q*(p*upper.denominator-q*upper.numerator)
            lower_den = upper.denominator << (bits+2)
            assert lower_num > lower_den
            if best is None or lower_num < best[0]:
                best = lower_num, length
        minimum, length = best
        exponent = minimum.bit_length()-lower_den.bit_length()
        if minimum < (lower_den << exponent):
            exponent -= 1
        lines.append(f"{n} {4*n} {length} {exponent}")
    return lines


def all_indices(u, v):
    count = 0
    for n in range(1, 129):
        expected = 8*n-4*n.bit_count()-v2_integer(n)+2*v2_integer(n+1)
        j = n+8
        reference = Q(u[j], v[j])
        reference_bits = 8*j-5-2*j.bit_count()-2*(j-1).bit_count()
        assert expected < reference_bits
        for _, theta, _ in truncated_weights(n, range(1, 2*n+1)):
            den = v[n+1] + 16*theta*v[n]
            assert v2(den) == 2*(n+1).bit_count()-1
            ratio = (u[n+1]+16*theta*u[n]) / den
            assert v2(ratio-reference) == expected
            count += 1
    return f"all-index dyadic checks: {count} cases, n=1..128, N=1..2n"


def run():
    u, v = sequence(1032)
    g = enclosure(128)
    pi = pi_interval()
    log2 = log2_interval()
    gamma = gamma_interval(log2)
    xcheck = connection_interval(u, pi)
    assert xcheck[0] < g[0]/2 < g[1]/2 < xcheck[1]
    lines = ["(D + pi^2 C/16 - B)/A at x=-11/576, scaled by 10^12: "
             + outward(xcheck, 10**12)]

    for n in range(1, 1025):
        assert (-1)**n * v[n] > 0
        assert v2(v[n]) == 2*n.bit_count()-1
        assert Q(u[n], v[n]) < g[0]
        if n >= 2:
            det = u[n]*v[n-1]-u[n-1]*v[n]
            assert det == -Q(32 * 256**(n-2), n**2 * (n-1)**2)
            assert Q(u[n-1], v[n-1]) < Q(u[n], v[n])
    lines.append("exact signs, strict monotonicity, dyadic denominator valuations "
                 "and consecutive determinants through n=1024")
    lines.append("n    unshifted n^2 residual, scaled by 10^10")
    for a in (4, 5, 6, 7, 8, 9, 10):
        n = 2**a
        bounds = normalized_error(Q(u[n], v[n]), g, pi, log2, gamma, a, 0)
        scaled = tuple(n**2*x for x in bounds)
        assert -Q(1, 700) < scaled[0] <= scaled[1] < -Q(1, 800)
        lines.append(f"{n:4} {outward(scaled, 10**10)}")
    for order in range(1, 5):
        for a in (6, 7, 8, 9, 10):
            n = 2**a
            ratio = Q(shift_value(u, n, order), shift_value(v, n, order))
            bounds = normalized_error(ratio, g, pi, log2, gamma, a, order)
            assert -20 < n*bounds[0] <= n*bounds[1] < 20
    lines.append("20 rigorous logarithmic residual checks for (E+16)^r, r=1..4")
    r = coefficients(7)
    lines.append("formal consecutive-ratio coefficients r_0..r_7: "
                 + ", ".join(map(str, r)))
    lines.append("k    n=512 real signed error times n^k, scaled by 10^6 "
                 "   exact dyadic bits")
    for k in range(1, 7):
        limit = (r[k+1]-1)*pi[0]**3/8
        for a in (5, 6, 7, 8, 9):
            n = 2**a
            ratio = Q(polynomial_transform(u, n, k, r), polynomial_transform(v, n, k, r))
            j = n+8
            difference = ratio - Q(u[j], v[j])
            observed = v2(difference)
            expected = 8*n-2*a-(5 if k == 1 else 7)
            reference = 8*j-5-2*j.bit_count()-2*(j-1).bit_count()
            assert observed == expected < reference
            real_error = tuple((x-ratio)*n**k for x in g)
            if a == 9:
                assert max(abs(x-limit) for x in real_error) < abs(limit)/10
                lines.append(f"{k}    {outward(real_error, 10**6)}    {observed}")
    lines.extend(growing_checks(u, v, pi))
    lines.extend(joint_scan(u, v))
    lines.append(all_indices(u, v))
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare with the saved output")
    args = parser.parse_args()
    result = run()
    if args.check and result != Path(__file__).with_name("output.txt").read_text():
        raise SystemExit("saved and computed output differ")
    print(result, end="")
