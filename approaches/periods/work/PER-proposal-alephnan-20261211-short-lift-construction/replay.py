"""Exact finite controls for the progression obstruction. Run with Python 3.10+."""
import argparse
from fractions import Fraction
from itertools import product
from math import comb, floor, gcd
from pathlib import Path


def mul_series(left, right, length):
    result = [Fraction(0)] * length
    for i, x in enumerate(left[:length]):
        for j, y in enumerate(right[:length - i]):
            result[i + j] += x * y
    return result


def series_power(series, exponent, length):
    result = [Fraction(1)] + [Fraction(0)] * (length - 1)
    for _ in range(exponent):
        result = mul_series(result, series, length)
    return result


def germ(length, denominator_power=2):
    """Coefficients of F(u/(2-u)) from the binomial expansion of (2-u)^(-k)."""
    result = [Fraction(1)]
    for r in range(1, length):
        result.append(sum(Fraction((-1)**k * comb(r - 1, k - 1),
                                   2**r * (2*k + 1)**denominator_power)
                          for k in range(1, r + 1)))
    return result


def operator(series):
    """1 + u(2-u) d/du on a series truncated at its original length."""
    return [(2*k + 1)*x - ((k - 1)*series[k - 1] if k else 0)
            for k, x in enumerate(series)]


def evaluated(form, y, x, length):
    """Taylor coefficients of a bivariate polynomial given its two input series."""
    result = [Fraction(0)] * length
    ys = {i: series_power(y, i, length) for i, _ in form}
    xs = {k: series_power(x, k, length) for _, k in form}
    for (i, k), coefficient in form.items():
        for j, value in enumerate(mul_series(ys[i], xs[k], length)):
            result[j] += coefficient * value
    return result


def polynomial_power(form, degree):
    result = {(0, 0): 1}
    for _ in range(degree):
        next_result = {}
        for (i, k), left in result.items():
            for (j, l), right in form.items():
                index = (i + j, k + l)
                next_result[index] = next_result.get(index, 0) + left*right
        result = next_result
    return {key: c for key, c in result.items() if c}


def first_live(form, fixed, order):
    """First nonzero [y^i] Q(y, fixed(y) + y^len(fixed) T), in ascending T."""
    rows = [{} for _ in range(order + 1)]
    for (i, k), coefficient in form.items():
        for j in range(k + 1):
            offset = i + len(fixed)*j
            if offset > order:
                continue
            scalar = coefficient * comb(k, j)
            for power, value in enumerate(series_power(fixed, k - j, order - offset + 1)):
                row = rows[offset + power]
                row[j] = row.get(j, 0) + scalar*value
    for i, row in enumerate(rows):
        live = [j for j, c in row.items() if c]
        if live:
            return i, tuple(row.get(j, 0) for j in range(max(live) + 1))
    return None


def recovered_pi(z, q):
    v = z[1] / (q*z[0])
    derivative = (2*z[2]/z[0] - (z[1]/z[0])**2) / q
    return 2*(1 + v) / ((1 + v)**2 + derivative)


def binomial_proxy(a, b, q):
    j = a[0]*b[0]
    u = a[1]*b[0] - b[1]*a[0]
    v = ((2*a[2]*a[0] - a[1]**2)*b[0]**2
         - (2*b[2]*b[0] - b[1]**2)*a[0]**2)
    s = q*j + u
    return Fraction(2*q*j*s, s*s + q*v)


def integral_and_disk():
    f = germ(48)
    first = operator(f)
    assert first == germ(48, 1)
    assert operator(first) == [1, Fraction(-1, 2)] + [0]*46
    arcs = 0
    for t in range(-12, 13):
        co = Fraction(1 - t*t, 1 + t*t)
        si = Fraction(2*t, 1 + t*t)
        y_re, y_im = (3*co - 1)/4, 3*si/4
        u_sq = (1 + y_re)**2 + y_im**2
        y_sq = y_re**2 + y_im**2
        re_z = (1 - y_sq)/((1 - y_re)**2 + y_im**2)
        assert 1 - y_sq == u_sq/3
        assert 0 <= re_z <= 3 and re_z >= u_sq/12
        arcs += 1
    return f"Source differential identities: 48 coefficients; disk boundary: {arcs} rational points."


def true_contact():
    # The last summand is y^3 (1+y)^3 (1+X+...+X^5). Its first center row is 3.
    a, b = (-1072, -1244, 1178), (1350, 2025, -675)
    form = {(i, 1): c for i, c in enumerate(a)}
    form.update({(i, 4): c for i, c in enumerate(b)})
    form.update({(3 + i, k): comb(3, i) for i in range(4) for k in range(6)})
    assert max(map(abs, form.values())) == 2025
    assert max(i for i, _ in form) == 6 and max(k for _, k in form) == 5
    assert {k for i, k in form if i <= 2} == {1, 4}
    assert {k for i, k in form if i == 3} == set(range(6))
    g = germ(4)
    actual = evaluated(form, [-1, 1], g, 4)
    assert actual == [0, 0, 0, Fraction(-63337, 2646)]
    assert g[0] == 1 and g[1] == Fraction(-1, 18)
    assert binomial_proxy(a, b, 3) == Fraction(573252, 222467)

    raw = tuple(form.get((0, k), 0) for k in range(5))
    content = gcd(*raw)
    primitive = tuple(c//content for c in raw)
    assert content == 2 and primitive == (0, -536, 0, 0, 675)
    assert sum(map(abs, primitive)) == 1211 and max(map(abs, primitive)) == 675
    # Bound both signs with independent interval evaluations at an alternating-sum enclosure.
    lower = sum(Fraction((-1)**k, (2*k + 1)**2) for k in range(256))
    upper = lower + Fraction(1, 513**2)
    lower_value = 675*lower**4 - 536*upper
    upper_value = 675*upper**4 - 536*lower
    left, right = floor(10*lower_value), -floor(-10*upper_value)
    assert left < right < 0
    return [
        f"Actual germ: (n,M,m,a,q,H)=(6,3,5,1,3,2025); source coefficients 0,0,0 then {actual[3]}.",
        f"Raw endpoint {raw}; primitive {primitive}; degree 4, H=675, length 1211.",
        f"Primitive value in ({Fraction(left,10)}, {Fraction(right,10)}); raw value in ({Fraction(left,5)}, {Fraction(right,5)}).",
        "Center extraction on finite contact: 573252/222467; higher centered row occupies powers 0 through 5.",
    ]


def multiple_roots():
    # The model satisfies x''+2x'+x=1/2 at zero. Its comparison value is rational.
    x = [Fraction(2, 3), Fraction(1, 9), Fraction(-7, 36)]
    assert 2*x[2] + 2*x[1] + x[0] == Fraction(1, 2)
    cases = 0
    for q in (1, 2, 5, 11):
        z = series_power(x, q, 3)
        alpha, beta, gamma = z
        assert recovered_pi(z, q) == 4*(x[0] + x[1]) == Fraction(28, 9)
        # The denominator product clears even when entries share a denominator.
        k = alpha.denominator * beta.denominator * gamma.denominator
        for d in range(1, 6):
            linear = {(0, 1): k, (0, 0): -k*alpha, (1, 0): -k*beta, (2, 0): -k*gamma}
            form = polynomial_power(linear, d)
            form[2*d + 1, 0] = 1
            assert all(Fraction(c).denominator == 1 for c in form.values())
            for fixed, expected_root, level in (([alpha], beta, d), ([alpha, beta], gamma, 2*d)):
                expected = tuple(k**d * comb(d, i) * (-expected_root)**(d - i) for i in range(d + 1))
                assert first_live(form, fixed, 2*d) == (level, expected)
            wrong = [alpha, beta, gamma + 1]
            err = evaluated(form, [0, 1], wrong, 2*d + 1)
            assert err == [0]*(2*d) + [k**d]
            cases += 1
    # A fractional-order branch produces a nonzero constant at stage two.
    ramified = polynomial_power({(0, 1): 1, (0, 0): -3, (1, 0): 2}, 2)
    ramified[3, 0] = -5
    assert first_live(ramified, [Fraction(3), Fraction(-2)], 4) == (3, (-5,))
    # Moving one more power into row 2 changes the center data; row 3 is invisible.
    marker = [Fraction(7, 8), Fraction(2, 7), Fraction(-1, 9)]
    assert evaluated({(3, 5): 1}, [0, 1], marker, 3) == [0, 0, 0]
    assert evaluated({(2, 5): 1}, [0, 1], marker, 3) == [0, 0, marker[0]**5]
    return f"Repeated roots: {cases} (D,q) pairs; first live orders D and 2D; recovered 28/9. Constant and late-row controls passed."


def translated_powers():
    def raw_power(t, exponent, factor=1):
        return [factor*comb(exponent, j)*(-t)**(exponent - j) for j in range(exponent + 1)]

    def euler(coeffs, t, exponent):
        extended = coeffs + [0]
        return [(j - exponent)*c - t*(j + 1)*extended[j + 1] for j, c in enumerate(coeffs)]

    tests = 0
    for d_slots in range(1, 5):
        for stride in (1, 3, 7):
            exponents = [2 + stride*j for j in range(d_slots + 1)]
            degree = exponents[-1]
            for t in (-257, -3, 0, 1, 11, 257):
                coeffs = [0]*(degree + 1)
                for j, exponent in enumerate(exponents):
                    for i, c in enumerate(raw_power(t, exponent, (-1)**j*(j + 1))):
                        coeffs[i] += c
                current = coeffs
                leading = coeffs[-1]
                for exponent in exponents[:-1]:
                    previous_norm = sum(map(abs, current))
                    current = euler(current, t, exponent)
                    assert sum(map(abs, current)) <= degree*(1 + abs(t))*previous_norm
                    leading *= degree - exponent
                assert current == raw_power(t, degree, leading)
                assert (1 + abs(t))**(degree - d_slots) <= (degree + 1)*max(map(abs, coeffs))*degree**d_slots
                tests += 1
    # X^D (X-t)^k uses shifted exponents k through k+D and has exact height |t|^k.
    sharp = 0
    for d_slots in (1, 3, 5):
        for k in (0, 1, 4, 9):
            for t in (-23, 37):
                coeffs = [0]*d_slots + raw_power(t, k)
                assert max(map(abs, coeffs)) == abs(t)**k
                expanded = [0]*len(coeffs)
                for j in range(d_slots + 1):
                    multiplier = comb(d_slots, j)*t**(d_slots - j)
                    for i, c in enumerate(raw_power(t, k + j, multiplier)):
                        expanded[i] += c
                assert expanded == coeffs
                sharp += 1
    mock = [Fraction(2, 3), Fraction(1, 9), Fraction(-7, 36)]
    count = 0
    for t in (-10000, -1, 0, 1, 7, 10000, Fraction(1, 2)):
        for q in (1, 3, 9):
            z = series_power([mock[0] - t, *mock[1:]], q, 3)
            v = z[1]/(q*z[0])
            dv = (2*z[2]/z[0] - (z[1]/z[0])**2)/q
            denominator = (1 + v)**2 + dv
            assert denominator == (Fraction(1, 2) - t)/(mock[0] - t)
            if t == Fraction(1, 2):
                assert denominator == 0
            else:
                assert abs(denominator) >= Fraction(1, 2)
                assert 4*t + (2 - 4*t)*(1 + v)/denominator == Fraction(28, 9)
            count += 1
    return [f"Integer translations: {tests} Euler isolations and {sharp} exact leading-coefficient height examples.",
            f"Shifted differential formula: {count} rational (shift,stride) tests, including the singular half-integer."]


def lattice_comparison():
    # After removing the common unit (f-1)/u, these are signed binomial columns.
    cols = [(1, i, comb(i, 2)) for i in range(5)]
    reachable = {tuple(sum(bit*col[k] for bit, col in zip(bits, cols)) for k in range(3))
                 for bits in product((0, 1), repeat=5)}
    assert len(reachable) == 32
    assert tuple(5*cols[0][i]+2*cols[2][i]+cols[4][i] for i in range(3)) == (8, 8, 8)
    assert (1, 1, 1) not in reachable
    # The first column (1,0,0) reduces both determinants to the last two coordinates.
    def det(i, j):
        return cols[i][1]*cols[j][2] - cols[i][2]*cols[j][1]
    assert (det(1, 2), det(2, 4)) == (1, 8)
    return "Kernel and sieve control: consecutive determinant 1, stride determinant 8, 32 distinct outputs; convex lattice point (1,1,1) absent."


def report():
    lines = [integral_and_disk(), *true_contact(), multiple_roots(), *translated_powers(), lattice_comparison(),
             "Rate profiles D=2, n=t^4, M=t^3, a=q=t, m=3t, H<=2^t:",
             "t | R | (m+log H)/R upper bound | R/(1536*D^3)"]
    for t in (2**12, 2**16, 2**20):
        r = t*t
        lines.append(f"{t} | {r} | {Fraction(4,t)} | {Fraction(r,1536*2**3)}")
    lines.append("The profiles compare scales. The implicit D-dependent constants give no finite cutoff here.")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="compare fresh calculations to output.txt")
    args = parser.parse_args()
    result = report()
    if args.check and result != Path(__file__).with_name("output.txt").read_text():
        raise SystemExit("Fresh calculation differs from output.txt")
    print(result, end="")
