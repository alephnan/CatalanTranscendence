"""Reconstruct the full n=70 contact kernel and verify its endpoint certificate."""
from argparse import ArgumentParser
from fractions import Fraction
import json
from math import gcd, isqrt, lcm
from operator import mul
from pathlib import Path
from random import Random

from replay import effective_product, height, independent_enclosure

HERE = Path(__file__).resolve().parent


def inverse_mod(matrix, prime):
    size = len(matrix)
    rows = [[a % prime for a in row] + [int(i == j) for j in range(size)]
            for i, row in enumerate(matrix)]
    for col in range(size):
        pivot = next(i for i in range(col, size) if rows[i][col] % prime)
        rows[col], rows[pivot] = rows[pivot], rows[col]
        factor = pow(rows[col][col], -1, prime)
        normalized = [a*factor % prime for a in rows[col][col:]]
        rows[col][col:] = normalized
        for i, row in enumerate(rows):
            if i != col and row[col]:
                multiple = row[col]
                row[col:] = [(a-multiple*b) % prime for a,b in zip(row[col:], normalized)]
    return [row[size:] for row in rows]


def rational_denominator(residue, modulus, bound):
    previous, current = modulus, residue
    old_coeff, coeff = 0, 1
    while current > bound:
        quotient, remainder = divmod(previous, current)
        previous, current = current, remainder
        old_coeff, coeff = coeff, old_coeff-quotient*coeff
    if not coeff or abs(coeff) > bound:
        return None
    return abs(coeff)//gcd(coeff, current)


def recover(matrix, rhs, residues, modulus):
    """Candidate selection is deterministic. Exact substitution decides success."""
    bound = isqrt(modulus//2)
    common_denominator = 1
    generator = Random(42371234)
    for attempt in range(25):
        if attempt < 4:
            candidate = sum(x*generator.randrange(1, 2**31) for x in residues) % modulus
        else:
            candidate = residues[largest]
        denominator = rational_denominator(candidate, modulus, bound)
        if denominator is None:
            return None
        common_denominator = lcm(common_denominator, denominator)
        if common_denominator > bound:
            return None
        nums = [(x*common_denominator+modulus//2) % modulus-modulus//2 for x in residues]
        largest = max(range(len(nums)), key=lambda j: abs(nums[j]))
        if abs(nums[largest]) <= bound:
            if all(sum(map(mul,row,nums)) == common_denominator*y for row,y in zip(matrix,rhs)):
                return nums, common_denominator
            return None
    return None


def solve_contact(matrix, rhs):
    prime = 2**255-19
    inverse = inverse_mod(matrix, prime)
    residues = [0]*len(rhs)
    residual = rhs[:]
    modulus = 1
    for count in range(1, 883):
        reduced = [v % prime for v in residual]
        digits = [sum(map(mul,row,reduced)) % prime for row in inverse]
        new_residual = [y-sum(map(mul,row,digits)) for y,row in zip(residual,matrix)]
        assert all(v % prime == 0 for v in new_residual)
        residual = [v//prime for v in new_residual]
        residues = [x+modulus*v for x,v in zip(residues,digits)]
        modulus *= prime
        if count in (686, 784, 882):
            result = recover(matrix, rhs, residues, modulus)
            if result is not None:
                return result
    raise ArithmeticError("Failed to reconstruct and verify the n=70 solution")


def record():
    n = 70
    f = [Fraction(1, (2*j+1)**2) for j in range(3*n+1)]
    square = [sum(map(mul, f[:r+1], reversed(f[:r+1]))) for r in range(len(f))]
    matrix, rhs = [], []
    for r in range(n+1, 3*n+1):
        row = [f[r-j] for j in range(n+1)] + [square[r-j] for j in range(1,n)] + [-square[r-n]]
        scale = lcm(*(v.denominator for v in row))
        integral = [int(v*scale) for v in row]
        content = gcd(*integral)
        matrix.append([v//content for v in integral[:-1]])
        rhs.append(integral[-1]//content)
    nums, c_top = solve_contact(matrix, rhs)
    b = nums[:n+1]
    c = [0]+nums[n+1:]+[c_top]
    a = [-sum(b[j]*f[r-j]+c[j]*square[r-j] for j in range(r+1)) for r in range(n+1)]
    scale = lcm(*(v.denominator for v in a))
    blocks = [[int(v*scale) for v in row] for row in (a,b,c)]
    content = gcd(*(v for row in blocks for v in row))
    full = [[v//content for v in row] for row in blocks]
    assert gcd(*(v for row in full for v in row)) == 1
    raw = [sum((-1)**j*v for j,v in enumerate(row)) for row in full]
    d = gcd(*raw)
    sign = 1 if next(v for v in reversed(raw) if v) > 0 else -1
    primitive = [sign*v//d for v in raw]
    assert gcd(*primitive) == 1 and primitive[2] > 0
    assert d == 2**69 * 5 * 31 * 97
    assert [height.valuation(x, 97) for x in raw] == [1,2,4]
    real_bounds = independent_enclosure(1050)
    assert real_bounds == height.enclosure(1050)
    low, high = height.polynomial_interval(primitive, real_bounds)
    assert 0 < low <= high
    exponent = low.numerator.bit_length()-low.denominator.bit_length()-20
    unit = Fraction(2)**exponent
    bounds = [int(low//unit), -int(-high//unit), exponent]
    assert bounds == [1262703, 1262704, 76853]
    products = [effective_product(n, d, k) for k in (2, 4)]
    assert products == [15035, 15035]
    return dict(n=n, degree=2, specialization_gcd=d, factorization=[[2,69],[5,1],[31,1],[97,1]],
                effective_prime_products=products,
                ascending_hex=[hex(v) for v in primitive], max_height_hex=hex(max(map(abs,primitive))),
                l1_hex=hex(sum(map(abs,primitive))), l1_bits=sum(map(abs,primitive)).bit_length(),
                value_dyadic=bounds, p97_raw_valuations=[1,2,4])


if __name__ == "__main__":
    args = ArgumentParser(description=__doc__)
    args.add_argument("--emit", action="store_true", help="print the full lossless certificate")
    options = args.parse_args()
    result = record()
    if options.emit:
        print(json.dumps(result, indent=2))
    else:
        if result != json.loads((HERE/"n70.json").read_text(encoding="utf-8")):
            raise SystemExit("n=70 certificate mismatch")
        print(f"n=70: exact joint-normalized endpoint gcd {result['specialization_gcd']}; primitive l1 has {result['l1_bits']} bits")
        print("All 140 high contact equations verified exactly. Signed value in [1262703,1262704] * 2^76853.")
