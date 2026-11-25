"""Construct integer vectors attaining the affine target just above the certified boxes."""

import argparse
import itertools
import json
from fractions import Fraction as Q
from math import gcd
from pathlib import Path

from check_lift import evaluate
from lattice_duals import affine_data, reduced_basis


def determinant(a):
    if not a:
        return 1
    if len(a) == 1:
        return a[0][0]
    if len(a) == 2:
        return a[0][0]*a[1][1]-a[0][1]*a[1][0]
    return sum((-1)**j*x*determinant([r[:j]+r[j+1:] for r in a[1:]])
               for j, x in enumerate(a[0]))


def adjugate(a):
    n = len(a)
    return [[(-1)**(i+j)*determinant([r[:i]+r[i+1:] for k,r in enumerate(a) if k!=j])
             for j in range(n)] for i in range(n)]


def flat_representation(H, coordinates, gram, v, previous):
    """Find a small maximum-norm real representation and verify its equality exactly."""
    n = len(coordinates)
    directions = reduced_basis(gram)
    columns = [[sum(a*b for a,b in zip(row,d)) for d in directions] for row in coordinates]
    target = [H*sum(a*b for a,b in zip(v,d)) for d in directions]
    scales = [max(abs(c[j]) for c in columns) for j in range(3)]
    bound = max(map(abs,previous))
    approx_columns = [[c[j]/scales[j] for j in range(3)] for c in columns]
    approx_target = [float(Q(t,s)/bound) for t,s in zip(target,scales)]

    def cross(x, y):
        return [x[1]*y[2]-x[2]*y[1], x[2]*y[0]-x[0]*y[2], x[0]*y[1]-x[1]*y[0]]

    candidates = []
    for i in range(n):
        for j in range(i):
            x,y,z = cross(approx_columns[i],approx_columns[j])
            support = sum(abs(x*a+y*b+z*c) for a,b,c in approx_columns)
            if support:
                score = abs(x*approx_target[0]+y*approx_target[1]+z*approx_target[2])/support
                candidates.append((score,i,j))
    # Floating point only orders a small set of candidate facets.
    for _, i, j in sorted(candidates, reverse=True)[:8]:
        normal = cross(columns[i],columns[j])
        products = [sum(x*y for x,y in zip(normal,c)) for c in columns]
        if sum(x==0 for x in products) != 2:
            continue
        direction = sum(x*y for x,y in zip(normal,target))
        support = sum(map(abs,products))
        signs = [(1 if x>0 else -1 if x<0 else 0)*(1 if direction>0 else -1) for x in products]
        cap = Q(abs(direction),support)
        real = [s*cap for s in signs]
        residual = [t*support-abs(direction)*sum(s*c[k] for s,c in zip(signs,columns))
                    for k,t in enumerate(target)]
        axis = next(k for k,x in enumerate(normal) if x)
        a,b = (axis+1)%3,(axis+2)%3
        det = columns[i][a]*columns[j][b]-columns[i][b]*columns[j][a]
        real[i] = Q(residual[a]*columns[j][b]-residual[b]*columns[j][a], support*det)
        real[j] = Q(columns[i][a]*residual[b]-columns[i][b]*residual[a], support*det)
        if max(map(abs,real)) <= cap:
            assert all(sum(x*c[k] for x,c in zip(real,columns)) == t for k,t in enumerate(target))
            return real
    return previous


def construct(m):
    steps = []
    H, columns, basis, coordinates, gram, scale = affine_data(m, steps)
    n, rank = len(columns), len(gram)
    dual_gram = adjugate(gram)
    reduced = reduced_basis(dual_gram)
    gram_det = determinant(gram)
    best = None
    for coeffs in itertools.product(range(-3,4), repeat=rank):
        v = [sum(t*r[i] for t,r in zip(coeffs,reduced)) for i in range(rank)]
        if v[0] % 2 == 0:
            continue
        vector = [sum(x*y for x,y in zip(row,v)) for row in dual_gram]
        numerator = [H*sum(x*y for x,y in zip(c,vector)) for c in coordinates]
        size = max(map(abs,numerator))
        if best is None or size < best[0]:
            best = size, v, numerator
    _, v, numerator = best
    real = [Q(x,gram_det) for x in numerator]
    if rank == 3:
        real = flat_representation(H, coordinates, gram, v, real)
    target = [sum(t*r[i] for t,r in zip(v,basis)) for i in range(rank)]

    # Reverse the row operations on one vector. Modulo the first minor suffices
    # because that minor times Z^rank lies in the first rank rows' span.
    base = columns[:rank]
    det_base = determinant(base)
    modulus = abs(det_base)
    integer = [v[0]*scale,*v[1:],*([0]*(n-rank))]
    for i, j, a, b, c, d in reversed(steps):
        if i == j:
            integer[i] = a*integer[i] % modulus
        else:
            x, y = integer[i], integer[j]
            integer[i], integer[j] = (a*x+c*y)%modulus, (b*x+d*y)%modulus
    residual = [t-sum(z*row[j] for z,row in zip(integer[rank:],columns[rank:]))
                for j,t in enumerate(target)]
    inverse_numerator = adjugate(base)
    for j in range(rank):
        value, rem = divmod(sum(x*row[j] for x,row in zip(residual,inverse_numerator)),det_base)
        assert rem == 0
        integer[j] = value

    difference = [z-x for z,x in zip(integer,real)]
    for i in range(n-rank):
        consecutive = columns[i:i+rank+1]
        kernel = [(-1)**j*determinant(consecutive[:j]+consecutive[j+1:]) for j in range(rank+1)]
        common = gcd(*kernel)
        kernel = [x//common for x in kernel]
        assert kernel[0]
        coefficient = difference[i]/kernel[0]
        rounded = round(coefficient)
        for j, x in enumerate(kernel):
            difference[i+j] -= coefficient*x
            integer[i+j] -= rounded*x
    assert all(x == 0 for x in difference)
    assert all(sum(z*c[j] for z,c in zip(integer,columns)) == target[j] for j in range(rank))
    if sum(z*c[1] for z,c in zip(integer,columns)) < 0:
        integer = [-z for z in integer]
    return {"m":m, "coefficients_in_increasing_b":integer, "evaluation":evaluate(m,integer)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--total", type=int)
    args = parser.parse_args()
    if args.total:
        row = construct(args.total)
        print(row["m"], row["evaluation"]["ceiling_log2_coefficient_maximum"])
    else:
        rows = [construct(m) for m in (32,68,256,512,1024)]
        result = json.dumps(rows, indent=2)+"\n"
        path = Path(__file__).with_name("positive-lift.json")
        if args.write:
            path.write_text(result, encoding="utf-8")
        elif path.read_text(encoding="utf-8") != result:
            raise SystemExit("positive affine vector mismatch")
        for row in rows:
            print(row["m"], row["evaluation"]["ceiling_log2_coefficient_maximum"])
