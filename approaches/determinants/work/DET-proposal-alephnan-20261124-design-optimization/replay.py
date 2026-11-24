"""Exact checks for the shifted even mixed-moment pencil. Run from any directory."""
import argparse
from fractions import Fraction as F
from functools import cache
import json
from math import comb, gcd, isqrt, lcm
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(HERE.parent / "DET-proposal-alephnan-20261122-prime-factors"))
from base_matrices import determinant_mod, rational_determinant, rational_moments
from shared.catalan import enclosure, polynomial_interval


@cache
def arcsine(k):
    return F(comb(2*k, k), 4**k) if k >= 0 else F(0)


def rational_det(matrix):
    denom = lcm(*(x.denominator for row in matrix for x in row))
    return rational_determinant([[int(denom*x) for x in row] for row in matrix], denom)


def interpolate(values):
    """Convert equally spaced values to ascending monomial coefficients."""
    degree = len(values)-1
    coefficients = [F(0)]*(degree+1)
    binomial = [F(1)]
    for i in range(degree+1):
        for j, term in enumerate(binomial):
            coefficients[j] += values[0]*term
        values = [b-a for a,b in zip(values, values[1:])]
        binomial = [(a-i*b)/(i+1) for a,b in zip([F(0), *binomial], [*binomial, F(0)])]
    return coefficients


def primitivize(coefficients):
    denom = lcm(*(x.denominator for x in coefficients))
    integral = [int(x*denom) for x in coefficients]
    content = gcd(*integral)
    return [x//content for x in integral]


def prime_list(stop):
    return [p for p in range(3, stop, 2) if all(p % q for q in range(3, isqrt(p)+1, 2))]


def reduce_at(x, p):
    return x.numerator * pow(x.denominator, -1, p) % p


def blocks(first, n, shift):
    return (
        [[first[2*(n-1+i+shift)][2*(n-1-k+shift)] for k in range(n)] for i in range(n)],
        [[4*arcsine(i+k) for k in range(n)] for i in range(n)],
    )


def combine(a, b, z):
    return [[u+z*v for u,v in zip(row_a, row_b)] for row_a,row_b in zip(a, b)]


def modular_check(first):
    counts = {"disjoint": 0, "overlapping": 0, "all_active": 0, "second_odd_multiple": 0}
    excluded = []
    for n in range(4, 15):
        for shift in sorted({0, n//3, n, 2*n, 3*n}):
            raw, slope = blocks(first, n, shift)
            for p in prime_list(2*(n+shift)+8):
                if p <= max(n, 11) or p*p <= 2*(2*n+shift):
                    continue
                t = p//2
                v = max(0, 2*n-1-p)
                scaled = [[reduce_at(p*p*x, p) for x in row] for row in raw]
                c = [[reduce_at(x, p) for x in row] for row in slope]
                s = 0
                exceptional = []
                max_crossings = 0
                for k in range(n):
                    b = n-1-k
                    crossings = sum(1 for z in range(p, 2*(b+shift), 2*p))
                    max_crossings = max(max_crossings, crossings)
                    sj = sum((1 / ((2*j+1)**2*arcsine(j)) for j in range(crossings)), F(0))
                    if crossings and not reduce_at(sj, p):
                        exceptional.append(crossings)
                    s += bool(crossings)
                    for i in range(n):
                        d = i+k
                        if not crossings:
                            expected = (-1)**t*arcsine(d-p)
                        elif d < p:
                            expected = -2*(-1)**t*arcsine(d)*sj
                        else:
                            continue  # (5) is intentionally restricted to d < p.
                        assert scaled[i][k] == reduce_at(expected, p)
                if exceptional:
                    excluded.append([n, shift, p, sorted(set(exceptional))])
                    continue
                # det(p² A + Y*4C) and its multiplicity at zero, independently of block ranks.
                values = [F(determinant_mod(combine(scaled, c, y), p)) for y in range(n+1)]
                coeff = [reduce_at(y, p) for y in interpolate(values)]
                assert coeff[-1] != 0
                nonzero_eigenvalues = n-next(i for i,z in enumerate(coeff) if z)
                if s <= n-v:
                    assert nonzero_eigenvalues == s+v
                    counts["disjoint"] += 1
                else:
                    assert nonzero_eigenvalues >= n-v
                    counts["overlapping"] += 1
                counts["all_active"] += (p > 2*n and s == n)
                counts["second_odd_multiple"] += (max_crossings >= 2)
    assert min(counts.values()) > 0
    return {**counts, "finite_exceptions_n_shift_p_J": excluded}


def check_rates():
    a, b = F(1), F(1,2)
    def moment(k, tilt):
        return arcsine(k) * (1+tilt*F(k,k+1))
    total = sum(moment(k,a)*moment(k,b)/k for k in range(1,65))
    assert total > F(92541, 100000)
    # log 2 = 2 atanh(1/3); bound all omitted denominators by the first.
    log2_upper = 2*sum(F(1, (2*j+1)*3**(2*j+1)) for j in range(8))
    log2_upper += 2*F(1, 17*3**17)*F(9,8)
    assert log2_upper < F(69315, 100000)
    assert total+F(3,8)-4*log2_upper > -F(1473,1000)
    assert F(3,2)-4*log2_upper > -F(1273,1000)
    minimum = F(14,9)-F(1473,1000)-(F(1273,1000)-F(8,9))**2/(4*F(32,9))
    assert minimum > F(7,100)
    return {"cross_term_64": str(total), "quadratic_minimum_lower_bound": str(minimum)}


def examples(first):
    lo,hi = enclosure(600)
    scale = 2**560
    certified_interval = (F(int(lo*scale),scale), F(-((-hi*scale)//1),scale))
    records = []
    for n,shift in [(1,0),(2,0),(3,1),(4,4),(5,10),(6,0),(7,21)]:
        raw,slope = blocks(first,n,shift)
        leading = F(4**n, 2**((n-1)*(2*n-1)))
        assert rational_det(slope) == leading
        q = interpolate([rational_det(combine(raw,slope,x))/leading for x in range(n+1)])
        assert q[-1] == 1
        for x in (F(-2),F(1,3),F(7,2)):
            assert sum(c*x**j for j,c in enumerate(q)) == rational_det(combine(raw,slope,x))/leading
        p = primitivize(q)
        assert p[-1]>0 and gcd(*p)==1
        low,high = polynomial_interval(p,certified_interval)
        if n*(n-1)//2 % 2:
            assert high < 0
        else:
            assert low > 0
        # Outward dyadic endpoints with a shared exponent.
        magnitude=max(abs(low),abs(high))
        exp = magnitude.numerator.bit_length()-magnitude.denominator.bit_length()-90
        unit = F(2)**exp
        lower=low//unit
        upper=-((-high)//unit)
        assert lower*upper>0
        records.append({"n":n,"shift":shift,"degree":n,"coefficients":p,"height":max(map(abs,p)),
                        "l1":sum(map(abs,p)),"interval":[lower,upper,exp]})
    return records


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--emit",action="store_true",help="print regenerated JSON")
    args=parser.parse_args()
    first,_ = rational_moments(2*(2*14+3*14)+1)
    data={"rates":check_rates(),"prime_cases":modular_check(first),"examples":examples(first)}
    if args.emit:
        print(json.dumps(data,indent=2))
    else:
        assert data==json.loads((HERE/"certificate.json").read_text(encoding="utf-8"))
        print("PASS: 64 rational Fourier moments, square minimum, prime blocks and 7 primitive pencils")
        print(data["prime_cases"])


if __name__ == "__main__":
    main()
