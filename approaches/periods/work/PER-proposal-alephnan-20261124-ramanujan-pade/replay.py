"""Exact Padé construction from Taylor coefficients, with local evaluations."""
import argparse
import json
import math
import sys
from fractions import Fraction as Q
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[3]))
from shared.catalan import enclosure


def moments(maximum, pullback):
    raw = [Q(4**i, 2*(2*i+1)**2*math.comb(2*i,i)) for i in range(maximum+1)]
    if not pullback:
        return raw
    result = []
    odd_sum = Q(0)
    for j in range(maximum+1):
        odd_sum += Q(1,2*j+1)
        value = sum(raw[t]*math.comb(t,j-t)*2**(2*t-j)*(-1)**(j-t)
                    for t in range((j+1)//2, j+1))
        assert value == raw[j]*(2*j+1)*odd_sum/2**j
        result.append(value)
    return result


def linear_solve(matrix, column):
    """Forward elimination and back substitution over Q on full-rank input."""
    rows = [r[:]+[value] for r,value in zip(matrix,column)]
    size = len(rows)
    for k in range(size):
        pivot = next(i for i in range(k,size) if rows[i][k])
        rows[k],rows[pivot] = rows[pivot],rows[k]
        for i in range(k+1,size):
            factor = rows[i][k]/rows[k][k]
            for j in range(k+1,size+1):
                rows[i][j] -= factor*rows[k][j]
    solution = [Q(0)]*size
    for i in reversed(range(size)):
        value = rows[i][-1]-sum(rows[i][j]*solution[j] for j in range(i+1,size))
        solution[i] = value/rows[i][i]
    return solution


def pade(values,n):
    """Solve the Taylor-contact equations; verify all matched coefficients."""
    mat = [[values[k-j] for j in range(1,n+1)] for k in range(n,2*n)]
    den = [Q(1)]+linear_solve(mat,[-values[k] for k in range(n,2*n)])
    residual = [sum(den[j]*values[k-j] for j in range(min(k,n)+1)) for k in range(2*n+1)]
    assert all(x == 0 for x in residual[n:2*n]) and residual[2*n] > 0
    assert sum(den) != 0
    return sum(residual[:n])/sum(den)


def v2int(x):
    if not x:
        raise ValueError("zero has no finite valuation")
    return (x & -x).bit_length()-1


def to_mod(x,modulus):
    return x.numerator*pow(x.denominator,-1,modulus)%modulus


def calculate():
    max_n = 18
    precision = 120
    modulus = 1 << precision
    twice_eta = sum(to_mod(Q(4**j,(2*j+1)**2*math.comb(2*j,j)),modulus)
                    for j in range(precision)) % modulus
    # v2 of all omitted doubled terms grows strictly, starting above precision.
    assert 2*precision-precision.bit_count() > precision
    lo,hi = enclosure(220)
    scale = 1 << 160
    rows = []
    for pullback in (False,True):
        values = moments(2*max_n,pullback)
        for n in range(1,max_n+1):
            fraction = pade(values,n)
            u,v = fraction.as_integer_ratio()
            diff = (to_mod(2*fraction,modulus)-twice_eta)%modulus
            val = v2int(diff)-1
            expected = ((2*n+v2int(n+1)) if pullback else 4*n)-2*n.bit_count()-1
            assert val == expected
            # The endpoints are stored for G-R_n; multiplying them by v gives
            # the interval for the displayed primitive polynomial v G - u.
            left = math.floor((lo-fraction)*scale)
            right = math.ceil((hi-fraction)*scale)
            assert 0 < left < right
            assert math.gcd(u,v)==1 and 0<u<v
            rows.append({
                "family":"pullback" if pullback else "original", "n":n,
                "coefficients":[str(-u),str(v)], "height":str(v), "length":str(u+v),
                "height_bits":v.bit_length(), "dyadic_error_valuation":val,
                "real_error_numerators":[str(left),str(right)],
            })
    return {
        "scale":str(scale), "real_enclosure_terms":220, "dyadic_precision_after_doubling":precision,
        "format":"degree-one primitive integer polynomial vX-u, ascending coefficients, positive leading. G-R in [left,right]/scale, vG-u in v*[left,right]/scale.",
        "rows":rows,
    }


if __name__ == "__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--emit",action="store_true",help="emit full computed certificate")
    args=parser.parse_args()
    result=calculate()
    if args.emit:
        print(json.dumps(result,indent=2))
    else:
        with (HERE/"certificate.json").open(encoding="utf-8") as source:
            assert result == json.load(source)
        for row in result["rows"]:
            if row["n"] in (1,4,8,12,18):
                print("{family} n={n} H bits={height_bits} dyadic error valuation={dyadic_error_valuation}".format(**row))
        print("PASS: 36 rational approximants, all Taylor contacts and certified error checks.")
