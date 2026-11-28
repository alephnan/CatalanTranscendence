"""Replay diagonal-factor dimensions, exact local products and actual WZ denominators."""

import argparse
import json
from fractions import Fraction
from functools import cache
from math import comb, gcd, prod
from pathlib import Path

HERE = Path(__file__).resolve().parent
CUTOFF = 4_844_179


def valuation(value):
    value = Fraction(value)
    if not value:
        raise ValueError("zero has infinite valuation")
    def integer_part(number):
        return (number & -number).bit_length() - 1
    return integer_part(value.numerator) - integer_part(value.denominator)


@cache
def endpoint_with_step(n, k):
    """Take the bottom horizontal segment, then ascend at the fixed column."""
    total = sum((Fraction((-1)**j, (2*j+1)**2) for j in range(k)), Fraction())
    term = Fraction((-1)**k, (2*k+1)**2)
    for row in range(n):
        last = 2*k + 4*row + 3
        numerator = 40*row**2 + 56*row + 19 + 24*row*k + 16*k + 4*k**2
        total += term * Fraction(numerator, 2*last**2)
        term *= -Fraction(16*(row+1)**2*(2*row+2)*(2*row+1), last**2*(last+2)**2)
    return total, term


def endpoint(n, k):
    return endpoint_with_step(n, k)[0]


def degree_rows(u, v):
    for degree in range(u + v + 1):
        low, high = max(0, degree-v), min(degree, u)
        for power in range(high-low+1):
            yield degree, low, power


def local_form(degree, low, power):
    """Expand X^low Y^(degree-low-power) (X-Y)^power."""
    return {(low+j, degree-low-j): (-1)**(power-j)*comb(power,j)
            for j in range(power+1)}


def real_form(i, j, target):
    return {(a,b): comb(i,a)*comb(j,b)*(-target)**(i+j-a-b)
            for a in range(i+1) for b in range(j+1)}


def diagonal_sum(u, v):
    return sum((u-j+1)*(v-j+1) for j in range(1,min(u,v)+1))


def degree_checks():
    rows_checked = 0
    spaces = 0
    for u in range(1,17):
        for v in range(1,17):
            rows = list(degree_rows(u,v))
            dimension = (u+1)*(v+1)
            assert len(rows) == dimension
            pivots = set()
            for h, low, power in rows:
                form = local_form(h,low,power)
                pivot = max(form)
                assert pivot == (low+power,h-low-power) and form[pivot] == 1
                assert all(0 <= a <= u and 0 <= b <= v for a,b in form)
                pivots.add(pivot)
            assert len(pivots) == dimension
            for j in range(1,min(u,v)+1):
                assert sum(power >= j for _,_,power in rows) == (u-j+1)*(v-j+1)
            M = diagonal_sum(u,v)
            short, long_ = sorted((u,v))
            assert 6*M == short*(short+1)*(3*long_-short+1)
            assert sum(j for _,_,j in rows) == M
            assert sum(u+v-h for h,_,_ in rows)*2 == dimension*(u+v)
            rows_checked += dimension
            spaces += 1
    return {"spaces":spaces, "basis_rows":rows_checked}


def exact_products():
    cases = ((1,0,2,3),(2,1,8,5),(3,2,15,10),(5,3,25,17),(6,2,6,9))
    tests = 0
    for n,k,m,ell in cases:
        x,y = endpoint(n,k),endpoint(m,ell)
        q,s = x.denominator,y.denominator
        w = valuation(x-y)
        if n != m:
            assert w == 8*n-3*n.bit_count()-1
        for u,v in ((1,1),(1,3),(2,2),(4,1),(4,4),(5,3)):
            dimension=(u+1)*(v+1)
            weight = q**u * s**v
            materialized = {(i,j): weight*x**i*y**j
                           for i in range(u+1) for j in range(v+1)}
            assert all(value.denominator == 1 for value in materialized.values())
            coordinates = {key:value.numerator for key,value in materialized.items()}
            assert gcd(*coordinates.values()) == 1
            def evaluate(form):
                return sum(coefficient*coordinates[key] for key,coefficient in form.items())
            actual = sum(valuation(evaluate(local_form(*row))) for row in degree_rows(u,v))
            predicted = dimension*(u+v)//2 + diagonal_sum(u,v)*(1+w)
            assert actual == predicted
            for target in (Fraction(4,5),Fraction(13,14)):
                arch = prod(abs(evaluate(real_form(i,j,target))) for i,j in coordinates)
                model = (q*q*abs(x-target))**(u*dimension//2)
                model *= (s*s*abs(y-target))**(v*dimension//2)
                assert arch == model
                tests += 1
    return tests


def residue_controls():
    primes = (29,31,37,41,43,47,53,59)
    cases = 0
    directions = set()
    for coarse in range(1,8):
        x,y = endpoint(coarse,0), endpoint(coarse,coarse)
        assert x != y
        directions.add(x/y)
        for p in primes:
            n = coarse*p+1
            for k,expected in ((0,x),(n,y)):
                a,rem = divmod(n,p)
                b,other = divmod(k+(p-1)//2,p)
                if p <= 2*abs(2*b-1)+8*(a+2):
                    continue
                assert rem*2 < p and other + (2*n % p) < p
                value = p**2 * endpoint(n,k)
                chi = (-1)**((p-1)//2)
                difference = value - chi*expected
                assert difference.denominator % p and not difference.numerator % p
                cases += 1
    assert len(directions) == 7 and cases > 0
    return {"residue_comparisons":cases,"distinct_coarse_directions":len(directions)}


def fixed_ray():
    numerator, denominator = 19**342, 5**90 * 7**252 * 2**70
    assert CUTOFF**21*denominator < numerator < (CUTOFF+1)**21*denominator
    rows = []
    for n in [*range(1,25),32,48,64,80,96,128,192]:
        q = endpoint(n,5*n//7).denominator
        s = endpoint(5*n,25*n//7).denominator
        upper = CUTOFF**n
        rows.append({"n":n,"q1_bits":q.bit_length(),"q2_bits":s.bit_length(),
                     "product_bits":(q*s).bit_length(),"cutoff_bits":upper.bit_length(),
                     "meets_cutoff":q*s <= upper})
    # On multiples of seven the seventh power of exp(A) is rational.
    exponential = Fraction(19**38, 5**10 * 7**28 * 2**14)
    prefactor = []
    for n in (7, 14, 28, 56, 112, 196):
        _, term = endpoint_with_step(n, 5*n//7)
        scale = n * term**2 * exponential**(2*n//7)
        assert Fraction(1,4) < scale < 2
        prefactor.append([n, (scale.numerator*10**6)//scale.denominator])
    metric = []
    for j in range(1,10):
        u,v = 5*j,3*j
        gain = Fraction(2*diagonal_sum(u,v),(u+1)*(v+1)*(u+5*v))
        assert gain == Fraction(12*j+1,20*(5*j+1)) and gain < Fraction(3,25)
        metric.append(str(gain))
    assert Fraction(2*diagonal_sum(4,4),4*25)==Fraction(3,5)
    return {"integer_cutoff":CUTOFF,"rows":rows,"hits":sum(r["meets_cutoff"] for r in rows),
            "asymmetric_gain_over_B":metric, "squared_horizontal_prefactor_floor_millionths":prefactor}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write",action="store_true",help="replace the saved certificate")
    args=parser.parse_args()
    data={"diagonal":degree_checks(),"two_place_products":exact_products(),
          "coarse_cells":residue_controls(),"fixed_ray":fixed_ray()}
    path=HERE/"certificate.json"
    if args.write:
        path.write_text(json.dumps(data,indent=2)+"\n",encoding="utf-8")
    elif json.loads(path.read_text(encoding="utf-8")) != data:
        raise SystemExit("saved certificate differs")
    print("Rectangular spaces and rows:", data["diagonal"])
    print("Exact products:",data["two_place_products"],"Coarse cells:",data["coarse_cells"])
    print("Cutoff hits:",data["fixed_ray"]["hits"],"of",len(data["fixed_ray"]["rows"]))
    print("Final denominator row:",data["fixed_ray"]["rows"][-1])


if __name__ == "__main__":
    main()
