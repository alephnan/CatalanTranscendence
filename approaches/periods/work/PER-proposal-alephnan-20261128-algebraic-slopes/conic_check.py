"""Optional full symbolic regeneration over Q(r), using SymPy."""

import argparse
import json
from math import factorial
from pathlib import Path

from sympy import QQ
from sympy.polys.fields import field


def derivative_ratios(r, order):
    """F^(j)(x)/F'(x), using x=r^2 and the logarithmic derivative of F'."""
    one = r.field.one
    v = 1 - 2 * r**2 / (1 - r)
    length = (2 - r) / (2 * r**2 * (1 - r))
    ratio = (length.diff(r) / length - v.diff(r) / (2 * v)) / (2 * r)
    values = [None, one]
    for j in range(1, order):
        values.append(values[j].diff(r) / (2*r) + ratio * values[j])
    return values


def inverse_jets(r, last):
    """Return d_0,...,d_last for H_m=m*x+sum d_i/m^i."""
    ring = r.field
    one, zero = ring.one, ring.zero
    x = r**2
    q, b = x * (1 - x), 1 - 2*x
    derivatives = derivative_ratios(r, 2*(last+1))
    jets = []
    for index in range(last+1):
        order = index + 1
        # Coefficients of u=d(z)+1/2-x, temporarily setting the unknown d_index=0.
        u = jets + [zero] * (order + 1 - len(jets))
        u[0] += one / 2 - x
        moments = [[one] + [zero] * order]
        residual = zero
        for j in range(2 * order):
            current = [zero] * (order + 1)
            previous = moments[j]
            for i in range(1, order+1):
                # (1+(j+1)z)mu_(j+1)=z[(u+jb)mu_j+jq mu_(j-1)].
                weighted = sum((u[k] * previous[i-1-k] for k in range(i)), zero)
                value = weighted + j*b*previous[i-1] - (j+1)*current[i-1]
                if j:
                    value += j*q*moments[j-1][i-1]
                current[i] = value
            moments.append(current)
            residual += derivatives[j+1] * current[order] / factorial(j+1)
        jets.append(-residual)
    return jets


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="write the exact rational-function certificate")
    args = parser.parse_args()
    _, r = field("r", QQ)
    d0, d1, d2, d3, d4 = inverse_jets(r, 4)
    invariant = d1**2*d4 + 2*d2**3 - 3*d1*d2*d3
    scale = 108716359680
    denominator = scale*r**11*(r-1)**4*(r+1)**4*(r-2)**12*(2*r-1)**15
    numerator = -denominator * invariant
    if numerator.denom != 1:
        raise ArithmeticError("denominator does not clear the invariant")
    coeffs = [int(numerator.numer.get((i,), 0)) for i in range(numerator.numer.degree()+1)]
    if sum((coefficient*r**i for i,coefficient in enumerate(coeffs)), r.field.zero) != numerator:
        raise ArithmeticError("numerator has a nonintegral coefficient")
    record = {"degree": len(coeffs)-1, "coefficients_ascending_positive_leading": coeffs,
              "height": max(map(abs,coeffs)), "l1": sum(map(abs,coeffs)),
              "denominator_constant": scale, "sign_of_numerator_in_invariant": -1,
              "field_prime": 11}
    path = Path(__file__).with_name("certificate.json")
    if args.write:
        path.write_text(json.dumps(record,indent=2)+"\n",encoding="utf-8")
    elif json.loads(path.read_text(encoding="utf-8")) != record:
        raise ArithmeticError("saved invariant differs")
    degrees = [(d.numer.degree(),d.denom.degree()) for d in (d0,d1,d2,d3,d4)]
    print("Inverse-jet numerator and denominator degrees:", degrees)
    print("Degree-51 conic invariant generated symbolically; denominator and integral coefficients matched.")


if __name__ == "__main__":
    main()
