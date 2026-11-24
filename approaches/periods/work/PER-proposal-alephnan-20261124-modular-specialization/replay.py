"""Exact rational interval checks and finite Lie-bracket calculations."""
from collections import deque
from dataclasses import dataclass
from fractions import Fraction as Q
from math import factorial


@dataclass(frozen=True)
class Interval:
    lower: Q
    upper: Q

    def __add__(self, other):
        return Interval(self.lower + other.lower, self.upper + other.upper)

    def __sub__(self, other):
        return Interval(self.lower - other.upper, self.upper - other.lower)

    def __mul__(self, other):
        values = [a * b for a in (self.lower, self.upper)
                  for b in (other.lower, other.upper)]
        return Interval(min(values), max(values))

    def divide_positive(self, other):
        if other.lower <= 0:
            raise ValueError("Need a positive denominator interval.")
        return self * Interval(1 / other.upper, 1 / other.lower)


def point(value):
    return Interval(Q(value), Q(value))


def restrict_dyadic(interval, bits):
    """Round outwards, returning integer endpoint numerators."""
    factor = 2 ** bits
    return interval.lower * factor // 1, -((-interval.upper * factor) // 1)


def hypergeometric_series(terms, degree):
    """Direct coefficient products for F,F_z at z=1/2 including tails."""
    term = [Q(1)] + [Q(0)] * degree
    values = [Q(0)] * (degree + 1)
    slopes = values.copy()
    for n in range(terms):
        for k in range(degree + 1):
            summand = term[k] / 2 ** n
            values[k] += summand
            slopes[k] += 2 * n * summand
        numerator = Q((2*n+1)**2, 4)
        term = [(numerator * term[k] - (term[k-1] if k else 0))
                / (n+1)**2 for k in range(degree+1)]

    def enclose(partial, multiplier):
        results = []
        for k, value in enumerate(partial):
            error = multiplier * Q(6 ** k, factorial(k))
            if k % 2:
                results.append(Interval(value - error, value))
            else:
                results.append(Interval(value, value + error))
        return results

    return (enclose(values, Q(2, 2 ** terms)),
            enclose(slopes, Q(4 * (terms + 1), 2 ** terms)))


def log_coefficients(series):
    """Use A'=A(log A)' for a positive constant term."""
    result = [point(0)]
    for k in range(1, len(series)):
        numerator = series[k] * point(k)
        for j in range(1, k):
            numerator -= result[j] * point(j) * series[k-j]
        result.append(numerator.divide_positive(series[0] * point(k)))
    return result


def beta_interval(k, terms):
    """Euler-transform the defining alternating series of positive moments."""
    row = [Q(1, (2*n+1) ** (2*k)) for n in range(terms)]
    partial = Q(0)
    for j in range(terms):
        if not (0 < row[0] <= 1):
            raise ArithmeticError("Invalid moment difference")
        partial += row[0] / 2 ** (j+1)
        row = [a-b for a, b in zip(row, row[1:])]
    return Interval(partial, partial + Q(1, 2 ** terms))


def lie_dimension(order, prime):
    """Close ce,cf under repeated brackets over the truncated finite ring."""
    width = order + 1
    # Absorb the constant -2i and use s=pi^2 t. Both are invertible in C.
    c = [(-1)**j * pow(factorial(2*j), -1, prime) % prime
         for j in range(width)]
    zero = [0] * width

    def multiply_c(poly):
        return [sum(c[j] * poly[k-j] for j in range(k+1)) % prime
                for k in range(width)]

    # A vector lists the coefficients of e, f and h in that order.
    pending = deque((c + zero + zero, zero + c + zero))
    basis = {}
    while pending:
        row = pending.popleft()
        for pivot in sorted(basis):
            multiple = row[pivot]
            if multiple:
                row = [(a - multiple*b) % prime
                       for a, b in zip(row, basis[pivot])]
        pivot = next((j for j, value in enumerate(row) if value), None)
        if pivot is None:
            continue
        inverse = pow(row[pivot], -1, prime)
        row = [value * inverse % prime for value in row]
        basis[pivot] = row
        ec, fc, hc = (multiply_c(row[start:start+width])
                      for start in (0, width, 2*width))
        pending.append([(-2*x) % prime for x in hc] + zero + fc)
        pending.append(zero + [(2*x) % prime for x in hc]
                       + [(-x) % prime for x in ec])
    return len(basis)



def compare_modular_coefficients(limit):
    """Multiply theta series and compare with the Eisenstein divisor sums."""
    def multiply(left, right):
        result = [0] * (limit+1)
        for i, a in enumerate(left):
            for j, b in enumerate(right[:limit+1-i]):
                result[i+j] += a*b
        return result

    # theta_2 has a q^(1/4) factor. Its fourth power shifts by one.
    theta2_scaled = [0] * (limit+1)
    theta4 = [0] * (limit+1)
    for n in range(limit+1):
        if n*(n+1) <= limit:
            theta2_scaled[n*(n+1)] = 2
        if n*n <= limit:
            theta4[n*n] = 2*(-1)**n if n else 1
    product = multiply(theta2_scaled, theta4)
    square = multiply(product, product)
    theta_coeffs = [0] + multiply(square, square)[:limit]
    sigma3 = [0] * (limit+1)
    for d in range(1, limit+1):
        for n in range(d, limit+1, d):
            sigma3[n] += d**3
    for n in range(1, limit+1):
        coeff = sigma3[n]
        if n % 2 == 0:
            coeff -= 17 * sigma3[n//2]
        if n % 4 == 0:
            coeff += 16 * sigma3[n//4]
        if theta_coeffs[n] != 16*coeff:
            raise ArithmeticError(f"Fourier coefficient mismatch at {n}")


def main():
    terms, degree, bits = 104, 6, 65
    values, slopes = hypergeometric_series(terms, degree)
    f_log, derivative_log = map(log_coefficients, (values, slopes))
    print("H_k(1/2) common outward dyadic bounds, denominator", 2 ** bits)
    for k in range(1, degree + 1):
        from_jets = f_log[k] - derivative_log[k]
        from_beta = beta_interval(k, terms) * point(Q(4 ** k, k))
        if max(from_jets.lower, from_beta.lower) > min(from_jets.upper, from_beta.upper):
            raise ArithmeticError(f"Value mismatch at order {k}")
        joint = Interval(min(from_jets.lower, from_beta.lower),
                         max(from_jets.upper, from_beta.upper))
        low, high = restrict_dyadic(joint, bits)
        if high - low > 2:
            raise ArithmeticError(f"Inadequate comparison precision at order {k}")
        print(f"k={k}  [{low}, {high}]")
    orders = range(11)
    for prime in (101, 1009):
        ranks = [lie_dimension(n, prime) for n in orders]
        if ranks != [3*(n+1) for n in orders]:
            raise ArithmeticError(f"Unexpected Lie dimensions modulo {prime}")
        print(f"Lie dimensions modulo {prime}, N=0..10:", *ranks)

    compare_modular_coefficients(80)
    print("Modular form: 80 exact Fourier coefficients match the Eisenstein expression.")


if __name__ == "__main__":
    main()
