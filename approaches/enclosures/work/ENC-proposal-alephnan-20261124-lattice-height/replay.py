"""Verify the saved bases in exact arithmetic. No lattice reduction is trusted."""
import argparse
import json
from fractions import Fraction
from itertools import product
from math import comb, gcd, isqrt
from pathlib import Path
import sys

from frontier import candidates
from lattice import (bareiss, bound_basis, catalan_interval, ceiling, coordinates,
                     dot, nearest, power_intervals)

HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parents[3]))
from shared.catalan import enclosure

# n counts the coordinates after the initial 1; the last family has degree 2n.
PROFILES = (
    (2,12288,4094), (4,8192,1635), (8,5120,565), (16,4096,237),
    (32,4096,119), (48,5120,98), (64,5632,79),
)
RECIPROCAL = (64,9216,134)


def load_basis(n, scale_bits, reciprocal):
    stem = "reciprocal" if reciprocal else "degree"
    file = HERE / f"{stem}-{n:02}.json"
    data = json.loads(file.read_text(encoding="utf-8"))
    if (data["degree"],data["scale_bits"]) != (n,scale_bits):
        raise ValueError("basis metadata mismatches the profile")
    rows = data["basis"]
    if any(type(x) != int for row in rows for x in row):
        raise ValueError("noninteger basis entry")
    return rows


def box(degree, scale_bits, h, reciprocal):
    precision = scale_bits+64
    low, high = catalan_interval(precision)
    powers = coordinates(low,high,precision,degree,reciprocal)
    rounded = nearest(powers,precision,scale_bits)
    basis = load_basis(degree,scale_bits,reciprocal)
    H, minimum = bound_basis(basis,rounded)
    if H < 1 << h:
        raise ArithmeticError("height certificate too weak")
    # The theorem with H=2**h includes a uniform, scale-specific value gap.
    K = 4*(degree+1)+(degree+2)**2
    if 4*minimum <= K * (1 << (2*h)):
        raise ArithmeticError("strict norm inequality failed")
    if reciprocal and not ((1 << h) * low > comb(2*degree,degree) << precision):
        raise ArithmeticError("Salem height upper bound exceeds the certificate")
    return basis, (low,high), H


def controls():
    # An exact small Gram example from the repository's research card.
    H, mu = bound_basis([[12,-36,25],[85,-47,-50],[0,-109,119]],
                        [10**6,915966,838993])
    if mu != 4466 or H != 25:
        raise ArithmeticError("small exact Gram control failed")
    # A genuine quadratic zero, with the field generator enclosed independently.
    bits = 176
    unit = 1 << bits
    r = isqrt(5*unit**2)
    low,high = (r-unit)//2, ceiling(r+1-unit,2)
    rounded = nearest(power_intervals(low,high,bits,2),bits,128)
    golden = [-1,1,1]
    if abs(dot(golden,rounded)) > 1:
        raise ArithmeticError("known quadratic root lost in rounding")
    A = load_basis(2,12288,False)
    H, _ = bound_basis(A, rounded)
    if H >= 1:
        raise ArithmeticError("spurious golden-ratio exclusion")
    for bad in ([[2,0],[0,1]], [[1,1],[2,2]]):
        try:
            bound_basis(bad,[16,13])
        except ValueError:
            continue
        raise ArithmeticError("invalid basis accepted")
    try:
        nearest([(15,17)],5,0)
    except ArithmeticError:
        pass
    else:
        raise ArithmeticError("ambiguous rounding accepted")
    rational = enclosure(100)
    lo,hi = catalan_interval(100)
    if not Fraction(lo,2**100) <= rational[0] < rational[1] <= Fraction(hi,2**100):
        raise ArithmeticError("fast interval misses exact ENC-0001 endpoints")
    if bareiss([[0,1,2],[0,3,4],[1,0,0]]) != -2:
        raise ArithmeticError("determinant pivot sign failed")
    powers = power_intervals(lo,hi,100,2)
    count = 0
    for a,b,c in product(range(-10,11),range(-10,11),range(1,11)):
        if gcd(a,b,c) == 1:
            row = [a,b,c]
            left = sum(j*(l if j >= 0 else u) for j,(l,u) in zip(row,powers))
            right = sum(j*(u if j >= 0 else l) for j,(l,u) in zip(row,powers))
            if left <= 0 <= right:
                raise ArithmeticError("inconclusive direct height-ten evaluation")
            count += 1
    if count != 3617:
        raise ArithmeticError("height-ten overlap count failed")
    print("controls: exact Gram, quadratic root, ambiguous rounding, two invalid bases, ENC-0001, pivot sign")
    print("direct interval overlap: all 3617 primitive height-ten quadratics exclude zero")


def display_witness(basis,bounds,scale_bits,reciprocal):
    """Display one primitive search row and a directed rational evaluation."""
    row = basis[0][:]
    high_degree = max(i for i,x in enumerate(row) if x)
    if row[high_degree] < 0:
        row = [-a for a in row]
    if gcd(*row) != 1:
        raise ArithmeticError("first row not primitive")
    if reciprocal:
        # Clear Laurent powers without adding any zero roots.
        coefficients = [0]*(2*high_degree+1)
        for j in range(high_degree+1):
            coefficients[high_degree+j] = coefficients[high_degree-j] = row[j]
    else:
        coefficients = row[:high_degree+1]
    n = scale_bits + 64
    powers = power_intervals(*bounds,n,len(coefficients)-1)
    lo = sum(a*(l if a>=0 else u) for a,(l,u) in zip(coefficients,powers))
    hi = sum(a*(u if a>=0 else l) for a,(l,u) in zip(coefficients,powers))
    print(json.dumps({"coefficients_ascending":coefficients,"degree":len(coefficients)-1,
                      "height":max(map(abs,coefficients)),"l1":sum(map(abs,coefficients)),
                      "lower_numerator":lo,"upper_numerator":hi,"denominator_exponent_2":n,
                      "zero_in_interval":lo<=0<=hi}))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--witness",action="store_true",help="also print a signed primitive row per basis")
    args = parser.parse_args()
    controls()
    for reciprocal, (degree,s,h) in [(False,p) for p in PROFILES] + [(True,RECIPROCAL)]:
        basis,bounds,H = box(degree,s,h,reciprocal)
        name = "reciprocal" if reciprocal else "ordinary"
        print(f"{name} degree<={2*degree if reciprocal else degree} "
              f"S=2^{s} H=2^{h} maximum-certified-H-bits={H.bit_length()-1}")
        if args.witness:
            display_witness(basis,bounds,s,reciprocal)
    actual = [item for n in (128,256,512) for item in candidates(n)]
    saved = [json.loads(line) for line in (HERE/"frontier.jsonl").read_text().splitlines()]
    if actual != saved:
        raise ArithmeticError("height-one witnesses differ from certificate")
    print("six exact degree-128, 256, 512 witnesses matched; signed inequalities verified")
    print("All eight exact lattice lower bounds pass.")


if __name__ == "__main__":
    main()
