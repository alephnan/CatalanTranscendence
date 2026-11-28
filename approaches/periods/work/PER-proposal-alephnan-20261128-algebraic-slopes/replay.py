"""Certify the conic obstruction using exact samples and finite-field arithmetic."""

import json
from fractions import Fraction as F
from math import comb, factorial, gcd
from pathlib import Path


POINTS = 397
HERE = Path(__file__).resolve().parent


def require(condition, detail):
    if not condition:
        raise ArithmeticError(detail)


def product(left, right, size):
    """Truncated product of power series about a fixed center."""
    return [sum(left[k]*right[j-k] for k in range(j+1)) for j in range(size)]


def derivative_values(r, count):
    """Compute F^(j)(x)/F'(x) at x=r² using Taylor series around this r."""
    def reciprocal(pole):
        inverse = 1 / (r-pole)
        return [inverse*(-inverse)**j for j in range(count)]

    inv_r = reciprocal(0)
    terms = ((F(1), F(2)), (F(-2), F(0)), (F(-1,2), F(1)),
             (F(-1,2), F(-1)), (F(-1,2), F(1,2)))
    log_derivative = [F(0)]*count
    for weight,pole in terms:
        series = reciprocal(pole)
        for j in range(count):
            log_derivative[j] += weight*series[j]
    dx_factor = [v/2 for v in inv_r]
    ratio = product(dx_factor, log_derivative, count)
    current = [F(1)] + [F(0)]*(count-1)
    samples = [None, F(1)]
    for j in range(1, count):
        size = len(current)-1
        derivative = [k*current[k] for k in range(1, size+1)]
        left = product(dx_factor, derivative, size)
        right = product(ratio, current, size)
        current = [u+v for u,v in zip(left,right)]
        samples.append(current[0])
    return samples


def inverse_jets(r):
    """Use raw rising-factorial beta moments, independently of the centered recurrence."""
    x = r*r
    ratios = derivative_values(r, 10)
    result = []
    for order in range(1, 6):
        deltas = result + [F(0)]*(order-len(result))
        current = [F(1)] + [F(0)]*order
        raw = [current[order]]
        for i in range(2*order):
            factor = [x] + deltas[:]
            factor[1] += F(1,2) + i
            scaled = product(current, factor, order+1)
            # Divide E(T^i) times the numerator factor by 1+(i+1)/m.
            current = [scaled[0]]
            for j in range(1, order+1):
                current.append(scaled[j]-(i+1)*current[-1])
            raw.append(current[order])
        residual = F(0)
        for j in range(1, 2*order+1):
            centered = sum(comb(j,i)*(-x)**(j-i)*raw[i] for i in range(j+1))
            residual += ratios[j]*centered/factorial(j)
        result.append(-residual)
    return result


def horner(coefficients, x):
    value = 0
    for coefficient in reversed(coefficients):
        value = value*x+coefficient
    return value


def trim(poly):
    while poly and not poly[-1]:
        poly.pop()
    return poly


def remainder(dividend, divisor, p):
    result = trim([x%p for x in dividend])
    inverse = pow(divisor[-1],-1,p)
    while len(result) >= len(divisor):
        scale = result[-1]*inverse % p
        offset = len(result)-len(divisor)
        for j,coefficient in enumerate(divisor):
            result[j+offset] = (result[j+offset]-scale*coefficient)%p
        trim(result)
    return result


def product_mod(f, g, poly, p):
    result = [0]*(len(f)+len(g)-1)
    for i,a in enumerate(f):
        for j,b in enumerate(g):
            result[i+j] += a*b
    return remainder(result,poly,p)


def frobenius(f, poly, p):
    result = [1]
    exponent = p
    while exponent:
        if exponent % 2:
            result = product_mod(result,f,poly,p)
        f = product_mod(f,f,poly,p)
        exponent //= 2
    return result


def gcd_degree(left, right, p):
    while right:
        left,right = right,remainder(left,right,p)
    return len(left)-1


def conic_controls():
    count = 0
    for slope_difference in (F(1,3),F(-5,2)):
        for intercept_difference in (F(-2),F(0),F(3,2)):
            for level in (F(-1),F(4)):
                d1 = level/slope_difference
                d2 = -intercept_difference*d1/slope_difference
                d3 = -(intercept_difference*d2+d1*d1)/slope_difference
                d4 = -(intercept_difference*d3+2*d1*d2)/slope_difference
                require(d1*d1*d4+2*d2**3-3*d1*d2*d3 == 0, "conic convention")
                count += 1
    return count


def main():
    data = json.loads((HERE/"certificate.json").read_text(encoding="utf-8"))
    coeff = data["coefficients_ascending_positive_leading"]
    require(len(coeff)-1 == data["degree"] == 51 and gcd(*coeff) == 1 and coeff[-1]>0,
            "degree and primitive normalization")
    require(data["height"] == max(map(abs,coeff)) and data["l1"] == sum(map(abs,coeff)),
            "coefficient sizes")
    require(data["denominator_constant"] == 108716359680 and
            data["sign_of_numerator_in_invariant"] == -1, "invariant normalization")
    for j in range(1, POINTS+1):
        r = F(j, 2*(j+1))
        d0,d1,d2,d3,d4 = inverse_jets(r)
        old_d0 = r*(3*r**3-4*r*r+r-1)/(4*(r-2)*(2*r-1))
        require(d0 == old_d0 and d1 < 0, ("first corrections",r))
        actual = d1*d1*d4+2*d2**3-3*d1*d2*d3
        denominator = data["denominator_constant"]*r**11*(r-1)**4*(r+1)**4*(r-2)**12*(2*r-1)**15
        require(denominator*actual == -horner(coeff,r), ("invariant identity",r))
    p = data["field_prime"]
    require(p == 11 and coeff[-1]%p != 0, "finite-field degree")
    poly = [v%p for v in coeff]
    x = [0,1]
    frob = x[:]
    degrees = []
    for _ in range(4):
        frob = frobenius(frob,poly,p)
        difference = frob[:] + [0]*max(0,2-len(frob))
        difference[1] = (difference[1]-1)%p
        degrees.append(gcd_degree(poly,trim(difference),p))
    require(degrees == [0,0,0,0], "proper factors of degrees one through four")
    print(f"{POINTS} exact rational evaluations matched the invariant (degree bound after clearing: 396).")
    print(f"Finite-field gcd degrees over F_{p}: {degrees}")
    print(f"{conic_controls()} conics matched the sign and coefficient convention.")


if __name__ == "__main__":
    main()
