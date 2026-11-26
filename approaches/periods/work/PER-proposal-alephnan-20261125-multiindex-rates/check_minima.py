"""Certify a lower bound for the minimum norm at every recorded positive affine lift."""

import argparse
import json
from fractions import Fraction as Q
from math import ceil, floor, isqrt
from pathlib import Path

from construct_lifts import adjugate, determinant
from lattice_duals import affine_data, reduced_basis


def candidates(H, rows, gram, threshold):
    """Enumerate the entire ellipsoid from the least-squares lower bound."""
    a = adjugate(gram)
    basis = reduced_basis(a)
    bound = Q(len(rows)*threshold**2*determinant(gram),H**2)
    inner = [[sum(x*a[i][j]*y for i,x in enumerate(r) for j,y in enumerate(s))
              for s in basis] for r in basis]
    norms = []
    mu = [[],[],[]]
    for i in range(3):
        for j in range(i):
            numerator = inner[i][j]-sum(mu[i][k]*mu[j][k]*norms[k] for k in range(j))
            mu[i].append(numerator/Q(norms[j]))
        norms.append(inner[i][i]-sum(mu[i][k]**2*norms[k] for k in range(i)))
    coefficients = [0,0,0]
    def visit(j, cost):
        if j < 0:
            v = [sum(n*r[i] for n,r in zip(coefficients,basis)) for i in range(3)]
            if v[0] > 0 and v[0] % 2:
                yield v
            return
        center = -sum(mu[k][j]*coefficients[k] for k in range(j+1,3))
        limit = (bound-cost)/norms[j]
        radius = isqrt(limit.numerator//limit.denominator)+1
        for k in range(ceil(center-radius),floor(center+radius)+1):
            updated = cost+(k-center)**2*norms[j]
            if updated <= bound:
                coefficients[j] = k
                yield from visit(j-1,updated)
    return list(visit(2,0))


def cross(a, b):
    return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]


def certify(m, upper, supplied=None):
    H, _, _, rows, gram, _ = affine_data(m)
    vs = candidates(H, rows, gram, upper)
    if supplied is None:
        reduced = reduced_basis(gram)
        columns = [[sum(a*b for a,b in zip(row,d)) for d in reduced] for row in rows]
        scales = [max(abs(c[j]) for c in columns) for j in range(3)]
        fp = [[x/s for x,s in zip(row,scales)] for row in columns]
        directions = []
        for i, row in enumerate(fp):
            for j in range(i):
                a,b,c = cross(row,fp[j])
                support = sum(abs(a*x+b*y+c*z) for x,y,z in fp)
                if support:
                    directions.append((a/support,b/support,c/support,i,j))
        pairs = set()
        for v in vs:
            x,y,z = [H*sum(a*b for a,b in zip(v,d))/(s*upper) for d,s in zip(reduced,scales)]
            _,_,_,i,j = max(directions, key=lambda d:abs(d[0]*x+d[1]*y+d[2]*z))
            pairs.add((i,j))
        pairs = [list(pair) for pair in sorted(pairs)]
    else:
        pairs = supplied
    assert pairs and vs
    supports = []
    for i,j in pairs:
        assert 0 <= j < i < len(rows)
        normal = cross(rows[i],rows[j])
        support = sum(abs(sum(x*y for x,y in zip(normal,row))) for row in rows)
        assert support
        supports.append((normal,support))
    lower = upper
    for v in vs:
        point_lower = 0
        for normal,support in supports:
            numerator = H*abs(sum(x*y for x,y in zip(normal,v)))
            point_lower = max(point_lower,(numerator+support-1)//support)
        lower = min(lower,point_lower)
    return {"m":m,"ellipsoid_half_candidates":len(vs),"support_pairs":pairs,
            "lower_integer_coefficient_bound":lower, "upper_integer_coefficient_bound":upper}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write",action="store_true")
    parser.add_argument("--total",type=int)
    args = parser.parse_args()
    package = Path(__file__).resolve().parent
    positive = json.loads((package/"positive-lift.json").read_text())
    path = package/"minimum-bounds.json"
    saved = {} if args.write or args.total else {r["m"]:r for r in json.loads(path.read_text())}
    output = []
    for row in positive:
        m = row["m"]
        if args.total and args.total != m:
            continue
        upper = row["evaluation"]["coefficient_maximum"]
        assert upper == max(map(abs,row["coefficients_in_increasing_b"]))
        supplied = None if not saved else saved[m]["support_pairs"]
        cert = certify(m,upper,supplied)
        if saved:
            assert cert == saved[m]
        output.append(cert)
        print(f"m={m}, {cert['ellipsoid_half_candidates']} triples, "
              f"integer bound gap has {(upper-cert['lower_integer_coefficient_bound']).bit_length()} bits",
              flush=True)
    if args.write:
        path.write_text(json.dumps(output,indent=2)+"\n",encoding="utf-8")
