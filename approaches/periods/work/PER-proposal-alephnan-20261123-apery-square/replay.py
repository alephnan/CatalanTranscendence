"""Replay the Apéry asymptotic and odd-denominator checks with exact rationals."""

import argparse
import json
from fractions import Fraction as Q
from math import ceil, comb, factorial, floor, gcd, isqrt, lcm, prod
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3]))
from shared.catalan import enclosure, polynomial_interval


def h(x):
    return 20*x*x - 8*x + 1


def recurrence(x):
    x = Q(x)
    middle = 3520*x**6 + 5632*x**5 + 2064*x**4 - 384*x**3 - 156*x**2 + 16*x + 7
    front = (2*x + 1)**2 * (2*x + 2)**2 * h(x)
    back = (2*x - 1)**2 * (2*x)**2 * h(x + 1)
    return middle / front, back / front


def solutions(limit):
    u = [Q(1), Q(7, 4)]
    v = [Q(0), Q(13, 8)]
    for n in range(1, limit):
        alpha, beta = recurrence(n)
        for w in (u, v):
            w.append(alpha*w[-1] + beta*w[-2])
    assert (u[2], v[2]) == (Q(649, 64), Q(10699, 1152))
    for n in range(limit):
        w = u[n]*v[n+1] - u[n+1]*v[n]
        assert w == Q((-1)**n*h(n+1), 8*(2*n+1)**2*(n+1)**2)
    return u, v


def grid(bounds):
    """Round outward to a rational grid. The returned strings are exact."""
    low, high = bounds
    assert low <= high
    unit = 10**9
    return [str(Q(floor(low*unit), unit)), str(Q(ceil(high*unit), unit))]


def positive_error(n, u, v, bounds):
    return sorted((-1)**n * (u[n]*x - v[n]) for x in bounds)


def radical_bounds(radicand, degree):
    scale = 10**32
    value = radicand*scale**degree
    integer = isqrt(value) if degree == 2 else isqrt(isqrt(value))
    assert integer**degree < value < (integer+1)**degree
    return Q(integer, scale), Q(integer+1, scale)


def pi_bounds():
    # Machin's identity follows by the tangent addition law and 0 < pi/4 < pi/2.
    def atan_bounds(q):
        terms = [Q((-1)**j, (2*j+1)*q**(2*j+1)) for j in range(22)]
        return sorted((sum(terms[:-1]), sum(terms)))

    a, b = atan_bounds(5)
    c, d = atan_bounds(239)
    return 16*a - 4*d, 16*b - 4*c


def integral_bracket(n, cutoff):
    """Bound the positive beta expansion of the unscaled integral I_n."""
    term = (factorial(n) / prod(Q(2*n+1, 2) + j for j in range(n+1)))**2
    partial = Q(0)
    for k in range(cutoff):
        partial += term
        term *= Q(2*(k+n+1)**2*(2*k+2*n+1), (k+1)*(2*k+4*n+3)**2)

    # For every integer k >= cutoff, b_k <= 4(k+1)b_k - 4(k+2)b_(k+1).
    # Clearing positive denominators gives the polynomial below of degree <= 4.
    def gap(k):
        return ((4*k+3)*(k+1)*(2*k+4*n+3)**2
                - 8*(k+2)*(k+n+1)**2*(2*k+2*n+1))

    differences = [gap(cutoff+j) for j in range(5)]
    while differences:
        assert differences[0] >= 0  # Newton's forward formula at cutoff.
        differences = [b-a for a, b in zip(differences, differences[1:])]
    return partial, partial + 4*(cutoff+1)*term


def real_checks(u, v, g):
    root_lo, root_hi = radical_bounds(5, 2)
    fourth_lo, fourth_hi = radical_bounds(5, 4)
    phi_lo, phi_hi = (1+root_lo)/2, (1+root_hi)/2
    lam_lo, lam_hi = (11+5*root_lo)/2, (11+5*root_hi)/2
    pi_lo, pi_hi = pi_bounds()
    a = (phi_lo/(2*pi_hi*fourth_hi), phi_hi/(2*pi_lo*fourth_lo))
    b = (pi_lo/(4*fourth_hi*phi_hi), pi_hi/(4*fourth_lo*phi_lo))
    ab = (1/(8*root_hi), 1/(8*root_lo))

    integrals = {}
    for n in range(5):
        low, high = integral_bracket(n, 192)
        r_lo, r_hi = positive_error(n, u, v, g)
        assert low < 8*r_lo <= 8*r_hi < high
        assert 4*r_hi < low
        integrals[n] = grid((low, high))

    samples = {}
    for n in (15, 16, 47, 48, 95, 96):
        r_lo, r_hi = positive_error(n, u, v, g)
        a_n = (n*u[n]/lam_hi**n, n*u[n]/lam_lo**n)
        b_n = (n*r_lo*lam_lo**n, n*r_hi*lam_hi**n)
        ab_n = (n*n*u[n]*r_lo, n*n*u[n]*r_hi)
        for measured, limit in ((a_n, a), (b_n, b), (ab_n, ab)):
            assert (1-Q(1,n))*limit[1] < measured[0] <= measured[1] < (1+Q(1,n))*limit[0]

        # A second enclosure for the same signed product, from later convergents.
        bracketing = sorted(v[j]/u[j] for j in (n+9, n+10))
        assert bracketing[0] < g[0] < g[1] < bracketing[1]
        second = [n*n*u[n]*x for x in positive_error(n, u, v, bracketing)]
        assert grid(second) == grid(ab_n)
        # A known real-coefficient simple root, P(X)=(X-G)(X+1).
        slow = (n*n*r_lo*(u[n]+v[n]), n*n*r_hi*(u[n]+v[n]))
        assert (1-Q(1,n))*(g[1]+1)*ab[1] < slow[0]
        assert slow[1] < (1+Q(1,n))*(g[0]+1)*ab[0]
        samples[n] = {"dominant": grid(a_n), "recessive": grid(b_n),
                      "mixed": grid(ab_n), "simple_root_control": grid(slow)}
    return {"enclosure_terms": 1024, "integral_terms": 192, "unscaled_integrals": integrals,
            "limits": {"dominant": grid(a), "recessive": grid(b), "mixed": grid(ab)},
            "scaled_samples": samples}


def odd_part(value):
    return value // (value & -value)


def vp_int(value, p):
    assert value
    exponent = 0
    while value % p == 0:
        value //= p
        exponent += 1
    return exponent


def residue(value, p):
    assert value.denominator % p
    return value.numerator * pow(value.denominator, -1, p) % p


def homogenize(coefficients, x, y):
    degree = len(coefficients) - 1
    return sum(c*x**(degree-i)*y**i for i, c in enumerate(coefficients))


def algebraic_control(g):
    # L_n is the trace of lambda^n in Q(sqrt(5)).
    traces = [2, 11]
    for n in range(1, 65):
        traces.append(11*traces[-1] + traces[-2])
    coeffs = (-1, -11, 1)
    for n in range(65):
        x, y = Q(traces[n], n+1), Q(traces[n+1], n+1)
        assert homogenize(coeffs, x, y) == Q(-125*(-1)**n, (n+1)**2)
    return {"coefficients_ascending": coeffs, "degree": 2, "height": 11, "l1_norm": 13,
            "P_at_G": grid(polynomial_interval(coeffs, g)), "P_at_lambda": [0, 0],
            "exact_terms_verified": 65}


def prefix_checks(u, v, g):
    fixtures = ((0, 1), (1, 1, 1), (1, 1, 243), (2, -1, 0, 1), (1, 0, 0, 0, 1))
    report = []
    for coeffs in fixtures:
        assert gcd(*coeffs) == 1 and coeffs[-1] > 0
        degree = len(coeffs)-1
        leading = coeffs[-1]
        values = [homogenize(coeffs, x, y) for x, y in zip(u, v)]
        lead_odd = odd_part(leading)
        start = 14 if leading == 243 else 0  # 3^3 is the first power with 2k > 5.
        common = odd_lcm = 1
        early = {}
        checked = 0
        for n, value in enumerate(values):
            common = lcm(common, odd_part(value.denominator))
            if n:
                odd_lcm = lcm(odd_lcm, 2*n-1)
            if n >= start:
                assert common*lead_odd == odd_lcm**(2*degree)
                checked += 1
            elif n in (0, 2, 5, 13):
                early[n] = str(common)
        interval = polynomial_interval(coeffs, g)
        assert interval[0] > 0
        report.append({"coefficients_ascending": coeffs, "degree": degree,
                       "height": max(map(abs, coeffs)), "l1_norm": sum(map(abs, coeffs)),
                       "P_at_G": grid(interval), "first_asserted_prefix": start,
                       "prefixes_verified": checked, "early_odd_denominators": early})
    return report


def half_sequence(length):
    values = [Q(1)]
    previous = Q(0)
    for j in range(length):
        alpha, beta = recurrence(j + Q(1,2))
        nxt = alpha*values[-1] + beta*previous
        previous = values[-1]
        values.append(nxt)
    assert values[:4] == [1, 4, Q(109,4), 218]
    return values


def check_square_annihilator(index, values, end):
    # Eliminate w_n*w_(n-1) from the original second-order recurrence.
    a, b = recurrence(index-1)
    c, e = recurrence(index-2)
    w, x, y, z = reversed(values[end-3:end+1])
    assert c*w == (c*a*a + a*b)*x + (c*b*b + a*b*c*c)*y - a*b*e*e*z


def transfer_rank_checks():
    """Evaluate the binary forms at regular indices and check their determinant."""
    checks = 0
    for n in (9, 21, Q(25, 2)):
        forms = [(Q(1), Q(0)), (Q(0), Q(1))]
        for lag in range(4):
            a, b = recurrence(n-lag-1)
            forms.append(tuple((x-a*y)/b for x, y in zip(forms[lag], forms[lag+1])))
        for d in range(1, 6):
            rows = forms[:d+1]
            matrix = [[comb(d,i)*x**(d-i)*y**i for i in range(d+1)] for x, y in rows]
            expected = prod(comb(d,i) for i in range(d+1))
            for i, (x, y) in enumerate(rows):
                expected *= prod(x*v-y*u for u, v in rows[i+1:])
            assert expected
            determinant = Q(1)
            for i in range(d+1):
                pivot = next(k for k in range(i,d+1) if matrix[k][i])
                if i != pivot:
                    matrix[i], matrix[pivot] = matrix[pivot], matrix[i]
                    determinant = -determinant
                determinant *= matrix[i][i]
                for row in matrix[i+1:]:
                    factor = row[i]/matrix[i][i]
                    for k in range(i,d+1):
                        row[k] -= factor*matrix[i][k]
            assert determinant == expected
            checks += 1
    return checks


def prime_checks(u, v):
    ceiling = 499
    window = 6
    half = half_sequence(20)
    quad = [x*x+x*y+y*y for x, y in zip(u, v)]
    cubic = [homogenize((2, -1, 0, 1), x, y) for x, y in zip(u, v)]
    half_square = [value**2 for value in half]
    for n in range(3, len(quad)):
        check_square_annihilator(n, quad, n)
    for j in range(3, len(half)):
        check_square_annihilator(j + Q(1,2), half_square, j)

    powers = residue_tests = filter_tests = witnesses = 0
    rational_weight_checks = 0
    skipped = []
    for p in range(3, ceiling+1, 2):
        if any(p % q == 0 for q in range(3, isqrt(p)+1, 2)):
            continue
        pk, k = p, 1
        while pk <= ceiling:
            n = (pk+1)//2
            assert vp_int(v[n].denominator, p) == 2*k
            assert all(vp_int(value.denominator, p) <= 2*(k-1) for value in v[:n])
            gamma = residue(pk**2*v[n], p)
            assert gamma*residue(u[n-1], p) % p == (-1)**(n-1) % p
            assert vp_int(quad[n].denominator, p) == 4*k
            # H(n) = 1/(2n-1) has a pole at the limiting half-index.
            assert vp_int((cubic[n] / (2*n-1)).denominator, p) == 7*k
            powers += 1
            for j in range(window+1):
                if j:
                    x = Q(1,2) + j-1
                    front = (2*x+1)**2 * (2*x+2)**2 * h(x)
                    if residue(front, p) == 0:
                        skipped.append([pk, j])
                        break
                assert residue(pk**2*v[n+j], p) == gamma*residue(half[j], p) % p
                residue_tests += 1
                if j == 1:
                    weighted = cubic[n+1] / (2*n+1)
                    assert vp_int(weighted.denominator, p) == 6*k
                    rational_weight_checks += 1
                if j <= 2:
                    w = (2*(n+j)-1)**4 * quad[n+j] - 256*quad[n+j-1]
                    expected = (0, 0, 186000)[j] * gamma**2 % p
                    assert residue(pk**4*w, p) == expected
                    filter_tests += 1
                    if expected:
                        assert vp_int(w.denominator, p) == 4*k
                        witnesses += 1
            pk *= p
            k += 1
    return {"largest_prime_power_tested_up_to": ceiling, "odd_prime_powers": powers,
            "half_sequence": [str(x) for x in half[:window+1]], "offset_residues": residue_tests,
            "first_singular_step_by_power": skipped, "filter_residues": filter_tests,
            "nonzero_filter_witnesses": witnesses,
            "rational_weight_pole_checks": powers,
            "rational_weight_regular_offsets": rational_weight_checks,
            "quadratic_filter_offsets_0_1_2": [0, 0, 186000],
            "universal_filter_integer_indices": len(quad)-3,
            "universal_filter_half_indices": len(half)-3}


def main():
    if not __debug__:
        raise SystemExit("Run the certificate with Python assertions enabled.")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--emit", action="store_true", help="print the exact certificate")
    args = parser.parse_args()
    u, v = solutions(256)
    g = enclosure(1024)
    record = {"last_recurrence_index": len(u)-1, "adjacent_determinants": len(u)-1,
              "real": real_checks(u, v, g), "prefixes": prefix_checks(u, v, g),
              "primes": prime_checks(u, v), "binary_transfer_determinants": transfer_rank_checks(),
              "algebraic_control": algebraic_control(g)}
    result = json.dumps(record, indent=2) + "\n"
    if args.emit:
        print(result, end="")
        return
    if (HERE / "certificate.json").read_text(encoding="utf-8") != result:
        raise SystemExit("Certificate mismatch. Use --emit to inspect the computed values.")
    print(f"Exact certificate matched: {len(u)-1} determinants, "
          f"{record['primes']['odd_prime_powers']} odd prime powers, "
          f"{sum(item['prefixes_verified'] for item in record['prefixes'])} polynomial prefixes.")


if __name__ == "__main__":
    main()
