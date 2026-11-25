"""Verify a supplied positive affine vector and its actual primitive real/dyadic form."""

import argparse
import json
from fractions import Fraction
from pathlib import Path

from replay import ceil_div, floor_log2, odd_lcm, profile, real_box, signed_valuation


def evaluate(m, coefficients):
    u = numerator = 0
    bs = range(ceil_div(m, 3), m//2+1)
    assert len(coefficients) == len(bs)
    for b, z in zip(bs, coefficients):
        _, _, _, U, P = profile(m-b, b)
        numerator += z*P.numerator
        u += z*U
    H = odd_lcm(m)**2
    p, rem = divmod(numerator, H)
    assert rem == 0 and p % 2 and u % 2
    value = Fraction(p, 2*u)
    q, p0 = value.denominator, value.numerator
    low, high = real_box(8*m+100)
    lower, upper = low*q-p0, high*q-p0
    assert lower*upper > 0
    minimum, maximum = sorted((abs(lower), abs(upper)))
    exponent = floor_log2(minimum)
    assert floor_log2(maximum) == exponent
    return {"profiles":len(bs), "coefficient_maximum":max(map(abs,coefficients)),
            "ceiling_log2_coefficient_maximum":(max(map(abs,coefficients))-1).bit_length(),
            "signed_denominator_before_reduction":2*u, "signed_numerator_before_reduction":p,
            "primitive_ascending":[-p0,q], "degree":1, "height":max(q,abs(p0)),
            "coefficient_length":q+abs(p0), "linear_sign":1 if lower>0 else -1,
            "absolute_linear_dyadic_interval_exponents":[exponent,exponent+1],
            "dyadic_error_valuation":signed_valuation(2*value, 5*m+100)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--vector", type=Path, default=Path(__file__).with_name("positive-lift.json"))
    data = json.loads(parser.parse_args().vector.read_text())
    for row in data:
        actual = evaluate(row["m"], row["coefficients_in_increasing_b"])
        assert actual == row["evaluation"]
        print(f"m={row['m']}, {actual['profiles']} integer coefficients, "
              f"affine box attained by 2^{actual['ceiling_log2_coefficient_maximum']}, "
              f"primitive height bits={actual['height'].bit_length()}.")
