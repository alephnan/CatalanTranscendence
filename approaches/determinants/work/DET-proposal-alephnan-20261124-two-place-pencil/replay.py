"""Exact independent checks for the dyadic mixed-moment determinant."""
from fractions import Fraction
from itertools import combinations
from math import comb, factorial, lcm, prod
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent /
                       "DET-proposal-alephnan-20261122-prime-factors"))
from base_matrices import rational_determinant, rational_moments


def ord2_integer(nonzero):
    return (nonzero & -nonzero).bit_length() - 1


def valuation(value):
    value = Fraction(value)
    if not value:
        return float("inf")
    return ord2_integer(value.numerator) - ord2_integer(value.denominator)


def dyadic_residue(value, modulus):
    """For rational values with odd denominator."""
    return value.numerator * pow(value.denominator, -1, modulus) % modulus


def central(index):
    return Fraction(comb(2 * index, index), 4 ** index)


def determinant(rows):
    denominator = lcm(*(x.denominator for row in rows for x in row))
    return rational_determinant([[int(x * denominator) for x in row] for row in rows],
                                denominator)


def interpolate(values):
    """Convert values at 0,1,... to ordinary coefficients by finite differences."""
    coefficients = [Fraction(0)] * len(values)
    basis = [Fraction(1)]
    for degree in range(len(coefficients)):
        scale = values[0] / factorial(degree)
        for index, value in enumerate(basis):
            coefficients[index] += scale * value
        basis = [a - degree * b for a, b in zip([0] + basis, basis + [0])]
        values = [right - left for left, right in zip(values, values[1:])]
    return coefficients


def pencils(moments, n, shift):
    top = n - 1 + shift
    intercept = [[moments[2 * (top + i)][2 * (top - k)] for k in range(n)]
                 for i in range(n)]
    slope = [[2 * central(i + k) for k in range(n)] for i in range(n)]
    normalization = determinant(slope)
    values = []
    for y in range(n + 1):
        rows = [[a + y * c for a, c in zip(arow, crow)]
                for arow, crow in zip(intercept, slope)]
        values.append(determinant(rows) / normalization)
    return interpolate(values)


def check_polynomials(moments, twice_eta, bits):
    results = []
    for n in range(1, 7):
        for shift in sorted({0, 1, n, 2 * n, 2 * n + 1}):
            top = n - 1 + shift
            coeff = pencils(moments, n, shift)  # R(y)=2^n Q(y/2)
            assert coeff[-1] == 1 and all(valuation(x) >= 0 for x in coeff)
            shifted = [
                sum(comb(k, j) * coeff[k] * twice_eta ** (k - j)
                    for k in range(j, n + 1))
                for j in range(n + 1)
            ]
            digits = sum((top + j).bit_count() + 3 * j.bit_count() for j in range(n))
            expected = 2 * n * shift + 8 * n * n - 10 * n + 1 - digits
            # Integral R and all its Hasse derivatives are 1-Lipschitz at integers.
            # B bits of 2*eta determine each translated coefficient modulo 2^B.
            assert expected + n < bits and valuation(shifted[0]) == expected + n
            min_slope = 2 * top - top.bit_count()
            # After the minimal root distance is scaled out the characteristic
            # polynomial reduces to Y^(n-1)*(Y+1), including the leading term.
            for j, value in enumerate(shifted):
                required = (n - j) * min_slope
                assert required < bits
                if j >= n - 1:
                    assert valuation(value) == required
                else:
                    assert valuation(value) > required
            lower = [0]
            for j in range(1, n + 1):
                pairs = j * (j - 1) // 2
                factorial_order = sum(valuation(factorial(h)) for h in range(j))
                local = sum(2 * (top + h) - (top + h).bit_count() for h in range(j))
                lower.append(1 - 2 * j + local + 7 * pairs + 3 * factorial_order)
                # R(y)=2^n Q(y/2) adds j to the valuation of coefficient n-j.
                assert lower[j] + j < bits
                assert valuation(shifted[n - j]) >= lower[j] + j
            assert lower[n] == expected
            slopes = [right - left for left, right in zip(lower, lower[1:])]
            assert all(x < y for x, y in zip(slopes, slopes[1:]))
            # Sample a finite, certified perturbation inside the constant-value ball.
            delta_y = 1 << (slopes[-1] + 2)
            perturbed = sum(valu * delta_y**j for j, valu in enumerate(shifted))
            assert valuation(perturbed) == expected + n
            if (n, shift) == (4, 0):
                exact_slopes = [valuation(shifted[n - j]) - valuation(shifted[n - j + 1]) - 1
                                for j in range(1, n + 1)]
                assert exact_slopes == [3, 13, 23, 31] and slopes[-1] == 32
            results.append((n, shift, expected))
    return results


def check_entries(moments, twice_eta, b, cutoff, modulus):
    bits = modulus.bit_length() - 1
    cases = 0
    for a in range(17):
        for e in range(a + 1):
            d = a - e
            tail = sum(dyadic_residue(b[a + r] / (2 * (e + r) + 1), modulus)
                       for r in range(cutoff)) % modulus
            affine = moments[2 * a][2 * e] + 2 * twice_eta * central(d)
            assert valuation(affine - 2 * tail) >= bits + 1 + valuation(central(d))
            assert valuation(affine) == 1 + 2 * a - a.bit_count()
            cases += 1
    return cases


def check_minors(b):
    cases = 0
    for n in range(1, 5):
        m = n * (n - 1) // 2
        v0 = prod(factorial(j) for j in range(n))
        for shift in (0, n + 1):
            top = n - 1 + shift
            for r in combinations(range(n + 3), n):
                vr = prod(y - x for x, y in combinations(r, 2))
                first = determinant([[b[top + i + j] for j in r] for i in range(n)])
                second = determinant([[Fraction(1, 2 * (top - k + j) + 1)
                                       for k in range(n)] for j in r])
                expected_first = sum(2 * (top + j) - (top + j).bit_count() for j in r)
                assert valuation(first) == expected_first + m + valuation(vr)
                assert valuation(second) == 2 * m + valuation(v0) + valuation(vr)
                total = valuation(first * second)
                if r == tuple(range(n)):
                    minimum = total
                else:
                    assert total > minimum
                cases += 1
    return cases


def inverse_gram(n):
    rows = [[Fraction(comb(2 * (i + k), i + k)) for k in range(n)]
            + [Fraction(i == k) for k in range(n)] for i in range(n)]
    for i in range(n):
        pivot = rows[i][i]  # The Gram matrix is positive definite.
        rows[i] = [v / pivot for v in rows[i]]
        for j in range(n):
            if j != i:
                factor = rows[j][i]
                rows[j] = [a - factor * b for a, b in zip(rows[j], rows[i])]
    return [row[n:] for row in rows]


def check_arbitrary_minors(moments, twice_eta, bits):
    cases = 0
    for n, shift in ((4, 0), (4, 3), (5, 0), (5, 6)):
        top = n - 1 + shift
        matrix = []
        for i in range(n):
            row = []
            for k in range(n):
                d = i + k
                entry = moments[2 * (top + i)][2 * (top - k)] + 2 * twice_eta * central(d)
                row.append(4**d * entry)
            matrix.append(row)
        # The exact F-entries are integral and agree with these at least mod 2^bits,
        # since the error scale 2*4^d*c_d is an even integer.
        inverse = inverse_gram(n)
        normalized = [[sum(inverse[i][h] * matrix[h][k] for h in range(n)) / 4
                       for k in range(n)] for i in range(n)]
        assert all(valuation(entry) >= 0 for row in normalized for entry in row)
        # Here substituting the approximation to 2*eta changes this matrix
        # by a scalar matrix of valuation at least bits-1.
        for j in range(1, n + 1):
            tuples = list(combinations(range(n), j))
            minimum = float("inf")
            fixed = (j + j * (j - 1) + 3 * sum(valuation(factorial(h)) for h in range(j))
                     + sum(2 * (top + h) - (top + h).bit_count() for h in range(j)))
            for rows in tuples:
                for cols in tuples:
                    bound = fixed + 3 * sum(rows) + 2 * sum(cols)
                    assert bound < bits
                    minor = determinant([[matrix[i][k] for k in cols] for i in rows])
                    assert valuation(minor) >= bound
                    minor = determinant([[normalized[i][k] for k in cols] for i in rows])
                    minimum = min(minimum, valuation(minor))
                    cases += 1
            pairs = j * (j - 1) // 2
            expected = fixed + 5 * pairs + 1 - 3 * j
            assert expected < bits - 1 and minimum == expected
    return cases


def main():
    bits, cutoff = 640, 330
    modulus = 1 << bits
    assert 2 * cutoff - cutoff.bit_count() >= bits
    b = [Fraction(1, (2 * i + 1) * central(i)) for i in range(cutoff + 17)]
    # The linear series supplies 2*eta independently of its defining square sum.
    twice_eta = sum(dyadic_residue(value / (2 * i + 1), modulus)
                    for i, value in enumerate(b[:cutoff])) % modulus
    from_squares = -sum(dyadic_residue(value * value, modulus) for value in b[:cutoff])
    assert (twice_eta - from_squares) % modulus == 0
    moments, unused = rational_moments(47)
    checked = check_polynomials(moments, twice_eta, bits)
    entries = check_entries(moments, twice_eta, b, cutoff, modulus)
    minors = check_minors(b)
    arbitrary = check_arbitrary_minors(moments, twice_eta, bits)
    print(f"PASS: two series for 2*eta agree modulo 2^{bits}")
    print(f"PASS: {entries} moment tails, {minors} exact Cauchy-Binet minor pairs")
    print(f"PASS: {arbitrary} arbitrary minors each of F and M, including exact Smith valuations")
    print(f"PASS: {len(checked)} monic evaluations and all translated coefficient bounds")
    print("zero shift v2(Q(eta)), n=1,...,6:", [v for n, shift, v in checked if shift == 0])


if __name__ == "__main__":
    main()
