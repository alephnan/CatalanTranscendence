"""Exact coefficient checks for both Taylor centers of the swept family."""

import argparse
from fractions import Fraction as F
from functools import lru_cache
from math import comb, lcm
from pathlib import Path


def mul(left, right):
    return [sum(left[j] * right[i-j] for j in range(i+1))
            for i in range(len(left))]


def scale(values, factor):
    return [factor*x for x in values]


def add(*terms):
    return [sum(values) for values in zip(*terms)]


def compose(coeff, inner):
    assert not inner[0]
    result = [F(0)] * len(inner)
    for factor in reversed(coeff):
        result = mul(result, inner)
        result[0] += factor
    return result


def primitive(values):
    return [F(0)] + [F(values[i-1], i) for i in range(1, len(values))]


def powers(series, count):
    table = [[F(1)] + [F(0)]*(len(series)-1)]
    for _ in range(count):
        table.append(mul(table[-1], series))
    return table


@lru_cache(None)
def prefix_lcm(limit):
    return lcm(*range(1, limit+1))


def clearing(order, s, center):
    clearing = 64**order
    for j in range(1, s+1):
        limit = (2*order+s)//j if center == 'origin' else order//j
        clearing *= prefix_lcm(limit)**2
    return clearing


def all_monomials(series, degree, center, y):
    """Test homogeneous powers, y translations, and all preceding orders."""
    tables = [powers(f,degree) for f in series]
    outputs, orders = 0, len(y)
    shifts = powers(y,3)
    for a in range(degree+1):
        for b in range(degree-a+1):
            xz = mul(tables[0][a], tables[1][b])
            for c in range(degree-a-b+1):
                monomial = mul(xz,tables[2][c])
                for shift in shifts:
                    values = mul(shift,monomial)
                    assert all((v*clearing(r,degree,center)).denominator == 1
                               for r,v in enumerate(values))
                    outputs += orders
    return outputs


def first_coefficient_check():
    count = 0
    for p in (5,7,11,13):
        for b in range(1,4):
            order = b*p + 2
            # k=log(1+y), Q=y^2 (Z-S_{p-1})^b.
            k = [F(0)] + [F((-1)**(j-1),j) for j in range(1,order+1)]
            residual = [F(0) if j < p else x for j,x in enumerate(k)]
            leading = powers(residual,b)[-1]
            assert all(x == 0 for x in leading[:b*p])
            assert leading[b*p].denominator == p**b
            assert order < p*p
            count += 1
    return count



def layer_pivot_check():
    for p in (5,7):
        degree, order = 3, 3*p+2
        assert order < p*p
        columns = []
        for r in range(order+1):
            a = min(degree,r//p)
            # The selected member in layer a is log(1+(a+1)y).
            base = [F(0)] + [F((-1)**(i-1)*(a+1)**i,i) for i in range(1,order+1)]
            shift = r-a*p
            column = [F(0)]*shift + powers(base,a)[-1][:order+1-shift]
            for t,x in enumerate(column):
                val = p**a*x
                assert val.denominator % p
                if t <= r:
                    assert (val.numerator % p != 0) == (t == r)
            columns.append(column)
        # An exact rational inverse of the row-scaled minor supplies coefficients
        # regular at p and an unscaled Taylor vector with all earlier entries zero.
        rows = [[col[r]*p**min(degree,r//p) for col in columns] + [F(r==order)]
                for r in range(order+1)]
        for i in range(order+1):
            pivot = next(j for j in range(i,order+1) if rows[j][i].numerator % p)
            rows[i],rows[pivot] = rows[pivot],rows[i]
            unit = rows[i][i]
            rows[i] = [x/unit for x in rows[i]]
            for j in range(order+1):
                if j != i and rows[j][i]:
                    factor = rows[j][i]
                    rows[j] = [x-factor*y for x,y in zip(rows[j],rows[i])]
        values = [row[-1] for row in rows]
        assert all(x.denominator % p for x in values)
        leading = [sum(x*col[r] for x,col in zip(values, columns)) for r in range(order+1)]
        assert leading == [F(0)]*order + [F(1,p**degree)]
    return 2


def math_check():
    # For |v|<=1/20 the strict rate exceeds 1 even using e<3.
    assert F(40,399) < F(1,9) and F(27,20)**8/F(5,2) > 3
    n, s = 14, 4
    u = [F(0),F(1)] + [F(0)]*(n-2)
    one = [F(1)] + [F(0)]*(n-1)
    y_origin = add(u,scale(one,-1))
    z = [F(0)] + [F(1,2**i) for i in range(1,n)]
    f = compose([F((-1)**i,(2*i+1)**2) for i in range(n)], z)
    j = compose([F((-1)**i,2*i+1) for i in range(n)], z)
    arg = scale(mul(u,add(one,scale(u,-1))), F(1,64))
    log1p = [F(0)] + [F((-1)**(i-1),i) for i in range(1,n)]
    k = compose(log1p,arg)
    assert (f[0],j[0],k[0],f[1],j[1],k[1]) == (1,1,0,F(-1,18),F(-1,6),F(1,64))
    origin_count = all_monomials((f,j,k),s,'origin',y_origin)

    # Use v=(sqrt(z)-1)/(sqrt(z)+1), with sample algebraic-data
    # constants chosen integral so no additional algebraic clearing is needed.
    y = [F(0) if i % 2 == 0 else F(2*(-1)**((i-1)//2)) for i in range(n)]
    b = [F(1)] + [F(2*(-1)**i) for i in range(1,n)]
    angle = [F(0) if i % 2 == 0 else F((-1)**((i-1)//2),i) for i in range(n)]
    log_r = [F(0) if i % 2 == 0 else F(2,i) for i in range(n)]
    dlog_r = [F(2) if i % 2 == 0 else F(0) for i in range(n)]
    integral = primitive(mul(angle,dlog_r))
    end_u = add(one,y)
    k_end = compose(log1p,scale(mul(end_u,scale(y,-1)), F(1,64)))
    assert k_end[0] == 0 and k_end[1] == F(-1,32)
    end_count = 0
    for alpha, initial_angle in ((2,3),(-1,0),(0,-2)):
        x = mul(b,add(scale(one,alpha),scale(log_r,initial_angle),integral))
        z_end = mul(b,add(scale(one,initial_angle),angle))
        end_count += all_monomials((x,z_end,k_end),s,'endpoint',y)
        assert x[:2] == [alpha,2*(initial_angle-alpha)]
        assert z_end[:2] == [initial_angle,1-2*initial_angle]
    assert origin_count == comb(s+3,3)*4*n
    first_count = first_coefficient_check()
    layers = layer_pivot_check()
    return [f"First surviving log coefficient: {first_count} prime/power witnesses attain their full denominator.",
            f"Layer-specific logs: {layers} exact local solves leave only the final p^(-3) coefficient.",
            f"Origin: {origin_count} rational monomial/translation coefficients cleared.",
            f"Endpoint: {end_count} rational coefficients cleared at three initial pairs.",
            "Actual origin slopes -1/18, -1/6, 1/64; closed-log endpoint v-slope -1/32.",
            "Disk inequalities verified: 40/399 < 1/9 and (27/20)^8/(5/2) > 3."]


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    answer = '\n'.join(math_check()) + '\n'
    if args.check and Path(__file__).with_name('contact-output.txt').read_text() != answer:
        raise SystemExit('Recorded output differs.')
    print(answer,end='')
