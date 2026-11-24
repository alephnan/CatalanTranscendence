"""Find integer basis changes with a staged floating-point LLL heuristic.

The proof lives in the separate exact verifier. Every candidate is checked
before writing. The floating-point path affects the particular basis found.
"""
import argparse
import json
import math
from pathlib import Path

from lattice import bound_basis, catalan_interval, coordinates, dot, nearest


def reduce_rows(rows):
    n = len(rows)
    shift = max(abs(x).bit_length() for row in rows for x in row)
    # Independent common scaling for this call keeps the Gram arithmetic finite.
    denom = 1 << shift
    star, norm, mu = [], [], [[0.0]*n for _ in range(n)]
    for i,row in enumerate(rows):
        residual = [x/denom for x in row]
        for j, prev in enumerate(star):
            weight = math.fsum(x*y for x,y in zip(residual,prev)) / norm[j]
            mu[i][j] = weight
            residual = [x-weight*y for x,y in zip(residual,prev)]
        size = math.fsum(x*x for x in residual)
        if not size:
            raise ArithmeticError("singular floating-point orthogonalization")
        star.append(residual)
        norm.append(size)
    k = 1
    while k < n:
        for j in reversed(range(k)):
            q = round(mu[k][j])
            if q:
                rows[k] = [x-q*y for x,y in zip(rows[k],rows[j])]
                mu[k][j] -= q
                for i in range(j):
                    mu[k][i] -= q*mu[j][i]
        t = mu[k][k-1]
        trial = norm[k] + t*t*norm[k-1]
        if trial >= .90*norm[k-1]:
            k += 1
            continue
        rows[k], rows[k-1] = rows[k-1], rows[k]
        f = norm[k-1] / trial
        norm[k], norm[k-1] = f*norm[k], trial
        mu[k][k-1] = t*f
        for j in range(k-1):
            mu[k][j], mu[k-1][j] = mu[k-1][j], mu[k][j]
        for i in range(k+1,n):
            old = mu[i][k]
            mu[i][k] = mu[i][k-1]-t*old
            mu[i][k-1] = old+mu[k][k-1]*mu[i][k]
        k = max(1,k-1)


def find_basis(degree, target, reciprocal=False, step=20):
    bits = target+64
    powers = coordinates(*catalan_interval(bits),bits,degree,reciprocal)
    n = degree+1
    basis = [[int(i==j) for j in range(n)] for i in range(n)]
    for current in [*range(step,target,step), target]:
        rounded = nearest(powers,bits,current)
        rows = [row+[dot(row,rounded)] for row in basis]
        reduce_rows(rows)
        basis = [row[:-1] for row in rows]
    height,_ = bound_basis(basis,rounded)
    print(f"degree={degree} bits={target} certified_height_bits={height.bit_length()-1}", flush=True)
    return basis


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("degree",type=int)
    parser.add_argument("bits",type=int)
    parser.add_argument("output",type=Path)
    parser.add_argument("--reciprocal",action="store_true")
    args = parser.parse_args()
    basis = find_basis(args.degree,args.bits,args.reciprocal)
    with args.output.open("w",encoding="utf-8") as f:
        json.dump({"degree":args.degree,"scale_bits":args.bits,"basis":basis},f,separators=(",",":"))
        f.write("\n")
